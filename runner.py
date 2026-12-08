#!/usr/bin/env python3
"""
AgencyOS company-workflow simulation harness.

One runner, one scenario file per company. The runner behaves like real companies
using AgencyOS: it grows data (projects, tasks, content, invoices, time entries)
and times the API as that data grows.

Modes
  seed    create a bounded slice of company data as fast as is safe
  live    one burst of realistic activity (the 15-minute cron uses this)
  probe   timed read scenarios only (dashboard, lists, reports)
  reset   remove everything this harness created (tagged SIM)
  report  build the daily report from stored history and deliver it

Everything created is tagged SIM in the fields the API exposes (tags, notes,
description, title prefix), so one reset removes all of it.

Safety: free-tier test server (256 MB). Defaults are deliberately small:
--workers 10, --max-requests 120 per burst, 1.2 s minimum spacing per worker.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import secrets
import re
import statistics
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

TAG = "SIM"
MARK = "SIM-"            # title/name prefix used to recognise our rows
CAIRO = ZoneInfo("Africa/Cairo")
UTC = timezone.utc
COLD_MS = 2500           # a first response slower than this means the site was asleep

# ---------------------------------------------------------------------------
# daily weight curve (Africa/Cairo). Peak 08:00-11:00, moderate afternoon,
# near zero overnight. Scaled by how many companies the harness runs.
# ---------------------------------------------------------------------------
HOURLY_WEIGHT = {
    0: 0.02, 1: 0.02, 2: 0.02, 3: 0.02, 4: 0.03, 5: 0.05,
    6: 0.15, 7: 0.40,
    8: 1.00, 9: 1.00, 10: 1.00, 11: 0.90,
    12: 0.55,
    13: 0.70, 14: 0.75, 15: 0.70, 16: 0.60,
    17: 0.45, 18: 0.30, 19: 0.18, 20: 0.10, 21: 0.06,
    22: 0.04, 23: 0.03,
}


def now_cairo() -> datetime:
    return datetime.now(CAIRO)


def weight_for(moment: datetime) -> float:
    """Interpolate the curve at the given Cairo-local moment."""
    h = moment.hour + moment.minute / 60.0
    lo = int(h) % 24
    hi = (lo + 1) % 24
    frac = h - int(h)
    return HOURLY_WEIGHT[lo] * (1 - frac) + HOURLY_WEIGHT[hi] * frac


# ---------------------------------------------------------------------------
# metrics
# ---------------------------------------------------------------------------
GUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
NUM_RE = re.compile(r"/(?:\d{2,})(?=/|$)")
SECRET_RE = re.compile(r"(?i)(bearer\s+[A-Za-z0-9._\-]+|eyJ[A-Za-z0-9._\-]{10,}|gh[pousr]_[A-Za-z0-9]{10,}|xkeysib-[A-Za-z0-9\-]+)")


def template_path(path: str) -> str:
    p = path.split("?")[0]
    p = GUID_RE.sub("{id}", p)
    p = NUM_RE.sub("/{n}", p)
    return p


def scrub(text: str, limit: int = 240) -> str:
    """Never let a token or a full body into a report."""
    if not text:
        return ""
    t = SECRET_RE.sub("<redacted>", text)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:limit]


OBJ_KEYS = ("taskNumber", "invoiceNumber", "projectNumber", "contentNumber", "employeeNumber",
            "title", "name", "companyName", "description")


def _obj_from(payload) -> str:
    """The thing the call acts on, taken from the request body when it is obvious."""
    if not isinstance(payload, dict):
        return ""
    for k in OBJ_KEYS:
        v = payload.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()[:80]
    items = payload.get("items")
    if isinstance(items, list) and items and isinstance(items[0], dict):
        d = items[0].get("description")
        if isinstance(d, str):
            return d[:80]
    return ""


def _who(ev: dict) -> str:
    actor = ev.get("actor") or ""
    role = ev.get("role") or ""
    handle = actor.split("@")[0] if actor else "system"
    name = ev.get("name") or ""
    if name:
        return f"{name} ({role})" if role else name
    if role:
        return f"{role} {handle}"
    return handle


def narrate(ev: dict) -> str:
    """One plain English sentence for one API call."""
    label = ev.get("label") or ""
    ep = ev.get("endpoint") or ""
    who, obj = _who(ev), ev.get("obj") or ""
    is_content = "/api/content" in ep
    is_task = "/api/tasks" in ep
    is_invoice = "/api/finance/invoices" in ep
    if label == "permission_gap":
        return f"note: {ev.get('detail') or ''}"
    if label == "create_agency":
        return f"{who} created the agency {obj or ''}".strip()
    if label.startswith("login:"):
        return f"{who} signed in"
    if label in ("context",):
        return f"{who} loaded their workspace context"
    if label in ("members",):
        return f"{who} listed the people in the workspace"
    if label == "clients":
        return f"{who} opened the client list"
    if label == "create_project":
        return f"{who} created project {obj or '(unnamed)'}"
    if label == "add_member":
        return f"{who} added a person to the project team"
    if label == "create_task":
        return f"{who} created task {obj or '(untitled)'}"
    if label == "move_task":
        return f"{who} moved task {obj or '(unnamed)'} to {ev.get('detail') or 'the next status'}"
    if label == "comment_task":
        return f"{who} commented on task {obj or '(unnamed)'}"
    if label in ("submit_review", "submit_content"):
        return f"{who} submitted {'content' if is_content else 'task'} {obj or '(unnamed)'} for review"
    if label in ("review_decision",):
        return f"{who} approved {'content' if is_content else 'task'} {obj or '(unnamed)'}"
    if label == "complete_task":
        return f"{who} completed task {obj or '(unnamed)'}"
    if label == "log_time":
        return f"{who} logged time on task {obj or '(unnamed)'}"
    if label == "create_content":
        return f"{who} created content {obj or '(untitled)'}"
    if label == "approve_content":
        return f"{who} approved content {obj or '(unnamed)'}"
    if label == "create_invoice":
        return f"{who} created invoice {obj or '(unnumbered)'}"
    if label == "send_invoice":
        return f"{who} sent invoice {obj or '(unnumbered)'} to the client"
    if label == "record_payment":
        return f"{who} recorded a payment on invoice {obj or '(unnumbered)'}"
    if label == "create_expense":
        return f"{who} recorded an expense {obj or ''}".strip()
    if label == "create_lead":
        return f"{who} created lead {obj or '(unnamed)'}"
    if label.startswith("read"):
        return f"{who} opened {label.replace('read_', '').replace('_', ' ') or 'a screen'}"
    if label.startswith("screen:"):
        return f"{who} opened the {label.split(':', 1)[1].replace('.', ' ')} screen"
    if label.startswith("seed_"):
        return f"{who} seeded {label.split('_', 1)[1].replace('_', ' ')} {obj or ''}".strip()
    verb = "wrote" if ev.get("write") else "read"
    return f"{who} {verb} {ep}{(' ' + obj) if obj else ''}"


def narrative_lines(events: list[dict]) -> list[str]:
    """Chronological story: one line per call, failures inline where they happened."""
    out = []
    for ev in sorted(events, key=lambda e: e.get("ts") or ""):
        ts = (ev.get("ts") or "")[11:19]
        line = f"{ts}  {narrate(ev)}"
        if ev.get("error"):
            body = (ev.get("response") or "").replace("\n", " ")[:220]
            line += f"  -> FAILED {ev.get('status')} {ev.get('error_code') or ''} {body}".rstrip()
        out.append(line)
    return out


class Recorder:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.events: list[dict] = []
        self.writes = 0
        self.started = time.time()
        self.max_requests = 10 ** 9

    def add(self, **ev) -> None:
        with self.lock:
            ev["ts"] = datetime.now(UTC).isoformat()
            ev.setdefault("cold", False)
            self.events.append(ev)
            if ev.get("write"):
                self.writes += 1

    def budget_left(self) -> bool:
        with self.lock:
            return len(self.events) < self.max_requests

    def summary(self) -> dict:
        with self.lock:
            evs = list(self.events)
        return {
            "requests": len(evs),
            "writes": sum(1 for e in evs if e.get("write")),
            "errors": sum(1 for e in evs if e.get("error")),
            "wall_seconds": round(time.time() - self.started, 1),
            "events": evs,
        }


REC = Recorder()

# Product observations worth keeping: where the app's real permissions or data
# scope differ from what the role name implies.
FINDINGS: list[str] = []

# Every create that names a client gets its client read back in the same run: a 404
# on a client that reads back Active is a product defect, on one that reads back
# Inactive or gone it is our own stale id.
CLIENT_CHECKS: list[dict] = []
CLIENT_404: list[dict] = []


def note_finding(text: str) -> None:
    with REC.lock:
        if text not in FINDINGS:
            FINDINGS.append(text)


def note_permission_gap(text: str) -> None:
    """A permission gap belongs in the narrative where it happened, not only in the
    findings list: a step that had to be re-routed must not look like the app refused it."""
    note_finding(text)
    REC.add(endpoint="runner permission", status=0, ms=0, error=None, error_code="",
            write=False, cold=False, label="permission_gap", detail=text)


# ---------------------------------------------------------------------------
# HTTP client
# ---------------------------------------------------------------------------
class Api:
    def __init__(self, base_url: str, timeout: int = 90) -> None:
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.tokens: dict[str, str] = {}
        self.agencies: dict[str, str] = {}
        self.lock = threading.Lock()

    def request(self, method: str, path: str, *, token=None, agency=None,
                payload=None, label=None, write=False, cold=False, soft=False,
                actor=None, role=None, obj=None, name=None, detail=None,
                company=None):
        url = self.base + path
        headers = {"Accept": "application/json"}
        if token:
            headers["Authorization"] = "Bearer " + token
        if agency:
            headers["X-Agency-Id"] = agency
        data = None
        if payload is not None:
            data = json.dumps(payload).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        t0 = time.perf_counter()
        status, body, err = 0, "", None
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                status = r.status
                body = r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            status = e.code
            body = e.read().decode("utf-8", "replace")
            err = f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001 - network/timeout
            err = type(e).__name__
        ms = int((time.perf_counter() - t0) * 1000)
        parsed = None
        if body:
            try:
                parsed = json.loads(body)
            except ValueError:
                parsed = None
        if not err and status >= 400:
            err = f"HTTP {status}"
        code = ""
        if isinstance(parsed, dict):
            code = str(parsed.get("error") or parsed.get("title") or "")[:80]
        if soft and err and status < 500:
            err = None
            code = "soft:" + code
        REC.add(endpoint=f"{method} {template_path(path)}", status=status, ms=ms,
                error=err, error_code=code, write=write, cold=cold,
                label=label or "", response=scrub(body) if err else "",
                actor=actor or "", role=role or "", obj=obj or "", company=company or "",
                agency_id=agency or "",
                name=name or "", detail=detail or "")
        if err:
            raise SimError(f"{method} {path} -> {status} {code} {scrub(body, 160)}")
        return parsed if parsed is not None else body

    # -- auth ---------------------------------------------------------------
    def login(self, email: str, password: str) -> str:
        with self.lock:
            if email in self.tokens:
                return self.tokens[email]
        out = self.request("POST", "/api/identity/auth/login",
                           payload={"email": email, "password": password, "rememberMe": False},
                           label=f"login:{email}")
        tok = (out or {}).get("accessToken")
        if not tok:
            raise SimError(f"login failed for {email}: {scrub(json.dumps(out))}")
        with self.lock:
            self.tokens[email] = tok
        return tok

    def agency_of(self, token: str) -> str:
        ctx = self.request("GET", "/api/identity/context", token=token, label="context")
        return ctx["tenant"]["tenantId"]


class SimError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# company context
# ---------------------------------------------------------------------------
class Company:
    def __init__(self, api: Api, scenario: dict, password: str) -> None:
        self.api = api
        self.sc = scenario
        self.password = password
        self.name = scenario["company"]
        self.personas = scenario["personas"]
        self.currency = scenario.get("currency", "EGP")
        self.clients: list[dict] = []        # active only: an archived id is refused
        self.clients_all: list[dict] = []
        self.members: dict[str, str] = {}      # email -> userId
        self.member_names: dict[str, str] = {}  # email -> display name the app returned
        self.member_roles: dict[str, str] = {}  # email -> role name the app returned
        self._project_clients: dict[str, str] = {}  # project id -> the client it belongs to
        self._tokens: dict[str, str] = {}
        self._perms: dict[str, set[str]] = {}   # email -> permissions from /api/identity/context
        self.agency: str | None = None
        self.ready = False

    # -- setup --------------------------------------------------------------
    def drop_token(self, email: str) -> None:
        """Forget a cached token so the next call signs in again, which is what a
        permission override needs: the token issued before the grant does not
        carry the new permission."""
        self._tokens.pop(email, None)
        self._perms.pop(email, None)

    def connect(self) -> None:
        owner = self.personas[0]
        tok = self.api.login(owner["email"], self.password)
        self.agency = self.api.agency_of(tok)
        self._tokens[owner["email"]] = tok
        self.refresh_members()
        self.refresh_clients()
        self.ready = True

    def token(self, email: str) -> str:
        if email in self._tokens:
            return self._tokens[email]
        tok = self.api.login(email, self.password)
        self._tokens[email] = tok
        return tok

    def perms_of(self, email: str) -> set[str]:
        """The permissions the app actually grants this persona."""
        if email not in self._perms:
            ctx = self.api.request("GET", "/api/identity/context",
                                   token=self.token(email), label="context") or {}
            self._perms[email] = set(ctx.get("permissions") or [])
        return self._perms[email]

    def can(self, email: str, need: tuple[str, ...]) -> bool:
        if not need:
            return True
        have = self.perms_of(email)
        return any(n in have for n in need)

    def role_of(self, email: str) -> str:
        for p in self.personas:
            if p.get("email") == email:
                return p.get("role") or p.get("key") or ""
        return ""

    def name_of(self, email: str) -> str:
        """Display name the app returns, else the name in the scenario, else empty.

        Never invented: an account with no display name renders as role + handle.
        """
        if email in self.member_names:
            return self.member_names[email]
        for p in self.personas:
            if p.get("email") == email and p.get("name"):
                return p["name"]
        return ""

    def call(self, email: str, method: str, path: str, payload=None, *, write=False, label=None, soft=False,
             obj=None, detail=None):
        return self.api.request(method, path, token=self.token(email),
                                agency=self.agency, payload=payload, write=write, label=label, soft=soft,
                                actor=email, role=self.role_of(email), obj=obj or _obj_from(payload),
                                name=self.name_of(email), detail=detail, company=self.name)

    def refresh_members(self) -> None:
        """Every person in the workspace, not just the first page.

        The endpoint caps a page at 100 rows whatever pageSize asks for and answers
        with totalCount, so a single call leaves everyone past row 100 without a
        user id (which silently blocked stories that need a specific persona).
        """
        owner = self.personas[0]["email"]
        page, seen, total = 1, 0, None
        while page <= 40:
            try:
                tm = self.call(owner, "GET",
                               f"/api/tenant/agencies/{self.agency}/team-members"
                               f"?page={page}&pageSize=200",
                               label="team_members") or {}
            except SimError:
                break
            rows = tm.get("members") or []
            if total is None:
                try:
                    total = int(tm.get("totalCount"))
                except (TypeError, ValueError):
                    total = None
            for m in rows:
                email = (m.get("email") or "").lower()
                if not email:
                    continue
                self.members[email] = m.get("userId", "")
                if m.get("fullName"):
                    self.member_names[email] = m["fullName"]
                if m.get("roleName"):
                    self.member_roles[email] = m["roleName"]
            seen += len(rows)
            if not rows or (total is not None and seen >= total) or len(rows) < 100:
                break
            page += 1
        if total is not None and seen < total:
            note_finding(f"{self.name}: read {seen} of {total} team members in {page} page(s)")
        rows = self.call(owner, "GET", "/api/mentions/members", label="members") or []
        for r in rows:
            self.members.setdefault(r.get("userName", ""), r.get("userId", ""))
        # display names come from the app; nothing is invented here
        for r in rows:
            email = r.get("userName") or r.get("email") or ""
            for key in ("displayName", "fullName", "name", "firstName"):
                v = r.get(key)
                if isinstance(v, str) and v.strip() and v.strip() != email:
                    self.member_names[email] = v.strip()
                    break

    def refresh_clients(self) -> None:
        out = self.call(self.personas[0]["email"], "GET", "/api/crm/clients", label="clients") or {}
        rows = out.get("clients", []) if isinstance(out, dict) else []
        self.clients_all = rows
        active = [r for r in rows if str(r.get("status") or "").lower() == "active"]
        if rows and not active:
            FINDINGS.append("this agency lists clients but none of them is Active, so an "
                            "archived row has to be used and the create is refused")
        self.clients = active or rows

    def client_status(self, email: str, client_id: str | None) -> str:
        """Read one client back and say what the app gives it now.

        A 404 on the read itself is separated from a status: the app answered 404 for an
        id the agency's own list still carries (readback-404-listed, the defect) or for one
        the list no longer carries (readback-404-unlisted, a client that is really gone).
        """
        if not client_id:
            return "unknown"
        try:
            out = self.call(email, "GET", f"/api/crm/clients/{client_id}", label="client_readback")
        except SimError as e:
            if " 404 " in f" {e} ":
                try:
                    self.refresh_clients()
                except SimError:
                    pass
                listed = any(str(r.get("id")) == str(client_id) for r in self.clients_all)
                return "readback-404-listed" if listed else "readback-404-unlisted"
            return "unreadable"
        row = out.get("client") if isinstance(out, dict) else None
        return str((row or {}).get("status") or "unknown")

    def ensure_active_client(self, email: str, client_id: str | None) -> str | None:
        """A client id has to be active at the moment it is used: an archive or a reset
        can leave a cached id that the app will refuse."""
        ids = [r.get("id") for r in self.clients if r.get("id")]
        if client_id and client_id in ids:
            return client_id
        self.refresh_clients()
        ids = [r.get("id") for r in self.clients if r.get("id")]
        return client_id if client_id in ids else (ids[0] if ids else None)

    def client_of_project(self, project_id: str | None) -> str | None:
        """The client the project itself belongs to, read from the app.

        Content and invoices must name the project's own client; a client id
        picked separately produces a write the database refuses.
        """
        if not project_id:
            return None
        if not self._project_clients:
            try:
                rows = _rows(self.call(self.personas[0]["email"], "GET", "/api/projects",
                                       label="projects_for_client"), "projects", "items")
                for row in rows:
                    pid = str(row.get("id") or "")
                    cid = row.get("clientAccountId") or row.get("clientId")
                    if pid and cid:
                        self._project_clients[pid] = str(cid)
            except SimError:
                pass
        return self._project_clients.get(str(project_id))

    def user_id(self, email: str) -> str:
        if email not in self.members:
            self.refresh_members()
        return self.members.get(email, "") or self.members.get(email.lower(), "")


# ---------------------------------------------------------------------------
# actions -- every write carries the SIM tag
# ---------------------------------------------------------------------------
def create_with_client_readback(c: Company, email: str, path: str, payload: dict,
                                label: str, client_id: str | None):
    """Create something that names a client, then read that client back.

    The read-back separates a product defect (the client reads back Active and the app
    still reports it missing) from our own stale id (it reads back Inactive, Archived or
    gone). Both are recorded; only the first pages.
    """
    err = None
    out = None
    try:
        out = c.call(email, "POST", path, payload, write=True, label=label,
                     detail=json.dumps(payload)[:300])
    except SimError as e:
        err = str(e)
    state = c.client_status(email, client_id)
    CLIENT_CHECKS.append({"company": c.name, "label": label, "client_id": client_id,
                          "readback": state, "ok": err is None, "error": err or ""})
    if err and "client not found in this agency" in err.lower():
        CLIENT_404.append({"company": c.name, "label": label, "client_id": client_id,
                           "readback": state, "error": err})
    if err:
        raise SimError(err)
    return out


def act_create_project(c: Company, p: dict, bag: dict, rng: random.Random):
    if not c.clients:
        c.refresh_clients()
    client_id = c.ensure_active_client(p["email"], rng.choice(c.clients)["id"])
    body = {
        "name": f"{MARK}{c.name.split()[0]}-{rng.randint(1000, 9999)} retainer",
        "clientAccountId": client_id,
        "type": rng.choice(["Retainer", "Campaign", "Project"]),
        "priority": rng.choice(["Low", "Medium", "High"]),
        "budget": rng.choice([15000, 25000, 40000, 60000]),
        "currency": c.currency,
        "startDate": datetime.now(UTC).isoformat(),
        "endDate": (datetime.now(UTC) + timedelta(days=rng.choice([30, 45, 60]))).isoformat(),
        "description": f"{TAG} simulated engagement",
        "tags": TAG,
    }
    out = create_with_client_readback(c, p["email"], "/api/projects", body,
                                      "create_project", client_id)
    bag["project"] = out["id"]
    bag["client"] = client_id
    # the people who will work on it must be project members before tasks are
    # assigned; the API already made the creator a member, so adding them again
    # is a 409 that says nothing about the product
    for email in dict.fromkeys(list(p.get("with", [])) + list(bag.get("_members") or [])):
        if email == p["email"]:
            continue
        uid = c.user_id(email)
        if uid:
            c.call(p["email"], "POST", f"/api/projects/{out['id']}/members",
                   {"userId": uid, "role": "Contributor"}, write=True, label="add_member")
    return out["id"]


def act_create_task(c: Company, p: dict, bag: dict, rng: random.Random):
    if "project" not in bag:
        act_create_project(c, p, bag, rng)
    assignee_email = p.get("assign") or p["email"]
    uid = c.user_id(assignee_email)
    body = {
        "title": f"{MARK}{rng.choice(['design', 'copy', 'report', 'brief', 'shoot', 'edit'])} {rng.randint(100, 999)}",
        "projectId": bag["project"],
        "assigneeUserId": uid or None,
        "priority": rng.choice(["Low", "Medium", "High", "Critical"]),
        "dueDate": (datetime.now(UTC) + timedelta(days=rng.randint(1, 10))).isoformat(),
        "estimatedHours": rng.choice([2, 3, 5, 8]),
        "description": f"{TAG} simulated task",
        "tags": TAG,
    }
    # the assignee must be a project member or every later step on this task is a 403
    if uid and bag.get("project"):
        c.call(p["email"], "POST", f"/api/projects/{bag['project']}/members",
               {"userId": uid, "role": "Contributor"}, write=True, label="add_member", soft=True)
    out = c.call(p["email"], "POST", "/api/tasks", body, write=True, label="create_task")
    bag["task"] = out["id"]
    bag["task_owner"] = assignee_email
    _task_cache.setdefault(c.name, {})[out["id"]] = out.get("status", "ToDo")
    _task_owner.setdefault(c.name, {})[out["id"]] = assignee_email
    if out.get("title"):
        _task_title.setdefault(c.name, {})[out["id"]] = out["title"]
    if uid:
        _task_assignee_id.setdefault(c.name, {})[out["id"]] = uid
    return out["id"]


NEXT_STATUS = {"Backlog": "InProgress", "ToDo": "InProgress", "InProgress": "Review",
               "Review": "InProgress", "Approved": "Done", "Blocked": "InProgress"}


def act_move_task(c: Company, p: dict, bag: dict, rng: random.Random):
    picked = _pick_task(c, p, rng)
    if not picked:
        return None
    tid, current = picked
    status = NEXT_STATUS.get(current, "InProgress")
    actor = _task_owner.get(c.name, {}).get(tid) or p["email"]
    out = c.call(actor, "POST", f"/api/tasks/{tid}/status", {"status": status},
                 write=True, label="move_task", soft=True,
                 obj=_task_title.get(c.name, {}).get(tid, ""), detail=status)
    _task_cache.setdefault(c.name, {})[tid] = status
    return out


def act_comment_task(c: Company, p: dict, bag: dict, rng: random.Random):
    picked = _pick_task(c, p, rng)
    tid = bag.get("task") or (picked[0] if picked else None)
    if not tid:
        return None
    actor = _task_owner.get(c.name, {}).get(tid) or p["email"]
    return c.call(actor, "POST", f"/api/tasks/{tid}/comments",
                  {"content": f"{TAG} update: {rng.choice(['draft ready', 'waiting on assets', 'revised per notes', 'sent to review'])}"},
                  write=True, label="comment_task", obj=_task_title.get(c.name, {}).get(tid, ""))


def act_complete_task(c: Company, p: dict, bag: dict, rng: random.Random):
    picked = _pick_task(c, p, rng)
    tid = bag.get("task") or (picked[0] if picked else None)
    if not tid:
        return None
    actor = _task_owner.get(c.name, {}).get(tid) or p["email"]
    # Nobody approves their own submission: submit as the assignee, decide as a
    # different persona that holds the review permission.
    reviewer = None
    for persona in c.personas:
        email = persona.get("email")
        if email and email != actor and c.can(email, ("tasks.review", "tasks.approve")):
            reviewer = email
            break
    if not reviewer and c.personas[0].get("email") != actor:
        reviewer = c.personas[0].get("email")   # the agency owner approves if nobody else can
    try:
        c.call(actor, "POST", f"/api/tasks/{tid}/submit-review", {}, write=True,
               label="submit_review", soft=True, obj=_task_title.get(c.name, {}).get(tid, ""))
        if reviewer:
            c.call(reviewer, "POST", f"/api/tasks/{tid}/review/decision",
                   {"decision": "Approved", "comment": f"{TAG} ok"}, write=True,
                   label="review_decision", soft=True, obj=_task_title.get(c.name, {}).get(tid, ""))
    except SimError:
        pass
    out = c.call(actor, "POST", f"/api/tasks/{tid}/complete", {}, write=True,
                 label="complete_task", soft=True, obj=_task_title.get(c.name, {}).get(tid, ""))
    _task_cache.setdefault(c.name, {})[tid] = "Done"
    return out


def act_log_time(c: Company, p: dict, bag: dict, rng: random.Random):
    tid = bag.get("task")
    owner = bag.get("task_owner") or p["email"]
    if not tid:
        picked = _pick_task(c, p, rng)
        tid = picked[0] if picked else None
    if not tid:
        return None
    body = {
        "entryDate": datetime.now(UTC).isoformat(),
        "hours": rng.choice([0.25, 0.5, 1]),
        "entryType": rng.choice(["Billable", "NonBillable", "InternalWork"]),
        "description": f"{TAG} time on simulated task",
        "taskId": tid,
        "projectId": bag.get("project"),
    }
    return c.call(owner, "POST", "/api/timetracking/entries", body, write=True, label="log_time",
                  obj=_task_title.get(c.name, {}).get(tid, ""))


def act_create_content(c: Company, p: dict, bag: dict, rng: random.Random):
    if "project" not in bag:
        act_create_project(c, p, bag, rng)      # content must be linked to a project
    if "client" not in bag:
        if not c.clients:
            c.refresh_clients()
        bag["client"] = rng.choice(c.clients)["id"]
    body = {
        "title": f"{MARK}{rng.choice(['post', 'reel', 'carousel', 'story'])} {rng.randint(100, 999)}",
        "description": f"{TAG} simulated content",
        "type": rng.choice(["Post", "Carousel", "Story", "Reel", "Video"]),
        "platform": rng.choice(["Facebook", "Instagram", "LinkedIn", "TikTok"]),
        "clientId": bag["client"],
        "projectId": bag.get("project"),
        "dueDate": (datetime.now(UTC) + timedelta(days=rng.randint(1, 7))).isoformat(),
    }
    body["clientId"] = c.client_of_project(bag.get("project")) or body.get("clientId")
    try:
        out = c.call(p["email"], "POST", "/api/content", body, write=True, label="create_content",
                     detail=json.dumps(body)[:300])
    except SimError as e:
        raise SimError(f"{e} | sent {json.dumps(body)[:300]}")
    bag["content"] = out["id"]
    return out["id"]


def act_submit_content(c: Company, p: dict, bag: dict, rng: random.Random):
    cid = bag.get("content")
    if not cid:
        return None
    return c.call(p["email"], "POST", f"/api/content/{cid}/submit-review",
                  {"step": "Creative Review", "comment": f"{TAG} ready for review"},
                  write=True, label="submit_content")


def act_approve_content(c: Company, p: dict, bag: dict, rng: random.Random):
    queue = c.call(p["email"], "GET", "/api/content/approvals/queue", label="approval_queue") or []
    me = c.user_id(p["email"])
    mine = [a for a in queue if a.get("status") == "Pending"
            and str(a.get("reviewerUserId") or "") != me]
    if not mine:
        return None
    a = rng.choice(mine)
    return c.call(p["email"], "POST",
                  f"/api/content/{a['contentItemId']}/approvals/{a['id']}/decision",
                  {"decision": "Approved", "comment": f"{TAG} approved"},
                  write=True, label="approve_content", soft=True)


def act_create_invoice(c: Company, p: dict, bag: dict, rng: random.Random):
    if "client" not in bag:
        if not c.clients:
            c.refresh_clients()
        bag["client"] = rng.choice(c.clients)["id"]
    amount = rng.choice([2500, 5000, 7500, 12000])
    body = {
        "clientAccountId": bag["client"],
        "projectId": bag.get("project"),
        "taxRate": 14,
        "currency": c.currency,
        "issueDateUtc": datetime.now(UTC).isoformat(),
        "dueDateUtc": (datetime.now(UTC) + timedelta(days=14)).isoformat(),
        "notes": f"{TAG} simulated invoice",
        "items": [{"description": f"{TAG} retainer", "quantity": 1, "unitPrice": amount}],
    }
    body["clientAccountId"] = c.client_of_project(bag.get("project")) or body.get("clientAccountId")
    body["clientAccountId"] = c.ensure_active_client(p["email"], body.get("clientAccountId"))
    try:
        out = create_with_client_readback(c, p["email"], "/api/finance/invoices", body,
                                          "create_invoice", body.get("clientAccountId"))
    except SimError as e:
        raise SimError(f"{e} | sent {json.dumps(body)[:300]}")
    bag["invoice"] = out["id"]
    bag["invoice_total"] = out.get("total", amount)
    return out["id"]


def act_send_invoice(c: Company, p: dict, bag: dict, rng: random.Random):
    iid = bag.get("invoice")
    if not iid:
        return None
    return c.call(p["email"], "POST", f"/api/finance/invoices/{iid}/send", write=True, label="send_invoice")


def act_record_payment(c: Company, p: dict, bag: dict, rng: random.Random):
    iid = bag.get("invoice")
    if not iid:
        return None
    body = {
        "invoiceId": iid,
        "amount": bag.get("invoice_total", 2500),
        "method": "BankTransfer",
        "reference": f"{TAG}-PAY-{rng.randint(1000, 9999)}",
        "notes": f"{TAG} simulated payment",
    }
    return c.call(p["email"], "POST", "/api/finance/payments", body, write=True, label="record_payment")


def act_create_expense(c: Company, p: dict, bag: dict, rng: random.Random):
    body = {
        "category": rng.choice(["Software", "Advertising", "Freelancers", "Office"]),
        "projectId": bag.get("project"),
        "vendor": f"{TAG} Vendor {rng.randint(10, 99)}",
        "amount": rng.choice([120, 300, 750]),
        "currency": c.currency,
        "description": f"{TAG} simulated expense",
        "expenseDateUtc": datetime.now(UTC).isoformat(),
    }
    return c.call(p["email"], "POST", "/api/finance/expenses", body, write=True, label="create_expense")


def act_create_lead(c: Company, p: dict, bag: dict, rng: random.Random):
    body = {
        "companyName": f"{MARK}lead {rng.randint(1000, 9999)}",
        "contactName": "SIM Contact",
        "contactEmail": f"sim{rng.randint(1000, 9999)}@example.test",
        "industry": "Retail",
        "country": "EG",
        "city": "Cairo",
        "source": "Referral",
        "priority": "Medium",
        "estimatedValue": rng.choice([10000, 25000, 50000]),
        "notes": f"{TAG} simulated lead",
    }
    out = c.call(p["email"], "POST", "/api/crm/leads", body, write=True, label="create_lead")
    bag["lead"] = out.get("id")
    return out.get("id")


# What each read needs, so a persona is never pointed at a page its role cannot open.
READ_PERMS = {
    "read_dashboard": ("__owner__",),
    "read_invoices": ("finance.view",),
    "read_reports": ("finance.view",),
    "read_content": ("content.view",),
    "read_approvals": ("content.view",),
    "read_timesheet": ("timetracking.view",),
    "read_clients": ("clients.view",),
    "read_projects": ("projects.view",),
    "read_tasks": ("tasks.view",),
}


# What each write needs, so every step runs as a persona that holds the permission.
ACTION_PERMS = {
    "create_project": ("projects.create",),
    "create_task": ("tasks.create",),
    "move_task": ("tasks.update",),
    "comment_task": ("tasks.view",),
    "complete_task": ("tasks.update",),
    "log_time": ("timetracking.manage", "timetracking.view"),
    "create_content": ("content.create",),
    "submit_content": ("content.update",),
    "approve_content": ("content.approve",),
    "create_invoice": ("finance.create",),
    "send_invoice": ("finance.update", "finance.create"),
    "record_payment": ("finance.update", "finance.create"),
    "create_expense": ("finance.create",),
    "create_lead": ("clients.create",),
    "read": (),
}

PERSONA_ORDER = ["owner", "gm", "pm", "am", "finance", "sales", "designer", "copy"]

READS = {
    "read_dashboard": ("GET", "/api/dashboard/owner"),
    "read_tasks": ("GET", "/api/tasks"),
    "read_projects": ("GET", "/api/projects"),
    "read_clients": ("GET", "/api/crm/clients"),
    "read_content": ("GET", "/api/content/kanban"),
    "read_invoices": ("GET", "/api/finance/invoices"),
    "read_timesheet": ("GET", "/api/timetracking/entries"),
    "read_reports": ("GET", "/api/reports/monthly"),
    "read_approvals": ("GET", "/api/content/approvals/queue"),
}


def act_read(c: Company, p: dict, bag: dict, rng: random.Random):
    allowed = [n for n in READS
               if "__owner__" in READ_PERMS.get(n, ())
               and "Owner" in (p.get("role") or "")
               or c.can(p["email"], READ_PERMS.get(n, ()))]
    if not allowed:
        note_permission_gap(f"{p.get('key') or p['email']} holds no read permission here, "
                            f"so no screen was opened as them")
        return None
    name = p.get("read") if p.get("read") in allowed else rng.choice(allowed)
    method, path = READS[name]
    if name == "read_reports":
        if not c.clients:
            c.refresh_clients()
        client = rng.choice(c.clients)["id"]
        today = now_cairo()
        path = (f"/api/reports/monthly?clientId={client}"
                f"&month={today.month}&year={today.year}")
    return c.call(p["email"], method, path, label=name)


ACTIONS = {
    "create_project": act_create_project,
    "create_task": act_create_task,
    "move_task": act_move_task,
    "comment_task": act_comment_task,
    "complete_task": act_complete_task,
    "log_time": act_log_time,
    "create_content": act_create_content,
    "submit_content": act_submit_content,
    "approve_content": act_approve_content,
    "create_invoice": act_create_invoice,
    "send_invoice": act_send_invoice,
    "record_payment": act_record_payment,
    "create_expense": act_create_expense,
    "create_lead": act_create_lead,
    "read": act_read,
}

_task_cache: dict[str, dict[str, str]] = {}     # company -> {task id: status}
_task_owner: dict[str, dict[str, str]] = {}     # company -> {task id: assignee email}
_task_assignee_id: dict[str, dict[str, str]] = {}  # company -> {task id: assignee userId}
_task_title: dict[str, dict[str, str]] = {}       # company -> {task id: title}


def _pick_task(c: Company, p: dict, rng: random.Random, own_only: bool = True):
    """Pick an open SIM task this persona may act on.

    The task API rejects a status move or a comment from anyone who is not the
    assignee, so a random SIM task produces a 403 that says nothing about the
    app. own_only restricts the pool to tasks assigned to this persona.
    """
    key = c.name
    if not _task_cache.get(key):
        out = c.call(p["email"], "GET", "/api/tasks", label="read_tasks_for_pick") or {}
        rows = [t for t in out.get("tasks", [])
                if TAG in (t.get("tags") or "")
                and t.get("status") not in ("Done", "Cancelled")]
        _task_cache[key] = {t["id"]: t.get("status", "ToDo") for t in rows}
        for t in rows:
            if t.get("title"):
                _task_title.setdefault(key, {})[t["id"]] = t["title"]
        for t in rows:
            aid = t.get("assigneeUserId") or ""
            if aid:
                _task_assignee_id.setdefault(key, {})[t["id"]] = aid
    pool = dict(_task_cache[key])
    if own_only:
        uid = c.user_id(p["email"])
        pool = {tid: st for tid, st in pool.items()
                if (_task_assignee_id.get(key, {}).get(tid) or "") == uid}
    if not pool:
        return None
    tid = rng.choice(list(pool))
    return tid, pool[tid]


# ---------------------------------------------------------------------------
# episodes: one story, executed in order, by the right persona
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# module mix -- one run touches every module the company works in, not one
# random story, so a quiet window cannot look like a healthy one
# ---------------------------------------------------------------------------
MIX_STEPS = (("pm", "create_project"), ("pm", "create_task"), ("am", "create_content"),
             ("am", "create_invoice"), ("designer", "log_time"), ("sales", "create_lead"),
             ("am", "read"))
MIX_MODE = True
MODULE_PREFIXES = (("/api/projects", "projects"), ("/api/tasks", "taskmanagement"),
                   ("/api/content", "content"), ("/api/finance", "finance"),
                   ("/api/timetracking", "timetracking"), ("/api/crm/client-portal", "portal"),
                   ("/api/crm", "crm"), ("/api/hr", "hr"), ("/api/tenant", "tenant"),
                   ("/api/identity/profile", "settings"), ("/api/identity", "identity"),
                   ("/api/subscriptions", "billing"), ("/api/notifications", "notifications"),
                   ("/api/dashboard", "dashboard"), ("/api/mentions", "identity"),
                   ("/api/reports", "reports"), ("/api/public", "public"))


def module_of(endpoint: str) -> str:
    path = (endpoint or "").split(" ", 1)[-1]
    for prefix, name in MODULE_PREFIXES:
        if path.startswith(prefix):
            return name
    return "other"


def module_totals(events: list[dict]) -> dict:
    out: dict = {}
    for e in events:
        slot = out.setdefault(module_of(e.get("endpoint")),
                              {"requests": 0, "writes": 0, "errors": 0})
        slot["requests"] += 1
        if e.get("write"):
            slot["writes"] += 1
        if e.get("error"):
            slot["errors"] += 1
    return dict(sorted(out.items()))


PROFILE_STEPS = {
    # one story per company profile, so ten agencies are not the same mix ten times
    "mixed_volume": MIX_STEPS,
    "project_heavy": (("pm", "create_project"), ("pm", "create_task"), ("lead", "comment_task"),
                      ("pm", "move_task"), ("pm", "complete_task"), ("pm", "read")),
    "task_heavy": (("pm", "create_task"), ("lead", "comment_task"), ("lead", "move_task"),
                   ("designer", "complete_task"), ("pm", "read")),
    "content_heavy": (("copy", "create_content"), ("copy", "create_content"),
                      ("am", "submit_content"), ("am", "approve_content"), ("am", "read")),
    "finance_heavy": (("pm", "create_project"), ("finance", "create_invoice"),
                      ("finance", "send_invoice"),
                      ("finance", "record_payment"), ("finance", "create_expense"),
                      ("finance", "read")),
    "crm_heavy": (("sales", "create_lead"), ("sales", "create_lead"), ("am", "create_project"),
                  ("sales", "read")),
    "client_portal": (("client", "read"), ("am", "create_project"), ("client", "read"),
                      ("client", "read")),
    "time_heavy": (("designer", "log_time"), ("designer", "log_time"), ("copy", "log_time"),
                   ("pm", "create_task"), ("designer", "read")),
    "team_collab": (("pm", "create_project"), ("lead", "create_task"), ("lead", "comment_task"),
                    ("am", "comment_task"), ("ops", "read")),
}


def mixed_episode(c: Company, rng: random.Random) -> list[tuple[str, str]]:
    """The story this company's profile calls for."""
    steps = PROFILE_STEPS.get(c.sc.get("profile") or "mixed_volume", MIX_STEPS)
    have = {p.get("key") for p in c.personas}
    fallback = c.personas[0].get("key")
    return [((k if k in have else fallback), a) for k, a in steps]


# ---------------------------------------------------------------------------
# row counts -- what the database holds, so growth is a number not a feeling
# ---------------------------------------------------------------------------
ROW_TABLES = (("projects", 'projects."Projects"'), ("tasks", 'taskmanagement."TaskItems"'),
              ("content", 'content."ContentItems"'), ("leads", 'crm."Leads"'),
              ("clients", 'crm."ClientAccounts"'), ("invoices", 'billing."Invoices"'),
              ("time_entries", '"TimeEntries"'))


def agency_ids_by_name(names: list[str]) -> dict[str, str]:
    names = [n for n in names if n]
    if not names:
        return {}
    cond = " or ".join('"Name" = ' + "'" + n.replace("'", "''") + "'" for n in names)
    code, out = _psql(f'select "Name", "Id" from tenant."Agencies" where {cond}')
    found = {}
    if code == 0:
        for line in out.splitlines():
            if "|" in line:
                name, ident = line.split("|", 1)
                found[name.strip()] = ident.strip()
    return found


def db_row_counts(agency_ids: list[str]) -> dict:
    """Exact row counts per module, summed over the seeded agencies."""
    ids = [a for a in agency_ids if UUID_RE.match(a or "")]
    if not ids:
        return {}
    parts = []
    for module, table in ROW_TABLES:
        cond = " or ".join(f"\"AgencyId\" = '{a}'" for a in ids)
        parts.append(f"select '{module}' as m, count(*) as n from {table} where {cond}")
    cond = " or ".join(f"mm.\"AgencyId\" = '{a}'" for a in ids)
    parts.append("select 'people' as m, count(distinct mm.\"UserId\") as n "
                 f'from tenant."AgencyMemberships" mm where {cond}')
    code, out = _psql(" union all ".join(parts))
    counts: dict[str, int] = {}
    if code == 0:
        for line in out.splitlines():
            if "|" in line:
                module, n = line.split("|", 1)
                try:
                    counts[module.strip()] = int(n)
                except ValueError:
                    continue
    return counts


def read_counts(state_dir: Path) -> list[dict]:
    path = state_dir / "row-counts.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return data if isinstance(data, list) else []


def write_counts(state_dir: Path, sample: dict) -> None:
    data = read_counts(state_dir)
    data.append(sample)
    try:
        state_dir.mkdir(parents=True, exist_ok=True)
        (state_dir / "row-counts.json").write_text(json.dumps(data[-200:], indent=1),
                                                   encoding="utf-8")
    except OSError:
        pass


def growth_since(samples: list[dict], hours: int = 24) -> dict:
    """Row growth over the window, from the stored samples."""
    if len(samples) < 2:
        return {}
    now = datetime.now(UTC)
    older = [s for s in samples[:-1]
             if now - datetime.fromisoformat(s["at"]) >= timedelta(hours=max(1, hours - 1))]
    ref = older[-1] if older else samples[0]
    out: dict = {"_since": ref.get("at", "")}
    for module, n in (samples[-1].get("counts") or {}).items():
        base = (ref.get("counts") or {}).get(module)
        if isinstance(base, int):
            out[module] = n - base
    return out


def build_episode(c: Company, rng: random.Random) -> list[tuple[str, str]]:
    """Return [(persona_key, action), ...] for one company story."""
    if MIX_MODE:
        return mixed_episode(c, rng)
    personas = {p["key"]: p for p in c.personas}
    flow = c.sc.get("flow") or ["delivery", "content", "finance"]
    story = rng.choice(flow)
    steps: list[tuple[str, str]] = []
    if story == "delivery":
        steps = [("pm", "create_project"), ("pm", "create_task"), ("designer", "move_task"),
                 ("designer", "comment_task"), ("designer", "log_time"), ("pm", "complete_task"),
                 ("am", "read")]
    elif story == "content":
        steps = [("am", "create_project"), ("am", "create_content"), ("copy", "submit_content"),
                 ("owner", "approve_content"), ("am", "read")]
    elif story == "finance":
        steps = [("am", "create_invoice"), ("finance", "send_invoice"),
                 ("finance", "record_payment"), ("finance", "read")]
    elif story == "crm":
        steps = [("sales", "create_lead"), ("am", "read"), ("owner", "read")]
    elif story == "time":
        steps = [("designer", "move_task"), ("designer", "log_time"), ("pm", "read")]
    fallback = c.personas[0]["key"]
    steps = [((k if k in personas else fallback), a) for k, a in steps]
    if rng.random() < 0.25:
        steps.append((rng.choice(list(personas)), "read"))
    # No re-routing: the step stays with the persona the workflow authored, and
    # run_episode has the owner grant the permission for that step and take it
    # back straight after. That is the company's own model, exercised as written.
    return steps


REFUSED_PERMS = (("/api/projects", "projects.create"), ("/api/tasks", "tasks.create"),
                 ("/api/content", "content.create"), ("/api/finance/invoices", "finance.create"),
                 ("/api/finance/expenses", "finance.create"), ("/api/crm/leads", "clients.create"),
                 ("/api/timetracking/entries", "timetracking.manage"))


def refused_permission(message: str) -> str:
    """The permission a 403 is missing: what the app named, else the endpoint's."""
    if "403" not in message:
        return ""
    named = re.findall(r'"(?:permissions|missingPermissions)"\s*:\s*\[\s*"([^"]+)"', message)
    if named:
        return named[0]
    for prefix, perm in REFUSED_PERMS:
        if prefix in message:
            return perm
    return ""


def run_episode(c: Company, rng: random.Random, think: tuple[float, float]) -> int:
    """One company story, with each step's permission granted for the step and
    revoked after it, instead of the step being moved to whoever holds it."""
    if not c.ready:
        c.connect()          # ten agencies: connect only what this run drives
    personas = {p["key"]: p for p in c.personas}
    owner = c.personas[0]["email"]
    steps = build_episode(c, rng)
    bag: dict = {"_members": [personas[k]["email"] for k, _ in steps]}
    done = 0
    for key, action in steps:
        if not REC.budget_left():
            break
        p = personas[key]
        email = p["email"]
        impl = ACTIONS[action]
        need = ACTION_PERMS.get(action, ())
        granted: str | None = None
        override = ""
        if need and email != owner and not c.can(email, need):
            perm = need[0]
            uid = c.user_id(email)
            override = f"/api/tenant/agencies/{c.agency}/team-members/{uid}/permission-overrides"
            if uid:
                try:
                    c.call(owner, "PUT", override, {"granted": [perm], "denied": []},
                           write=True, label="episode_grant")
                    c.drop_token(email)      # sign in again so the step carries the grant
                    granted = perm
                except SimError as e:
                    note_permission_gap(f"{c.name}: the owner could not grant {perm} to {key} "
                                        f"for {action.replace('_', ' ')}: {str(e)[:160]}")
        try:
            impl(c, p, bag, rng)
            done += 1
        except SimError as first:
            # a step the role refuses is not a failure: the owner grants the
            # permission the refused call needs, the persona signs in again, the
            # step runs once more, and the finally block revokes it
            perm = refused_permission(str(first))
            if not perm or email == owner or granted:
                pass      # recorded as a metric; a broken step must not kill the burst
            else:
                uid = c.user_id(email)
                override = (f"/api/tenant/agencies/{c.agency}/team-members/{uid}"
                            "/permission-overrides")
                try:
                    c.call(owner, "PUT", override, {"granted": [perm], "denied": []},
                           write=True, label="episode_grant")
                    c.drop_token(email)
                    granted = perm
                    impl(c, p, bag, rng)
                    done += 1
                except SimError:
                    pass
        except Exception:  # noqa: BLE001
            REC.add(endpoint=f"runner {action}", status=0, ms=0, error="runner_exception",
                    error_code="runner_exception", write=False, cold=False, label=action,
                    response=scrub(traceback.format_exc(limit=1)))
        finally:
            if granted:
                try:
                    c.call(owner, "PUT", override, {"granted": [], "denied": []},
                           write=True, label="episode_revoke")
                    c.drop_token(email)
                except SimError as e:
                    note_finding(f"{c.name}: the override granted to {key} for "
                                 f"{action.replace('_', ' ')} could not be cleared: {str(e)[:160]}")
        time.sleep(rng.uniform(*think))
    return done


# ---------------------------------------------------------------------------
# module coverage: the modules the hourly mix never touched
# ---------------------------------------------------------------------------
# Each one is its own episode, run per company, so a report names the module and
# the company. Every call carries an expectation (what the app should answer) and
# the episode keeps the verdict, because a module nobody asserted on is not
# coverage.
MODULE_NAMES = ("contracts", "ai", "admin", "platformsecurity", "campaign",
                "collaboration", "operations", "resource",
                "portal", "billing", "notifications", "hr", "hrself", "finance", "crm", "projects", "taskmanagement", "content", "timetracking", "tenant", "identity")
# requests one episode costs per company, measured, used to raise the budget
# floor so module coverage never starves the mix it was added to
MODULE_COST = {"contracts": 33, "ai": 16, "admin": 12, "platformsecurity": 14,
               "campaign": 12, "collaboration": 10, "operations": 32, "resource": 24,
               "portal": 10, "billing": 12, "notifications": 7, "hr": 11, "hrself": 18,
               "finance": 12, "crm": 16, "projects": 20, "taskmanagement": 16, "content": 16, "timetracking": 16,
               "tenant": 19, "identity": 14}
# every company this run drives, so a cross-tenant probe can borrow another agency's owner
RUN_COMPANIES: list["Company"] = []
# the writes that must leave a notification behind, so the assertion does not
# count a settings change or a portal comment as one that should have
NOTIFY_LABELS = {"create_project", "create_task", "create_content", "create_invoice",
                 "create_lead", "add_member", "submit_content", "approve_content",
                 "create_expense"}


def _status_of(err: "SimError") -> int:
    m = re.search(r"-> (\d{3})\b", str(err))
    return int(m.group(1)) if m else 0


def _persona_by_role(c: "Company", role: str) -> str | None:
    for p in c.personas:
        if (p.get("role") or "") == role and p.get("email"):
            return p["email"]
    return None


def _ts(value) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def _try(c: "Company", who: str | None, method: str, path: str, out: dict, *,
         payload=None, write: bool = False, want=200, label: str = "module",
         note: str = "", platform_token: str | None = None):
    """One call with its expectation attached. Never raises.

    who=None with no platform token sends the call with no token at all: the public
    contract signing link is the one flow in these modules a person reaches without
    signing in. platform_token sends it as the SystemAdmin, with no agency header,
    which is the identity the platform-scoped modules answer to.
    """
    try:
        if platform_token:
            body = c.api.request(method, path, token=platform_token, payload=payload,
                                 label=label, write=write, company=c.name,
                                 actor="system-admin", role="SystemAdmin")
        elif who is None:
            body = c.api.request(method, path, payload=payload, label=label,
                                 company=c.name, write=write)
        else:
            body = c.call(who, method, path, payload, write=write, label=label)
        got, err = 200, ""
    except SimError as e:
        body, got, err = None, _status_of(e), str(e)[:200]
    wanted = want if isinstance(want, tuple) else (want,)
    ok = got in wanted
    out["expectations"].append({
        "endpoint": f"{method} {template_path(path)}",
        "want": want, "got": got, "verdict": "ok" if ok else "MISMATCH",
        "role": "SystemAdmin" if platform_token else ((c.role_of(who) if who else "anonymous") or ""),
        "note": note or ("" if ok else err)})
    return body


def _check(c: "Company", out: dict, who: str | None, label: str, want, got,
           note: str = "") -> bool:
    """One field-level assertion, in the same shape as a status assertion.

    A module that only checks the status of its calls does not say whether the
    state it asked for actually changed, so every episode states both.
    """
    ok = want == got
    out["expectations"].append({
        "endpoint": label, "want": want, "got": got,
        "verdict": "ok" if ok else "MISMATCH",
        "role": (c.role_of(who) if who else "anonymous") or "",
        "note": "" if ok else note})
    return ok


PLATFORM_EMAIL_ENV = "SIM_PLATFORM_EMAIL"
PLATFORM_PASSWORD_ENV = "SIM_PLATFORM_PASSWORD"


def _platform_token(c: "Company") -> tuple[str | None, str]:
    """The SystemAdmin identity the platform-scoped modules answer to.

    Admin and PlatformSecurity are platform modules: every endpoint there refuses an
    agency owner with 403 and answers the SystemAdmin. The credential is never in a
    scenario file or in the repo, so an unset environment is reported, not guessed.
    """
    email = os.environ.get(PLATFORM_EMAIL_ENV, "").strip()
    password = os.environ.get(PLATFORM_PASSWORD_ENV, "").strip()
    if not email or not password:
        return None, (f"{PLATFORM_EMAIL_ENV}/{PLATFORM_PASSWORD_ENV} are not set, so the platform "
                      f"modules have no SystemAdmin identity to run as; the agency-owner refusal "
                      f"is still asserted")
    try:
        return c.api.login(email, password), ""
    except SimError as e:
        return None, f"the SystemAdmin identity could not sign in: {str(e)[:160]}"


def _note_roles(c: "Company", out: dict, emails) -> None:
    """Record which roles an episode actually acted as, so a report names them."""
    for email in emails:
        role = c.role_of(email) if email else ""
        if role and role not in out["roles"]:
            out["roles"].append(role)


def episode_portal(c: "Company", run_start: str) -> dict:
    """What the customer sees: the client portal driven as this company's client."""
    out = {"module": "portal", "company": c.name, "expectations": [], "skipped": [], "roles": [],
           "notes": []}
    client = _persona_by_role(c, "Client")
    if not client:
        out["skipped"].append("this scenario has no Client persona")
        return out
    me = _try(c, client, "GET", "/api/crm/client-portal/me", out, label="portal_me")
    account = me.get("clientAccountId") if isinstance(me, dict) else None
    # what a client may open is a flag on their own portal profile, so a 403 on
    # the invoice list is the right answer when canViewInvoices is false
    can_invoices = True if not isinstance(me, dict) else bool(me.get("canViewInvoices", True))
    reqs = _try(c, client, "GET", "/api/crm/client-portal/requests", out, label="portal_requests")
    items = (reqs or {}).get("items") or [] if isinstance(reqs, dict) else []
    if items:
        rid = items[0].get("id")
        _try(c, client, "GET", f"/api/crm/client-portal/requests/{rid}", out,
             label="portal_request")
        _try(c, client, "POST", f"/api/crm/client-portal/requests/{rid}/comments", out,
             payload={"content": f"{TAG} portal comment"}, write=True, want=(200, 201),
             label="portal_comment")
    else:
        out["skipped"].append("no portal request to read or comment on")
    approvals = _try(c, client, "GET", "/api/crm/client-portal/approvals", out,
                     label="portal_approvals")
    rows = (approvals or {}).get("items") or [] if isinstance(approvals, dict) else []
    pending = [a for a in rows
               if str(a.get("status") or "").lower() == "pending"
               and str(a.get("title") or "").startswith(TAG)]
    if pending:
        # only a SIM item: the harness approves its own content, never the
        # agency's real approval queue
        _try(c, client, "POST", f"/api/crm/client-portal/approvals/{pending[0]['id']}/decision",
             out, payload={"decision": "Approved", "comment": f"{TAG} client decision"},
             write=True, want=(200, 201, 204), label="portal_decision",
             note="payload shape unverified; a 400 here is the harness, not the app")
    else:
        out["skipped"].append("no pending SIM approval for the client to decide")
    _try(c, client, "GET", "/api/crm/client-portal/tasks", out, label="portal_tasks")
    _try(c, client, "GET", "/api/finance/portal/invoices", out,
         want=200 if can_invoices else 403, label="portal_invoices",
         note="" if can_invoices else
         "this client's portal profile has canViewInvoices false, so 403 is correct")
    _try(c, client, "GET", "/api/crm/clients", out, want=403, label="portal_clients_refused",
         note="a client portal user holds no agency CRM key; the portal is their only surface")
    owner = c.personas[0]["email"]
    if account:
        # the access screen is a list filtered by account, not a path segment:
        # /access/{id} answers 404 for an id the list itself returns
        _try(c, owner, "GET",
             f"/api/crm/client-portal/access?clientAccountId={account}", out,
             label="portal_access")
    else:
        out["skipped"].append("portal access needs a client account id; /me returned none")
    _note_roles(c, out, [client, owner])
    return out


def episode_billing(c: "Company", run_start: str) -> dict:
    """Plan and subscription state, usage, and the settings update path.

    Nothing here charges, changes the plan, changes auto-renew or redeems a
    coupon: those are recorded as not covered instead of called.
    """
    out = {"module": "billing", "company": c.name, "expectations": [], "skipped": [], "roles": [],
           "notes": []}
    owner = c.personas[0]["email"]
    _try(c, owner, "GET", "/api/subscriptions/me", out, label="billing_subscription")
    for label, path in (("billing_overview", "/api/subscriptions/my-overview"),
                        ("billing_usage", "/api/subscriptions/my-usage"),
                        ("billing_seats", "/api/subscriptions/my-seats"),
                        ("billing_plans", "/api/subscriptions/plans"),
                        ("billing_modules", "/api/subscriptions/my-modules")):
        _try(c, owner, "GET", path, out, label=label)
    _try(c, owner, "GET", "/api/identity/profile", out, label="settings_profile")
    st = _try(c, owner, "GET", "/api/identity/profile/settings", out, label="settings_read")
    if isinstance(st, dict) and st.get("density"):
        before = str(st["density"])
        flip = "Compact" if before != "Compact" else "Comfortable"
        changed = _try(c, owner, "PUT", "/api/identity/profile/settings", out,
                       payload={"density": flip}, write=True, want=(200, 204),
                       label="settings_update")
        if changed is not None or out["expectations"][-1]["got"] in (200, 204):
            _try(c, owner, "PUT", "/api/identity/profile/settings", out,
                 payload={"density": before}, write=True, want=(200, 204),
                 label="settings_restore")
            after = _try(c, owner, "GET", "/api/identity/profile/settings", out,
                         label="settings_verify")
            if isinstance(after, dict) and str(after.get("density")) != before:
                out["expectations"].append({
                    "endpoint": "GET /api/identity/profile/settings", "want": f"density {before}",
                    "got": after.get("density"), "verdict": "MISMATCH",
                    "role": c.role_of(owner),
                    "note": "the settings update was not restored to its earlier value"})
    else:
        out["skipped"].append("settings read did not return a density, so the update path "
                              "was not exercised")
    _try(c, owner, "GET", "/api/admin/subscriptions/plans", out, want=403,
         label="billing_platform_admin_refused",
         note="that surface needs platform.billing.view, which an agency Owner does not hold")
    out["skipped"].append("billing writes not covered by policy: no charge, no plan change, "
                          "no auto-renew change, no coupon redemption, and no payment-method "
                          "read endpoint exists to call")
    out["notes"].append("no invoice is paid here: a paid invoice cannot be cancelled (409, "
                        "refund first) and there is no refund route to undo it, so the episode "
                        "stays on reads and the settings path")
    _note_roles(c, out, [owner])
    return out


def episode_notifications(c: "Company", run_start: str) -> dict:
    """The notification list, the unread count, mark-read, and the assertion that
    a write in this run produced a notification."""
    out = {"module": "notifications", "company": c.name, "expectations": [], "skipped": [], "roles": [],
           "notes": []}
    owner = c.personas[0]["email"]
    rows = _try(c, owner, "GET", "/api/notifications", out, label="notif_list")
    _try(c, owner, "GET", "/api/notifications/unread-count", out, label="notif_unread")
    items = rows if isinstance(rows, list) else (rows or {}).get("items") or []
    unread = [n for n in items if not n.get("isRead")]
    before = None
    count = _try(c, owner, "GET", "/api/notifications/unread-count", out, label="notif_unread_before")
    if isinstance(count, dict):
        before = count.get("count", count.get("unread"))
    elif isinstance(count, int):
        before = count
    if unread:
        _try(c, owner, "POST", f"/api/notifications/{unread[0]['id']}/read", out,
             write=True, want=(200, 204), label="notif_mark_read")
    else:
        out["skipped"].append("no unread notification to mark read")
    _try(c, owner, "POST", "/api/notifications/read-all", out, write=True,
         want=(200, 204), label="notif_read_all")
    after = _try(c, owner, "GET", "/api/notifications/unread-count", out,
                 label="notif_unread_after")
    after_v = (after.get("count", after.get("unread")) if isinstance(after, dict)
               else after if isinstance(after, int) else None)
    if before is not None and after_v is not None:
        _check(c, out, owner, "marking everything read empties the unread count", 0, after_v)
    start = _ts(run_start)
    wrote = [e for e in list(REC.events)
             if e.get("company") == c.name and e.get("write") and _ts(e.get("ts"))
             and e.get("label") in NOTIFY_LABELS]
    wrote = [e for e in wrote if start and _ts(e.get("ts")) >= start]
    fresh = [n for n in items
             if start and _ts(n.get("createdAtUtc")) and _ts(n.get("createdAtUtc")) >= start]
    if not wrote:
        out["skipped"].append("no write that should notify happened in this run yet, so the "
                              "notification assertion did not run")
    if wrote:
        out["expectations"].append({
            "endpoint": "GET /api/notifications",
            "want": f">=1 notification for {len(wrote)} write(s)",
            "got": len(fresh), "verdict": "ok" if fresh else "MISMATCH",
            "role": c.role_of(owner),
            "note": "" if fresh else "this run wrote rows in this company and no notification "
                                    "was created for them"})
    _note_roles(c, out, [owner])
    return out


def episode_hr(c: "Company", run_start: str) -> dict:
    """HR reads as the owner, then the known defect: hr.view granted, still 403."""
    out = {"module": "hr", "company": c.name, "expectations": [], "skipped": [], "roles": [],
           "notes": []}
    owner = c.personas[0]["email"]
    _try(c, owner, "GET", "/api/hr/employees", out, label="hr_employees")
    _try(c, owner, "GET", "/api/hr/settings", out, label="hr_settings")
    _try(c, owner, "GET", "/api/hr/leaves", out, label="hr_leaves")
    _try(c, owner, "GET", "/api/hr/attendance", out, label="hr_attendance")
    who = next((p["email"] for p in c.personas[1:] if p.get("email")), None)
    if not who:
        out["skipped"].append("no non-owner persona to hold hr.view")
        return out
    dept = _try(c, owner, "POST", "/api/hr/departments", out, write=True, label="hr_department_create",
                payload={"name": f"{MARK}department-{random.randint(1000, 9999)}",
                         "description": f"{TAG} episode department"})
    dept_id = (dept or {}).get("id") if isinstance(dept, dict) else None
    if dept_id:
        depts = _try(c, owner, "GET", "/api/hr/departments", out, label="hr_departments")
        d_rows = depts if isinstance(depts, list) else (depts or {}).get("items") or []
        _check(c, out, owner, "the department is on the roster's department list", True,
               any(isinstance(d, dict) and str(d.get("id")) == str(dept_id) for d in d_rows))
        _try(c, owner, "DELETE", f"/api/hr/departments/{dept_id}", out, write=True,
             want=(200, 204), label="hr_department_delete")
    else:
        out["skipped"].append("the department could not be created, so its removal was not driven")
    uid = c.user_id(who)
    if not uid:
        out["skipped"].append("no user id for the persona, so the override cannot be set")
        return out
    _try(c, who, "POST", "/api/hr/employees", out, write=True, want=403,
         label="hr_employee_create_refused",
         payload={"userId": str(uid), "fullName": f"{MARK}not-allowed",
                  "position": "Designer", "weeklyCapacityHours": 40},
         note="adding someone to the roster needs hr.manage, which a team member does not hold")
    override = f"/api/tenant/agencies/{c.agency}/team-members/{uid}/permission-overrides"
    try:
        held_before = "hr.view" in c.perms_of(who)
    except SimError:
        held_before = False
    granted = False
    try:
        c.call(owner, "PUT", override, {"granted": ["hr.view"], "denied": []},
               write=True, label="hr_grant")
        granted = True
        c.drop_token(who)          # the token issued before the grant does not carry it
        row = _try(c, who, "GET", "/api/hr/employees", out, want=200,
                   label="hr_employees_granted")
        if row is None and out["expectations"] and out["expectations"][-1]["got"] == 403:
            out["expectations"][-1]["note"] = (
                "hr.view is granted to this persona and the endpoint still answers 403"
                + (" (it already held hr.view before the grant)" if held_before else ""))
        elif out["expectations"]:
            out["expectations"][-1]["note"] = (
                f"hr.view {'was already held' if held_before else 'was granted for this check'}"
                f" and the endpoint answered 200")
    except SimError as e:
        out["expectations"].append({
            "endpoint": "PUT .../permission-overrides", "want": 200, "got": _status_of(e),
            "verdict": "MISMATCH", "role": c.role_of(owner),
            "note": f"could not grant hr.view for the defect check: {str(e)[:160]}"})
    finally:
        if granted:
            try:
                c.call(owner, "PUT", override, {"granted": [], "denied": []},
                       write=True, label="hr_revoke")
            except SimError as e:
                note_finding(f"{c.name}: the hr.view override could not be cleared: {str(e)[:160]}")
            c.drop_token(who)
    _note_roles(c, out, [owner, who])
    return out


def episode_contracts(c: "Company", run_start: str) -> dict:
    """The contract lifecycle, driven by the roles that own it.

    Operations Manager writes the contract and drives it to Active (contracts.create,
    contracts.update, contracts.view); the Owner is the only one who may decide the
    owner-approval step; the Account Manager may read and may not create; the client
    signs through the public token link and then sees the contract in the portal.
    Every step asserts the status the app returns and the state it reports afterwards.
    """
    out = {"module": "contracts", "company": c.name, "expectations": [], "skipped": [],
           "roles": []}
    owner = c.personas[0]["email"]
    ops = _persona_by_role(c, "Operations Manager")
    am = _persona_by_role(c, "Account Manager")
    client = _persona_by_role(c, "Client")
    if not ops:
        out["skipped"].append("this scenario has no Operations Manager, the role that holds "
                              "contracts.create/update on this agency")
        return out
    _note_roles(c, out, [ops, owner, am, client])

    # the contract belongs to the portal client of this company, so the client's own
    # portal list is the cross-role assertion at the end; else the first active client
    account = None
    if client:
        me = _try(c, client, "GET", "/api/crm/client-portal/me", out, label="contracts_portal_me")
        account = (me or {}).get("clientAccountId") if isinstance(me, dict) else None
    if not account:
        account = c.ensure_active_client(owner, None)
    if not account:
        out["skipped"].append("no client account to attach a contract to")
        return out

    today = datetime.now(UTC).date()
    name = f"{MARK}contract-{random.randint(1000, 9999)}"
    created = _try(c, ops, "POST", "/api/contracts", out, write=True, label="contracts_create",
                   payload={"clientAccountId": account, "name": name, "type": "Retainer",
                            "value": 24000, "currency": c.currency, "cycle": "Monthly",
                            "paymentTerms": "Net 15",
                            "startDate": f"{today}T00:00:00Z",
                            "endDate": f"{today + timedelta(days=90)}T00:00:00Z",
                            "renewalProb": "Medium", "requireOwnerApproval": True,
                            "requireClientApproval": True, "requireLegalApproval": False,
                            "notes": f"{TAG} episode contract",
                            "services": [{"serviceName": "Retainer hours", "quantity": 1,
                                          "frequency": "Monthly", "unitPrice": 24000}]})
    cid = (created or {}).get("id") if isinstance(created, dict) else None
    if cid:
        _check(c, out, ops, "contract status after create", "Draft", created.get("status"),
               "a new contract starts as a draft")
        _check(c, out, ops, "contract number shape", True,
               bool(re.match(r"^CTR-\d{4}-\d{5}$", str(created.get("contractNumber") or ""))),
               f"got {created.get('contractNumber')!r}")
    else:
        out["skipped"].append("the contract could not be created, so the lifecycle was not driven")
        return out

    # the role boundary: an Account Manager holds contracts.view only
    if am:
        _try(c, am, "GET", "/api/contracts", out, label="contracts_list_as_am")
        _try(c, am, "POST", "/api/contracts", out, write=True, want=403,
             label="contracts_create_as_am",
             payload={"clientAccountId": account, "name": f"{MARK}am-{random.randint(100, 999)}",
                      "type": "Retainer", "value": 5000, "currency": c.currency,
                      "cycle": "Monthly", "renewalProb": "Medium",
                      "requireOwnerApproval": False, "requireClientApproval": False,
                      "requireLegalApproval": False})

    submitted = _try(c, ops, "POST", f"/api/contracts/{cid}/submit", out, write=True,
                     label="contracts_submit")
    if isinstance(submitted, dict):
        _check(c, out, ops, "contract status after submit", "PendingApproval",
               submitted.get("status"), "submit moves a draft into the approval chain")

    details = _try(c, ops, "GET", f"/api/contracts/{cid}", out, label="contracts_details")
    approvals = (details or {}).get("approvals") or [] if isinstance(details, dict) else []
    steps = {str(a.get("step")): a for a in approvals}
    _check(c, out, ops, "approval steps after submit",
           ["ClientApproval", "InternalReview", "OwnerApproval"], sorted(steps),
           "owner and client steps follow the contract's own flags")
    _try(c, ops, "GET", "/api/contracts/approvals", out, label="contracts_approvals_queue")

    # the owner step is the owner's alone, and the client step is the client's
    owner_step = steps.get("OwnerApproval") or {}
    review_step = steps.get("InternalReview") or {}
    if owner_step.get("id"):
        _try(c, ops, "POST", f"/api/contracts/{cid}/approvals/{owner_step['id']}/decision", out,
             write=True, want=403, label="contracts_owner_step_as_ops",
             payload={"decision": "Approved", "comment": f"{TAG} should be refused"},
             note="the owner-approval step is the agency owner's decision only")
        decided = _try(c, owner, "POST", f"/api/contracts/{cid}/approvals/{owner_step['id']}/decision",
                       out, write=True, label="contracts_owner_step_as_owner",
                       payload={"decision": "Approved", "comment": f"{TAG} owner approval"})
        if isinstance(decided, dict):
            _check(c, out, owner, "contract status after the owner step", "PendingApproval",
                   decided.get("status"), "one step approved, the review is still open")
    if review_step.get("id"):
        _try(c, ops, "POST", f"/api/contracts/{cid}/approvals/{review_step['id']}/decision", out,
             write=True, label="contracts_review_step_as_ops",
             payload={"decision": "Approved", "comment": f"{TAG} internal review"})
    client_step = steps.get("ClientApproval") or {}
    if client_step.get("id"):
        _try(c, ops, "POST", f"/api/contracts/{cid}/approvals/{client_step['id']}/decision", out,
             write=True, want=403, label="contracts_client_step_as_staff",
             payload={"decision": "Approved", "comment": f"{TAG} staff cannot sign for the client"},
             note="the client approves by signing, never by a staff decision")

    # activation is gated on the client signature, so it is refused before the sign
    _try(c, ops, "POST", f"/api/contracts/{cid}/activate", out, write=True, want=409,
         label="contracts_activate_before_sign",
         note="activation requires the client's own e-signature")

    link = _try(c, ops, "POST", f"/api/contracts/{cid}/client-sign-link", out, write=True,
                label="contracts_sign_link")
    token = (link or {}).get("token") if isinstance(link, dict) else None
    if token:
        # the client opens the link and signs: no login, the token is the credential
        _try(c, None, "GET", f"/api/public/contracts/{token}", out, label="contracts_public_view")
        signed = _try(c, None, "POST", f"/api/public/contracts/{token}/sign", out, write=True,
                      label="contracts_client_sign",
                      payload={"signerName": f"{TAG} client signer", "consent": True,
                               "comment": f"{TAG} signed by the client"})
        if isinstance(signed, dict):
            _check(c, out, None, "contract status after the client signs", "Signed",
                   signed.get("status"), "every step approved plus the client signature")
            _check(c, out, None, "client signer recorded", True,
                   bool(signed.get("clientSignedByName")), "the signature keeps the signer's name")
    else:
        out["skipped"].append("no client sign token came back, so the signing leg was not driven")

    activated = _try(c, ops, "POST", f"/api/contracts/{cid}/activate", out, write=True,
                     label="contracts_activate")
    if isinstance(activated, dict):
        _check(c, out, ops, "contract status after activate", "Active", activated.get("status"),
               "activation is the agency's last step")
        _check(c, out, ops, "contract end date set on activate", True,
               bool(activated.get("endDate")), "an active contract carries its cycle end")

    # the client sees the same contract in the portal, and may not read the agency side
    if client:
        rows = _try(c, client, "GET", "/api/contracts/portal/contracts", out,
                    want=(200, 403), label="contracts_portal_list")
        if isinstance(rows, list):
            _check(c, out, client, "the client portal lists the contract just signed", True,
                   any(str(r.get("id")) == str(cid) for r in rows),
                   "the portal list is the client's own contracts")
        _try(c, client, "GET", "/api/contracts", out, want=403, label="contracts_agency_list_as_client",
             note="the agency-side contract workflow is not the client's to read")

    # a second, disposable draft: the delete boundary and the invoice guard
    draft = _try(c, ops, "POST", "/api/contracts", out, write=True, label="contracts_create_draft",
                 payload={"clientAccountId": account, "name": f"{MARK}draft-{random.randint(100, 999)}",
                          "type": "ProjectBased", "value": 12000, "currency": c.currency,
                          "cycle": "Monthly", "renewalProb": "Low",
                          "requireOwnerApproval": False, "requireClientApproval": False,
                          "requireLegalApproval": False, "notes": f"{TAG} disposable draft"})
    did = (draft or {}).get("id") if isinstance(draft, dict) else None
    if did:
        _try(c, ops, "POST", f"/api/contracts/{did}/generate-invoice", out, write=True, want=409,
             label="contracts_invoice_on_draft",
             note="only an active contract can be invoiced")
        _try(c, ops, "DELETE", f"/api/contracts/{did}", out, write=True, want=403,
             label="contracts_delete_as_ops",
             note="contracts.delete is not part of the operations role")
        _try(c, owner, "DELETE", f"/api/contracts/{did}", out, write=True,
             label="contracts_delete_as_owner")

    # re-submitting a contract that already left draft is refused, not silently re-run
    _try(c, ops, "POST", f"/api/contracts/{cid}/submit", out, write=True, want=409,
         label="contracts_resubmit_active")
    _try(c, ops, "GET", "/api/contracts/renewals", out, label="contracts_renewals")
    out["skipped"].append("contract-to-invoice is not asserted: the invoice the contract generates "
                          "is created in the platform Billing module (subscription invoices), not in "
                          "Finance as a client invoice, so the harness does not write one")
    return out


def episode_ai(c: "Company", run_start: str) -> dict:
    """The AI action layer, exercised as the roles that use it.

    The catalog an assistant may use is filtered by the caller's own permissions, a
    mutating action becomes a pending preview that only its requester can confirm, the
    confirm writes through the module's own service, and the audit trail is the owner's
    alone. The dev manual-plan box replaces where the completion text comes from, so the
    whole path runs with no model and no provider credit.
    """
    out = {"module": "ai", "company": c.name, "expectations": [], "skipped": [], "roles": []}
    owner = c.personas[0]["email"]
    ops = _persona_by_role(c, "Operations Manager")
    pm = _persona_by_role(c, "Project Manager")
    client = _persona_by_role(c, "Client")
    if not ops:
        out["skipped"].append("this scenario has no Operations Manager, the role that holds contracts.create")
        return out
    _note_roles(c, out, [ops, pm, owner])
    account = None
    if client:
        me = _try(c, client, "GET", "/api/crm/client-portal/me", out, label="ai_portal_me")
        account = (me or {}).get("clientAccountId") if isinstance(me, dict) else None
    if not account:
        account = c.ensure_active_client(owner, None)

    catalog = _try(c, ops, "GET", "/api/ai/actions", out, label="ai_actions_as_ops")
    if isinstance(catalog, list):
        keys = [str(a.get("key")) for a in catalog]
        _check(c, out, ops, "the catalog offers the contracts actions to a role that holds them",
               True, "contracts.create" in keys, f"catalog size {len(keys)}")
        _check(c, out, ops, "a mutating action is marked mutating", True,
               bool([a for a in catalog if a.get("key") == "contracts.create" and a.get("mutating")]))
    narrow = _try(c, pm, "GET", "/api/ai/actions", out, label="ai_actions_as_pm")
    if isinstance(narrow, list):
        offered = [str(a.get("key")) for a in narrow]
        _check(c, out, pm, "a role without contracts.view is not offered any contracts action",
               [], [k for k in offered if k.startswith("contracts.")],
               f"catalog size {len(offered)}")
    _try(c, ops, "GET", "/api/ai/pending", out, label="ai_pending")
    _try(c, ops, "GET", "/api/ai/morning-brief", out, label="ai_morning_brief")
    _try(c, ops, "GET", "/api/ai/audit", out, want=403, label="ai_audit_as_ops",
         note="the audit trail is the agency owner's alone")
    _try(c, owner, "GET", "/api/ai/audit", out, label="ai_audit_as_owner")

    # the dev box that pastes a hand-written plan instead of calling a model. Off it answers
    # 404 and the pending path needs a provider; on, the whole action layer can be driven with
    # no model. Which of the two this server is, is recorded rather than judged: this is the
    # test server, so having the dev box open may be deliberate.
    dev = _try(c, ops, "GET", "/api/ai/dev/manual-plan", out, want=(200, 404),
               label="ai_dev_manual_plan_state")
    if isinstance(dev, dict) and dev.get("enabled"):
        out.setdefault("notes", []).append(
            "the dev manual-plan box is ON on this server (Ai:DevManualPlan:Enabled), so a "
            "signed-in member can hand the assistant a written plan instead of a model's answer; "
            "the action's own permission checks still run")
    if not isinstance(dev, dict) or not dev.get("enabled"):
        out["skipped"].append("the dev manual-plan box is off, so the pending-action path needs a "
                              "model provider and was not driven")
        return out

    name = f"{MARK}assistant-{random.randint(1000, 9999)}"
    plan = json.dumps([{"action": "contracts.create",
                        "parameters": {"clientId": account, "name": name, "value": 15000,
                                       "currency": c.currency, "type": "Retainer",
                                       "cycle": "Monthly",
                                       "notes": f"{TAG} created through the assistant"}}])
    proposed = _try(c, ops, "POST", "/api/ai/dev/manual-plan", out, write=True,
                    label="ai_plan_as_ops",
                    payload={"plan": plan, "message": f"{TAG} draft a contract"})
    pending = (proposed or {}).get("pendingAction") if isinstance(proposed, dict) else None
    if isinstance(proposed, dict):
        _check(c, out, ops, "a mutating action comes back as a proposal, not a write",
               "action_proposal", proposed.get("replyType"))
    pid = (pending or {}).get("id")
    if not pid:
        out["skipped"].append("the plan produced no pending action, so the confirm path was not driven")
        return out
    _check(c, out, ops, "the proposal names the action it would run", "contracts.create",
           (pending or {}).get("actionKey"))
    _check(c, out, ops, "the proposal waits for a confirm", "Pending",
           str((pending or {}).get("status") or ""))

    # a role that does not hold contracts.create cannot turn the same plan into a proposal
    rejected = _try(c, pm, "POST", "/api/ai/dev/manual-plan", out, label="ai_plan_as_pm",
                    payload={"plan": plan, "message": f"{TAG} pm tries the same action"})
    if isinstance(rejected, dict):
        _check(c, out, pm, "a role without the action's permission gets no proposal", None,
               rejected.get("pendingAction"),
               "the catalog is filtered by the caller's own permissions")

    confirmed = _try(c, ops, "POST", f"/api/ai/pending/{pid}/confirm", out, write=True,
                     payload={}, label="ai_confirm_as_ops")
    if isinstance(confirmed, dict):
        _check(c, out, ops, "the confirm reports the action as executed", "Executed",
               str(confirmed.get("status") or ""))

    listed = _try(c, ops, "GET", "/api/contracts", out, label="ai_contract_written")
    if isinstance(listed, dict):
        rows = listed.get("contracts") or []
        _check(c, out, ops, "the confirmed action wrote a real contract", True,
               any(str(r.get("name")) == name for r in rows),
               "the assistant executes through the module's own service")
    audit = _try(c, owner, "GET", "/api/ai/audit?pageSize=20", out, label="ai_audit_after_confirm")
    if isinstance(audit, dict):
        rows = audit.get("items") or []
        _check(c, out, owner, "the executed action lands in the audit trail", True,
               any(str(r.get("actionKey")) == "contracts.create" for r in rows),
               f"{len(rows)} audit row(s) in this page")
    out["skipped"].append("left behind by this module: the pending action, its chat turn and the "
                          "audit rows have no delete endpoint")
    return out


def episode_admin(c: "Company", run_start: str) -> dict:
    """The platform admin surface: the SystemAdmin's, and refused to an agency owner.

    The state change is a SIM-named feature flag: created, listed, evaluated for a
    caller, then deleted, so the platform is left exactly as it was found.
    """
    out = {"module": "admin", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    _note_roles(c, out, [owner])
    # no agency role holds a platform permission, so the owner is refused, not redirected
    _try(c, owner, "GET", "/api/admin/system-settings", out, want=403,
         label="admin_settings_as_owner",
         note="platform settings need a platform permission, which no agency role holds")
    _try(c, owner, "GET", "/api/admin/feature-flags", out, want=403, label="admin_flags_as_owner")
    token, why = _platform_token(c)
    if not token:
        out["skipped"].append(why)
        return out
    out["roles"].append("SystemAdmin")
    _try(c, None, "GET", "/api/admin/system-settings", out, platform_token=token,
         label="admin_settings")
    _try(c, None, "GET", "/api/admin/platform/dashboard/sections", out, platform_token=token,
         label="admin_dashboard")
    _try(c, None, "GET", "/api/admin/feature-flags/catalog", out, platform_token=token,
         label="admin_flag_catalog")

    key = f"sim.episode.flag.{random.randint(1000, 9999)}"
    created = _try(c, None, "POST", "/api/admin/feature-flags", out, platform_token=token,
                   write=True, label="admin_flag_create",
                   payload={"key": key, "name": f"{MARK}episode flag",
                            "description": f"{TAG} episode flag, removed at the end of the episode",
                            "module": None, "type": None})
    fid = (created or {}).get("id") if isinstance(created, dict) else None
    if not fid:
        out["skipped"].append("the feature flag could not be created, so its lifecycle was not driven")
        return out
    listed = _try(c, None, "GET", f"/api/admin/feature-flags?search={key}", out,
                  platform_token=token, label="admin_flag_listed")
    if isinstance(listed, dict):
        _check(c, out, None, "the new flag is listed", True,
               any(str(r.get("key")) == key for r in (listed.get("items") or [])),
               f"{listed.get('total')} row(s) matched")
    evaluated = _try(c, None, "GET", "/api/feature-flags/evaluate", out, platform_token=token,
                     label="admin_flag_evaluated")
    if isinstance(evaluated, dict):
        _check(c, out, None, "the new flag is part of what a caller evaluates", True,
               key in evaluated, f"{len(evaluated)} flag(s) evaluated")
    _try(c, None, "DELETE", f"/api/admin/feature-flags/{fid}", out, platform_token=token,
         write=True, want=(200, 204), label="admin_flag_delete")
    gone = _try(c, None, "GET", f"/api/admin/feature-flags?search={key}", out,
                platform_token=token, label="admin_flag_gone")
    if isinstance(gone, dict):
        _check(c, out, None, "the flag is gone once the episode deletes it", 0,
               len(gone.get("items") or []), "the episode leaves no flag behind")
    out["skipped"].append("not covered by policy: creating a platform announcement, changing an AI "
                          "provider or sending a test email all reach real infrastructure, so only "
                          "the settings read, the dashboard and the flag lifecycle are driven")
    return out


def episode_platformsecurity(c: "Company", run_start: str) -> dict:
    """The security centre, incidents, compliance and access governance: SystemAdmin only.

    The state change is the security settings save: the same settings are written back
    with the version the read returned, so the platform's policy is unchanged while the
    settings history gains one entry that proves the save path works.
    """
    out = {"module": "platformsecurity", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    _note_roles(c, out, [owner])
    _try(c, owner, "GET", "/api/platform-security/health", out, want=403,
         label="security_health_as_owner",
         note="the security centre is a platform surface; an agency owner has no platform role")
    token, why = _platform_token(c)
    if not token:
        out["skipped"].append(why)
        return out
    out["roles"].append("SystemAdmin")
    health = _try(c, None, "GET", "/api/platform-security/health", out, platform_token=token,
                  label="security_health")
    if isinstance(health, dict):
        _check(c, out, None, "the security centre reports a score and a threat count", True,
               health.get("securityScore") is not None and "activeThreats" in health)
    _try(c, None, "GET", "/api/platform-security/incidents", out, platform_token=token,
         label="security_incidents")
    _try(c, None, "GET", "/api/platform-security/compliance/overview", out, platform_token=token,
         label="security_compliance")
    _try(c, None, "GET", "/api/platform-security/governance/summary", out, platform_token=token,
         label="security_governance")
    _try(c, None, "GET", "/api/platform-security/settings/geo-status", out, platform_token=token,
         label="security_geo_status")

    before = _try(c, None, "GET", "/api/platform-security/settings", out, platform_token=token,
                  label="security_settings_read")
    history = _try(c, None, "GET", "/api/platform-security/settings/history?page=1&pageSize=1", out,
                   platform_token=token, label="security_history_before")
    snap = before if isinstance(before, dict) else {}
    if not snap.get("settings") or not snap.get("version"):
        out["skipped"].append("the security settings read returned no settings/version, so the save "
                              "path was not driven")
        return out
    # the save path is driven with the version the read returned and the settings unchanged,
    # so the platform's live policy is not altered; the concurrency guard is asserted by
    # sending the same body with a version that is not the current one
    _try(c, None, "PUT", "/api/platform-security/settings", out, platform_token=token,
         write=True, label="security_settings_save",
         payload={"settings": snap["settings"], "expectedVersion": snap["version"]})
    _try(c, None, "PUT", "/api/platform-security/settings", out, platform_token=token, want=409,
         label="security_settings_stale_version",
         payload={"settings": snap["settings"],
                  "expectedVersion": "11111111-1111-1111-1111-111111111111"},
         note="a save that names a version other than the current one is refused, never applied")
    after = _try(c, None, "GET", "/api/platform-security/settings", out, platform_token=token,
                 label="security_settings_unchanged")
    if isinstance(after, dict) and isinstance(snap.get("settings"), dict):
        _check(c, out, None, "the refused save left the stored policy untouched",
               snap.get("version"), after.get("version"),
               "the version is the identity of the stored policy")
    out["skipped"].append("not covered: changing a security setting for real (it alters the live "
                          "policy), incident comments/assignment (needs an incident) and compliance "
                          "report generation (writes a report row with no delete endpoint)")
    return out


def episode_campaign(c: "Company", run_start: str) -> dict:
    """Campaigns, run as the roles the module answers to.

    Only the Owner holds Campaigns.Manage on this dataset, so the Owner drives the
    campaign and a Project Manager, who holds no Campaigns.* key at all, is refused on
    both the list and the create. The state change is a SIM-named campaign moved from
    Planning to Running with a metric captured against it, then archived so it leaves
    the active views.
    """
    out = {"module": "campaign", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    pm = _persona_by_role(c, "Project Manager")
    _note_roles(c, out, [owner, pm])
    projects = _try(c, owner, "GET", "/api/projects", out, label="campaign_projects")
    rows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
    row = next((p for p in rows if p.get("clientAccountId")), None)
    if not row:
        out["skipped"].append("no project with a client to hang a campaign on")
        return out
    if pm:
        _try(c, pm, "GET", "/api/campaigns", out, want=403, label="campaigns_list_as_pm",
             note="a Project Manager holds no Campaigns.View, so the list is refused")
    today = datetime.now(UTC).date()
    created = _try(c, owner, "POST", "/api/campaigns", out, write=True, label="campaign_create",
                   payload={"name": f"{MARK}campaign-{random.randint(1000, 9999)}",
                            "description": f"{TAG} episode campaign",
                            "clientAccountId": row.get("clientAccountId"),
                            "projectId": row.get("id"), "platform": "Facebook",
                            "type": "BrandAwareness", "budget": 5000, "currency": c.currency,
                            "startDate": f"{today}T00:00:00Z",
                            "endDate": f"{today + timedelta(days=30)}T00:00:00Z"})
    cid = (created or {}).get("id") if isinstance(created, dict) else None
    if not cid:
        out["skipped"].append("the campaign could not be created, so its lifecycle was not driven")
        return out
    _check(c, out, owner, "a new campaign starts in Planning", "Planning",
           created.get("status"))
    if pm:
        _try(c, pm, "POST", "/api/campaigns", out, write=True, want=403,
             label="campaign_create_as_pm",
             payload={"name": f"{MARK}pm-campaign", "clientAccountId": row.get("clientAccountId"),
                      "projectId": row.get("id"), "platform": "Facebook", "budget": 1000,
                      "currency": c.currency})
    # the pipeline is a state machine: Planning may go to ContentCreation, Approval,
    # Scheduling or Archived, and a jump straight to Running is refused
    _try(c, owner, "POST", f"/api/campaigns/{cid}/status", out, payload="Running", write=True,
         want=409, label="campaign_skip_step_refused",
         note="a campaign in Planning cannot jump to Running; the pipeline steps are ordered")
    still = _try(c, owner, "GET", f"/api/campaigns/{cid}", out, label="campaign_after_refusal")
    if isinstance(still, dict):
        _check(c, out, owner, "the refused move left the campaign where it was", "Planning",
               still.get("status"))
    _try(c, owner, "POST", f"/api/campaigns/{cid}/status", out, payload="Scheduling", write=True,
         want=(200, 204), label="campaign_set_status")
    after = _try(c, owner, "GET", f"/api/campaigns/{cid}", out, label="campaign_readback")
    if isinstance(after, dict):
        _check(c, out, owner, "the status change is what the campaign reports", "Scheduling",
               after.get("status"))
    _try(c, owner, "POST", f"/api/campaigns/{cid}/metrics", out, write=True, want=(200, 201),
         label="campaign_metric", payload={"reach": 12000, "engagement": 900, "clicks": 240,
                                           "leads": 18, "conversions": 4, "spend": 250,
                                           "revenue": 900})
    metrics = _try(c, owner, "GET", f"/api/campaigns/{cid}/metrics", out, label="campaign_metrics")
    if metrics is not None:
        _check(c, out, owner, "the captured metric is on the campaign", True,
               bool(metrics), "the metrics read returns what the capture wrote")
    _try(c, owner, "POST", f"/api/campaigns/{cid}/status", out, payload="Archived", write=True,
         want=(200, 204), label="campaign_archive")
    archived = _try(c, owner, "GET", f"/api/campaigns/{cid}", out, label="campaign_archived_readback")
    if isinstance(archived, dict):
        _check(c, out, owner, "the archived campaign says so", "Archived", archived.get("status"))
    out["skipped"].append("not covered: the CSV metric import (it would write rows with no delete "
                          "endpoint) and campaign deletion, which the API does not offer; a SIM "
                          "campaign is archived by reset instead")
    return out


def episode_hrself(c: "Company", run_start: str) -> dict:
    """My Compensation & Payroll: the employee's own record, and the refusal that proves it.

    A team member reads their own summary, payslips, compensation, attendance and leave
    pages, checks in and out, files a leave request and cancels it, and is then refused the
    HR screens that need hr.view. That pair is the whole point: the self-service surface is
    open to the employee and the agency-wide screens are not.

    The roster is seeded first, through the product's own POST /api/hr/employees, because
    nothing outside an HR action creates an Employee row: not accepting an invitation, not
    creating a membership, not adding a member to a department. Without that row every
    /api/hr/my/* route answers 404 EMPLOYEE_PROFILE_NOT_FOUND, which is what this company
    looked like before the seed.
    """
    out = {"module": "hrself", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    employees = _try(c, owner, "GET", "/api/hr/employees", out, label="hrself_employees_as_owner")
    rows = (employees if isinstance(employees, list)
            else (employees or {}).get("items") or (employees or {}).get("employees") or [])
    by_user = {str(r.get("userId")): r for r in rows if isinstance(r, dict)}
    me = None
    for p in c.personas[1:]:
        if p.get("role") == "Client" or not p.get("email"):
            continue
        if str(c.user_id(p["email"])) in by_user:
            me = p["email"]
            break
    seeded = None
    if not me:
        cand = next((p for p in c.personas[1:]
                     if p.get("role") != "Client" and p.get("email")), None)
        if not cand:
            out["skipped"].append("no non-owner persona to test the self-service surface with")
            return out
        me = cand["email"]
        seeded = _try(c, owner, "POST", "/api/hr/employees", out, write=True, want=(200, 201),
                      label="hrself_seed_employee",
                      payload={"userId": str(c.user_id(me)),
                               "fullName": f"{MARK}employee {cand.get('role') or 'member'}",
                               "position": cand.get("role"), "weeklyCapacityHours": 40},
                      note="no HR action had ever created a row for this member, so the roster "
                           "is seeded with one SIM row; salary is left at zero rather than invented")
        if not (isinstance(seeded, dict) and seeded.get("id")):
            out["skipped"].append("the employee row could not be created, so the self-service "
                                  "legs could not run")
            for label, path in (("hrself_employees_refused", "/api/hr/employees"),
                                ("hrself_leaves_refused", "/api/hr/leaves"),
                                ("hrself_attendance_refused", "/api/hr/attendance")):
                _try(c, me, "GET", path, out, want=403, label=label,
                     note="reading the agency's HR records needs hr.view or hr.manage, which a "
                          "designer or copywriter does not hold")
            return out
        _check(c, out, owner, "the seeded employee is on the roster", str(c.user_id(me)),
               str(seeded.get("userId")))
    _note_roles(c, out, [me, owner])

    # the self-service surface, on the caller's own record only
    summary = _try(c, me, "GET", "/api/hr/my/summary", out, label="hrself_summary")
    if isinstance(summary, dict):
        _check(c, out, me, "the summary describes the caller's own record", True,
               bool(summary), f"keys: {','.join(sorted(summary)[:6])}")
    payslips = _try(c, me, "GET", "/api/hr/my/payslips/page", out, label="hrself_payslips")
    if isinstance(payslips, dict):
        _check(c, out, me, "the payslip page is paged and names its own total", True,
               "items" in payslips and "total" in payslips)
    _try(c, me, "GET", "/api/hr/my/compensation/page", out, label="hrself_compensation")
    _try(c, me, "GET", "/api/hr/my/attendance/page", out, label="hrself_attendance")
    _try(c, me, "GET", "/api/hr/my/leaves/page", out, label="hrself_leaves")
    balance = _try(c, me, "GET", "/api/hr/my/leaves/balance", out, label="hrself_leave_balance")
    if isinstance(balance, list):
        _check(c, out, me, "the leave balance is stated per leave type", True,
               bool(balance) and all(isinstance(b, dict) and ("leaveType" in b or "LeaveType" in b)
                                     for b in balance), f"{len(balance)} leave type(s)")

    # the employee's own attendance: a second check-in the same day is refused, not duplicated
    checked = _try(c, me, "POST", "/api/hr/attendance/check-in", out, write=True,
                   want=(200, 201), label="hrself_check_in",
                   payload={"notes": f"{TAG} self-service check-in"})
    if isinstance(checked, dict):
        _try(c, me, "POST", "/api/hr/attendance/check-in", out, write=True, want=409,
             label="hrself_second_check_in_refused",
             payload={"notes": f"{TAG} duplicate check-in"},
             note="an open record already exists for today, so a second check-in is a conflict")
        out_rec = _try(c, me, "POST", "/api/hr/attendance/check-out", out, write=True,
                       want=(200, 201), label="hrself_check_out",
                       payload={"notes": f"{TAG} self-service check-out"})
        if isinstance(out_rec, dict):
            _check(c, out, me, "check-out closes the record it opened", True,
                   out_rec.get("checkOutUtc") is not None)
    else:
        out["skipped"].append("the check-in did not open a record, so check-out was not called")

    # a leave request the employee files for themselves, then cancels: both halves change state
    today = datetime.now(UTC).date()
    leave = _try(c, me, "POST", "/api/hr/leaves", out, write=True, label="hrself_leave_submit",
                 payload={"leaveType": "Annual",
                          "startDate": f"{today + timedelta(days=30)}T00:00:00Z",
                          "endDate": f"{today + timedelta(days=31)}T00:00:00Z",
                          "reason": f"{TAG} self-service leave request"})
    lid = (leave or {}).get("id") if isinstance(leave, dict) else None
    if lid:
        _check(c, out, me, "a leave request the employee files starts Pending", "Pending",
               leave.get("status"))
        cancelled = _try(c, me, "POST", f"/api/hr/leaves/{lid}/cancel", out, write=True,
                         label="hrself_leave_cancel")
        if isinstance(cancelled, dict):
            _check(c, out, me, "the employee can cancel their own pending request", "Cancelled",
                   cancelled.get("status"))
    else:
        out["skipped"].append("no leave request came back, so the cancel leg was not driven")
    _try(c, me, "GET", "/api/hr/my/requests/page", out, label="hrself_requests")

    # the refusal half: the same person, the agency-wide HR screens, no hr.view
    for label, path in (("hrself_employees_refused", "/api/hr/employees"),
                        ("hrself_leaves_refused", "/api/hr/leaves"),
                        ("hrself_attendance_refused", "/api/hr/attendance")):
        _try(c, me, "GET", path, out, want=403, label=label,
             note="reading the agency's HR records needs hr.view or hr.manage, which a designer "
                  "or copywriter does not hold")
    if seeded:
        out["notes"].append("the seeded employee row is archived by reset (DELETE "
                            "/api/hr/employees/{id}, the same soft archive the roster screen uses)")
    out["skipped"].append("left behind: the attendance row for today and the cancelled leave "
                          "request have no delete endpoint; the leave is cancelled by the episode")
    return out


def episode_collaboration(c: "Company", run_start: str) -> dict:
    """Collaboration discussions, run as the three roles the module distinguishes.

    An ordinary member authors a discussion; a different member who is neither the author
    nor a moderator is refused on pin and on edit; the Owner moderates, so pinning and
    archiving work for them. The state changes are the discussion's own: Open, pinned,
    Resolved with a resolution time, a reply marked as the solution, then Archived.
    """
    out = {"module": "collaboration", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    author = (_persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
              or _persona_by_role(c, "Project Manager"))
    other = next((p["email"] for p in c.personas[1:]
                  if p.get("email") and p.get("role") != "Client" and p["email"] != author), None)
    if not author or not other:
        out["skipped"].append("this company has no two non-owner members to separate the author "
                              "from an ordinary member")
        return out
    _note_roles(c, out, [author, other, owner])

    def _disc(d):
        return ((d or {}).get("discussion") or d or {}) if isinstance(d, dict) else {}

    created = _try(c, author, "POST", "/api/collaboration/discussions", out, write=True,
                   label="collab_discussion_create",
                   payload={"title": f"{MARK}discussion-{random.randint(1000, 9999)}",
                            "content": f"{TAG} episode discussion body", "type": "Question"})
    did = (created or {}).get("id") if isinstance(created, dict) else None
    if not did:
        out["skipped"].append("the discussion could not be created, so its lifecycle was not driven")
        return out
    _check(c, out, author, "a new discussion starts Open", "Open", _disc(created).get("status"))
    _check(c, out, author, "a new discussion is not pinned", False, _disc(created).get("isPinned"))

    # an ordinary member is neither the author nor a moderator
    _try(c, other, "POST", f"/api/collaboration/discussions/{did}/pin", out, write=True, want=403,
         label="collab_pin_as_member",
         note="only the author, an Owner or a SystemAdmin may pin")
    _try(c, other, "PUT", f"/api/collaboration/discussions/{did}", out, write=True, want=403,
         label="collab_edit_as_member",
         payload={"title": f"{MARK}hijacked", "content": f"{TAG} not mine", "type": "Question"},
         note="only the author may edit a discussion")

    # the moderator pins it, and the pin is what the discussion reports
    _try(c, owner, "POST", f"/api/collaboration/discussions/{did}/pin", out, write=True,
         want=(200, 204), label="collab_pin_as_owner")
    detail = _try(c, author, "GET", f"/api/collaboration/discussions/{did}", out,
                  label="collab_pin_readback")
    _check(c, out, author, "the pin is what the discussion reports", True,
           _disc(detail).get("isPinned"))

    reply = _try(c, other, "POST", f"/api/collaboration/discussions/{did}/replies", out, write=True,
                 label="collab_reply", payload={"content": f"{TAG} episode answer"})
    rid = (reply or {}).get("id") if isinstance(reply, dict) else None
    if rid:
        solution = _try(c, author, "POST",
                        f"/api/collaboration/discussions/{did}/replies/{rid}/solution", out,
                        write=True, want=(200, 204), label="collab_mark_solution",
                        note="the author may mark a solution on their own discussion")
        if isinstance(solution, dict):
            _check(c, out, author, "the reply is marked as the solution", True,
                   solution.get("isSolution"))
    else:
        out["skipped"].append("no reply came back, so marking a solution was not driven")

    resolved = _try(c, author, "POST", f"/api/collaboration/discussions/{did}/resolve", out,
                    write=True, want=(200, 204), label="collab_resolve")
    if isinstance(resolved, dict):
        _check(c, out, author, "resolving a discussion is what it reports", "Resolved",
               _disc(resolved).get("status"))
        _check(c, out, author, "a resolved discussion carries its resolution time", True,
               _disc(resolved).get("resolvedAtUtc") is not None)
    _try(c, owner, "POST", f"/api/collaboration/discussions/{did}/archive", out, write=True,
         want=(200, 204), label="collab_archive")
    archived = _try(c, author, "GET", f"/api/collaboration/discussions/{did}", out,
                    label="collab_archived_readback")
    _check(c, out, author, "the archived discussion says so", "Archived",
           _disc(archived).get("status"))
    out["skipped"].append("left behind: a discussion has no delete endpoint, so a SIM discussion "
                          "stays archived; the module's message, attachment and mention routes "
                          "were not driven in this episode")
    return out


def episode_operations(c: "Company", run_start: str) -> dict:
    """Operations: announcements, SOPs and OKRs, run as the roles that own them.

    Everything that manages these needs operations.manage, which the Owner holds and a
    Designer does not, so the Owner drives the three surfaces and the Designer is refused on
    the managing routes while still being able to read their own announcement feed. Each
    surface has its own state machine, and the episode asserts the rule as well as the
    result: an announcement is Draft until published and can only be read once Active; an SOP
    cannot be activated without a step and cannot be executed before it is Active; a key
    result refuses a zero target and only the objective's owner may move its progress.
    """
    out = {"module": "operations", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    member = (_persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
              or _persona_by_role(c, "General Manager"))
    _note_roles(c, out, [owner, member])

    # ---- announcements ----
    ann = _try(c, owner, "POST", "/api/operations/announcements", out, write=True,
               label="ops_announcement_create",
               payload={"title": f"{MARK}announcement-{random.randint(1000, 9999)}",
                        "message": f"{TAG} episode announcement", "priority": "High",
                        "audienceType": "AllAgency", "audienceId": None, "publishAtUtc": None})
    aid = (ann or {}).get("id") if isinstance(ann, dict) else None
    if aid:
        _check(c, out, owner, "a new announcement is a Draft", "Draft", ann.get("status"))
        _try(c, owner, "POST", f"/api/operations/announcements/{aid}/read", out, write=True,
             want=409, label="ops_read_before_publish_refused",
             note="only an Active announcement can be marked read")
        published = _try(c, owner, "POST", f"/api/operations/announcements/{aid}/publish", out,
                         write=True, want=(200, 204), label="ops_announcement_publish")
        if isinstance(published, dict):
            _check(c, out, owner, "publishing makes the announcement Active", "Active",
                   published.get("status"))
        if member:
            _try(c, member, "POST", f"/api/operations/announcements/{aid}/read", out, write=True,
                 want=(200, 204), label="ops_announcement_read_as_member",
                 note="marking read is open to the audience, not only to operations.manage")
            _try(c, member, "GET", "/api/operations/announcements/my", out,
                 label="ops_my_announcements_as_member")
        _try(c, owner, "POST", f"/api/operations/announcements/{aid}/publish", out, write=True,
             want=409, label="ops_publish_twice_refused",
             note="only a draft or scheduled announcement can be published")
        archived = _try(c, owner, "POST", f"/api/operations/announcements/{aid}/archive", out,
                        write=True, want=(200, 204), label="ops_announcement_archive")
        if isinstance(archived, dict):
            _check(c, out, owner, "the archived announcement says so", "Archived",
                   archived.get("status"))
    else:
        out["skipped"].append("the announcement could not be created, so its lifecycle was not driven")
    if member:
        _try(c, member, "GET", "/api/operations/announcements", out, want=403,
             label="ops_announcements_as_member",
             note="managing announcements needs operations.manage, which a designer does not hold")
        _try(c, member, "POST", "/api/operations/announcements", out, write=True, want=403,
             label="ops_announcement_create_as_member",
             payload={"title": f"{MARK}member-announcement", "message": f"{TAG} nope",
                      "priority": "Low", "audienceType": "AllAgency", "audienceId": None,
                      "publishAtUtc": None})

    # ---- SOPs ----
    sop = _try(c, owner, "POST", "/api/operations/sops", out, write=True,
               label="ops_sop_create",
               payload={"title": f"{MARK}sop-{random.randint(1000, 9999)}",
                        "objective": f"{TAG} episode SOP", "category": "Delivery",
                        "steps": [{"title": f"{MARK}step prepare the brief", "sortOrder": 0},
                                  {"title": f"{MARK}step review with the client", "sortOrder": 1}]})
    sopd = ((sop or {}).get("sop") or sop or {}) if isinstance(sop, dict) else {}
    sid = sopd.get("id")
    if sid:
        _check(c, out, owner, "a new SOP starts as a Draft", "Draft", sopd.get("status"))
        active = _try(c, owner, "POST", f"/api/operations/sops/{sid}/status", out, write=True,
                      want=(200, 204), label="ops_sop_activate", payload={"status": "Active"})
        if isinstance(active, dict):
            _check(c, out, owner, "activating a SOP with steps works", "Active",
                   ((active.get("sop") or active)).get("status"))
        projects = _try(c, owner, "GET", "/api/projects", out, label="ops_projects")
        rows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
        project = next((p for p in rows if p.get("id")), None)
        if project:
            ran = _try(c, owner, "POST", f"/api/operations/sops/{sid}/execute", out, write=True,
                       label="ops_sop_execute", payload={"projectId": project.get("id")})
            if isinstance(ran, dict):
                _check(c, out, owner, "executing an active SOP creates its steps as tasks", True,
                       int(ran.get("createdTasks") or 0) >= 2,
                       f"createdTasks={ran.get('createdTasks')}")
        else:
            out["skipped"].append("no project to execute the SOP into")
    else:
        out["skipped"].append("the SOP could not be created, so activation and execution were not driven")
    # an SOP with no steps cannot be activated, and a draft SOP cannot be executed
    empty = _try(c, owner, "POST", "/api/operations/sops", out, write=True, label="ops_sop_empty",
                 payload={"title": f"{MARK}empty-sop-{random.randint(1000, 9999)}",
                          "objective": f"{TAG} no steps"})
    eid = (((empty or {}).get("sop") or empty or {}) if isinstance(empty, dict) else {}).get("id")
    if eid:
        _try(c, owner, "POST", f"/api/operations/sops/{eid}/status", out, write=True, want=400,
             label="ops_sop_activate_without_steps_refused", payload={"status": "Active"},
             note="an SOP needs at least one step before it can be activated")
        if project:
            _try(c, owner, "POST", f"/api/operations/sops/{eid}/execute", out, write=True,
                 want=400, label="ops_sop_execute_draft_refused",
                 payload={"projectId": project.get("id")},
                 note="only an Active SOP can be executed")
        _try(c, owner, "DELETE", f"/api/operations/sops/{eid}", out, write=True,
             want=(200, 204), label="ops_sop_delete")
    if member:
        _try(c, member, "POST", "/api/operations/sops", out, write=True, want=403,
             label="ops_sop_create_as_member",
             payload={"title": f"{MARK}member-sop", "objective": f"{TAG} nope"})

    # ---- OKRs ----
    year = datetime.now(UTC).year
    okr = _try(c, owner, "POST", "/api/operations/okrs", out, write=True, label="ops_okr_create",
               payload={"title": f"{MARK}objective-{random.randint(1000, 9999)}",
                        "description": f"{TAG} episode objective",
                        "ownerUserId": str(c.user_id(owner)), "departmentId": None,
                        "quarter": "Q1", "year": year, "targetDateUtc": None})
    oid = (okr or {}).get("id") if isinstance(okr, dict) else None
    if oid:
        kr = _try(c, owner, "POST", f"/api/operations/okrs/{oid}/key-results", out, write=True,
                  label="ops_okr_key_result",
                  payload={"title": f"{MARK}key-result", "targetValue": 100, "unit": "%",
                           "dueDateUtc": None})
        krid = (kr or {}).get("id") if isinstance(kr, dict) else None
        if krid:
            _check(c, out, owner, "a new key result starts at zero progress", 0.0,
                   float(kr.get("currentValue") or 0))
            _try(c, owner, "POST", f"/api/operations/okrs/{oid}/key-results", out, write=True,
                 want=409, label="ops_okr_zero_target_refused",
                 payload={"title": f"{MARK}bad-key-result", "targetValue": 0, "unit": "%"},
                 note="a key result target must be greater than zero")
            moved = _try(c, owner, "PUT", f"/api/operations/okrs/key-results/{krid}", out,
                         write=True, want=(200, 204), label="ops_okr_progress",
                         payload={"currentValue": 100})
            if isinstance(moved, dict):
                _check(c, out, owner, "hitting the target completes the key result", "Achieved",
                       moved.get("status"))
            if member:
                _try(c, member, "PUT", f"/api/operations/okrs/key-results/{krid}", out, write=True,
                     want=403, label="ops_okr_progress_as_member",
                     payload={"currentValue": 50},
                     note="only the objective's owner may move its progress")
        else:
            out["skipped"].append("no key result came back, so progress was not driven")
        _try(c, owner, "POST", f"/api/operations/okrs/{oid}/archive", out, write=True,
             want=(200, 204), label="ops_okr_archive")
    else:
        out["skipped"].append("the objective could not be created, so its key results were not driven")
    out["skipped"].append("left behind: SIM announcements and objectives are archived, not deleted, "
                          "and executing an SOP writes real tasks into the project; reset archives "
                          "the announcement and the objective and deletes the SIM SOP")
    return out


def episode_resource(c: "Company", run_start: str) -> dict:
    """Resource: the member's own availability and skills, and the manager's view.

    resource.view is the key that opens the module at all, so a Project Manager can keep
    their own availability blocks and skills while a Designer, who holds no resource key,
    is refused on the same routes. Allocation is a separate key: a Project Manager reads
    allocations but cannot create one, which is what the refusal below asserts.

    Nothing here creates an allocation or a resource request: neither has a delete route, so
    an episode that created one would leave a row behind that reset cannot remove.
    """
    out = {"module": "resource", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    pm = _persona_by_role(c, "Project Manager")
    outsider = (_persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
                or _persona_by_role(c, "Account Manager"))
    if not pm:
        out["skipped"].append("this company has no Project Manager, the role that holds resource.view")
        return out
    _note_roles(c, out, [pm, owner, outsider] if outsider else [pm, owner])

    # the member's own availability: created, listed, then removed
    _try(c, pm, "GET", "/api/resource/availability", out, label="resource_availability")
    today = datetime.now(UTC).date()
    block = _try(c, pm, "POST", "/api/resource/availability", out, write=True,
                 label="resource_availability_create",
                 payload={"startDateUtc": f"{today + timedelta(days=10)}T09:00:00Z",
                          "endDateUtc": f"{today + timedelta(days=10)}T17:00:00Z",
                          "type": "Training", "notes": f"{TAG} episode availability block"})
    bid = (block or {}).get("id") if isinstance(block, dict) else None
    if bid:
        listed = _try(c, pm, "GET", "/api/resource/availability", out, label="resource_availability_readback")
        rows = listed if isinstance(listed, list) else (listed or {}).get("items") or []
        _check(c, out, pm, "the availability block is on the member's own calendar", True,
               any(isinstance(r, dict) and str(r.get("id")) == str(bid) for r in rows))
        _try(c, pm, "DELETE", f"/api/resource/availability/{bid}", out, write=True,
             want=(200, 204), label="resource_availability_delete")
        after = _try(c, pm, "GET", "/api/resource/availability", out, label="resource_availability_after")
        rows2 = after if isinstance(after, list) else (after or {}).get("items") or []
        _check(c, out, pm, "the deleted block is gone", True,
               not any(isinstance(r, dict) and str(r.get("id")) == str(bid) for r in rows2))
    else:
        out["skipped"].append("the availability block could not be created, so its removal was not driven")

    # the member's own skills: same shape
    _try(c, pm, "GET", "/api/resource/skills", out, label="resource_skills")
    skill = _try(c, pm, "POST", "/api/resource/skills", out, write=True, label="resource_skill_create",
                 payload={"skillName": f"{MARK}skill-{random.randint(1000, 9999)}",
                          "category": "Design", "level": "Intermediate", "yearsExperience": 2})
    kid = (skill or {}).get("id") if isinstance(skill, dict) else None
    if kid:
        slisted = _try(c, pm, "GET", "/api/resource/skills", out, label="resource_skills_readback")
        srows = slisted if isinstance(slisted, list) else (slisted or {}).get("items") or []
        _check(c, out, pm, "the skill is on the member's own profile", True,
               any(isinstance(r, dict) and str(r.get("id")) == str(kid) for r in srows))
        _try(c, pm, "DELETE", f"/api/resource/skills/{kid}", out, write=True, want=(200, 204),
             label="resource_skill_delete")
    else:
        out["skipped"].append("the skill could not be created, so its removal was not driven")

    # allocation is a manager key: a Project Manager reads it and cannot create it
    _try(c, pm, "GET", "/api/resource-management/allocations", out,
         label="resource_allocations_as_pm")
    employees = _try(c, owner, "GET", "/api/hr/employees", out, label="resource_roster")
    emp = next((r for r in (employees if isinstance(employees, list) else [])
                if isinstance(r, dict) and r.get("id")), None)
    projects = _try(c, owner, "GET", "/api/projects", out, label="resource_projects")
    prows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
    project = next((p for p in prows if p.get("id")), None)
    if emp and project:
        _try(c, pm, "POST", "/api/resource-management/allocations", out, write=True, want=403,
             label="resource_allocation_as_pm_refused",
             payload={"employeeId": emp.get("id"), "projectId": project.get("id"),
                      "role": f"{MARK}role", "allocationPercentage": 50, "hoursPerWeek": 20,
                      "startDate": f"{today}T00:00:00Z", "endDate": None},
             note="creating an allocation needs resource.manage; a Project Manager holds only "
                  "resource.view, and an allocation has no delete route to undo one")
    else:
        out["skipped"].append("no employee record or project to attempt an allocation against")
    _try(c, owner, "GET", "/api/resource-management/allocations", out, label="resource_allocations")
    capacity = _try(c, owner, "GET", "/api/resource-management/team-capacity", out,
                    label="resource_team_capacity")
    cap_rows = (capacity if isinstance(capacity, list)
                else (capacity or {}).get("items") or (capacity or {}).get("members") or [])
    if cap_rows:
        _check(c, out, owner, "every capacity row states the member's hours and what is allocated",
               True, all(isinstance(r, dict) and "weeklyCapacityHours" in r and "allocatedHours" in r
                         for r in cap_rows), f"{len(cap_rows)} member(s)")
    else:
        out["notes"].append("team capacity came back empty because this roster holds no employee "
                            "rows, so the per-member field contract was not asserted")

    # the member with no resource key at all
    if outsider:
        for label in ("resource_availability_outsider", "resource_skills_outsider"):
            _try(c, outsider, "GET", "/api/resource/availability" if "availability" in label
                 else "/api/resource/skills", out, want=403, label=label,
                 note="the whole resource surface needs resource.view, which a designer does "
                      "not hold")
    out["skipped"].append("left alone on purpose: allocation creation and resource requests "
                          "have no delete or cancel route, so the episode does not create rows "
                          "reset could not remove; a member's preferences are also left as they are")
    return out


def episode_finance(c: "Company", run_start: str) -> dict:
    """Finance: an invoice's money path, and the rule that guards it.

    The invoice is created, sent, paid, then cancelled: the cancel is refused while a payment
    sits against it, which is the rule reset has been hitting all along. The payment is then
    refunded through the payments route (refunds live on the payment, not the invoice) and the
    same cancel goes through, so the episode leaves a cancelled invoice rather than a paid one
    reset cannot remove. A Designer holds no finance key and is refused the invoice list.
    """
    out = {"module": "finance", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    outsider = (_persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
                or _persona_by_role(c, "Account Manager"))
    _note_roles(c, out, [owner, outsider] if outsider else [owner])
    _try(c, owner, "GET", "/api/finance/invoices", out, label="finance_invoices")
    clients = _try(c, owner, "GET", "/api/crm/clients", out, label="finance_clients")
    rows = (clients if isinstance(clients, list)
            else (clients or {}).get("clients") or (clients or {}).get("items") or [])
    client = next((r for r in rows if isinstance(r, dict) and r.get("id")), None)
    if not client:
        out["skipped"].append("no client account to bill, so the invoice path was not driven")
        return out
    today = datetime.now(UTC).date()
    inv = _try(c, owner, "POST", "/api/finance/invoices", out, write=True, label="finance_invoice_create",
               payload={"clientAccountId": client.get("id"), "contractId": None, "projectId": None,
                        "taxRate": 0, "currency": c.currency,
                        "issueDateUtc": f"{today}T00:00:00Z",
                        "dueDateUtc": f"{today + timedelta(days=14)}T00:00:00Z",
                        "notes": f"{TAG} episode invoice",
                        "items": [{"description": f"{MARK}service", "quantity": 1,
                                   "unitPrice": 100}]})
    iid = (inv or {}).get("id") if isinstance(inv, dict) else None
    if not iid:
        out["skipped"].append("the invoice could not be created, so its money path was not driven")
        return out
    _check(c, out, owner, "a new invoice is a Draft", "Draft", inv.get("status"))
    sent = _try(c, owner, "POST", f"/api/finance/invoices/{iid}/send", out, write=True,
                want=(200, 204), label="finance_invoice_send")
    if isinstance(sent, dict):
        _check(c, out, owner, "sending the invoice moves it out of Draft", "Sent", sent.get("status"))
    amount = inv.get("total") or inv.get("totalAmount") or 100
    pay = _try(c, owner, "POST", "/api/finance/payments", out, write=True, label="finance_payment",
               payload={"invoiceId": iid, "amount": amount, "method": "BankTransfer",
                        "reference": f"{MARK}payment", "notes": f"{TAG} episode payment"})
    pid = (pay or {}).get("id") if isinstance(pay, dict) else None
    if pid:
        _try(c, owner, "POST", f"/api/finance/invoices/{iid}/cancel", out, write=True, want=409,
             label="finance_cancel_paid_invoice_refused",
             payload={"reason": f"{TAG} episode cancel"},
             note="an invoice with a payment against it refuses cancellation; the payment has to "
                  "be refunded first")
        refunded = _try(c, owner, "POST", f"/api/finance/payments/{pid}/refund", out, write=True,
                        want=(200, 201), label="finance_refund_payment",
                        payload={"paymentId": pid, "reason": f"{TAG} episode refund"},
                        note="the refund lives on the payment route, not on the invoice")
        if refunded is not None:
            cancelled = _try(c, owner, "POST", f"/api/finance/invoices/{iid}/cancel", out,
                             write=True, want=(200, 204), label="finance_cancel_after_refund",
                             payload={"reason": f"{TAG} episode cancel after refund"})
            if isinstance(cancelled, dict):
                _check(c, out, owner, "the invoice cancels once its payment is refunded",
                       "Cancelled", cancelled.get("status"))
            else:
                after = _try(c, owner, "GET", f"/api/finance/invoices/{iid}", out,
                             label="finance_invoice_readback")
                _check(c, out, owner, "the invoice cancels once its payment is refunded",
                       "Cancelled", (after or {}).get("status") if isinstance(after, dict) else None)
    else:
        out["skipped"].append("the payment was not recorded, so the paid-invoice rule and the "
                              "refund were not driven")
    if outsider:
        _try(c, outsider, "GET", "/api/finance/invoices", out, want=403,
             label="finance_invoices_refused",
             note="the finance surface needs a finance key, which a designer does not hold")
    out["notes"].append("this is the refund route the earlier reset note was missing: refunds "
                        "are recorded against the payment, and the invoice can then be cancelled")
    return out


def episode_crm(c: "Company", run_start: str) -> dict:
    """CRM on the agency side: the client book and the lead pipeline.

    The Account Manager is the role that owns both (clients.create and leads.create), so they
    create a client, edit it, archive it and restore it, and work a lead from New to Qualified
    before deleting it. A Designer holds no CRM key and is refused the client list. The client
    and lead this episode creates are both named with the SIM marker, so reset archives the
    client and deletes the lead.
    """
    out = {"module": "crm", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    am = (_persona_by_role(c, "Account Manager") or _persona_by_role(c, "Operations Manager"))
    outsider = _persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
    if not am:
        out["skipped"].append("this company has no Account Manager to own the client book")
        return out
    _note_roles(c, out, [am, owner, outsider] if outsider else [am, owner])

    name = f"{MARK}client-{random.randint(1000, 9999)}"
    created = _try(c, am, "POST", "/api/crm/clients", out, write=True, label="crm_client_create",
                   payload={"companyName": name, "industry": "Marketing",
                            "email": f"sim{random.randint(100,999)}@example.invalid",
                            "country": "Egypt", "city": "Cairo"})
    cid = (created or {}).get("id") if isinstance(created, dict) else None
    if not cid:
        out["skipped"].append("the client could not be created, so the client book was not driven")
    else:
        listed = _try(c, am, "GET", "/api/crm/clients", out, label="crm_clients")
        rows = (listed if isinstance(listed, list)
                else (listed or {}).get("clients") or (listed or {}).get("items") or [])
        _check(c, out, am, "the new client is in the agency's client book", True,
               any(isinstance(r, dict) and str(r.get("id")) == str(cid) for r in rows))
        _try(c, am, "PUT", f"/api/crm/clients/{cid}", out, write=True, want=(200, 204),
             label="crm_client_update",
             payload={"industry": "Advertising", "email": None, "phone": None, "website": None,
                      "address": None, "taxId": None, "tags": TAG, "country": "Egypt",
                      "city": "Cairo"})
        _try(c, am, "POST", f"/api/crm/clients/{cid}/archive", out, write=True,
             want=(200, 204), label="crm_client_archive")
        gone = _try(c, am, "GET", "/api/crm/clients", out, label="crm_clients_after_archive")
        grows = (gone if isinstance(gone, list)
                 else (gone or {}).get("clients") or (gone or {}).get("items") or [])
        _check(c, out, am, "an archived client leaves the active client book", True,
               not any(isinstance(r, dict) and str(r.get("id")) == str(cid)
                       and str(r.get("status") or "").lower() not in ("inactive", "archived")
                       for r in grows))
        _try(c, am, "POST", f"/api/crm/clients/{cid}/restore", out, write=True,
             want=(200, 204), label="crm_client_restore")

    lead = _try(c, am, "POST", "/api/crm/leads", out, write=True, label="crm_lead_create",
                payload={"companyName": f"{MARK}lead-{random.randint(1000, 9999)}",
                         "contactName": "SIM Contact", "contactEmail": "sim@example.invalid",
                         "contactPhone": None, "industry": "Retail", "website": None,
                         "country": "Egypt", "city": "Cairo", "source": "Referral",
                         "priority": "Medium", "estimatedValue": 1000,
                         "notes": f"{TAG} episode lead", "assignedToUserId": None,
                         "billingType": "OneTime"})
    lid = (lead or {}).get("id") if isinstance(lead, dict) else None
    if lid:
        _check(c, out, am, "a new lead starts in the New stage", "New", lead.get("stage"))
        moved = _try(c, am, "POST", f"/api/crm/leads/{lid}/stage", out, write=True,
                     want=(200, 204), label="crm_lead_stage", payload={"stage": "Qualified"})
        if isinstance(moved, dict):
            _check(c, out, am, "moving a lead changes the stage it reports", "Qualified",
                   moved.get("stage"))
        _try(c, am, "DELETE", f"/api/crm/leads/{lid}", out, write=True, want=(200, 204),
             label="crm_lead_delete")
    else:
        out["skipped"].append("the lead could not be created, so the pipeline was not driven")
    if outsider:
        _try(c, outsider, "GET", "/api/crm/clients", out, want=403, label="crm_clients_refused",
             note="the client book needs a clients key, which a designer does not hold")
    out["notes"].append("the client this episode creates carries the SIM marker, so reset "
                        "archives it; the lead is deleted by the episode itself")
    return out


def episode_projects(c: "Company", run_start: str) -> dict:
    """Projects: the project a Project Manager owns, and who may write to it.

    The Project Manager holds projects.create, so they create the project, put a member on it,
    take them off again, and carry a milestone from Upcoming to Completed. An Account Manager
    and a Designer hold projects.view only, so both are refused the write paths. The project
    carries the SIM tag, which is what reset matches to archive it.
    """
    out = {"module": "projects", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    pm = _persona_by_role(c, "Project Manager")
    viewer = _persona_by_role(c, "Account Manager") or _persona_by_role(c, "Designer")
    member = _persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
    if not pm:
        out["skipped"].append("this company has no Project Manager, the role that creates projects")
        return out
    _note_roles(c, out, [pm, owner, viewer] if viewer else [pm, owner])
    clients = _try(c, owner, "GET", "/api/crm/clients", out, label="projects_clients")
    rows = (clients if isinstance(clients, list)
            else (clients or {}).get("clients") or (clients or {}).get("items") or [])
    client = next((r for r in rows if isinstance(r, dict) and r.get("id")), None)
    if not client:
        out["skipped"].append("no client account to hang a project on")
        return out
    today = datetime.now(UTC).date()
    proj = _try(c, pm, "POST", "/api/projects", out, write=True, label="projects_create",
                payload={"name": f"{MARK}project-{random.randint(1000, 9999)}",
                         "clientAccountId": client.get("id"), "contractId": None,
                         "type": "Custom", "priority": "Medium", "budget": 5000,
                         "estimatedCost": None, "currency": c.currency,
                         "startDate": f"{today}T00:00:00Z",
                         "endDate": f"{today + timedelta(days=30)}T00:00:00Z",
                         "managerUserId": str(c.user_id(pm)), "description": f"{TAG} episode project",
                         "tags": TAG})
    pid = (proj or {}).get("id") if isinstance(proj, dict) else None
    if not pid:
        out["skipped"].append("the project could not be created, so its members were not driven")
        return out
    listed = _try(c, pm, "GET", "/api/projects", out, label="projects_list")
    prows = (listed or {}).get("projects") or [] if isinstance(listed, dict) else []
    _check(c, out, pm, "the new project is in the agency's project list", True,
           any(isinstance(r, dict) and str(r.get("id")) == str(pid) for r in prows))
    if member:
        _try(c, pm, "POST", f"/api/projects/{pid}/members", out, write=True, want=(200, 201),
             label="projects_member_add",
             payload={"userId": str(c.user_id(member)), "role": "Contributor", "department": None})
        members = _try(c, pm, "GET", f"/api/projects/{pid}/members", out, label="projects_members")
        mrows = members if isinstance(members, list) else (members or {}).get("members") or []
        mrow = next((m for m in mrows if isinstance(m, dict)
                     and str(m.get("userId")) == str(c.user_id(member))), None)
        _check(c, out, pm, "the added member is on the project", True, bool(mrow))
        if mrow:
            _try(c, pm, "DELETE", f"/api/projects/{pid}/members/{mrow.get('id')}", out, write=True,
                 want=(200, 204), label="projects_member_remove")
            after = _try(c, pm, "GET", f"/api/projects/{pid}/members", out, label="projects_members_after")
            arows = after if isinstance(after, list) else (after or {}).get("members") or []
            _check(c, out, pm, "the removed member is off the project", True,
                   not any(isinstance(m, dict) and str(m.get("userId")) == str(c.user_id(member))
                           for m in arows))
    ms = _try(c, pm, "POST", f"/api/projects/{pid}/milestones", out, write=True,
              want=(200, 201), label="projects_milestone",
              payload={"name": f"{MARK}milestone", "targetDate": f"{today + timedelta(days=7)}T00:00:00Z"})
    mid = (ms or {}).get("id") if isinstance(ms, dict) else None
    if mid:
        _check(c, out, pm, "a new milestone starts Upcoming", "Upcoming", ms.get("status"))
        done = _try(c, pm, "POST", f"/api/projects/{pid}/milestones/{mid}/complete", out, write=True,
                    want=(200, 204), label="projects_milestone_complete",
                    payload={"completedAt": None})
        if isinstance(done, dict) and done.get("status"):
            _check(c, out, pm, "completing the milestone says so", "Completed", done.get("status"))
        else:
            detail = _try(c, pm, "GET", f"/api/projects/{pid}", out, label="projects_detail")
            dm = next((m for m in ((detail or {}).get("milestones") or [])
                       if isinstance(m, dict) and str(m.get("id")) == str(mid)), None) if isinstance(detail, dict) else None
            if dm:
                _check(c, out, pm, "completing the milestone says so", "Completed", dm.get("status"))
    if viewer:
        _try(c, viewer, "POST", "/api/projects", out, write=True, want=403,
             label="projects_create_refused",
             payload={"name": f"{MARK}not-allowed", "clientAccountId": client.get("id"),
                      "budget": 100, "currency": c.currency})
    out["notes"].append("the project carries the SIM tag, so reset archives it; its members and "
                        "milestones go with it")
    return out


def episode_taskmanagement(c: "Company", run_start: str) -> dict:
    """TaskManagement: a task through its own status machine, and who cannot see it.

    A Designer creates a task on a project they can see, moves it to InProgress, adds a
    checklist item and completes it, and comments on it. A Client holds no task key at all, so
    the task list is refused for them. The task carries the SIM tag, which is what reset
    matches to archive it.
    """
    out = {"module": "taskmanagement", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    doer = (_persona_by_role(c, "Project Manager") or _persona_by_role(c, "Operations Manager")
            or _persona_by_role(c, "Designer"))
    client = _persona_by_role(c, "Client")
    if not doer:
        out["skipped"].append("no team member persona to create a task as")
        return out
    _note_roles(c, out, [doer, owner] + ([client] if client else []))
    projects = _try(c, doer, "GET", "/api/projects", out, label="tasks_projects")
    prows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
    project = next((p for p in prows if isinstance(p, dict) and p.get("id")), None)
    if not project:
        out["skipped"].append("no project to put a task on")
        return out
    today = datetime.now(UTC).date()
    task = _try(c, doer, "POST", "/api/tasks", out, write=True, label="tasks_create",
                payload={"title": f"{MARK}task-{random.randint(1000, 9999)}",
                         "projectId": project.get("id"), "milestoneId": None,
                         "assigneeUserId": str(c.user_id(doer)), "priority": "High",
                         "dueDate": f"{today + timedelta(days=5)}T00:00:00Z",
                         "estimatedHours": 4, "description": f"{TAG} episode task",
                         "acceptanceCriteria": None, "tags": TAG, "department": None})
    tid = (task or {}).get("id") if isinstance(task, dict) else None
    if not tid:
        out["skipped"].append("the task could not be created, so its status machine was not driven")
        return out
    moved = _try(c, doer, "POST", f"/api/tasks/{tid}/status", out, write=True,
                 want=(200, 204), label="tasks_status", payload={"status": "InProgress"})
    if isinstance(moved, dict):
        _check(c, out, doer, "moving the task changes the status it reports", "InProgress",
               moved.get("status"))
    else:
        read = _try(c, doer, "GET", f"/api/tasks/{tid}", out, label="tasks_readback")
        if isinstance(read, dict):
            _check(c, out, doer, "moving the task changes the status it reports", "InProgress",
                   read.get("status"))
    item = _try(c, doer, "POST", f"/api/tasks/{tid}/checklist", out, write=True,
                want=(200, 201), label="tasks_checklist_add",
                payload={"title": f"{MARK}checklist item", "sortOrder": 0, "ownerUserId": None})
    iid = (item or {}).get("id") if isinstance(item, dict) else None
    if iid:
        done = _try(c, doer, "POST", f"/api/tasks/{tid}/checklist/{iid}/complete", out, write=True,
                    want=(200, 204), label="tasks_checklist_complete")
        if isinstance(done, dict) and done.get("isCompleted") is not None:
            _check(c, out, doer, "completing the checklist item marks it done", True,
                   bool(done.get("isCompleted")))
    else:
        out["skipped"].append("no checklist item came back, so completing it was not driven")
    _try(c, doer, "POST", f"/api/tasks/{tid}/comments", out, write=True, want=(200, 201),
         label="tasks_comment", payload={"content": f"{TAG} episode task comment",
                                          "isInternal": True})
    designer = _persona_by_role(c, "Designer")
    if designer and designer != doer:
        try:
            c.call(designer, "POST", "/api/tasks",
                   {"title": f"{MARK}designer-task", "projectId": project.get("id"),
                    "assigneeUserId": str(c.user_id(designer)), "priority": "Medium",
                    "tags": TAG}, write=True, label="tasks_create_as_designer")
        except SimError as e:
            if _status_of(e) == 403:
                out["notes"].append("observed: a Designer holds tasks.create yet POST /api/tasks "
                                    "answered 403 on this project; recorded, not asserted, because "
                                    "the cause (project membership or another guard) is unknown")
    if client:
        _try(c, client, "GET", "/api/tasks", out, want=403, label="tasks_refused_for_client",
             note="a client holds no task key; their surface is the client portal")
    out["notes"].append("the task carries the SIM tag, so reset archives it with its checklist")
    return out


def episode_content(c: "Company", run_start: str) -> dict:
    """Content: an item through its review, and the split between making and approving.

    A Designer (content.create) creates the item and submits it for review; a Project Manager
    (content.approve) sees the request in the approval queue and approves it, and the approval
    reads back Approved. An Account Manager holds content.view only, so creating an item is
    refused. The item is titled with the SIM marker, which is what reset matches to delete it.
    """
    out = {"module": "content", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    author = _persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
    approver = _persona_by_role(c, "Project Manager") or _persona_by_role(c, "Operations Manager")
    viewer = _persona_by_role(c, "Account Manager")
    if not author:
        out["skipped"].append("no content author persona in this company")
        return out
    _note_roles(c, out, [author, approver, owner] if approver else [author, owner])
    clients = _try(c, owner, "GET", "/api/crm/clients", out, label="content_clients")
    rows = (clients if isinstance(clients, list)
            else (clients or {}).get("clients") or (clients or {}).get("items") or [])
    client = next((r for r in rows if isinstance(r, dict) and r.get("id")), None)
    # content must belong to a project of a client: the create is refused without one
    projects = _try(c, author, "GET", "/api/projects", out, label="content_projects")
    prows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
    project = next((p for p in prows if isinstance(p, dict) and p.get("id")
                    and p.get("clientAccountId")), None)
    if not project:
        out["skipped"].append("no project with a client to hang content on; the create requires one")
        return out
    today = datetime.now(UTC).date()
    item = _try(c, author, "POST", "/api/content", out, write=True, label="content_create",
                payload={"title": f"{MARK}content-{random.randint(1000, 9999)}",
                         "description": f"{TAG} episode content item", "type": "Post",
                         "platform": "Instagram", "campaignId": None,
                         "clientId": project.get("clientAccountId"),
                         "dueDate": f"{today + timedelta(days=5)}T00:00:00Z",
                         "projectId": project.get("id")})
    iid = (item or {}).get("id") if isinstance(item, dict) else None
    if not iid:
        out["skipped"].append("the content item could not be created, so its review was not driven")
        return out
    # submitting for review is a publisher's key, not the author's: content.publish
    _try(c, author, "POST", f"/api/content/{iid}/submit-review", out, write=True, want=403,
         label="content_submit_review_refused",
         payload={"step": "InternalReview", "comment": f"{TAG} episode review request"},
         note="the submit-review route needs content.publish; an author with content.create only "
              "is refused")
    _try(c, owner, "POST", f"/api/content/{iid}/submit-review", out, write=True,
         want=(200, 204), label="content_submit_review",
         payload={"step": "InternalReview", "comment": f"{TAG} episode review request"})
    if approver:
        queue = _try(c, approver, "GET", "/api/content/approvals/queue", out,
                     label="content_approval_queue")
        qrows = (queue if isinstance(queue, list)
                 else (queue or {}).get("items") or (queue or {}).get("approvals") or [])
        mine = next((q for q in qrows if isinstance(q, dict)
                     and str(q.get("contentItemId")) == str(iid)), None)
        _check(c, out, approver, "the submitted item is in the approver's queue", True, bool(mine))
        if mine:
            decided = _try(c, approver, "POST",
                           f"/api/content/{iid}/approvals/{mine.get('id')}/decision", out,
                           write=True, want=(200, 204), label="content_approval_decision",
                           payload={"decision": "Approved", "comment": f"{TAG} approved"})
            after = _try(c, approver, "GET", "/api/content/approvals/all", out,
                         label="content_approvals_all")
            arows = (after if isinstance(after, list)
                     else (after or {}).get("items") or (after or {}).get("approvals") or [])
            decided_row = next((a for a in arows if isinstance(a, dict)
                                and str(a.get("id")) == str(mine.get("id"))), None)
            if decided_row:
                _check(c, out, approver, "the approval reads back Approved", "Approved",
                       decided_row.get("status"))
    else:
        out["skipped"].append("no approver persona to decide the review")
    if viewer:
        _try(c, viewer, "POST", "/api/content", out, write=True, want=403,
             label="content_create_refused",
             payload={"title": f"{MARK}not-allowed", "type": "Post", "platform": "Instagram"})
    out["notes"].append("the content.design.* actions live in the AI action layer, not this REST "
                        "surface; the AI episode drives that path, and this episode drives the "
                        "content item itself")
    return out


def episode_timetracking(c: "Company", run_start: str) -> dict:
    """TimeTracking: a logged entry, a timer, and who may approve either.

    A Designer holds timetracking.manage, so they log an entry, edit it, run the timer start to
    stop, and delete the entry again; a Project Manager holds only timetracking.view, so
    approving an entry is refused for them. Both the entry and the timer are closed by the
    episode, so nothing is left running.
    """
    out = {"module": "timetracking", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    doer = _persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
    viewer = _persona_by_role(c, "Project Manager")
    if not doer:
        out["skipped"].append("no team member with timetracking.manage in this company")
        return out
    _note_roles(c, out, [doer, owner] + ([viewer] if viewer else []))
    projects = _try(c, doer, "GET", "/api/projects", out, label="tt_projects")
    prows = (projects or {}).get("projects") or [] if isinstance(projects, dict) else []
    project = next((p for p in prows if isinstance(p, dict) and p.get("id")), None)
    today = datetime.now(UTC).date()
    if not project:
        # time must be logged against a project of a client, so without one the API refuses
        _try(c, doer, "POST", "/api/timetracking/entries", out, write=True, want=400,
             label="tt_entry_without_project_refused",
             payload={"entryDate": f"{today}T00:00:00Z", "hours": 2, "entryType": "Billable",
                      "description": f"{TAG} no project", "taskId": None, "projectId": None},
             note="a time entry needs a project of a client; with none the create is refused")
        _try(c, doer, "POST", "/api/timetracking/timer/start", out, write=True, want=400,
             label="tt_timer_without_project_refused",
             payload={"taskId": None, "projectId": None},
             note="the timer follows the same rule as an entry")
        out["skipped"].append("this company has no project, so the entry and timer lifecycle "
                              "could not be driven; the project rule was asserted instead")
        return out
    entry = _try(c, doer, "POST", "/api/timetracking/entries", out, write=True,
                 label="tt_entry_create",
                 payload={"entryDate": f"{today}T00:00:00Z", "hours": 2,
                          "entryType": "Billable", "description": f"{TAG} episode time entry",
                          "taskId": None, "projectId": project.get("id") if project else None})
    eid = (entry or {}).get("id") if isinstance(entry, dict) else None
    if eid:
        _try(c, doer, "PUT", f"/api/timetracking/entries/{eid}", out, write=True,
             want=(200, 204), label="tt_entry_update",
             payload={"id": eid, "entryDate": f"{today}T00:00:00Z", "hours": 3,
                      "entryType": "Billable", "description": f"{TAG} episode time entry, edited",
                      "taskId": None, "projectId": project.get("id") if project else None})
        listed = _try(c, doer, "GET", "/api/timetracking/entries", out, label="tt_entries")
        rows = listed if isinstance(listed, list) else (listed or {}).get("items") or []
        row = next((r for r in rows if isinstance(r, dict) and str(r.get("id")) == str(eid)), None)
        if row:
            _check(c, out, doer, "the edit is what the entry reports", 3.0,
                   float(row.get("hours") or 0))
        if viewer:
            _try(c, viewer, "POST", f"/api/timetracking/entries/{eid}/approve", out, write=True,
                 want=403, label="tt_approve_refused",
                 note="approving a time entry needs timetracking.manage; a Project Manager holds "
                      "only timetracking.view")
        _try(c, doer, "DELETE", f"/api/timetracking/entries/{eid}", out, write=True,
             want=(200, 204), label="tt_entry_delete")
        after = _try(c, doer, "GET", "/api/timetracking/entries", out, label="tt_entries_after")
        arows = after if isinstance(after, list) else (after or {}).get("items") or []
        _check(c, out, doer, "the deleted entry is gone", True,
               not any(isinstance(r, dict) and str(r.get("id")) == str(eid) for r in arows))
    else:
        out["skipped"].append("the time entry could not be created, so its lifecycle was not driven")
    timer = _try(c, doer, "POST", "/api/timetracking/timer/start", out, write=True,
                 label="tt_timer_start",
                 payload={"taskId": None, "projectId": project.get("id") if project else None})
    tid = (timer or {}).get("id") if isinstance(timer, dict) else None
    if tid:
        _try(c, doer, "GET", "/api/timetracking/timer/active", out, label="tt_timer_active")
        _try(c, doer, "POST", "/api/timetracking/timer/stop", out, write=True,
             want=(200, 201, 204), label="tt_timer_stop", payload={"timerId": tid},
             note="the episode stops the timer it started, so nothing is left running")
    else:
        out["skipped"].append("the timer did not start, so stopping it was not driven")
    out["notes"].append("the entry is deleted by the episode and the timer is stopped by it")
    return out


def episode_tenant(c: "Company", run_start: str) -> dict:
    """Tenant: the agency's own access controls, and who may read them.

    The Owner sets a visibility rule for one role, sees it on the list, and removes it again;
    they invite a team member and then delete the invitation. A Designer is refused the access
    audit, which is an owner-level read. Everything the episode creates is deleted by it.
    """
    out = {"module": "tenant", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    outsider = _persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
    _note_roles(c, out, [owner, outsider] if outsider else [owner])
    base = f"/api/tenant/agencies/{c.agency}"
    for label, path in (("tenant_access_dashboard", f"{base}/access-dashboard"),
                        ("tenant_access_audit", f"{base}/access-audit"),
                        ("tenant_security_settings", f"{base}/security-settings")):
        _try(c, owner, "GET", path, out, label=label)
    roles = _try(c, owner, "GET", f"{base}/roles", out, label="tenant_roles")
    rrows = (roles if isinstance(roles, list)
             else (roles or {}).get("roles") or (roles or {}).get("items") or [])
    role = next((r for r in rrows if isinstance(r, dict) and r.get("id")
                 and str(r.get("name") or "").lower() not in ("owner",)), None)
    if role:
        # one rule per role: anything already there for this role is removed first
        pre = _try(c, owner, "GET", f"{base}/visibility-rules", out, label="tenant_rules_before")
        prows0 = (pre if isinstance(pre, list)
                  else (pre or {}).get("rules") or (pre or {}).get("items") or [])
        stale = next((r for r in prows0 if isinstance(r, dict)
                      and str(r.get("roleId")) == str(role.get("id"))), None)
        if stale:
            _try(c, owner, "DELETE", f"{base}/visibility-rules/{stale.get('id')}", out, write=True,
                 want=(200, 204), label="tenant_visibility_rule_cleanup",
                 note="a rule left by an earlier run for this role is removed before the create")
        _try(c, owner, "POST", f"{base}/visibility-rules", out, write=True,
             want=(200, 204), label="tenant_visibility_rule_create",
             payload={"roleId": role.get("id"), "level": "AgencyWide",
                      "entityTypeRestriction": None})
        listed = _try(c, owner, "GET", f"{base}/visibility-rules", out,
                      label="tenant_visibility_rules")
        lrows = (listed if isinstance(listed, list)
                 else (listed or {}).get("rules") or (listed or {}).get("items") or [])
        mine = next((r for r in lrows if isinstance(r, dict)
                     and str(r.get("roleId")) == str(role.get("id"))), None)
        _check(c, out, owner, "the visibility rule is on the agency's list", True, bool(mine))
        if mine:
            _check(c, out, owner, "the rule is stored at the level it was set to", "AgencyWide",
                   mine.get("level"))
            _try(c, owner, "POST", f"{base}/visibility-rules", out, write=True, want=409,
                 label="tenant_visibility_rule_duplicate_refused",
                 payload={"roleId": role.get("id"), "level": "OwnData",
                          "entityTypeRestriction": None},
                 note="a role holds one visibility rule; the second create is refused and the "
                      "existing one is updated instead")
            updated = _try(c, owner, "PUT", f"{base}/visibility-rules/{mine.get('id')}", out,
                           write=True, want=(200, 204), label="tenant_visibility_rule_update",
                           payload={"level": "DepartmentData", "entityTypeRestriction": None})
            after = _try(c, owner, "GET", f"{base}/visibility-rules", out,
                         label="tenant_visibility_rules_after_update")
            arows = (after if isinstance(after, list)
                     else (after or {}).get("rules") or (after or {}).get("items") or [])
            arow = next((r for r in arows if isinstance(r, dict)
                         and str(r.get("id")) == str(mine.get("id"))), None)
            if arow:
                _check(c, out, owner, "the update is what the rule reports", "DepartmentData",
                       arow.get("level"))
            _try(c, owner, "DELETE", f"{base}/visibility-rules/{mine.get('id')}", out, write=True,
                 want=(200, 204), label="tenant_visibility_rule_delete")
            gone = _try(c, owner, "GET", f"{base}/visibility-rules", out,
                        label="tenant_visibility_rules_after")
            grows = (gone if isinstance(gone, list)
                     else (gone or {}).get("rules") or (gone or {}).get("items") or [])
            _check(c, out, owner, "the deleted rule is off the list", True,
                   not any(isinstance(r, dict) and str(r.get("id")) == str(mine.get("id"))
                           for r in grows))
    else:
        out["skipped"].append("no non-owner role to hang a visibility rule on")
    inv = _try(c, owner, "POST", f"{base}/invitations/team-member", out, write=True,
               want=(200, 201), label="tenant_invite_member",
               payload={"email": f"{MARK.lower()}invite-{random.randint(1000, 9999)}@example.invalid",
                        "role": None, "workspaceId": None,
                        "roleId": role.get("id") if role else None})
    iid = ((inv or {}).get("invitationId") or (inv or {}).get("id")) if isinstance(inv, dict) else None
    if iid:
        pend = _try(c, owner, "GET", f"{base}/invitations", out, label="tenant_invitations")
        prows = (pend if isinstance(pend, list)
                 else (pend or {}).get("items") or (pend or {}).get("invitations") or [])
        _check(c, out, owner, "the invitation is on the pending list", True,
               any(isinstance(r, dict) and str(r.get("id")) == str(iid) for r in prows))
        _try(c, owner, "DELETE", f"{base}/invitations/{iid}", out, write=True,
             want=(200, 204), label="tenant_invitation_delete")
    else:
        out["skipped"].append("the invitation was not created, so it was not listed or deleted")
    if outsider:
        _try(c, outsider, "GET", f"{base}/access-audit", out, want=403,
             label="tenant_access_audit_refused",
             note="the access audit is an owner-level read, not a member one")
    # cross-tenant isolation as a real assertion: another agency's owner must not read this
    # agency's clients, and the refusal has to say why. A tenantless signup token cannot prove
    # this - it is refused for having no tenant at all - so the probe borrows a real second
    # tenant from the same run.
    others = [x for x in RUN_COMPANIES if x is not c]
    if not others:
        out["skipped"].append("this run drives one agency, so there is no second tenant to "
                              "probe cross-tenant isolation with")
    for other in others:
        other_owner = other.personas[0]["email"]
        try:
            tok = c.api.login(other_owner, other.password)
            if not other.agency:
                # the other company may not have been connected yet in this run order
                other.agency = c.api.agency_of(tok)
        except SimError as e:
            out["skipped"].append(f"{other.name}'s owner could not sign in for the cross-tenant "
                                  f"probe: {str(e)[:120]}")
            continue
        if not other.agency or other.agency == c.agency:
            out["skipped"].append(f"{other.name} reports no separate agency, so there is no "
                                  f"second tenant to probe against")
            continue
        got, err, code = 0, "", ""
        try:
            c.api.request("GET", "/api/crm/clients", token=tok, agency=c.agency,
                          label="tenant_cross_tenant_clients", company=c.name,
                          actor=other_owner, role=other.role_of(other_owner),
                          obj=f"{other.name}'s owner asks for {c.name}'s clients")
            got = 200
        except SimError as e:
            got, err = _status_of(e), str(e)[:200]
            m = re.search(r"-> \d{3} (\S+)", str(e))
            code = m.group(1) if m else ""
        out["expectations"].append({
            "endpoint": f"GET /api/crm/clients as {other.name}'s owner with X-Agency-Id of {c.name}",
            "want": 403, "got": got, "verdict": "ok" if got == 403 else "MISMATCH",
            "role": other.role_of(other_owner) or "",
            "note": "" if got == 403 else (err or f"the call answered {got}")})
        _check(c, out, other_owner,
               f"{other.name}'s owner is refused {c.name}'s clients with WORKSPACE_ACCESS_REQUIRED",
               "WORKSPACE_ACCESS_REQUIRED", code,
               note=f"the call answered {got} {code}".strip())
    out["notes"].append("the visibility rule and the invitation are both removed by the episode")
    return out


def episode_identity(c: "Company", run_start: str) -> dict:
    """Identity: the caller's own account surface, and the line around it.

    A team member reads their own context, profile, sessions and security events, and changes
    their own profile setting and puts it back. Suspending an account is a platform action, so
    it is refused for an agency Owner too. Nothing here touches a password or a session.
    """
    out = {"module": "identity", "company": c.name, "expectations": [], "skipped": [],
           "roles": [], "notes": []}
    owner = c.personas[0]["email"]
    member = (_persona_by_role(c, "Designer") or _persona_by_role(c, "Copywriter")
              or _persona_by_role(c, "Project Manager"))
    if not member:
        out["skipped"].append("no non-owner member to read the account surface as")
        return out
    _note_roles(c, out, [member, owner])
    ctx = _try(c, member, "GET", "/api/identity/context", out, label="identity_context")
    if isinstance(ctx, dict):
        _check(c, out, member, "the context describes the caller, not someone else", member,
               str((ctx.get("user") or {}).get("email")))
    _try(c, member, "GET", "/api/identity/profile", out, label="identity_profile")
    sessions = _try(c, member, "GET", "/api/identity/sessions", out, label="identity_sessions")
    if sessions is not None:
        _check(c, out, member, "the session list is a list of the caller's sessions", True,
               isinstance(sessions, list) or isinstance(sessions, dict))
    _try(c, member, "GET", "/api/identity/security-events", out, label="identity_security_events")
    st = _try(c, member, "GET", "/api/identity/profile/settings", out, label="identity_settings")
    if isinstance(st, dict) and st.get("density"):
        before = str(st["density"])
        flip = "Compact" if before != "Compact" else "Comfortable"
        _try(c, member, "PUT", "/api/identity/profile/settings", out, write=True,
             want=(200, 204), label="identity_settings_update", payload={"density": flip})
        _try(c, member, "PUT", "/api/identity/profile/settings", out, write=True,
             want=(200, 204), label="identity_settings_restore", payload={"density": before})
        after = _try(c, member, "GET", "/api/identity/profile/settings", out,
                     label="identity_settings_verify")
        if isinstance(after, dict):
            _check(c, out, member, "the member's own setting is back where it was", before,
                   str(after.get("density")))
    else:
        out["skipped"].append("the settings read returned no density, so the update was not driven")
    uid = c.user_id(owner)
    if uid:
        _try(c, owner, "POST", f"/api/identity/accounts/{uid}/suspend", out, write=True,
             want=400, label="identity_self_suspend_refused", payload=f"{TAG} not allowed",
             note="the account lifecycle route refuses SELF_ACTION: no one suspends their own "
                  "account, whatever their role")
    out["notes"].append("no password change and no session revocation: both would break the "
                        "shared SIM login the rest of the harness uses")
    return out


MODULE_EPISODES = {"portal": episode_portal, "billing": episode_billing,
                   "notifications": episode_notifications, "hr": episode_hr,
                   "contracts": episode_contracts,
                   "ai": episode_ai,
                   "admin": episode_admin, "platformsecurity": episode_platformsecurity,
                   "campaign": episode_campaign, "hrself": episode_hrself,
                   "collaboration": episode_collaboration, "operations": episode_operations,
                   "resource": episode_resource, "finance": episode_finance,
                   "crm": episode_crm, "projects": episode_projects,
                   "taskmanagement": episode_taskmanagement,
                   "content": episode_content, "timetracking": episode_timetracking,
                   "tenant": episode_tenant, "identity": episode_identity}


# ---------------------------------------------------------------------------
# permission matrix: 12 roles x 30 endpoints, one line per pair, twice a day
# ---------------------------------------------------------------------------
# The expected answer comes from the app's own permission set for that user
# (/api/identity/context), so the oracle is the product's data: a role that holds
# the endpoint's permission must get 200, a role that does not must get 403.
# "any" = any signed-in user; "client" = a Client-role user only.
MATRIX_ENDPOINTS = (
    ("GET", "/api/projects", "projects.view"),
    ("GET", "/api/tasks", "tasks.view"),
    ("GET", "/api/content/kanban", "content.view"),
    ("GET", "/api/content/approvals/queue", "content.view"),
    ("GET", "/api/finance/invoices", "finance.view"),
    ("GET", "/api/finance/expenses", "finance.view"),
    ("GET", "/api/crm/clients", "clients.view"),
    ("GET", "/api/crm/leads", "leads.view"),
    ("GET", "/api/timetracking/entries", "timetracking.view"),
    ("GET", "/api/mentions/members", "staff"),
    ("GET", "/api/tenant/agencies/{agency}/team-members", "members.view"),
    ("GET", "/api/hr/employees", "hr.view"),
    ("GET", "/api/hr/settings", "hr.manage"),
    ("GET", "/api/hr/leaves", "hr.view"),
    ("GET", "/api/hr/attendance", "hr.view"),
    ("GET", "/api/notifications", "any"),
    ("GET", "/api/notifications/unread-count", "any"),
    ("GET", "/api/subscriptions/me", "any"),
    ("GET", "/api/subscriptions/my-overview", "billing.view"),
    ("GET", "/api/subscriptions/my-usage", "billing.view"),
    ("GET", "/api/subscriptions/my-seats", "billing.view"),
    ("GET", "/api/subscriptions/plans", "any"),
    ("GET", "/api/subscriptions/my-modules", "any"),
    ("GET", "/api/identity/profile", "any"),
    ("GET", "/api/identity/profile/settings", "any"),
    ("GET", "/api/identity/context", "any"),
    ("GET", "/api/crm/client-portal/me", "client"),
    ("GET", "/api/crm/client-portal/requests", "any"),
    ("GET", "/api/crm/client-portal/approvals", "any"),
    ("GET", "/api/finance/portal/invoices", "client:canViewInvoices"),
)

# mismatches we already know about, so the detector does not cry wolf every run.
# "*" matches the endpoint for any role; a pair matches only that role.
KNOWN_MATRIX = {("*", "GET /api/hr/employees"),          # hr.view granted, still 403
                ("Finance Manager", "GET /api/tasks"),
                ("Finance Manager", "GET /api/content/kanban"),
                ("Finance Manager", "GET /api/content/approvals/queue")}


def _matrix_known(row: dict) -> bool:
    return ((row["role"], row["endpoint"]) in KNOWN_MATRIX
            or ("*", row["endpoint"]) in KNOWN_MATRIX)


def mode_matrix(api: Api, companies: list[Company], args) -> dict:
    """One agency per run (rotating), every role in it, every endpoint, one line each."""
    if not companies:
        return {"matrix": {"company": "", "rows": [], "mismatches": [],
                           "new_mismatches": [], "skipped": "no scenarios"}}
    idx = len(read_history(Path(args.state_dir))) % len(companies)
    c = companies[idx]
    if not c.ready:
        c.connect()
    rows: list[dict] = []
    flags: dict = {}
    for p in c.personas[:12]:
        email = p["email"]
        role = c.role_of(email)
        if role == "Client" and email not in flags:
            # what this client is allowed to see is a flag on their own portal
            # profile, not a role permission, so ask the app for it
            try:
                me = c.call(email, "GET", "/api/crm/client-portal/me", label="matrix")
                flags[email] = me if isinstance(me, dict) else {}
            except SimError:
                flags[email] = {}
        try:
            perms = c.perms_of(email)
        except SimError as e:
            rows.append({"role": role, "endpoint": "-", "want": "-", "got": _status_of(e),
                         "verdict": "MISMATCH", "note": "identity context failed"})
            continue
        for method, path, need in MATRIX_ENDPOINTS:
            real = path.replace("{agency}", c.agency or "")
            if "{" in real:
                continue
            if need == "any":
                want = 200
            elif need == "staff":
                want = 403 if role == "Client" else 200
            elif need.startswith("client:"):
                flag = need.split(":", 1)[1]
                if role != "Client":
                    want = 403
                else:
                    want = 200 if flags.get(email, {}).get(flag) else 403
            elif need == "client":
                want = 200 if role == "Client" else 403
            else:
                want = 200 if need in perms else 403
            try:
                c.call(email, method, real, label="matrix")
                got = 200
            except SimError as e:
                got = _status_of(e)
            rows.append({"role": role, "endpoint": f"{method} {template_path(path)}",
                         "want": want, "got": got,
                         "verdict": "ok" if got == want else "MISMATCH", "note": ""})
    mism = [r for r in rows if r["verdict"] != "ok"]
    return {"matrix": {"company": c.name, "agency": c.agency, "rows": rows,
                       "roles": len({r["role"] for r in rows}),
                       "endpoints": len({r["endpoint"] for r in rows}),
                       "mismatches": mism,
                       "new_mismatches": [r for r in mism if not _matrix_known(r)]}}


def matrix_report_markdown(info: dict) -> str:
    m = info.get("matrix") or {}
    rows = m.get("rows") or []
    mism = m.get("mismatches") or []
    started = (info.get("started_at") or "")[:19].replace("T", " ")
    lines = [f"# Permission matrix {run_id_of(info)}", "",
             f"- started: {started}Z",
             f"- agency: {m.get('company', '-')} ({m.get('agency') or 'no agency id'})",
             f"- roles: {m.get('roles', 0)}, endpoints: {m.get('endpoints', 0)}, "
             f"pairs: {len(rows)}",
             f"- expected answers: {len(rows) - len(mism)} correct, {len(mism)} wrong",
             f"- oracle: the permissions the app reports for each user "
             f"(/api/identity/context)"]
    if info.get("fatal"):
        lines.append(f"- **run failed**: {info['fatal']}")
    lines.append("")
    if mism:
        lines.append("## Mismatches")
        lines.append("")
        lines.append("| role | endpoint | expected | actual | note |")
        lines.append("|---|---|---|---|---|")
        for r in mism:
            known = "known defect" if _matrix_known(r) else "new"
            lines.append(f"| {r['role']} | {r['endpoint']} | {r['want']} | {r['got']} | {known} |")
        lines.append("")
    lines.append("## Every role-endpoint pair")
    lines.append("")
    lines.append("```")
    for r in rows:
        lines.append(f"{r['role']:<18} | {r['endpoint']:<44} | expected {str(r['want']):<4} "
                     f"| got {str(r['got']):<4} | {'ok' if r['verdict'] == 'ok' else 'MISMATCH'}")
    lines.append("```")
    lines.append("")
    return "\n".join(lines)

# ---------------------------------------------------------------------------
# modes
# ---------------------------------------------------------------------------
def load_scenarios(paths: list[str]) -> list[dict]:
    out = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            out.append(json.load(f))
    return out


def warmup(api: Api) -> dict:
    """One cheap request before measuring: detects the sleeping free-tier site."""
    t0 = time.perf_counter()
    status = 0
    try:
        with urllib.request.urlopen(api.base + "/api/public/approvals/ping", timeout=api.timeout) as r:
            status = r.status
    except urllib.error.HTTPError as e:
        status = e.code
    except Exception:  # noqa: BLE001
        status = 0
    ms = int((time.perf_counter() - t0) * 1000)
    return {"status": status, "ms": ms, "cold": ms >= COLD_MS}


STORY_ROTATION = ("permission", "hr", "client", "signup")


def run_story_set(api: Api, companies: list[Company], slot: int, args) -> list:
    """One story per live run, rotated by the hour, so a widened harness stays
    inside the request cap instead of slowing the soak into uselessness."""
    name = STORY_ROTATION[slot % len(STORY_ROTATION)]
    out = []
    for c in companies:
        if not REC.budget_left():
            out.append({"against": c.name, "story": name, "skipped": "request cap reached"})
            continue
        if not c.ready:
            # A story acts as this company's own people, so it needs the agency id
            # that connect() resolves. Run unconnected, every call went out without
            # X-Agency-Id and the app answered 400 MISSING_AGENCY_CONTEXT, which read
            # like a product failure when it was the harness. Only companies this
            # run drove are connected.
            out.append({"against": c.name, "story": name,
                        "skipped": "company not driven by this run, so it has no agency context"})
            continue
        try:
            if name == "permission":
                out.append(story_permission_revocation(c, random.Random(random.random())))
            elif name == "hr":
                out.append(story_hr_window(c, random.Random(random.random())))
            elif name == "client":
                out.append(story_client_thread(c, random.Random(random.random())))
            else:
                out.append(story_signup(api, c, random.Random(random.random())))
        except Exception as e:  # noqa: BLE001
            out.append({"against": c.name, "story": name,
                        "blocked": [f"harness error: {type(e).__name__}: {e}"], "steps": []})
    return out


def mode_live(api: Api, companies: list[Company], args) -> dict:
    moment = now_cairo()
    run_start = datetime.now(UTC).isoformat()   # module episodes assert against it
    weight = weight_for(moment)
    w = warmup(api)
    info = {"mode": "live", "cairo_time": moment.isoformat(), "weight": round(weight, 3),
            "warmup_ms": w["ms"], "cold_start": w["cold"]}
    # --only-modules: these episodes against the companies given, with no mix and no
    # stories. It exists so one episode can be proven on its own before it joins the
    # hourly rotation; the hourly run never sets it.
    only = [s.strip() for s in (getattr(args, "only_modules", "") or "").split(",") if s.strip()]
    if only:
        info["module_mode"] = "only"
        info["only_modules"] = only
        REC.max_requests = 10 ** 6
        module_out = []
        for c in companies:
            if not c.ready:
                c.connect()
            for name in only:
                if name not in MODULE_EPISODES:
                    module_out.append({"module": name, "company": c.name, "expectations": [],
                                       "roles": [], "skipped": [f"unknown module {name!r}"]})
                    continue
                try:
                    module_out.append(MODULE_EPISODES[name](c, run_start))
                except Exception as e:  # noqa: BLE001
                    module_out.append({"module": name, "company": c.name, "expectations": [],
                                       "roles": [], "skipped": [
                                           f"harness error: {type(e).__name__}: {e}"]})
        info["modules"] = module_out
        info["findings"] = list(FINDINGS)
        return info
    # the burst never idles: the floor below keeps the quiet hours cheap while
    # the curve still lifts the busy ones
    n_before = len(REC.events)
    # row counts: the database when it is reachable, otherwise the list endpoints
    # for a fixed pair of agencies (a stable sample keeps the run-over-run trend
    # honest without spending 70 requests on bookkeeping every hour)
    # the row-count sample follows the two profiles that write the most rows
    # (mixed volume and finance), so invoices and expenses are visible in it
    sample = sorted(companies, key=lambda c: (c.sc.get("profile") or "") not in
                    ("mixed_volume", "finance_heavy"))[:2]
    for c in sample:
        if not c.ready:
            c.connect()              # agency id is only known after connecting
    db_counts = db_row_counts([c.agency for c in sample if c.agency])
    if db_counts:
        counts_now, count_source, partial = db_counts, "database", []
    else:
        counts_now, partial = api_row_counts(sample)
        count_source = "list endpoints"
    info_counts_note = "sample: " + ", ".join(c.name for c in sample)
    with REC.lock:
        del REC.events[n_before:]          # bookkeeping reads are not load
    rows_now = (sum(v for k, v in counts_now.items() if k not in partial)
                if counts_now else None)
    plan = ramp_plan(Path(args.state_dir), rows_now)
    ceiling = min(plan["requests"], max(20, args.max_requests))
    from_curve = int(ceiling * weight)
    cover_all = getattr(args, "cover", "rotate") == "all"
    module_mode = getattr(args, "modules", "rotate")
    per_company_modules = (sum(MODULE_COST.values()) if module_mode == "all"
                           else (max(MODULE_COST.values()) if module_mode == "rotate" else 0))
    module_budget = per_company_modules * (len(companies) if cover_all else 3)
    budget_floor = (max(LIVE_BUDGET_FLOOR, PER_COMPANY_REQUESTS * len(companies))
                    if cover_all else LIVE_BUDGET_FLOOR) + module_budget
    REC.max_requests = max(budget_floor, from_curve)
    info.update({"row_counts": counts_now, "ramp": plan, "ramp_ceiling": ceiling,
                 "row_counts_note": info_counts_note, "row_counts_source": count_source,
                 "row_counts_partial": partial, "budget_floor": budget_floor,
                 "budget_from_curve": from_curve, "cover": "all" if cover_all else "rotate",
                 "module_mode": module_mode, "module_budget": module_budget})
    workers = max(LIVE_WORKER_FLOOR_ALL if cover_all else LIVE_WORKER_FLOOR,
                  min(args.workers, int(round(args.workers * max(weight, 0.2)))))
    info["workers"] = workers
    info["budget"] = REC.max_requests
    deadline = time.time() + args.duration
    seeds = [(c, random.Random(random.random())) for c in companies]
    info["profiles"] = {c.name: (c.sc.get("profile") or "mixed_volume") for c in companies}
    n = len(seeds)
    start = len(read_history(Path(args.state_dir))) % n if n else 0
    order = [seeds[(start + i) % n] for i in range(n)]
    allow = n if cover_all else max(2, min(n, REC.max_requests // 8))
    # module coverage runs before the profile episodes: it is the deterministic
    # part of the run, and a long profile episode must never starve it
    module_out: list = []
    late_modules: list = []
    if module_mode != "off":
        targets = [c for c, _ in order[:min(allow, 3)]]
        slot = start % len(MODULE_NAMES)
        for i, c in enumerate(targets):
            if not REC.budget_left():
                break
            if not c.ready:
                c.connect()      # agency id and member ids, or every call is 400
            names = (MODULE_NAMES if module_mode == "all"
                     else (MODULE_NAMES[(slot + i) % len(MODULE_NAMES)],))
            for name in names:
                if name == "notifications":
                    continue          # it asserts on the mix's writes, so it runs last
                if not REC.budget_left():
                    break
                try:
                    module_out.append(MODULE_EPISODES[name](c, run_start))
                except Exception as e:  # noqa: BLE001
                    module_out.append({"module": name, "company": c.name, "expectations": [],
                                       "skipped": [f"harness error: {type(e).__name__}: {e}"]})
            if "notifications" in names:
                late_modules.append(c)
    info["modules"] = module_out
    # hold back the budget the late module episodes need: the burst would
    # otherwise spend every last request before they run
    # a profile episode can overshoot the cap by a whole episode's worth of
    # calls, so reserve the notification episodes plus that headroom
    reserve = (MODULE_COST["notifications"] + 8) * len(late_modules)
    saved_max = REC.max_requests
    if reserve:
        REC.max_requests = max(0, saved_max - reserve)
    if MIX_MODE:
        # a profile episode per company, as many as the budget allows, rotating the
        # start each run so all ten agencies are covered over the day
        ran = 0
        for c, rng in order[:allow]:
            if not REC.budget_left():
                break
            run_episode(c, rng, (args.min_interval, args.min_interval * 2))
            ran += 1
        info["mix_episodes"] = ran
        info["agencies_touched"] = [c.name for c, _ in order[:ran]]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = []
        i = 0
        while time.time() < deadline and REC.budget_left():
            c, rng = seeds[i % len(seeds)]
            futures.append(pool.submit(run_episode, c, rng, (args.min_interval, args.min_interval * 2)))
            i += 1
            time.sleep(max(0.05, args.min_interval / max(1, workers / 2)))
        for f in futures:
            try:
                f.result()
            except Exception:  # noqa: BLE001
                pass
    REC.max_requests = saved_max
    for c in late_modules:
        if not REC.budget_left():
            break
        try:
            module_out.append(MODULE_EPISODES["notifications"](c, run_start))
        except Exception as e:  # noqa: BLE001
            module_out.append({"module": "notifications", "company": c.name,
                               "expectations": [], "skipped": [
                                   f"harness error: {type(e).__name__}: {e}"]})
    info["modules"] = module_out
    info["episodes"] = i
    if not getattr(args, "no_stories", False):
        info["story"] = run_story_set(api, companies, moment.hour, args)
    info["findings"] = list(FINDINGS)
    return info


# ---------------------------------------------------------------------------
# seed: make every screen a story touches show real data
# ---------------------------------------------------------------------------
SEED_TASK_STATES = ["ToDo", "InProgress", "Review", "Done"]
_SEED_DIAG: list[dict] = []
SEED_CONTENT_STATES = ["Idea", "Writing", "Review", "ClientApproval", "Published"]
SEED_LEAD_STATES = ["New", "Contacted", "Qualified", "ProposalSent", "Negotiation"]


def _rows(out, *keys):
    """Pull a list out of whatever shape a list endpoint answers with."""
    if isinstance(out, list):
        return out
    if isinstance(out, dict):
        for k in keys:
            v = out.get(k)
            if isinstance(v, list):
                return v
    return []


def _persona(c: Company, key: str) -> str:
    for p in c.personas:
        if p.get("key") == key:
            return p["email"]
    return c.personas[0]["email"]


def _actor_for(c: Company, need: tuple[str, ...], prefer: tuple[str, ...] = ()) -> str | None:
    """The first persona that actually holds the permission the API checks."""
    order = list(prefer) + [k for k in PERSONA_ORDER if k not in prefer]
    for key in order:
        email = _persona(c, key)
        if email and c.can(email, need):
            return email
    for persona in c.personas:
        email = persona.get("email")
        if email and c.can(email, need):
            return email
    return None


def _reviewer_email(c: Company, actor: str) -> str | None:
    for persona in c.personas:
        email = persona.get("email")
        if email and email != actor and c.can(email, ("tasks.review", "tasks.approve")):
            return email
    first = c.personas[0].get("email")
    return first if first and first != actor else None


def _seed_project(c: Company, rng: random.Random, viewer: str) -> tuple[str | None, str | None]:
    """Pick a project the working persona can actually reach.

    Projects are workspace-scoped: a project the owner sees is not necessarily in
    the PM's data scope, and a task created there is refused with
    "This project is outside your data scope". So list as the persona who will
    work in the project, not as the owner.
    """
    rows = _rows(c.call(viewer, "GET", "/api/projects", label="seed_projects"), "projects", "items")
    plain = [p for p in rows if MARK not in (p.get("name") or "") and not p.get("isArchived")]
    pool = plain or rows
    if pool:
        proj = rng.choice(pool)
        return proj.get("id"), proj.get("clientAccountId") or proj.get("clientId")
    # nothing visible: create one as this persona, else as the owner and hand it over
    if not c.clients:
        c.refresh_clients()
    client = rng.choice(c.clients)["id"]
    body = {"name": f"{MARK}{c.name.split()[0]}-seed retainer", "clientAccountId": client,
            "type": "Retainer", "priority": "Medium", "budget": 25000, "currency": c.currency,
            "startDate": datetime.now(UTC).isoformat(),
            "endDate": (datetime.now(UTC) + timedelta(days=45)).isoformat(),
            "description": f"{TAG} simulated engagement", "tags": TAG}
    creator = viewer if c.can(viewer, ("projects.create",)) else _persona(c, "owner")
    out = c.call(creator, "POST", "/api/projects", body, write=True, label="seed_project")
    pid = out.get("id")
    if pid:
        _ensure_members(c, pid, [viewer, _persona(c, "designer"), _persona(c, "copy"), _persona(c, "am")])
    return pid, client


def _ensure_members(c: Company, project_id: str, emails: list[str]) -> None:
    owner = _persona(c, "owner")
    for email in dict.fromkeys(emails):
        uid = c.user_id(email)
        if not uid:
            continue
        c.call(owner, "POST", f"/api/projects/{project_id}/members",
               {"userId": uid, "role": "Contributor"}, write=True, label="seed_member", soft=True)


def _seed_task(c: Company, rng: random.Random, project_id: str, state: str,
               assignee: str, creator: str, reviewer: str | None) -> str | None:
    uid = c.user_id(assignee)
    body = {"title": f"{MARK}seed {state.lower()} task {rng.randint(100, 999)}",
            "projectId": project_id, "assigneeUserId": uid or None,
            "priority": rng.choice(["Low", "Medium", "High"]),
            "dueDate": (datetime.now(UTC) + timedelta(days=rng.randint(1, 10))).isoformat(),
            "estimatedHours": rng.choice([2, 3, 5]), "description": f"{TAG} simulated task", "tags": TAG}
    out = c.call(creator, "POST", "/api/tasks", body, write=True, label="seed_task")
    tid = out.get("id")
    _SEED_DIAG.append({"state": state, "uid": bool(uid), "assignee": out.get("assigneeUserId"),
                       "projectId": project_id, "id": tid})
    if not tid:
        return None
    if state != "ToDo":
        c.call(assignee, "POST", f"/api/tasks/{tid}/status", {"status": "InProgress"},
               write=True, label="seed_task_move", soft=True)
    if state in ("Review", "Done"):
        c.call(assignee, "POST", f"/api/tasks/{tid}/submit-review", {},
               write=True, label="seed_task_submit", soft=True)
    if state == "Done" and reviewer:
        c.call(reviewer, "POST", f"/api/tasks/{tid}/review/decision",
               {"decision": "Approved", "comment": f"{TAG} ok"},
               write=True, label="seed_task_decision", soft=True)
        c.call(assignee, "POST", f"/api/tasks/{tid}/complete", {},
               write=True, label="seed_task_complete", soft=True)
    return tid


def _seed_content(c: Company, rng: random.Random, project_id: str, client_id: str,
                  state: str, creator: str) -> str | None:
    body = {"title": f"{MARK}seed {state.lower()} piece {rng.randint(100, 999)}",
            "description": f"{TAG} simulated content",
            "type": rng.choice(["Post", "Carousel", "Story", "Reel"]),
            "platform": rng.choice(["Facebook", "Instagram", "LinkedIn"]),
            "clientId": client_id, "projectId": project_id,
            "dueDate": (datetime.now(UTC) + timedelta(days=rng.randint(1, 7))).isoformat()}
    body["clientId"] = c.client_of_project(project_id) or body.get("clientId")
    try:
        out = c.call(creator, "POST", "/api/content", body, write=True, label="seed_content",
                     detail=json.dumps(body)[:300])
    except SimError as e:
        raise SimError(f"{e} | sent {json.dumps(body)[:300]}")
    cid = out.get("id")
    if not cid:
        return None
    if state != "Idea":
        c.call(creator, "POST", f"/api/content/{cid}/stage", {"newStatus": state},
               write=True, label="seed_content_stage", soft=True)
    return cid


def _seed_lead(c: Company, rng: random.Random, state: str, creator: str) -> str | None:
    body = {"companyName": f"{MARK}seed lead {rng.randint(1000, 9999)}",
            "contactName": "SIM Contact", "contactEmail": f"sim{rng.randint(1000, 9999)}@example.test",
            "industry": "Retail", "country": "EG", "city": "Cairo", "source": "Referral",
            "priority": "Medium", "estimatedValue": rng.choice([10000, 25000]),
            "notes": f"{TAG} simulated lead"}
    out = c.call(creator, "POST", "/api/crm/leads", body, write=True, label="seed_lead")
    lid = out.get("id")
    if not lid:
        return None
    if state != "New":
        c.call(creator, "POST", f"/api/crm/leads/{lid}/stage", {"stage": state},
               write=True, label="seed_lead_stage", soft=True)
    return lid


def seed_company(c: Company, rng: random.Random) -> dict:
    """Populate every module a story touches, then report what each screen shows."""
    out = {"company": c.name, "blocked": [], "created": {}, "screens": {}}
    pm, designer = _persona(c, "pm"), _persona(c, "designer")
    am, owner = _persona(c, "am"), _persona(c, "owner")
    finance, sales, copy = _persona(c, "finance"), _persona(c, "sales"), _persona(c, "copy")
    project_id, client_id = _seed_project(c, rng, pm)
    out["project"] = project_id
    if not project_id:
        out["blocked"].append("projects: could not create or find a project")
        return out
    if not client_id:
        c.refresh_clients()
        client_id = c.clients[0]["id"] if c.clients else None
    _ensure_members(c, project_id, [designer, copy, am, pm])

    # Roles differ per agency: resolve every actor from the permissions the app
    # actually grants, never from an assumed role name.
    content_by = _actor_for(c, ("content.create",), ("am", "designer", "copy", "pm"))
    lead_by = _actor_for(c, ("clients.create",), ("sales", "am", "owner"))
    lead_view = _actor_for(c, ("clients.view",), ("sales", "am", "owner"))
    inv_by = _actor_for(c, ("finance.create",), ("finance", "am", "owner"))
    inv_view = _actor_for(c, ("finance.view",), ("finance", "am", "owner"))
    out["actors"] = {"content": content_by, "lead": lead_by, "invoice": inv_by}
    for label, who in (("content.create", content_by), ("clients.create", lead_by),
                       ("finance.create", inv_by), ("finance.view", inv_view)):
        if not who:
            out["blocked"].append(f"{label}: no persona in this scenario holds it")

    reviewer = _reviewer_email(c, designer)
    task_ids = []
    for state in SEED_TASK_STATES:
        try:
            tid = _seed_task(c, rng, project_id, state, designer, pm, reviewer)
        except SimError as e:
            out["blocked"].append(f"task {state}: {e}")
            break
        if tid:
            task_ids.append((state, tid))
    out["created"]["tasks"] = len(task_ids)
    out["task_diag"] = _SEED_DIAG[-4:]

    for state in SEED_CONTENT_STATES:
        if not content_by:
            break
        try:
            _seed_content(c, rng, project_id, client_id, state, content_by)
        except SimError as e:
            out["blocked"].append(f"content {state}: {e}")
            break
    for state in SEED_LEAD_STATES:
        if not lead_by:
            break
        try:
            _seed_lead(c, rng, state, lead_by)
        except SimError as e:
            out["blocked"].append(f"lead {state}: {e}")
            break

    for state, tid in task_ids[:2]:
        try:
            c.call(designer, "POST", "/api/timetracking/entries",
                   {"entryDate": datetime.now(UTC).isoformat(), "hours": 1.5,
                    "entryType": "Billable", "description": f"{TAG} time on simulated task",
                    "taskId": tid, "projectId": project_id},
                   write=True, label="seed_time", soft=True)
        except SimError as e:
            out["blocked"].append(f"time entry: {e}")
            break

    # an invoice must name the project's own client, or the write is refused
    inv_body = {"clientAccountId": c.client_of_project(project_id) or client_id,
                "projectId": project_id, "taxRate": 14,
                "currency": c.currency, "issueDateUtc": datetime.now(UTC).isoformat(),
                "dueDateUtc": (datetime.now(UTC) + timedelta(days=14)).isoformat(),
                "notes": f"{TAG} simulated invoice",
                "items": [{"description": f"{TAG} retainer", "quantity": 1, "unitPrice": 5000}]}
    try:
        create_with_client_readback(c, inv_by or am, "/api/finance/invoices", inv_body,
                                    "seed_invoice", inv_body.get("clientAccountId"))
        out["created"]["invoice"] = 1
    except SimError as e:
        out["blocked"].append(f"invoice create: {e} | sent {json.dumps(inv_body)[:300]}")

    # what each persona now sees on their screen
    screens = {
        "tasks.pm": (_actor_for(c, ("tasks.view",), ("pm",)) or pm, "/api/tasks", ("tasks",)),
        "tasks.designer": (designer, "/api/tasks", ("tasks",)),
        "content.kanban": (_actor_for(c, ("content.view",), ("am", "designer")) or am,
                           "/api/content/kanban", ()),
        "leads.sales": (lead_view, "/api/crm/leads", ("leads", "items")),
        "invoices.finance": (inv_view, "/api/finance/invoices", ("invoices", "items")),
        "timesheet.designer": (_actor_for(c, ("timetracking.view",), ("designer",)) or designer,
                               "/api/timetracking/entries", ("entries", "items")),
        "projects.pm": (pm, "/api/projects", ("projects", "items")),
        "dashboard.owner": (owner, "/api/dashboard/owner", ()),
    }
    for label, (email, path, keys) in screens.items():
        if not email:
            out["screens"][label] = "no persona holds the read permission"
            continue
        try:
            body = c.call(email, "GET", path, label=f"screen:{label}")
            if isinstance(body, dict) and not _rows(body, *keys):
                out["screens"][label] = f"ok ({len(body)} fields, object response)"
            else:
                out["screens"][label] = len(_rows(body, *keys))
        except SimError as e:
            out["screens"][label] = f"error: {e}"
    return out


MAILTM = "https://api.mail.tm"


def _hydra(payload) -> list:
    """mail.tm answers either a hydra collection or a plain list."""
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        return payload.get("hydra:member") or payload.get("@graph") or []
    return []


def _mailtm(method: str, path: str, payload=None, token=None):
    headers = {"Accept": "application/json"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(MAILTM + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raise SimError(f"mailbox {method} {path} -> {e.code} "
                       f"{scrub(e.read().decode('utf-8', 'replace'), 160)}")
    except Exception as e:  # noqa: BLE001
        raise SimError(f"mailbox {method} {path} -> {type(e).__name__}")
    try:
        return json.loads(raw or "null")
    except ValueError:
        raise SimError(f"mailbox {method} {path} returned non-JSON")


class Mailbox:
    """A disposable inbox the runner can read, so the invitation leg is real.

    The address and its password are generated per run and never printed or
    stored; only the inbox is used, and only to read the invite the app sent.
    """

    def __init__(self, local: str) -> None:
        domains = _hydra(_mailtm("GET", "/domains"))
        if not domains:
            raise SimError("the disposable mail service returned no domain")
        self.address = f"{local}@{domains[0]['domain']}"
        self.password = "Sim-" + secrets.token_hex(10)   # never printed, never stored
        _mailtm("POST", "/accounts", {"address": self.address, "password": self.password})
        self.token = (_mailtm("POST", "/token",
                              {"address": self.address, "password": self.password}) or {}).get("token")
        if not self.token:
            raise SimError("the disposable mailbox would not issue a token")

    def messages(self) -> list:
        return _hydra(_mailtm("GET", "/messages", token=self.token))

    def wait_for_token(self, timeout: float = 120.0) -> str | None:
        """Poll the inbox for the invitation link and return its token."""
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                for m in self.messages():
                    body = _mailtm("GET", "/messages/" + m.get("id", ""), token=self.token) or {}
                    text = " ".join(str(body.get(k) or "") for k in ("text", "html", "intro"))
                    found = re.search(r"token=([A-Za-z0-9%._\-]+)", text)
                    if found:
                        return urllib.parse.unquote(found.group(1))
            except SimError:
                pass
            time.sleep(5)
        return None


def story_signup(api: Api, c: Company, rng: random.Random) -> dict:
    """A new company registers, invites a teammate, and is proven isolated.

    The invitation accept leg needs the token that only goes out by email; with
    @*.test addresses there is no mailbox to read, so that leg is reported as
    blocked rather than faked.
    """
    out: dict = {"against": c.name, "steps": [], "blocked": []}
    stamp = int(time.time())
    email = f"sim-owner-{stamp}@sim.test"
    password = "Sim-" + secrets.token_hex(8)          # never stored, never printed
    terms, privacy = "1", "1"
    try:
        pol = api.request("GET", "/api/identity/signup-policy", label="signup_policy",
                          actor=email, role="New owner") or {}
        terms = str(pol.get("termsVersion") or terms)
        privacy = str(pol.get("privacyVersion") or privacy)
    except SimError:
        pass
    box = None
    try:
        box = Mailbox(f"sim-{stamp}-{secrets.token_hex(3)}")
        invitee = box.address
    except SimError as e:
        invitee = f"sim-member-{stamp}@sim.test"
        out["blocked"].append(f"disposable mailbox unavailable ({e}); the accept leg cannot be read")
    try:
        reg = api.request("POST", "/api/identity/auth/register/owner",
                          payload={"firstName": "SIM", "lastName": f"Signup{stamp}",
                                   "email": email, "password": password,
                                   "country": "EG", "timezone": "Africa/Cairo", "currency": "EGP",
                                   "hasAcceptedTerms": True, "termsVersion": terms,
                                   "hasAcceptedPrivacyPolicy": True,
                                   "privacyPolicyVersion": privacy},
                          write=True, label="register_owner", actor=email, role="New owner",
                          obj=f"SIM signup {stamp}")
        owner_id = (reg or {}).get("userId") if isinstance(reg, dict) else None
        out["steps"].append({"step": "register",
                             "agencyId": (reg or {}).get("agencyId") if isinstance(reg, dict) else None,
                             "userId": owner_id})
    except SimError as e:
        msg = str(e)
        if "429" in msg:
            # The app limits owner signups to five per hour per IP. Reported, not retried.
            out["blocked"].append("register: rate limited by the app (5 owner signups per hour "
                                  "per IP); the signup leg cannot run again this hour")
        else:
            out["blocked"].append(f"register: {e}")
        return out
    try:
        tok = (api.request("POST", "/api/identity/auth/login",
                           payload={"email": email, "password": password, "rememberMe": False},
                           label="login", actor=email, role="New owner") or {}).get("accessToken")
    except SimError as e:
        out["blocked"].append(f"login as the new owner: {e}")
        return out
    if not tok:
        out["blocked"].append("register returned no usable login")
        return out
    # Registering an owner does not create a tenant: the agency and its workspace are a
    # second call, and it needs country and timeZoneId (a "timezone" field is a 400).
    try:
        made = api.request("POST", "/api/tenant/agencies", token=tok,
                           payload={"name": f"SIM {c.name.split()[0]} signup {stamp}",
                                    "country": "EG", "timeZoneId": "Africa/Cairo",
                                    "currency": c.currency},
                           write=True, label="create_agency", actor=email, role="New owner",
                           obj=f"SIM agency {stamp}") or {}
        new_agency = made.get("agencyId") or made.get("id")
        out["steps"].append({"step": "create agency", "agencyId": new_agency})
        record_signup_artifact(new_agency, owner_id or "", made.get("name") or f"SIM signup {stamp}")
    except SimError as e:
        out["blocked"].append(f"create agency: {e}")
        return out
    try:
        ctx = api.request("GET", "/api/identity/context", token=tok, label="context",
                          actor=email, role="New owner") or {}
        agency = (ctx.get("tenant") or {}).get("tenantId")
        out["steps"].append({"step": "context", "agencyId": agency, "role": ctx.get("role")})
    except SimError as e:
        out["blocked"].append(f"context: {e}")
        return out
    if agency:
        try:
            inv = api.request("POST", f"/api/tenant/agencies/{agency}/invitations/team-member",
                              token=tok, payload={"email": invitee, "role": "Team Member"},
                              write=True, label="invite_member", actor=email, role="New owner",
                              obj=invitee)
            out["steps"].append({"step": "invite", "invitationId": (inv or {}).get("invitationId")})
            accept_token = box.wait_for_token() if box else None
            if not accept_token:
                out["blocked"].append(f"accept invitation: no invite email reached {invitee}")
            else:
                pwd = "Sim-" + secrets.token_hex(8)      # never printed, never stored
                try:
                    api.request("POST", "/api/identity/invitations/accept",
                                payload={"token": accept_token, "firstName": "SIM",
                                         "lastName": f"Invited{stamp}", "password": pwd},
                                write=True, label="accept_invitation", actor=invitee,
                                role="Invited member", obj=invitee)
                    out["steps"].append({"step": "accept", "who": invitee})
                except SimError as e:
                    out["blocked"].append(f"accept invitation: {e}")
                    accept_token = None
                if accept_token:
                    try:
                        tok2 = api.login(invitee, pwd)
                        ctx2 = api.request("GET", "/api/identity/context", token=tok2,
                                           label="context:invited", actor=invitee,
                                           role="Invited member") or {}
                        joined = (ctx2.get("tenant") or {}).get("tenantId")
                        role2 = ctx2.get("role")
                        out["steps"].append({"step": "joined", "agency": joined, "role": role2,
                                             "sameTenant": joined == agency})
                        if joined and joined != agency:
                            note_finding(f"an invited member accepted into {agency} but landed in "
                                         f"tenant {joined}")
                        if role2 and "team member" not in str(role2).lower():
                            note_finding(f"invited as Team Member but the app reports role "
                                         f"'{role2}' for {invitee}")
                    except SimError as e:
                        out["blocked"].append(f"login as the invited member: {e}")
        except SimError as e:
            out["blocked"].append(f"invite: {e}")
        # isolation: the new tenant must not reach the seeded agency's data
        for probe_agency, label in ((c.agency, f"{c.name} (seeded agency)"),):
            try:
                resp = api.request("GET", "/api/crm/clients", token=tok, agency=probe_agency,
                                   label="isolation_probe", actor=email, role="New owner",
                                   obj=label, soft=True)
                if isinstance(resp, dict) and resp.get("error"):
                    out["steps"].append({"step": "isolation", "agency": label,
                                         "result": f"refused: {resp.get('error')}"[:160]})
                else:
                    rows = (resp or {}).get("clients") if isinstance(resp, dict) else None
                    out["steps"].append({"step": "isolation", "agency": label,
                                         "result": "REACHABLE (leak)",
                                         "clients": len(rows or [])})
                    note_finding(f"tenant isolation: a brand-new agency's owner read {label}'s clients")
            except SimError as e:
                out["steps"].append({"step": "isolation", "agency": label, "result": f"refused: {e}"[:160]})
    return out


def _probe_call(c: Company, email: str, method: str, path: str, payload=None, label: str = "probe"):
    """Did this persona get through? (True, detail) or (False, refusal text).

    Judged on the HTTP status alone: a 2xx means the call went through, any
    other status means it did not. Soft mode is deliberately not used here,
    because it returns the error body as if the call had succeeded.
    """
    try:
        c.call(email, method, path, payload, write=(method != "GET"), label=label)
        return True, "call succeeded"
    except SimError as e:
        msg = str(e)
        m = re.search(r"-> (\d{3})", msg)
        status = int(m.group(1)) if m else 0
        return (0 < status < 400), msg[:200]


def assert_revoked(c: Company, email: str, key: str, checks: list) -> list:
    """The shared after-revocation assertion for every permission story.

    Each check must now be refused. One that still succeeds is a security
    defect: a grant that outlives its own revocation. It is recorded as a
    finding with the person, the call and the status, not worked around.
    """
    out = []
    for method, path, payload, what in checks:
        allowed, detail = _probe_call(c, email, method, path, payload, label="after_revocation")
        out.append({"check": what, "stillAllowed": allowed, "detail": detail})
        if allowed:
            note_finding(
                f"permission '{key}' survived its own revocation in {c.name}: {email} "
                f"({c.role_of(email)}) still completed {what} ({method} {path}) after the "
                f"owner cleared the override")
    return out


def story_permission_revocation(c: Company, rng: random.Random, key: str | None = None,
                               path: str | None = None, title: str = "") -> dict:
    """Owner grants one permission to one person, that person uses it, the owner
    removes it, and the same access must stop.

    The after-revocation check is asserted, never assumed: it re-reads the
    person's context and repeats the very call the grant opened.
    """
    spec = (getattr(c, "sc", {}) or {}).get("permissionStory") or {}
    key = key or spec.get("key") or "members.view"
    path = path or spec.get("probePath") or f"/api/tenant/agencies/{c.agency}/team-members"
    out: dict = {"against": c.name, "story": title or "permission grant and revocation",
                 "permission": key, "probe": f"GET {path}", "steps": [], "blocked": []}
    owner = _actor_for(c, ("members.manage",), prefer=("owner", "admin"))
    if not owner:
        out["blocked"].append("no persona holds members.manage, so the override cannot be set")
        return out
    target = spec.get("member")
    if not target:
        for p in c.personas:
            e = p.get("email")
            if e and e != owner and key not in c.perms_of(e):
                target = e
                break
    if not target:
        out["blocked"].append(f"no persona lacks {key} before the grant, so elevation would be a no-op")
        return out
    uid = c.user_id(target)
    if not uid:
        out["blocked"].append(f"the app returned no user id for {target}")
        return out
    override = f"/api/tenant/agencies/{c.agency}/team-members/{uid}/permission-overrides"
    before, detail = _probe_call(c, target, "GET", path, label="before_grant")
    out["steps"].append({"step": "before grant", "who": c.name_of(target) or c.role_of(target),
                         "allowed": before, "detail": detail})
    if before:
        out["blocked"].append(f"{target} already reaches {path} before any grant; "
                              "this story needs a persona that does not")
        return out
    try:
        c.call(owner, "PUT", override, {"granted": [key], "denied": []}, write=True, label="grant_override")
        out["steps"].append({"step": "grant", "who": c.name_of(owner) or c.role_of(owner),
                             "permission": key, "to": c.name_of(target) or c.role_of(target)})
    except SimError as e:
        out["blocked"].append(f"grant failed: {e}")
        return out
    c._perms.pop(target, None)
    during, detail = _probe_call(c, target, "GET", path, label="while_granted")
    out["steps"].append({"step": "use the grant", "allowed": during, "detail": detail})
    if not during:
        out["blocked"].append(f"the granted permission did not open {path} (refused: {detail})")
    try:
        c.call(owner, "PUT", override, {"granted": [], "denied": []}, write=True, label="revoke_override")
        out["steps"].append({"step": "revoke", "who": c.name_of(owner) or c.role_of(owner)})
    except SimError as e:
        out["blocked"].append(f"revoke failed: {e}")
        return out
    c._perms.pop(target, None)
    have = c.perms_of(target)
    out["steps"].append({"step": "context after revoke", "permissionStillListed": key in have})
    if key in have:
        note_finding(f"the app still lists '{key}' for {target} in /api/identity/context "
                     "after the owner cleared the override")
    out["afterRevocation"] = assert_revoked(
        c, target, key, [("GET", path, None, "the endpoint the grant opened")])
    return out


def story_hr_window(c: Company, rng: random.Random) -> dict:
    """A team lead is given HR visibility for a period, uses it, and loses it.

    Same helper and the same after-revocation assertion as the member override
    story; only the permission and the guarded endpoint differ.
    """
    spec = (getattr(c, "sc", {}) or {}).get("hrStory") or {}
    key = spec.get("key") or "hr.view"
    path = spec.get("probePath") or "/api/hr/employees"
    return story_permission_revocation(c, rng, key=key, path=path,
                                       title="HR visibility for a period, then removed")


# ---------------------------------------------------------------------------
# permission cycle -- every permission the workflow needs, granted by the owner
# to the persona that lacks it, used by that persona, revoked, refusal proved
# ---------------------------------------------------------------------------
# The workflow model is: the owner grants a permission for a task, the person
# does the work, the owner takes it back. Nothing here falls back to the owner
# for the work itself; the owner only ever sets and clears the override.
PERMISSION_CYCLE = (
    ("content.create", ("am", "copy", "designer", "pm"), "POST", "/api/content", "content"),
    ("content.update", ("am", "copy", "designer", "pm"),
     "PUT", "/api/content/{content}", "content_update"),
    ("projects.create", ("am", "pm", "ops", "gm"), "POST", "/api/projects", "project"),
    ("finance.create", ("am", "finance", "ops", "gm", "pm"), "POST", "/api/finance/invoices", "invoice"),
    ("finance.view", ("am", "finance", "ops", "gm"), "GET", "/api/finance/invoices", None),
    ("clients.create", ("sales", "am", "ops", "gm", "pm"), "POST", "/api/crm/leads", "lead"),
    ("clients.view", ("sales", "am", "ops", "gm", "pm"), "GET", "/api/crm/clients", None),
    ("hr.view", ("pm", "ops", "gm", "am"), "GET", "/api/hr/employees", None),
)
# A permission gate is open when the request reached the handler, whatever the
# handler then made of it. 400/409/422/500 all mean the caller was allowed in.
GATE_OPEN_EXTRA = (400, 409, 422, 500)
GATE_CLOSED = (401, 403)
GATE_INCONCLUSIVE = (0, 404, 405)



def _cycle_target(c: Company, prefer: tuple[str, ...], key: str) -> tuple[str, str]:
    """The person the owner elevates: the first preferred job role in this
    scenario that does not already hold the permission, else the first one."""
    owner = c.personas[0]["email"]
    by_key = {p.get("key"): p["email"] for p in c.personas if p.get("email")}
    order = list(dict.fromkeys(list(prefer) + [p.get("key") for p in c.personas]))
    candidates = [(k, by_key[k]) for k in order if k and k in by_key and by_key[k] != owner]
    for k, email in candidates:
        if key not in c.perms_of(email):
            return email, k
    return (candidates[0][1], candidates[0][0]) if candidates else ("", "")


def _gate(c: Company, email: str, method: str, path: str, payload, label: str) -> tuple[int, str]:
    """The HTTP status the app answered this persona with, refusal body kept."""
    try:
        c.call(email, method, path, payload, write=(method != "GET"), label=label)
        return 200, "ok"
    except SimError as e:
        m = re.search(r"-> (\d{3})", str(e))
        return (int(m.group(1)) if m else 0), str(e)[:220]


def _ids_in(payload, want_status: tuple[str, ...] = ()) -> list[str]:
    """Every id under a board/list response, preferring items in the wanted state."""
    plain, wanted = [], []
    stack = [payload]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            if node.get("id"):
                st = str(node.get("status") or node.get("state") or "")
                (wanted if st in want_status else plain).append(str(node["id"]))
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)
    return list(dict.fromkeys(wanted + plain))


def _cycle_context(c: Company, owner: str) -> tuple[str | None, str | None]:
    """A project and the client that project itself belongs to."""
    try:
        rows = _rows(c.call(owner, "GET", "/api/projects", label="cycle_projects"),
                     "projects", "items")
    except SimError:
        rows = []
    for row in rows:
        pid = str(row.get("id") or "")
        if pid:
            return pid, c.client_of_project(pid) or (str(row.get("clientAccountId") or "") or None)
    if not c.clients:
        try:
            c.refresh_clients()
        except SimError:
            pass
    return None, (c.clients[0]["id"] if c.clients else None)


def _cycle_content(c: Company, owner: str) -> str | None:
    """One content item the persona can be asked to submit for review."""
    for path in ("/api/content/kanban", "/api/content"):
        try:
            ids = _ids_in(c.call(owner, "GET", path, label="cycle_content"),
                          ("Idea", "Draft", "InProgress", "In Progress"))
        except SimError:
            continue
        if ids:
            return ids[0]
    return None


def _cycle_payload(c: Company, kind: str | None, project_id, client_id, content_id,
                   rng: random.Random):
    """The same body shape the workflow itself sends, dates included as sent today."""
    if kind is None:
        return None
    stamp = rng.randint(1000, 9999)
    if kind == "content":
        return {"title": f"{MARK}perm post {stamp}", "description": f"{TAG} permission probe",
                "type": "Post", "platform": "Facebook", "clientId": client_id,
                "projectId": project_id,
                "dueDate": (datetime.now(UTC) + timedelta(days=3)).isoformat()}
    if kind == "content_update":
        # PUT /api/content/{id} is the update route; submit-review asks for
        # content.publish, a different permission, so it is not this probe.
        return {"title": f"{MARK}perm rename {stamp}"}
    if kind == "project":
        return {"name": f"{MARK}perm retainer {stamp}", "clientAccountId": client_id,
                "type": "Retainer", "priority": "Medium", "budget": 15000,
                "currency": c.currency, "startDate": datetime.now(UTC).isoformat(),
                "endDate": (datetime.now(UTC) + timedelta(days=30)).isoformat(),
                "description": f"{TAG} permission probe", "tags": TAG}
    if kind == "invoice":
        return {"clientAccountId": client_id, "projectId": project_id, "taxRate": 14,
                "currency": c.currency, "issueDateUtc": datetime.now(UTC).isoformat(),
                "dueDateUtc": (datetime.now(UTC) + timedelta(days=14)).isoformat(),
                "notes": f"{TAG} permission probe",
                "items": [{"description": f"{TAG} retainer", "quantity": 1, "unitPrice": 2500}]}
    if kind == "lead":
        return {"companyName": f"{MARK}perm lead {stamp}", "contactName": "SIM Contact",
                "contactEmail": f"sim{stamp}@example.test", "industry": "Retail",
                "country": "EG", "city": "Cairo", "source": "Referral",
                "priority": "Medium", "estimatedValue": 10000,
                "notes": f"{TAG} permission probe"}
    return None


def permission_cycle(c: Company, rng: random.Random) -> dict:
    """For each permission the workflow needs: owner grants it to the persona,
    that persona does the work, the owner revokes it, and the refusal is proved.

    The verdict is read off the status codes, never assumed: the gate must be
    closed before the grant, open while granted, and closed again after it.
    """
    out: dict = {"against": c.name, "story": "grant, act, revoke for every permission the workflow needs",
                 "rows": [], "blocked": []}
    owner = _actor_for(c, ("members.manage",), prefer=("owner", "admin"))
    if not owner:
        out["blocked"].append("no persona holds members.manage, so no override can be set")
        return out
    project_id, client_id = _cycle_context(c, owner)
    content_id = _cycle_content(c, owner)
    out["context"] = {"project": project_id, "client": client_id, "content": content_id}
    for key, prefer, method, path, kind in PERMISSION_CYCLE:
        target, pkey = _cycle_target(c, prefer, key)
        probe = f"{method} {path}"
        row: dict = {"permission": key, "persona": target or "no eligible persona in this scenario",
                     "personaKey": pkey, "probe": probe, "steps": [], "verdict": ""}
        if not target:
            row["verdict"] = "skipped: this scenario has nobody outside the owner to elevate"
            out["rows"].append(row)
            continue
        if key in c.perms_of(target):
            row["verdict"] = "default: the persona already holds it, so there is nothing to grant"
            out["rows"].append(row)
            continue
        uid = c.user_id(target)
        if not uid:
            row["verdict"] = "blocked: the app returned no user id for the persona"
            out["rows"].append(row)
            continue
        if "{content}" in path and not content_id:
            row["verdict"] = "blocked: no content item to act on for this probe"
            out["rows"].append(row)
            continue
        real_path = path.format(content=content_id or "")
        payload = _cycle_payload(c, kind, project_id, client_id, content_id, rng)
        before, before_detail = _gate(c, target, method, real_path, payload, "cycle_before_grant")
        row["steps"].append({"step": "before grant", "status": before, "detail": before_detail})
        override = f"/api/tenant/agencies/{c.agency}/team-members/{uid}/permission-overrides"
        try:
            c.call(owner, "PUT", override, {"granted": [key], "denied": []},
                   write=True, label="cycle_grant")
        except SimError as e:
            row["steps"].append({"step": "grant", "error": str(e)[:200]})
            row["verdict"] = "fail: the owner could not set the override"
            out["rows"].append(row)
            continue
        c._perms.pop(target, None)
        listed = key in c.perms_of(target)
        row["steps"].append({"step": "grant", "who": c.name_of(owner) or c.role_of(owner),
                             "to": c.name_of(target) or c.role_of(target),
                             "listedInContext": listed})
        during, during_detail = _gate(c, target, method, real_path, payload, "cycle_while_granted")
        row["steps"].append({"step": "act as the persona", "status": during, "detail": during_detail})
        try:
            c.call(owner, "PUT", override, {"granted": [], "denied": []},
                   write=True, label="cycle_revoke")
        except SimError as e:
            row["steps"].append({"step": "revoke", "error": str(e)[:200]})
            row["verdict"] = "fail: the owner could not clear the override"
            out["rows"].append(row)
            continue
        c._perms.pop(target, None)
        still = key in c.perms_of(target)
        after, after_detail = _gate(c, target, method, real_path, payload, "cycle_after_revoke")
        row["steps"].append({"step": "after revoke", "status": after, "detail": after_detail,
                             "stillListed": still})
        if before not in GATE_CLOSED:
            row["verdict"] = (f"inconclusive: the persona reached {real_path} before any grant "
                              f"({before}), so this probe does not test '{key}'")
        elif not listed:
            row["verdict"] = "fail: the grant never showed up in the persona's context"
            note_finding(f"{c.name}: the owner granted '{key}' to {target} but /api/identity/context "
                         "never listed it")
        elif during in GATE_CLOSED:
            row["verdict"] = f"fail: the grant did not open the endpoint ({during} while granted)"
            note_finding(f"{c.name}: '{key}' was granted to {target} and listed in context, but "
                         f"{probe} still answered {during}")
        elif during in GATE_INCONCLUSIVE:
            row["verdict"] = f"inconclusive: the probe answered {during}"
        elif after not in GATE_CLOSED:
            row["verdict"] = f"fail: still allowed after the revoke ({after})"
            note_finding(f"{c.name}: '{key}' survived its own revocation for {target}: {probe} "
                         f"answered {after} after the owner cleared the override")
        elif during == 200:
            row["verdict"] = "pass"
        elif during == 500:
            row["verdict"] = ("pass: the gate opened (500 from the handler, the known DateTime "
                              "defect) and closed after the revoke")
        elif still:
            row["verdict"] = f"fail: the revoke left '{key}' listed in context"
        else:
            row["verdict"] = f"pass: the gate opened ({during} from the handler, not a refusal) and closed after the revoke"
        out["rows"].append(row)
    return out


def _rows_of(payload) -> list:
    """Lists come back either bare or wrapped; take whichever is there."""
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for k in ("items", "rows", "approvals", "requests", "data"):
            v = payload.get(k)
            if isinstance(v, list):
                return v
    return []


def story_client_thread(c: Company, rng: random.Random) -> dict:
    """One client across the life of the relationship, in order: portal access,
    a deliverable to approve, a request thread, then narrowed access, then no
    access at all.

    The agency side is always a persona that holds the permission; the client
    side is always the client's own login. What the client can still reach
    after access is narrowed or removed is asserted, not assumed.
    """
    out: dict = {"against": c.name, "steps": [], "blocked": [], "afterRevocation": []}
    client = ""
    for p in c.personas:
        if "client" in (p.get("role") or "").lower() or "portal" in (p.get("email") or ""):
            client = p.get("email") or ""
            break
    if not client:
        out["blocked"].append("the scenario has no client portal login")
        return out
    owner = ""
    for p in c.personas:
        if "owner" in (p.get("role") or "").lower():
            owner = p.get("email") or ""
            break
    owner = owner or c.personas[0].get("email")

    # 1. what the client itself says it may do
    try:
        me = c.call(client, "GET", "/api/crm/client-portal/me", label="portal_me") or {}
    except SimError as e:
        out["blocked"].append(f"the client cannot read its own portal access: {e}")
        return out
    cid = me.get("clientAccountId")
    out["steps"].append({"step": "client reads its own access", "who": client,
                         "status": me.get("status"), "flags": {k: me.get(k) for k in
                         ("canViewProjects", "canApproveContent", "canViewInvoices", "canDownloadFiles")}})
    if not cid:
        out["blocked"].append("the portal returned no clientAccountId for the client login")
        return out
    base = f"/api/crm/client-portal/access/{cid}"

    # the client's own profile must be the client's, not the agency user's
    try:
        prof = c.call(client, "GET", "/api/identity/profile", label="client_profile") or {}
        owner_prof = c.call(owner, "GET", "/api/identity/profile", label="owner_profile") or {}
        cname = str(prof.get("fullName") or prof.get("firstName") or "").strip()
        oname = str(owner_prof.get("fullName") or owner_prof.get("firstName") or "").strip()
        out["steps"].append({"step": "client profile", "name": cname or "(empty)",
                             "jobTitle": prof.get("jobTitle") or ""})
        if cname and oname and cname.lower() == oname.lower():
            note_finding(f"the seeded client {client} in {c.name} carries the agency owner's profile "
                         f"name '{cname}'; the client's own profile should not be the owner's")
            # repair the seeded row so the client is a person of its own, named
            # after the client account the app itself returns
            company = ""
            for row in (c.clients or []):
                if str(row.get("id")) == str(cid):
                    company = str(row.get("companyName") or "")
                    break
            parts = [w for w in company.split() if w]
            first = parts[0] if parts else "Client"
            last = " ".join(parts[1:]) if len(parts) > 1 else "Contact"
            try:
                c.call(client, "PUT", "/api/identity/profile/personal",
                       {"firstName": first, "lastName": last,
                        "displayName": f"{first} {last}".strip()},
                       write=True, label="repair_client_profile")
                fixed = c.call(client, "GET", "/api/identity/profile", label="client_profile_after") or {}
                out["steps"].append({"step": "client profile repaired",
                                     "name": fixed.get("fullName") or f"{first} {last}"})
            except SimError as e:
                out["blocked"].append(f"repair the client's profile: {e}")
    except SimError as e:
        out["steps"].append({"step": "client profile", "detail": str(e)[:160]})

    orig = {k: me.get(k) for k in ("canViewProjects", "canApproveContent", "canViewInvoices",
                                   "canDownloadFiles", "canViewTasks", "canViewContracts")}
    # 2. the agency turns the relationship on and gives the client what the story needs
    for label, path, payload in (
        ("enable access", base + "/enable", None),
        ("grant view and approve", base + "/permissions",
         {"canViewProjects": True, "canApproveContent": True, "canViewInvoices": True}),
    ):
        try:
            c.call(owner, "POST" if payload is None else "PUT", path, payload,
                   write=True, label=label)
            out["steps"].append({"step": label, "who": c.name_of(owner) or owner})
        except SimError as e:
            out["blocked"].append(f"{label}: {e}")

    # 3. a deliverable the client has to decide on
    approval_id = None
    try:
        made = c.call(owner, "POST", f"/api/crm/client-portal/approvals?clientAccountId={cid}",
                      {"itemType": "Content", "title": f"{MARK}client review {rng.randint(1000, 9999)}",
                       "description": f"{TAG} deliverable sent to the client for approval"},
                      write=True, label="create_approval") or {}
        approval_id = made.get("id")
        out["steps"].append({"step": "agency sends a deliverable for approval",
                             "who": c.name_of(owner) or owner, "approvalId": approval_id})
    except SimError as e:
        out["blocked"].append(f"create approval: {e}")

    if approval_id:
        try:
            seen = _rows_of(c.call(client, "GET", "/api/crm/client-portal/approvals", label="client_approvals"))
            found = any(str(a.get("id")) == str(approval_id) for a in seen)
            out["steps"].append({"step": "client sees it in the portal", "visible": found})
            if not found:
                note_finding(f"an approval raised for client account {cid} in {c.name} was not "
                             "visible to the client in its own approvals list")
        except SimError as e:
            out["blocked"].append(f"client approvals list: {e}")
        try:
            c.call(client, "POST", f"/api/crm/client-portal/approvals/{approval_id}/decision",
                   {"decision": "Approved", "comment": f"{TAG} approved by the client"},
                   write=True, label="client_decision")
            out["steps"].append({"step": "client approves it", "who": client})
        except SimError as e:
            out["blocked"].append(f"client decision: {e}")

    # 4. a request thread that both sides speak in
    req_id = None
    try:
        req = c.call(client, "POST", "/api/crm/client-portal/requests",
                     {"type": "Support", "priority": "Normal",
                      "title": f"{MARK}client request {rng.randint(1000, 9999)}",
                      "description": f"{TAG} raised by the client from the portal"},
                     write=True, label="client_request") or {}
        req_id = req.get("id")
        out["steps"].append({"step": "client raises a request", "who": client, "requestId": req_id})
    except SimError as e:
        out["blocked"].append(f"client request: {e}")
    if req_id:
        for who, text, label in ((client, f"{TAG} any update on this?", "client_comment"),
                                 (owner, f"{TAG} looking at it today", "agency_comment")):
            try:
                c.call(who, "POST", f"/api/crm/client-portal/requests/{req_id}/comments",
                       {"content": text, "isInternal": False}, write=True, label=label)
            except SimError as e:
                out["blocked"].append(f"{label}: {e}")
        try:
            thread = c.call(client, "GET", f"/api/crm/client-portal/requests/{req_id}",
                            label="client_reads_request") or {}
            comments = _rows_of(thread.get("comments")) if isinstance(thread, dict) else []
            out["steps"].append({"step": "client reads the thread", "comments": len(comments)})
            if isinstance(thread, dict) and thread.get("comments") is not None and len(comments) < 2:
                note_finding(f"the client's request thread in {c.name} shows {len(comments)} of the "
                             "2 comments written on it")
        except SimError as e:
            out["blocked"].append(f"client reads the request: {e}")

    # 5. narrowed access: invoices off, and the client must lose that view
    try:
        c.call(owner, "PUT", base + "/permissions",
               {"canViewProjects": True, "canApproveContent": True, "canViewInvoices": False},
               write=True, label="narrow_access")
        after = c.call(client, "GET", "/api/crm/client-portal/me", label="portal_me_after") or {}
        still = after.get("canViewInvoices")
        out["steps"].append({"step": "agency narrows access", "clientStillSeesInvoices": still})
        if still:
            note_finding(f"the client in {c.name} still reports canViewInvoices after the agency "
                         "turned it off")
    except SimError as e:
        out["blocked"].append(f"narrow access: {e}")

    # 6. the relationship ends: access disabled, and the client must be shut out
    try:
        c.call(owner, "POST", base + "/disable", None, write=True, label="disable_access")
        out["steps"].append({"step": "agency disables portal access",
                             "who": c.name_of(owner) or owner})
    except SimError as e:
        out["blocked"].append(f"disable access: {e}")
    # /me is designed to keep answering while access is disabled (it is how the
    # client is told), so the test is that it reports Disabled, not that it fails.
    try:
        me_after = c.call(client, "GET", "/api/crm/client-portal/me", label="portal_me_disabled") or {}
        out["steps"].append({"step": "client sees its access is off", "status": me_after.get("status")})
        if str(me_after.get("status") or "").lower() != "disabled":
            note_finding(f"portal access was disabled for {client} in {c.name} but the client's "
                         f"own view still reports status '{me_after.get('status')}'")
    except SimError as e:
        out["steps"].append({"step": "client sees its access is off", "detail": str(e)[:160]})
    # the data behind the portal must now be shut
    out["afterRevocation"] = assert_revoked(
        c, client, "portal access", [
            ("GET", "/api/crm/client-portal/approvals", None, "listing its approvals"),
            ("GET", "/api/crm/client-portal/requests", None, "listing its requests"),
        ])

    # put the seeded client back exactly as found: a harness that leaves a real
    # client locked out would break the very thing it is testing
    restored = []
    try:
        c.call(owner, "POST", base + "/enable", None, write=True, label="restore_access")
        restored.append("access enabled")
    except SimError as e:
        restored.append(f"enable failed: {str(e)[:120]}")
    flags = {k: v for k, v in orig.items() if isinstance(v, bool)}
    if flags:
        try:
            c.call(owner, "PUT", base + "/permissions", flags, write=True, label="restore_permissions")
            restored.append("permissions restored")
        except SimError as e:
            restored.append(f"permissions failed: {str(e)[:120]}")
    try:
        back = c.call(client, "GET", "/api/crm/client-portal/me", label="portal_me_restored") or {}
        restored.append(f"status now {back.get('status')}")
        if str(back.get("status") or "").lower() != "active":
            note_finding(f"the harness could not restore portal access for the seeded client "
                         f"{client} in {c.name}; the client is left with status "
                         f"'{back.get('status')}'")
    except SimError as e:
        restored.append(f"re-read failed: {str(e)[:120]}")
    out["steps"].append({"step": "restore the seeded client", "detail": "; ".join(restored)})
    return out


def mode_seed(api: Api, companies: list[Company], args) -> dict:
    if getattr(args, "only_signup", False):
        info = {"mode": "seed", "onlySignup": True}
        info["signup"] = [story_signup(api, c, random.Random(hash(c.name) & 0xFFFF)) for c in companies]
        for row in info["signup"]:
            print(f"\n== signup: {row.get('against')}", flush=True)
            for st in row.get("steps", []):
                print(f"  {st}", flush=True)
            for b in row.get("blocked", []):
                print(f"  blocked: {b}", flush=True)
        info["findings"] = list(FINDINGS)
        return info
    if getattr(args, "only_cycle", False):
        info = {"mode": "seed", "cap": args.cap, "onlyCycle": True}
        cycles = []
        for c in companies:
            try:
                cycles.append(permission_cycle(c, random.Random((hash(c.name) + 3) & 0xFFFF)))
            except Exception as e:  # noqa: BLE001
                cycles.append({"against": c.name, "story": "permission cycle", "rows": [],
                               "blocked": [f"harness error in the permission cycle: {type(e).__name__}: {e}"]})
        info["permissionCycle"] = cycles
        for cyc in cycles:
            print(f"\n== permission cycle: {cyc.get('against')}")
            for row in cyc.get("rows", []):
                st = " ".join(f"{s['step']}={s.get('status', s.get('error', ''))}" for s in row.get("steps", []))
                print(f"  {row['permission']:16s} {row['persona']:28s} {row['verdict']}   [{st}]")
            for b in cyc.get("blocked", []):
                print(f"  blocked: {b}")
        info["findings"] = list(FINDINGS)
        return info
    w = warmup(api)
    REC.max_requests = args.cap
    info = {"mode": "seed", "cap": args.cap, "warmup_ms": w["ms"], "cold_start": w["cold"]}
    seeded = []
    for c in companies:
        rng = random.Random(hash(c.name) & 0xFFFF)
        try:
            seeded.append(seed_company(c, rng))
        except SimError as e:
            seeded.append({"company": c.name, "fatal": str(e), "blocked": [], "screens": {}})
    info["seed"] = seeded
    signups = []
    for c in companies:
        try:
            signups.append(story_signup(api, c, random.Random(hash(c.name) & 0xFFFF)))
        except Exception as e:  # noqa: BLE001 - a harness bug must not kill the run
            signups.append({"against": c.name, "story": "signup",
                            "blocked": [f"harness error in the signup story: {type(e).__name__}: {e}"],
                            "steps": []})
    info["signup"] = signups
    perm_stories = []
    for c in companies:
        try:
            perm_stories.append(story_permission_revocation(c, random.Random(hash(c.name) & 0xFFFF)))
        except Exception as e:  # noqa: BLE001
            perm_stories.append({"against": c.name, "story": "permission grant and revocation",
                                 "blocked": [f"harness error in the permission story: {type(e).__name__}: {e}"],
                                 "steps": []})
    info["permissionStory"] = perm_stories
    hr_stories = []
    for c in companies:
        try:
            hr_stories.append(story_hr_window(c, random.Random((hash(c.name) + 1) & 0xFFFF)))
        except Exception as e:  # noqa: BLE001
            hr_stories.append({"against": c.name, "story": "HR visibility for a period",
                               "blocked": [f"harness error in the HR story: {type(e).__name__}: {e}"],
                               "steps": []})
    info["hrWindow"] = hr_stories
    client_stories = []
    for c in companies:
        try:
            client_stories.append(story_client_thread(c, random.Random((hash(c.name) + 2) & 0xFFFF)))
        except Exception as e:  # noqa: BLE001
            client_stories.append({"against": c.name, "story": "client through a project",
                                   "blocked": [f"harness error in the client story: {type(e).__name__}: {e}"],
                                   "steps": []})
    info["clientThread"] = client_stories
    cycles = []
    for c in companies:
        try:
            cycles.append(permission_cycle(c, random.Random((hash(c.name) + 3) & 0xFFFF)))
        except Exception as e:  # noqa: BLE001
            cycles.append({"against": c.name, "story": "permission cycle", "rows": [],
                           "blocked": [f"harness error in the permission cycle: {type(e).__name__}: {e}"]})
    info["permissionCycle"] = cycles
    for cyc in cycles:
        print(f"\n== permission cycle: {cyc.get('against')}")
        for row in cyc.get("rows", []):
            st = " ".join(f"{s['step']}={s.get('status', s.get('error', ''))}" for s in row.get("steps", []))
            print(f"  {row['permission']:16s} {row['persona']:28s} {row['verdict']}   [{st}]")
        for b in cyc.get("blocked", []):
            print(f"  blocked: {b}")
    info["findings"] = list(FINDINGS)
    return info


def mode_probe(api: Api, companies: list[Company], args) -> dict:
    w = warmup(api)
    info = {"mode": "probe", "rounds": args.rounds, "warmup_ms": w["ms"], "cold_start": w["cold"]}
    rng = random.Random(7)
    for r in range(args.rounds):
        for c in companies:
            p = c.personas[0]
            for name in READS:
                act_read(c, p, {}, rng)
                time.sleep(0.15)
    return info


def mode_reset(api: Api, companies: list[Company], args) -> dict:
    report = {"mode": "reset", "companies": []}
    for c in companies:
        p = c.personas[0]
        removed = {"tasks_archived": 0, "projects_archived": 0, "content_deleted": 0,
                   "time_entries_deleted": 0, "invoices_cancelled": 0, "leads_deleted": 0,
                   "clients_archived": 0, "contracts_deleted": 0, "contracts_cancelled": 0, "campaigns_archived": 0,
                   "errors": 0, "left_behind": []}
        # tasks
        out = c.call(p["email"], "GET", "/api/tasks", label="reset_tasks") or {}
        for t in out.get("tasks", []):
            if TAG in (t.get("tags") or "") or str(t.get("title") or "").startswith(MARK):
                try:
                    c.call(p["email"], "POST", f"/api/tasks/{t['id']}/archive", write=True, label="reset_task")
                    removed["tasks_archived"] += 1
                except SimError:
                    removed["errors"] += 1
        # projects
        out = c.call(p["email"], "GET", "/api/projects", label="reset_projects") or {}
        for pr in out.get("projects", []):
            if TAG in (pr.get("tags") or ""):
                try:
                    c.call(p["email"], "POST", f"/api/projects/{pr['id']}/archive", write=True, label="reset_project")
                    removed["projects_archived"] += 1
                except SimError:
                    removed["errors"] += 1
        # content
        for board in (c.call(p["email"], "GET", "/api/content/kanban", label="reset_content") or []):
            for item in board.get("items", []):
                if str(item.get("title", "")).startswith(MARK):
                    try:
                        c.call(p["email"], "DELETE", f"/api/content/{item['id']}", write=True, label="reset_content")
                        removed["content_deleted"] += 1
                    except SimError:
                        removed["errors"] += 1
        # campaigns: the API has no delete, so a SIM campaign is archived out of the active views
        try:
            listed_c = c.call(p["email"], "GET", "/api/campaigns", label="reset_campaigns") or []
            rows_c = listed_c if isinstance(listed_c, list) else (listed_c.get("campaigns") or [])
            for row in rows_c:
                if not isinstance(row, dict) or not str(row.get("name") or "").startswith(MARK):
                    continue
                if str(row.get("status")) == "Archived":
                    continue
                try:
                    c.call(p["email"], "POST", f"/api/campaigns/{row['id']}/status",
                           "Archived", write=True, label="reset_campaign", soft=True)
                    removed["campaigns_archived"] += 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        # operations: an announcement and an objective are archived (no delete route), an SOP
        # has a real delete, and the tasks an SOP execution wrote carry the marker in the title
        try:
            anns = c.call(p["email"], "GET", "/api/operations/announcements", label="reset_announcements") or []
            anns = anns if isinstance(anns, list) else (anns.get("announcements") or [])
            for a in anns:
                if not isinstance(a, dict) or not str(a.get("title") or "").startswith(MARK) or str(a.get("status")) == "Archived":
                    continue
                try:
                    c.call(p["email"], "POST", f"/api/operations/announcements/{a['id']}/archive",
                           write=True, label="reset_announcement", soft=True)
                    removed["announcements_archived"] = removed.get("announcements_archived", 0) + 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        try:
            sops = c.call(p["email"], "GET", "/api/operations/sops", label="reset_sops") or []
            sops = sops if isinstance(sops, list) else (sops.get("sops") or sops.get("items") or [])
            for sp in sops:
                if not isinstance(sp, dict) or not str(sp.get("title") or "").startswith(MARK):
                    continue
                try:
                    c.call(p["email"], "DELETE", f"/api/operations/sops/{sp['id']}", write=True,
                           label="reset_sop", soft=True)
                    removed["sops_deleted"] = removed.get("sops_deleted", 0) + 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        try:
            okrs = c.call(p["email"], "GET", "/api/operations/okrs", label="reset_okrs") or []
            okrs = okrs if isinstance(okrs, list) else (okrs.get("objectives") or okrs.get("items") or [])
            for ob in okrs:
                if not isinstance(ob, dict) or not str(ob.get("title") or "").startswith(MARK) or str(ob.get("status")) == "Archived":
                    continue
                try:
                    c.call(p["email"], "POST", f"/api/operations/okrs/{ob['id']}/archive", write=True,
                           label="reset_okr", soft=True)
                    removed["objectives_archived"] = removed.get("objectives_archived", 0) + 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        # hr: the episode seeds one employee row so the self-service surface has a profile
        # to serve; the roster's own soft archive removes it again
        try:
            roster = c.call(p["email"], "GET", "/api/hr/employees", label="reset_employees") or []
            rows = roster if isinstance(roster, list) else (roster.get("items") or [])
            for emp in rows:
                if not isinstance(emp, dict) or not str(emp.get("fullName") or "").startswith(MARK):
                    continue
                try:
                    c.call(p["email"], "DELETE", f"/api/hr/employees/{emp['id']}", write=True,
                           label="reset_employee", soft=True)
                    removed["employees_archived"] = removed.get("employees_archived", 0) + 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        # contracts: a draft is deleted, anything the episode drove to Active can only be
        # terminated (the API keeps contracts as history, like invoices)
        try:
            listed = c.call(p["email"], "GET", "/api/contracts", label="reset_contracts") or {}
            for row in (listed.get("contracts") or []):
                if not str(row.get("name") or "").startswith(MARK):
                    continue
                status = str(row.get("status") or "")
                try:
                    if status == "Draft":
                        c.call(p["email"], "DELETE", f"/api/contracts/{row['id']}", write=True,
                               label="reset_contract")
                        removed["contracts_deleted"] += 1
                    elif status in ("PendingApproval", "Signed", "Active"):
                        c.call(p["email"], "POST", f"/api/contracts/{row['id']}/terminate",
                               {"reason": f"{TAG} reset"}, write=True, label="reset_contract", soft=True)
                        removed["contracts_cancelled"] += 1
                except SimError:
                    removed["errors"] += 1
        except SimError:
            removed["errors"] += 1
        # time entries
        for e in (c.call(p["email"], "GET", "/api/timetracking/entries", label="reset_time") or []):
            if TAG in str(e.get("description") or ""):
                try:
                    c.call(p["email"], "DELETE", f"/api/timetracking/entries/{e['id']}", write=True, label="reset_time")
                    removed["time_entries_deleted"] += 1
                except SimError:
                    removed["errors"] += 1
        # invoices
        for inv in (c.call(p["email"], "GET", "/api/finance/invoices", label="reset_invoices") or []):
            if TAG in str(inv.get("notes") or "") and inv.get("status") not in ("Cancelled", "Paid"):
                try:
                    c.call(p["email"], "POST", f"/api/finance/invoices/{inv['id']}/cancel",
                           {"reason": f"{TAG} reset"}, write=True, label="reset_invoice", soft=True)
                    removed["invoices_cancelled"] += 1
                except SimError:
                    removed["errors"] += 1
        # leads
        for lead in (c.call(p["email"], "GET", "/api/crm/leads", label="reset_leads") or {}).get("leads", []):
            if str(lead.get("companyName", "")).startswith(MARK):
                try:
                    c.call(p["email"], "DELETE", f"/api/crm/leads/{lead['id']}", write=True, label="reset_lead")
                    removed["leads_deleted"] += 1
                except SimError:
                    removed["errors"] += 1
        removed["left_behind"] = ["expenses (no delete endpoint)",
                                  "paid invoices (kept as financial history)",
                                  "cancelled contracts (kept as history, like invoices)",
                                  "archived campaigns (no delete endpoint)",
                                  "archived tasks/projects (soft-archived by the API)"]
        report["companies"].append({"company": c.name, **removed})
    # the signup leg leaves an owner and an agency the API cannot delete itself
    try:
        artifacts = json.loads(SIGNUP_ARTIFACTS.read_text(encoding="utf-8")) if SIGNUP_ARTIFACTS.exists() else []
    except (OSError, ValueError):
        artifacts = []
    cleanup, kept = [], []
    for art in (artifacts if isinstance(artifacts, list) else []):
        if not isinstance(art, dict):
            continue
        res = db_cleanup_signup(art.get("agencyId", ""), art.get("ownerUserId", ""))
        cleanup.append({"agencyId": art.get("agencyId"), "name": art.get("name", ""),
                        "status": res["status"], "deleted": res["deleted"],
                        "refused": res["refused"], "remaining": res["remaining"]})
        if res["status"] not in ("cleaned", "nothing to do: no agency with that id"):
            kept.append(art)
    report["signupCleanup"] = cleanup
    try:
        if kept:
            SIGNUP_ARTIFACTS.write_text(json.dumps(kept, indent=1), encoding="utf-8")
        elif SIGNUP_ARTIFACTS.exists():
            SIGNUP_ARTIFACTS.unlink()
    except OSError:
        pass
    return report



# ---------------------------------------------------------------------------
# signup cleanup -- registering an owner creates a person and an agency that the
# API itself cannot delete, so they are recorded as they are made and removed
# from the database here, by id, at reset time
# ---------------------------------------------------------------------------
DB_VAULT = Path("/home/sandbox/.vault/monsterasp-test-db-db83347-02b4f8")
DB_DSN_DEFAULT = ("host=db83347.public.databaseasp.net port=5432 "
                  "dbname=db83347 user=db83347 sslmode=prefer")
SIGNUP_ARTIFACTS: Path = Path("signup-artifacts.json")
UUID_RE = re.compile(r"^[0-9a-fA-F-]{36}$")
# Any row in these tables means the agency is doing real work, and cleanup refuses.
BUSINESS_TABLES = (("crm", "ClientAccounts"), ("crm", "Leads"), ("projects", "Projects"),
                   ("content", "ContentItems"), ("billing", "Invoices"),
                   ("taskmanagement", "TaskItems"), ("contracts", "Contracts"),
                   ("campaign", "Campaigns"))


def set_state_dir(path: str) -> None:
    """Point the signup ledger at the run's state directory."""
    global SIGNUP_ARTIFACTS
    SIGNUP_ARTIFACTS = Path(path) / "signup-artifacts.json"


def _psql(sql: str) -> tuple[int, str]:
    """One statement against the test database. Credentials stay out of the code."""
    env = dict(os.environ)
    if not env.get("PGPASSWORD") and (DB_VAULT / "password").exists():
        env["PGPASSWORD"] = (DB_VAULT / "password").read_text().strip()
    dsn = os.environ.get("SIM_DB_DSN", DB_DSN_DEFAULT)
    if "SIM_DB_DSN" not in os.environ and (DB_VAULT / "username").exists():
        user = (DB_VAULT / "username").read_text().strip()
        dsn = re.sub(r"user=\S+", f"user={user}", dsn)
    try:
        p = subprocess.run(["psql", dsn, "-v", "ON_ERROR_STOP=1", "-t", "-A", "-F", "|", "-c", sql],
                           capture_output=True, text=True, env=env, timeout=60)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except (OSError, subprocess.SubprocessError) as e:
        return 1, f"{type(e).__name__}: {e}"


def _db_business_counts(agency_id: str) -> dict[str, int]:
    """Rows of real work in the agency: any of these and cleanup refuses."""
    parts = [f"select '{s}.{t}' as t, count(*) as n from {s}.\"{t}\" where \"AgencyId\" = '{agency_id}'"
             for s, t in BUSINESS_TABLES]
    code, out = _psql(" union all ".join(parts))
    found: dict[str, int] = {}
    if code != 0:
        return found
    for line in out.splitlines():
        if "|" not in line:
            continue
        name, n = line.split("|", 1)
        try:
            if int(n) > 0:
                found[name] = int(n)
        except ValueError:
            continue
    return found


def _db_count(table: str, column: str, value: str) -> int:
    code, out = _psql(f"select count(*) from {table} where \"{column}\" = '{value}'")
    if code != 0:
        return -1
    try:
        return int(out.strip().splitlines()[0])
    except (ValueError, IndexError):
        return -1


def _db_delete_all(column: str, value: str, skip: tuple[str, ...] = ()) -> tuple[dict, list[str]]:
    """Delete every row that carries this id, in one pass over the catalog.

    Each table is tried inside its own exception block, so a table that a
    foreign key still holds is reported and retried on the next pass instead of
    aborting the whole cleanup. Nothing is forced.
    """
    skip_clause = ""
    if skip:
        listed = ",".join(f"'{t}'" for t in skip)
        skip_clause = f"AND (table_schema||'.'||table_name) NOT IN ({listed})"
    sql = f"""
DO $clean$
DECLARE r record; n bigint;
BEGIN
  FOR r IN SELECT table_schema, table_name FROM information_schema.columns
           WHERE column_name = '{column}'
             AND table_schema NOT IN ('pg_catalog','information_schema') {skip_clause}
  LOOP
    BEGIN
      EXECUTE format('delete from %I.%I where %I = %L',
                     r.table_schema, r.table_name, '{column}', '{value}');
      GET DIAGNOSTICS n = ROW_COUNT;
      IF n > 0 THEN RAISE NOTICE 'deleted % from %.%', n, r.table_schema, r.table_name; END IF;
    EXCEPTION WHEN others THEN
      RAISE NOTICE 'blocked %.%: %', r.table_schema, r.table_name, SQLERRM;
    END;
  END LOOP;
END $clean$;
"""
    deleted: dict[str, int] = {}
    blocked: list[str] = []
    code, out = _psql(sql)
    for line in out.splitlines():
        hit = re.search(r"NOTICE:\s+deleted (\d+) from (\S+)", line)
        if hit:
            deleted[hit.group(2)] = deleted.get(hit.group(2), 0) + int(hit.group(1))
            continue
        miss = re.search(r"NOTICE:\s+blocked (\S+):", line)
        if miss:
            blocked.append(miss.group(1))
    return deleted, blocked


def _db_left(agency_id: str) -> dict[str, int]:
    """What still carries the agency id, read back after the deletes."""
    sql = f"""
DO $left$
DECLARE r record; n bigint;
BEGIN
  FOR r IN SELECT table_schema, table_name FROM information_schema.columns
           WHERE column_name = 'AgencyId'
             AND table_schema NOT IN ('pg_catalog','information_schema')
  LOOP
    EXECUTE format('select count(*) from %I.%I where %I = %L',
                   r.table_schema, r.table_name, 'AgencyId', '{agency_id}') INTO n;
    IF n > 0 THEN RAISE NOTICE 'left % in %.%', n, r.table_schema, r.table_name; END IF;
  END LOOP;
  SELECT count(*) INTO n FROM tenant."Agencies" WHERE "Id" = '{agency_id}';
  IF n > 0 THEN RAISE NOTICE 'left % in tenant.Agencies', n; END IF;
END $left$;
"""
    code, out = _psql(sql)
    left: dict[str, int] = {}
    for line in out.splitlines():
        hit = re.search(r"NOTICE:\s+left (\d+) in (\S+)", line)
        if hit:
            left[hit.group(2)] = int(hit.group(1))
    return left


def db_cleanup_signup(agency_id: str, owner_user_id: str = "") -> dict:
    """Remove one signup agency and its owner, and nothing else.

    Refuses when the agency holds business data, so a seeded agency can never be
    taken down by a wrong id. The result says what was deleted and what stayed.
    """
    out: dict = {"agencyId": agency_id, "ownerUserId": owner_user_id, "status": "",
                 "deleted": {}, "refused": [], "remaining": {}}
    if not UUID_RE.match(agency_id or ""):
        out["status"] = "refused: the agency id is not a GUID"
        return out
    if _db_count('tenant."Agencies"', "Id", agency_id) <= 0:
        out["status"] = "nothing to do: no agency with that id"
        return out
    busy = _db_business_counts(agency_id)
    if busy:
        out["refused"] = [f"{t}: {n} row(s)" for t, n in sorted(busy.items())]
        out["status"] = "refused: this agency holds business data"
        return out
    for _ in range(3):
        deleted, blocked = _db_delete_all("AgencyId", agency_id, skip=('tenant.Agencies',))
        for table, n in deleted.items():
            out["deleted"][table] = out["deleted"].get(table, 0) + n
        if not blocked:
            break
    code, txt = _psql(f'delete from tenant."Agencies" where "Id" = \'{agency_id}\'')
    if code != 0:
        out["status"] = f"failed: the agency row would not delete ({txt.strip()[:160]})"
        return out
    out["deleted"]['tenant.Agencies'] = 1
    if owner_user_id and UUID_RE.match(owner_user_id):
        for column in ("UserId", "ApplicationUserId"):
            for _ in range(2):
                more, blocked = _db_delete_all(column, owner_user_id)
                for table, n in more.items():
                    out["deleted"][table] = out["deleted"].get(table, 0) + n
                if not blocked:
                    break
        if _db_count('tenant."AgencyMemberships"', "UserId", owner_user_id) <= 0:
            code, txt = _psql(f'delete from identity."Users" where "Id" = \'{owner_user_id}\'')
            if code == 0:
                out["deleted"]['identity.Users'] = 1
            else:
                out["remaining"]['identity.Users'] = txt.strip()[:160]
        else:
            out["remaining"]['identity.Users'] = "kept: the person still belongs to another agency"
    left = _db_left(agency_id)
    if left:
        out["remaining"]["agency_rows"] = left
    out["status"] = "cleaned" if not out["remaining"] else "cleaned with leftovers"
    return out

def record_signup_artifact(agency_id: str, owner_user_id: str, name: str = "") -> None:
    """Remember what the signup leg created, so --mode reset can take it away."""
    if not agency_id:
        return
    try:
        data = json.loads(SIGNUP_ARTIFACTS.read_text(encoding="utf-8")) if SIGNUP_ARTIFACTS.exists() else []
    except (OSError, ValueError):
        data = []
    if not isinstance(data, list):
        data = []
    data = [d for d in data if isinstance(d, dict) and d.get("agencyId") != agency_id]
    data.append({"agencyId": agency_id, "ownerUserId": owner_user_id, "name": name,
                 "at": datetime.now(UTC).isoformat()})
    try:
        SIGNUP_ARTIFACTS.parent.mkdir(parents=True, exist_ok=True)
        SIGNUP_ARTIFACTS.write_text(json.dumps(data, indent=1), encoding="utf-8")
    except OSError:
        pass


# ---------------------------------------------------------------------------
# history + report
# ---------------------------------------------------------------------------
HISTORY_MAX_LINES = 5000


def append_history(state_dir: Path, entry: dict) -> None:
    state_dir.mkdir(parents=True, exist_ok=True)
    path = state_dir / "history.jsonl"
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > HISTORY_MAX_LINES:
        path.write_text("\n".join(lines[-HISTORY_MAX_LINES:]) + "\n", encoding="utf-8")


def read_history(state_dir: Path) -> list[dict]:
    path = state_dir / "history.jsonl"
    if not path.exists():
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue
    return out


def pct(values: list[float], q: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    k = max(0, min(len(s) - 1, int(round((len(s) - 1) * q))))
    return s[k]


def stats_for(events: list[dict]) -> dict:
    by: dict[str, list[dict]] = {}
    for e in events:
        by.setdefault(e["endpoint"], []).append(e)
    out = {}
    for ep, evs in by.items():
        warm = [e for e in evs if not e.get("cold")]
        lat = [e["ms"] for e in warm if e.get("status")]
        errs = [e for e in evs if e.get("error")]
        out[ep] = {
            "n": len(evs),
            "errors": len(errs),
            "error_rate": round(len(errs) / len(evs), 3) if evs else 0.0,
            "p50": int(pct(lat, 0.50)), "p95": int(pct(lat, 0.95)), "p99": int(pct(lat, 0.99)),
            "max": int(max(lat)) if lat else 0,
            "cold": sum(1 for e in evs if e.get("cold")),
        }
    return out


def story_lines(entries: list) -> list[str]:
    """One plain line per step for the stories these runs carried out.

    Person, role, action and outcome where the step recorded them; a blocked
    step says blocked and why, and an after-revocation check says what it saw.
    """
    out: list[str] = []
    for entry in entries:
        stamp = (entry.get("started_at") or "")[:16].replace("T", " ")
        for key, title in (("signup", "a new company signs up and invites someone"),
                           ("permissionStory", "a permission granted then removed"),
                           ("hrWindow", "HR visibility for a period, then removed"),
                           ("clientThread", "one client through a project")):
            for st in entry.get(key) or []:
                out.append(f"{stamp}Z - {st.get('against', '')} - "
                           f"{st.get('story') or title}")
                for step in st.get("steps") or []:
                    bits = [f"{k}={v}" for k, v in step.items()
                            if k != "step" and v not in (None, "", [], {})]
                    out.append("    " + str(step.get("step", ""))
                               + (": " + ", ".join(bits) if bits else ""))
                for b in st.get("blocked") or []:
                    out.append("    blocked: " + str(b))
                for a in st.get("afterRevocation") or []:
                    out.append("    after revocation: " + str(a.get("check"))
                               + " -> " + ("STILL ALLOWED" if a.get("stillAllowed") else "refused"))
    return out


def build_report(state_dir: Path, hours: int = 24, counts: dict | None = None,
                  growth: dict | None = None) -> dict:
    hist = read_history(state_dir)
    now = datetime.now(UTC)
    win_start = now - timedelta(hours=hours)
    prev_start = win_start - timedelta(hours=hours)
    cur, prev, cur_entries = [], [], []
    cold_starts = 0
    for entry in hist:
        ts = datetime.fromisoformat(entry["started_at"])
        if ts >= win_start:
            cur_entries.append(entry)
            cur.extend(entry.get("events", []))
            cold_starts += 1 if entry.get("cold_start") else 0
        elif ts >= prev_start:
            prev.extend(entry.get("events", []))
    cur_stats = stats_for(cur)
    prev_stats = stats_for(prev)
    deltas = {}
    for ep, s in cur_stats.items():
        p = prev_stats.get(ep)
        if p and p["p95"]:
            deltas[ep] = round(s["p95"] / p["p95"], 2)
    # new error fingerprints vs everything older than the window
    old_errors = set()
    for entry in hist:
        ts = datetime.fromisoformat(entry["started_at"])
        if ts < win_start:
            for e in entry.get("events", []):
                if e.get("error"):
                    old_errors.add((e["endpoint"], e.get("status"), e.get("error_code")))
    new_errors = {}
    for e in cur:
        if not e.get("error"):
            continue
        key = (e["endpoint"], e.get("status"), e.get("error_code"))
        if key in old_errors:
            continue
        k = f"{key[0]} | {key[1]} | {key[2]}"
        slot = new_errors.setdefault(k, {"count": 0, "sample": e.get("response", "")})
        slot["count"] += 1
    slow = sorted(((ep, s) for ep, s in cur_stats.items() if s["n"] >= 5),
                  key=lambda kv: kv[1]["p95"], reverse=True)[:10]
    alerts = []
    for ep, ratio in deltas.items():
        if ratio >= 2.0 and cur_stats[ep]["n"] >= 10:
            alerts.append(f"p95 doubled: {ep} {prev_stats[ep]['p95']}ms -> {cur_stats[ep]['p95']}ms (x{ratio})")
    for k, v in new_errors.items():
        alerts.append(f"new error: {k} (x{v['count']})")
    # per-module request/write counts: one story per module, every run
    modules = module_totals(cur)
    # failures with the endpoint and status that produced them
    fails: dict = {}
    for e in cur:
        if not e.get("error"):
            continue
        key = (e.get("endpoint"), e.get("status"))
        slot = fails.setdefault(key, {"endpoint": key[0], "status": key[1], "count": 0,
                                      "sample": (e.get("response") or "")[:200]})
        slot["count"] += 1
    failures = sorted(fails.values(), key=lambda x: x["count"], reverse=True)[:20]
    # the two product defects that stay at the top of the report until they clear
    known_broken = []
    for what, needle in (("content create", "POST /api/content"),
                         ("invoice create", "POST /api/finance/invoices")):
        n = sum(1 for e in cur
                if (e.get("endpoint") or "").startswith(needle) and e.get("status") == 500
                and before_datetime_fix(e))
        if n:
            known_broken.append({
                "what": what,
                "count": n,
                "endpoint": needle,
                "cause": ("HTTP 500 on a DateTime field: the client sends +00:00 and the "
                          "server rejects the value (docs/known-defects.md)"),
            })
    return {
        "generated_at": now.isoformat(),
        "window_hours": hours,
        "bursts": sum(1 for e in hist if datetime.fromisoformat(e["started_at"]) >= win_start),
        "requests": len(cur),
        "writes": sum(1 for e in cur if e.get("write")),
        "error_rate": round(sum(1 for e in cur if e.get("error")) / len(cur), 3) if cur else 0.0,
        "cold_starts": cold_starts,
        "endpoints": cur_stats,
        "previous": prev_stats,
        "deltas": deltas,
        "top10_slowest": [{"endpoint": ep, **s} for ep, s in slow],
        "new_errors": new_errors,
        "alerts": alerts,
        "stories": story_lines(cur_entries),
        "findings": sorted({f for e in cur_entries for f in (e.get("findings") or [])}),
        "blocked_steps": sum(1 for e in cur_entries
                             for k in ("signup", "permissionStory", "hrWindow", "clientThread")
                             for st in (e.get(k) or []) for _ in (st.get("blocked") or [])),
        "modules": modules,
        "failures": failures,
        "known_broken": known_broken,
        "row_counts": counts or {},
        "growth": growth or {},
        "mix": [f"{persona}: {action}" for persona, action in MIX_STEPS],
        "coverage": {
            "endpoints": len(cur_stats),
            "stories_run": sum(1 for e in cur_entries
                               for k in ("signup", "permissionStory", "hrWindow", "clientThread")
                               for _ in (e.get(k) or [])),
        },
    }


def report_markdown(rep: dict) -> str:
    lines = [f"# AgencyOS simulation report - {rep['generated_at'][:16]}Z", ""]
    lines.append(f"Window: last {rep['window_hours']}h - {rep['bursts']} bursts, "
                 f"{rep['requests']} requests ({rep['writes']} writes), "
                 f"error rate {rep['error_rate']*100:.1f}%, cold starts {rep['cold_starts']}")
    lines.append("")
    if rep.get("known_broken"):
        lines.append("## Still broken (product side, not the harness)")
        lines.append("")
        for b in rep["known_broken"]:
            lines.append(f"- **{b['what']}** - `{b['endpoint']}` returned HTTP 500 "
                         f"{b['count']}x in this window. {b['cause']}")
        lines.append("")
    lines.append(f"Runs fired: {rep['bursts']} in the last {rep['window_hours']}h.")
    lines.append("")
    if rep.get("modules"):
        lines.append("## Modules exercised (requests / writes / errors)")
        lines.append("")
        lines.append("| module | requests | writes | errors |")
        lines.append("|---|---|---|---|")
        for mod, m in rep["modules"].items():
            lines.append(f"| {mod} | {m['requests']} | {m['writes']} | {m['errors']} |")
        lines.append("")
        lines.append("Story mix per run: " + ", ".join(rep.get("mix") or []) + ".")
        lines.append("")
    if rep.get("row_counts"):
        lines.append("## Rows in the test database")
        lines.append("")
        lines.append("| table | rows now | change over window |")
        lines.append("|---|---|---|")
        g = rep.get("growth") or {}
        for mod, n in rep["row_counts"].items():
            d = g.get(mod)
            if isinstance(d, int):
                lines.append(f"| {mod} | {n} | {'+' if d >= 0 else ''}{d} |")
            else:
                lines.append(f"| {mod} | {n} | - |")
        lines.append("")
        if g.get("_since"):
            lines.append(f"Change measured against the sample at {g['_since'][:16]}Z. "
                         "Cleanup is manual, so this is the growth the test database is carrying.")
        else:
            lines.append("First sample: growth shows from the next daily report.")
        lines.append("")
    # no counts: the section is left out rather than shown empty
    if rep.get("failures"):
        lines.append("## Failures by endpoint and status")
        lines.append("")
        lines.append("| endpoint | status | count | sample body |")
        lines.append("|---|---|---|---|")
        for f in rep["failures"]:
            sample = (f["sample"] or "").replace("|", "/").replace(chr(10), " ")[:160]
            lines.append(f"| `{f['endpoint']}` | {f['status']} | {f['count']} | {sample} |")
        lines.append("")
    if rep["alerts"]:
        lines.append("## Alerts")
        lines += [f"- {a}" for a in rep["alerts"]]
        lines.append("")
    if rep.get("stories"):
        lines.append("## What the runs did, in order")
        lines.append("")
        lines.append("```")
        lines += rep["stories"]
        lines.append("```")
        lines.append("")
    if rep.get("findings"):
        lines.append("## Findings")
        lines += [f"- {f}" for f in rep["findings"]]
        lines.append("")
    lines.append("## Endpoints (cold starts excluded)")
    lines.append("")
    lines.append("| endpoint | n | err% | p50 | p95 | p99 | vs prev day |")
    lines.append("|---|---|---|---|---|---|---|")
    for ep, s in sorted(rep["endpoints"].items(), key=lambda kv: kv[1]["p95"], reverse=True)[:20]:
        d = rep["deltas"].get(ep)
        lines.append(f"| `{ep}` | {s['n']} | {s['error_rate']*100:.1f}% | {s['p50']} | {s['p95']} | {s['p99']} | "
                     f"{'x%.2f' % d if d else '-'} |")
    lines.append("")
    lines.append("## Top 10 slowest (p95)")
    lines += [f"- `{t['endpoint']}` p95 {t['p95']}ms (n={t['n']})" for t in rep["top10_slowest"]]
    if rep["new_errors"]:
        lines.append("")
        lines.append("## New errors")
        for k, v in rep["new_errors"].items():
            lines.append(f"- {k} x{v['count']}: {v['sample']}")
    cov = rep.get("coverage") or {}
    lines.append("")
    lines.append("## What this window did not cover")
    lines.append("")
    lines.append(f"{cov.get('stories_run', 0)} stories ran against {cov.get('endpoints', 0)} endpoints; "
                 f"{rep.get('blocked_steps', 0)} steps ended blocked and are listed above as blocked, "
                 "not as passing. Modules with no story yet are not exercised by this window.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# per-run report -- one file per run, written next to the run JSON, appended to
# Notion when a token is configured, and pushed to Slack only when it fails
# ---------------------------------------------------------------------------
COUNT_ENDPOINTS = (("projects", "/api/projects"), ("tasks", "/api/tasks"),
                   ("content", "/api/content"), ("leads", "/api/crm/leads"),
                   ("clients", "/api/crm/clients"), ("invoices", "/api/finance/invoices"),
                   ("time_entries", "/api/timetracking/entries"))


ROW_COUNT_SOURCES = (
    # module, path, count rule. The list endpoints ignore page/pageSize, so a
    # list length is the count the app is willing to show; kpis.total is exact.
    ("projects", "/api/projects", "list:projects"),
    ("tasks", "/api/tasks", "kpis.total"),
    ("content", "/api/content/kanban", "list"),
    ("leads", "/api/crm/leads", "kpis.total"),
    ("clients", "/api/crm/clients", "kpis.active+inactive"),
    ("time_entries", "/api/timetracking/entries", "list"),
)
# invoices answers with a fixed page of rows and ignores paging, so its count is
# a lower bound and stays out of the growth total.
ROW_COUNT_PARTIAL = (("invoices", "/api/finance/invoices"),)


def _count_from(parsed, rule: str) -> int | None:
    if isinstance(parsed, list):
        return len(parsed)
    if not isinstance(parsed, dict):
        return None
    kpis = parsed.get("kpis") if isinstance(parsed.get("kpis"), dict) else {}
    if rule == "kpis.total":
        n = kpis.get("total")
        return n if isinstance(n, int) else None
    if rule == "kpis.active+inactive":
        a, i = kpis.get("active"), kpis.get("inactive")
        return a + i if isinstance(a, int) and isinstance(i, int) else None
    if rule.startswith("list:"):
        items = parsed.get(rule.split(":", 1)[1])
        return len(items) if isinstance(items, list) else None
    for v in parsed.values():
        if isinstance(v, list):
            return len(v)
    return None


def api_row_counts(companies: list) -> tuple[dict, list]:
    """Row counts from the app's own list endpoints, for environments without DB
    access (GitHub Actions). Returns (counts, modules that are lower bounds).

    kpis.total where the endpoint publishes one; otherwise the length of the list
    it returns. The list endpoints ignore page/pageSize, so a capped list is only
    a lower bound and is kept out of the growth total.
    """
    counts: dict = {}
    partial: list = []
    for c in companies:
        owner = c.personas[0]["email"]
        for module, path, rule in ROW_COUNT_SOURCES:
            try:
                out = c.call(owner, "GET", path, label="row_count")
            except SimError:
                continue
            n = _count_from(out, rule)
            if n is not None:
                counts[module] = counts.get(module, 0) + n
        for module, path in ROW_COUNT_PARTIAL:
            try:
                out = c.call(owner, "GET", path, label="row_count")
            except SimError:
                continue
            if isinstance(out, list):
                counts[module] = counts.get(module, 0) + len(out)
                if module not in partial:
                    partial.append(module)
    return counts, partial


def run_id_of(info: dict) -> str:
    return (os.environ.get("GITHUB_RUN_ID")
            or (info.get("started_at") or "").replace(":", "").replace("-", "")[:15]
            or "local")


# The DateTime-offset defect was fixed and served from 2026-12-07 18:53 EET
# (main af4945900). A 500 on these endpoints before that moment is the known
# defect; after it, it is a regression and pages like any other failure.
DATETIME_FIXED_AT = datetime(2026, 12, 7, 16, 53, tzinfo=UTC)   # 18:53 Africa/Cairo
KNOWN_BROKEN = ("POST /api/content", "POST /api/finance/invoices", "POST /api/finance/expenses")
KNOWN_NOISE = ("POST /api/projects/{id}/members",)
AVAIL_STATUSES = {429, 502, 503, 504}
NETWORK_CODES = ("network", "timeout", "timed out", "connection", "urlerror", "socket")
RAMP_BASE_REQUESTS = 200
RAMP_MIN_REQUESTS = 40
# The hourly soak keeps loading the site around the clock, so the workday curve
# may only lift the busy hours: these floors hold every hour (decision 2026-12-07).
LIVE_BUDGET_FLOOR = 60
LIVE_WORKER_FLOOR = 2
# What one company's profile episode costs in requests. A run that has to cover
# every company needs at least this much per company, so the floor scales with
# the number of companies instead of staying at 60 (measured 2026-12-07: 3
# episodes plus bookkeeping took 60 requests, so ~18-22 each).
PER_COMPANY_REQUESTS = 22
LIVE_WORKER_FLOOR_ALL = 4
RAMP_MAX_REQUESTS = 600
RAMP_AVAIL_LIMIT = 0.05
RAMP_ANY_LIMIT = 0.30
ALERT_RATE = 0.25
HOST_NOTE = (
    "Host: MonsterASP.NET Free plan, shared Windows app pool. Limits that look like product "
    "failures: 256 MB private-bytes memory per website, and going over it recycles the app pool "
    "(slow first request, dropped sessions, occasional 503); idle timeout 3 hours, after which "
    "the site is stopped and the next request pays a cold start; AlwaysRunning is not available "
    "on Free; CPU is shared with other sites on the pool. Sources: "
    "https://help.monsterasp.net/websites/configuration/memory-limit and "
    "https://help.monsterasp.net/websites/configuration/always-running . Read a 502/503/504 "
    "burst, a cold start, or a p95 jump across every endpoint at once as a host event first."
)


def before_datetime_fix(e: dict) -> bool:
    try:
        return datetime.fromisoformat(e.get("ts") or "") < DATETIME_FIXED_AT
    except (TypeError, ValueError):
        return False


def is_known_broken(e: dict) -> bool:
    return (any((e.get("endpoint") or "").startswith(k) for k in KNOWN_BROKEN)
            and before_datetime_fix(e))


def is_known_noise(e: dict) -> bool:
    return any((e.get("endpoint") or "").startswith(k) for k in KNOWN_NOISE)


def failure_note(endpoint: str, status, code, sample: str = "", known: bool = True) -> str:
    if known and any((endpoint or "").startswith(k) for k in KNOWN_BROKEN):
        return "known product defect (DateTime), before the 18:53 fix"
    if any((endpoint or "").startswith(k) for k in KNOWN_NOISE) and status == 409:
        return "expected: already a member"
    if (endpoint or "").startswith("POST /api/timetracking/entries") and status == 400 \
            and "cannot exceed 24" in (sample or ""):
        return "expected: 24h/day cap, repeated runs on one day"
    return ""


def overall_lat(events: list[dict]) -> tuple[int, int]:
    lat = [e["ms"] for e in events if e.get("ms") and not e.get("cold") and e.get("status")]
    return int(pct(lat, 0.5)), int(pct(lat, 0.95))


def status_mix(events: list[dict]) -> dict:
    mix: dict = {}
    for e in events:
        key = str(e.get("status") or "network")
        mix[key] = mix.get(key, 0) + 1
    return dict(sorted(mix.items(), key=lambda kv: -kv[1]))


def previous_run(state_dir: Path) -> dict | None:
    live = [h for h in read_history(state_dir) if h.get("mode") == "live" and h.get("events")]
    return live[-1] if live else None


def ramp_plan(state_dir: Path, rows_now: int | None) -> dict:
    """Load grows with the data and backs off when the app looks unavailable."""
    live = [h for h in read_history(state_dir) if h.get("mode") == "live" and h.get("events")]
    base_rows = None
    for h in live:
        c = h.get("row_counts") or {}
        if c:
            base_rows = sum(c.values())
            break
    plan = {"base_requests": RAMP_BASE_REQUESTS, "requests": RAMP_BASE_REQUESTS,
            "rows_now": rows_now, "baseline_rows": base_rows, "factor": 1.0,
            "backoff": 1.0, "capped": ""}
    if rows_now and base_rows:
        plan["factor"] = round(rows_now / base_rows, 3)
        plan["requests"] = int(round(RAMP_BASE_REQUESTS * plan["factor"]))
    if plan["requests"] > RAMP_MAX_REQUESTS:
        plan["requests"] = RAMP_MAX_REQUESTS
        plan["capped"] = f"capped at {RAMP_MAX_REQUESTS}"
    plan["requests"] = max(RAMP_BASE_REQUESTS, plan["requests"])
    halves = 0
    for h in live[-2:]:
        ev = h.get("events") or []
        if not ev:
            continue
        any_err = sum(1 for e in ev if e.get("error"))
        avail_n = sum(1 for e in ev if e.get("status") in AVAIL_STATUSES
                      or (not e.get("status") and any(k in (e.get("error_code") or "").lower()
                                                      for k in NETWORK_CODES)))
        if avail_n / len(ev) >= RAMP_AVAIL_LIMIT or any_err / len(ev) >= RAMP_ANY_LIMIT:
            halves += 1
    if halves:
        plan["backoff"] = round(0.5 ** halves, 3)
        plan["requests"] = max(RAMP_MIN_REQUESTS, int(plan["requests"] * plan["backoff"]))
    plan["rule"] = (
        f"{RAMP_BASE_REQUESTS} requests per run at the baseline row count "
        f"({base_rows if base_rows else 'n/a'} rows), scaled linearly with the row count "
        f"(x{plan['factor']:.2f} now = {plan['requests']} requests), capped at {RAMP_MAX_REQUESTS}; "
        f"halved for each of the last two runs that hit >= {RAMP_AVAIL_LIMIT*100:.0f}% "
        f"429/502/503/504/network or >= {RAMP_ANY_LIMIT*100:.0f}% errors "
        f"(backoff x{plan['backoff']:.2f}, floor {RAMP_MIN_REQUESTS}).")
    return plan


def run_report_markdown(info: dict, counts: dict | None = None,
                        prev: dict | None = None, plan: dict | None = None) -> str:
    events = info.get("events") or []
    modules = module_totals(events)
    lat = stats_for(events)
    prev_events = (prev or {}).get("events") or []
    prev_lat = stats_for(prev_events)
    p50, p95 = overall_lat(events)
    pp50, pp95 = overall_lat(prev_events) if prev_events else (0, 0)
    errs = sum(1 for e in events if e.get("error"))
    rate = errs / len(events) if events else 0.0
    prev_rate = (sum(1 for e in prev_events if e.get("error")) / len(prev_events)) if prev_events else None
    started = (info.get("started_at") or "")[:19].replace("T", " ")
    lines = [f"# SIM run {run_id_of(info)}", "",
             f"- started: {started}Z",
             f"- finished: {(info.get('finished_at') or '')[:19].replace('T', ' ')}Z",
             f"- mode: {info.get('mode')} - companies configured: {', '.join(info.get('scenarios') or [])}"
             + (f"; driven in this run: {', '.join(info.get('agencies_touched') or [])}"
                if info.get("agencies_touched") else ""),
             f"- requests: {len(events)} ({sum(1 for e in events if e.get('write'))} writes), "
             f"errors: {errs} ({rate*100:.1f}%)",
             f"- episodes: {info.get('mix_episodes', 0)} mixed + {info.get('episodes', 0)} random, "
             f"request budget {info.get('budget', '-')} at load weight {info.get('weight', '-')}",
             f"- latency across the run: p50 {p50}ms, p95 {p95}ms"
             + (f" (previous run p50 {pp50}ms, p95 {pp95}ms)" if prev_events else " (first run)")]
    by_company: dict = {}
    for e in events:
        comp = e.get("company") or ""
        if not comp:
            continue
        d = by_company.setdefault(comp, {"requests": 0, "writes": 0, "errors": 0, "ms": []})
        d["requests"] += 1
        d["writes"] += 1 if e.get("write") else 0
        d["errors"] += 1 if e.get("error") else 0
        d["ms"].append(int(e.get("ms") or 0))
    if len(by_company) > 1:
        lines.append("")
        lines.append("## Companies exercised")
        lines.append("")
        lines.append("| company | requests | writes | errors | p50 | p95 |")
        lines.append("|---|---|---|---|---|---|")
        for comp, d in sorted(by_company.items()):
            ms = sorted(d["ms"]) or [0]
            p50 = ms[len(ms) // 2]
            p95 = ms[min(len(ms) - 1, int(len(ms) * 0.95))]
            lines.append(f"| {comp} | {d['requests']} | {d['writes']} | {d['errors']} | {p50}ms | {p95}ms |")
    if CLIENT_CHECKS or CLIENT_404:
        lines.append("")
        lines.append("## Client read-back (every create that names a client)")
        lines.append("")
        for row in CLIENT_CHECKS:
            verdict = "ok" if row["ok"] else f"refused: {row['error'][:120]}"
            lines.append(f"- {row['label']} | {row['company']} | client {row['client_id']} | "
                         f"read-back {row['readback']} | {verdict}")
        for x in CLIENT_404:
            state = str(x.get("readback") or "").lower()
            if state in ("inactive", "archived", "readback-404-unlisted"):
                kind = f"stale id: the client reads back {x.get('readback')}"
            elif state == "readback-404-listed":
                kind = "PRODUCT DEFECT: the client is in the agency's list but cannot be read by id"
            elif state == "active":
                kind = "PRODUCT DEFECT: the client reads back Active"
            else:
                kind = f"unexplained: read-back {x.get('readback')}"
            lines.append(f"- refused as missing | {x['label']} | {x['company']} | "
                         f"client {x['client_id']} | {kind}")
    if info.get("fatal"):
        lines.append(f"- **run failed**: {info['fatal']}")
    if info.get("skipped"):
        lines.append(f"- skipped: {info['skipped']}")
    if info.get("alert"):
        lines.append(f"- **alert**: {info['alert']['reason']}")
    lines.append("")
    if plan:
        lines.append("## Ramp rule")
        lines.append("")
        lines.append(plan["rule"])
        lines.append("")
    lines.append("## Modules exercised")
    lines.append("")
    lines.append("| module | requests | writes | errors |")
    lines.append("|---|---|---|---|")
    for mod, m in modules.items():
        lines.append(f"| {mod} | {m['requests']} | {m['writes']} | {m['errors']} |")
    lines.append("")
    if info.get("modules"):
        lines.append("## Module coverage")
        lines.append("")
        pairs = [e for m in info["modules"] for e in (m.get("expectations") or [])]
        bad = [e for e in pairs if e["verdict"] != "ok"]
        lines.append(f"- expectations: {len(pairs) - len(bad)} met, {len(bad)} not met "
                     f"(mode {info.get('module_mode', 'rotate')})")
        for m in info["modules"]:
            lines.append("")
            lines.append(f"### {m['module']} - {m['company']}")
            lines.append("")
            if m.get("roles"):
                lines.append(f"roles: {', '.join(m['roles'])}")
                lines.append("")
            if m.get("expectations"):
                lines.append("| endpoint | role | expected | got | verdict |")
                lines.append("|---|---|---|---|---|")
                for e in m["expectations"]:
                    want = e["want"]
                    want = "/".join(str(w) for w in want) if isinstance(want, tuple) else str(want)
                    lines.append(f"| {e['endpoint']} | {e.get('role', '')} | {want} | "
                                 f"{e['got']} | {e['verdict']} |")
            for note in m.get("notes") or []:
                lines.append(f"- note: {note}")
            for note in m.get("skipped") or []:
                lines.append(f"- not covered: {note}")
        lines.append("")
    lines.append("## Response time per endpoint (cold starts excluded)")
    lines.append("")
    lines.append("| endpoint | n | p50 | p95 | p99 | p95 vs previous run |")
    lines.append("|---|---|---|---|---|---|")
    for ep, s in sorted(lat.items(), key=lambda kv: -kv[1]["p95"])[:18]:
        p = prev_lat.get(ep)
        delta = f"x{s['p95'] / p['p95']:.2f}" if p and p["p95"] else "-"
        lines.append(f"| `{ep}` | {s['n']} | {s['p50']} | {s['p95']} | {s['p99']} | {delta} |")
    lines.append("")
    lines.append("## Status mix")
    lines.append("")
    lines.append(" | ".join(f"{k}: {v}" for k, v in status_mix(events).items()) or "no requests")
    lines.append("")
    lines.append("## Failures")
    lines.append("")
    fails: dict = {}
    for e in events:
        if not e.get("error"):
            continue
        key = (e.get("endpoint"), e.get("status"), e.get("error_code"))
        slot = fails.setdefault(key, {"count": 0, "sample": (e.get("response") or "")[:160],
                                      "known": is_known_broken(e)})
        slot["count"] += 1
    if fails:
        lines.append("| endpoint | status | code | count | note | sample |")
        lines.append("|---|---|---|---|---|---|")
        for (ep, status, code), v in sorted(fails.items(), key=lambda kv: -kv[1]["count"]):
            sample = (v["sample"] or "").replace("|", "/").replace(chr(10), " ")
            lines.append(f"| `{ep}` | {status} | {code or ''} | {v['count']} | "
                         f"{failure_note(ep, status, code, sample, v.get('known', False))} | {sample} |")
    else:
        lines.append("No failed requests in this run.")
    lines.append("")
    if counts:
        partial = info.get("row_counts_partial") or []
        prev_counts = (prev or {}).get("row_counts") or {}
        lines.append("## Rows in the test database (at run start)")
        lines.append("")
        lines.append("| table | rows | change since previous run |")
        lines.append("|---|---|---|")
        for mod, n in counts.items():
            base = prev_counts.get(mod)
            change = f"{n - base:+d}" if isinstance(base, int) else "-"
            shown = f">={n}" if mod in partial else str(n)
            lines.append(f"| {mod} | {shown} | {change} |")
        lines.append("")
        exact = sum(v for k, v in counts.items() if k not in partial)
        lines.append(f"Total: {exact} rows. Retention is off on purpose: the data is meant to "
                     "accumulate so latency can be read against size.")
        if info.get("row_counts_note"):
            note = str(info["row_counts_note"])
            lines.append("")
            lines.append(f"{note[:1].upper()}{note[1:]}; counts read from the "
                         f"{info.get('row_counts_source') or 'database'}.")
        if partial:
            lines.append("")
            lines.append("Lower bounds: " + ", ".join(partial) +
                         " (the endpoint answers with a fixed page and ignores paging, so no "
                         "total is available; kept out of the total).")
        lines.append("")
    # no counts: the section is left out rather than shown empty
    lines.append("## Host limits")
    lines.append("")
    lines.append(HOST_NOTE)
    lines.append("")
    return "\n".join(lines)


def run_alert(state_dir: Path, info: dict) -> dict | None:
    """Narrow on purpose: a run that broke, the host throttling us, an endpoint that
    used to pass now failing, or a broad collapse. The two known DateTime 500s and
    the duplicate-member 409 never fire it; they go in the report and the daily rollup."""
    if info.get("fatal"):
        return {"level": "error", "reason": f"run failed: {str(info['fatal'])[:200]}"}
    if info.get("skipped"):
        return None
    events = info.get("events") or []
    if not events:
        return {"level": "error", "reason": "run recorded no requests at all"}
    avail = [e for e in events
             if e.get("status") in AVAIL_STATUSES
             or (not e.get("status") and any(k in (e.get("error_code") or "").lower()
                                             for k in NETWORK_CODES))]
    if avail:
        codes: dict = {}
        for e in avail:
            k = str(e.get("status") or "network")
            codes[k] = codes.get(k, 0) + 1
        return {"level": "error",
                "reason": "host availability failures: "
                          + ", ".join(f"{k} x{v}" for k, v in codes.items())}
    # a create refused as missing is the defect unless the read-back explains it:
    # an Inactive or Archived status, or an id the agency's list no longer carries
    explained = ("inactive", "archived", "readback-404-unlisted")
    real_hits = [x for x in CLIENT_404
                 if str(x.get("readback") or "").lower() not in explained]
    # and a client that the list still carries but that cannot be read by id is the
    # same defect on the read path, whatever the create did
    real_hits += [c for c in CLIENT_CHECKS
                  if str(c.get("readback") or "") == "readback-404-listed"]
    if not CLIENT_404 and not CLIENT_CHECKS:
        # no read-back in this run (an older stream): judge from the events themselves
        real_hits = [e for e in events
                     if "client not found in this agency"
                     in f"{e.get('error_code') or ''} {e.get('response') or ''}".lower()]
    if real_hits:
        detail = []
        if any(str(x.get("readback") or "").lower() == "readback-404-listed" for x in real_hits):
            detail.append("the agency's list carries the client but it cannot be read by id")
        if any(str(x.get("readback") or "").lower() == "active" for x in real_hits):
            detail.append("the client reads back Active yet a create naming it was refused as missing")
        if not detail:
            detail.append("no read-back available for the client")
        return {"level": "error",
                "reason": f"client reported missing on {len(real_hits)} request(s): "
                          + "; ".join(detail)}
    passed_before: set = set()
    failed_before: set = set()
    for h in read_history(state_dir):
        if h.get("mode") != "live":
            continue
        for e in h.get("events") or []:
            ep = e.get("endpoint")
            if not ep or is_known_broken(e) or is_known_noise(e):
                continue
            (failed_before if e.get("error") else passed_before).add(ep)
    new_fail: dict = {}
    for e in events:
        ep = e.get("endpoint")
        if not e.get("error") or not ep or is_known_broken(e) or is_known_noise(e):
            continue
        if e.get("status") in (401, 403):
            continue          # a role refusing a call is the harness's business, not a page
        if e.get("status") == 400 and (ep or "").startswith("POST /api/timetracking/entries"):
            continue          # the 24h/day cap, hit by repeated runs on one day
        if ep in passed_before and ep not in failed_before:
            new_fail[ep] = new_fail.get(ep, 0) + 1
    if new_fail:
        return {"level": "warn",
                "reason": "endpoint failing that used to pass: "
                          + ", ".join(f"{k} x{v}" for k, v in new_fail.items())}
    errs = sum(1 for e in events if e.get("error"))
    if events and errs / len(events) >= ALERT_RATE:
        return {"level": "warn",
                "reason": f"{errs} of {len(events)} requests failed ({errs / len(events) * 100:.0f}%)"}
    return None


def notify_slack(text: str) -> str:
    hook = os.environ.get("SLACK_WEBHOOK_URL")
    if not hook:
        return "no webhook"
    req = urllib.request.Request(hook, data=json.dumps({"text": text}).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return f"HTTP {r.status}"
    except Exception as e:  # noqa: BLE001
        return type(e).__name__


def notion_append(title: str, md: str) -> dict:
    """Append one run to the shared Notion page, when a token is configured."""
    token = os.environ.get("NOTION_TOKEN")
    page = os.environ.get("NOTION_PAGE_ID")
    if not (token and page):
        return {"skipped": "NOTION_TOKEN or NOTION_PAGE_ID not set"}
    blocks = [{"object": "block", "type": "heading_3",
               "heading_3": {"rich_text": [{"type": "text", "text": {"content": title[:200]}}]}}]
    body = md[:36000]
    for i in range(0, len(body), 1800):
        blocks.append({"object": "block", "type": "paragraph",
                       "paragraph": {"rich_text": [{"type": "text",
                                                    "text": {"content": body[i:i + 1800]}}]}})
    req = urllib.request.Request(
        f"https://api.notion.com/v1/blocks/{page}/children",
        data=json.dumps({"children": blocks[:95]}).encode(),
        headers={"Authorization": f"Bearer {token}", "Notion-Version": "2022-06-28",
                 "Content-Type": "application/json"}, method="PATCH")
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            return {"status": r.status}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "error": e.read().decode("utf-8", "replace")[:200]}
    except Exception as e:  # noqa: BLE001
        return {"error": type(e).__name__}


def deliver(subject: str, body_md: str) -> dict:
    """Deliver the report without adding a paid service: Brevo email (his own
    free account), optional Slack webhook, and the Actions run summary."""
    result = {"email": None, "slack": None, "summary": False}
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(body_md + "\n")
        result["summary"] = True
    key = os.environ.get("BREVO_API_KEY")
    to = os.environ.get("REPORTS_EMAIL")
    sender = os.environ.get("REPORTS_SENDER", to or "")
    if key and to and sender:
        payload = {"sender": {"email": sender, "name": "AgencyOS SIM"},
                   "to": [{"email": to}],
                   "subject": subject,
                   "textContent": body_md}
        req = urllib.request.Request("https://api.brevo.com/v3/smtp/email",
                                     data=json.dumps(payload).encode(),
                                     headers={"api-key": key, "Content-Type": "application/json",
                                              "Accept": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                result["email"] = r.status
        except urllib.error.HTTPError as e:
            result["email"] = f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001
            result["email"] = type(e).__name__
    hook = os.environ.get("SLACK_WEBHOOK_URL")
    if hook:
        req = urllib.request.Request(hook, data=json.dumps({"text": f"*{subject}*\n{body_md[:3000]}"}).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                result["slack"] = r.status
        except Exception as e:  # noqa: BLE001
            result["slack"] = type(e).__name__
    return result


def mode_report(state_dir: Path, args) -> dict:
    # row counts come from the database when credentials are present, so the
    # report says how much data the runs are leaving behind
    names: list[str] = []
    try:
        files = args.scenario or sorted(str(p) for p in Path("scenarios").glob("*.json"))
        names = [sc.get("company", "") for sc in load_scenarios(files)]
    except (OSError, ValueError):
        names = []
    ids = agency_ids_by_name(names)
    counts = db_row_counts(list(ids.values()))
    growth: dict = {}
    if counts:
        write_counts(state_dir, {"at": datetime.now(UTC).isoformat(), "counts": counts})
        growth = growth_since(read_counts(state_dir))
    rep = build_report(state_dir, args.hours, counts=counts, growth=growth)
    md = report_markdown(rep)
    rep["delivery"] = deliver(f"AgencyOS SIM daily report - {rep['error_rate']*100:.1f}% errors", md)
    if args.print_markdown:
        print(md)
    return rep


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="AgencyOS company-workflow simulation harness")
    ap.add_argument("--mode", required=True,
                    choices=["seed", "live", "probe", "reset", "report", "matrix"])
    ap.add_argument("--scenario", action="append", default=[], help="scenario file (repeatable)")
    ap.add_argument("--all-scenarios", action="store_true", help="run every file in scenarios/")
    ap.add_argument("--base-url", default=os.environ.get("SIM_BASE_URL", ""))
    ap.add_argument("--password", default=os.environ.get("SIM_PASSWORD", ""))
    ap.add_argument("--tokens-file", default=os.environ.get("SIM_TOKENS_FILE", ""),
                    help="local runs only: JSON map email->access token, bypasses login")
    ap.add_argument("--state-dir", default="state")
    ap.add_argument("--workers", type=int, default=10, help="parallel workers (10..50)")
    ap.add_argument("--duration", type=int, default=300, help="burst length in seconds")
    ap.add_argument("--max-requests", type=int, default=120, help="request budget per burst")
    ap.add_argument("--min-interval", type=float, default=1.2, help="seconds between requests per worker")
    ap.add_argument("--cap", type=int, default=40, help="seed mode: total request budget")
    ap.add_argument("--rounds", type=int, default=2, help="probe mode: rounds over the read list")
    ap.add_argument("--hours", type=int, default=24, help="report window")
    ap.add_argument("--force", action="store_true", help="run even in the overnight idle window")
    ap.add_argument("--only-signup", action="store_true",
                    help="seed mode: run only the signup story")
    ap.add_argument("--only-cycle", action="store_true",
                    help="seed mode: run only the permission grant/act/revoke cycle")
    ap.add_argument("--no-notify", action="store_true",
                    help="live mode: do not push a failed run to Slack")
    ap.add_argument("--cover", choices=["rotate", "all"], default=os.environ.get("SIM_COVER", "rotate"),
                    help="rotate: a slice of companies per run, sized by the budget; "
                         "all: every company in every run, with the budget floor scaled to match")
    ap.add_argument("--no-mix", action="store_true",
                    help="live mode: one random story instead of every module")
    ap.add_argument("--no-stories", action="store_true",
                    help="live mode: skip the rotated story for this run")
    ap.add_argument("--modules", choices=["off", "rotate", "all"],
                    default=os.environ.get("SIM_MODULES", "rotate"),
                    help="live mode: off, rotate (one module per company per run) or "
                         "all (every module for every company the run drives)")
    ap.add_argument("--only-modules", default=os.environ.get("SIM_ONLY_MODULES", ""),
                    help="live mode: run only these module episodes (comma-separated), with no "
                         "mix and no stories, so one episode can be proven on its own")
    ap.add_argument("--print-markdown", action="store_true")
    ap.add_argument("--out", default="", help="write the run JSON here")
    args = ap.parse_args(argv)

    global MIX_MODE
    MIX_MODE = not args.no_mix
    args.workers = max(1, min(50, args.workers))
    state_dir = Path(args.state_dir)

    if args.mode == "report":
        rep = mode_report(state_dir, args)
        if args.out:
            Path(args.out).write_text(json.dumps(rep, indent=2), encoding="utf-8")
        return 0

    if not args.base_url:
        print("SIM_BASE_URL is not set", file=sys.stderr)
        return 2
    if not args.password and not args.tokens_file:
        print("SIM_PASSWORD is not set", file=sys.stderr)
        return 2

    files = args.scenario
    if args.all_scenarios or not files:
        files = sorted(str(p) for p in Path("scenarios").glob("*.json"))
    scenarios = load_scenarios(files)
    api = Api(args.base_url)
    if args.tokens_file:
        api.tokens.update(json.loads(Path(args.tokens_file).read_text(encoding="utf-8")))
    companies = [Company(api, sc, args.password) for sc in scenarios]
    RUN_COMPANIES[:] = companies

    set_state_dir(args.state_dir)
    started = datetime.now(UTC).isoformat()
    info = {"mode": args.mode, "started_at": started, "scenarios": [s["company"] for s in scenarios]}
    try:
        if args.mode != "live":
            for c in companies:
                c.connect()
        if args.mode == "live":
            info.update(mode_live(api, companies, args))
        elif args.mode == "seed":
            info.update(mode_seed(api, companies, args))
        elif args.mode == "probe":
            info.update(mode_probe(api, companies, args))
        elif args.mode == "reset":
            info.update(mode_reset(api, companies, args))
        elif args.mode == "matrix":
            info.update(mode_matrix(api, companies, args))
    except SimError as e:
        info["fatal"] = str(e)
        print(f"sim error: {e}", file=sys.stderr)
    except Exception as e:  # noqa: BLE001
        info["fatal"] = f"{type(e).__name__}: {e}"
        traceback.print_exc()

    summ = REC.summary()
    info["summary"] = {k: v for k, v in summ.items() if k != "events"}
    info["events"] = summ["events"]
    # narrative first: one plain sentence per call, failures inline where they happened
    info["narrative"] = narrative_lines(summ["events"])
    info["findings"] = list(FINDINGS)
    try:
        Path("narrative.md").write_text(
            "## What happened\n\n```\n" + "\n".join(info["narrative"]) + "\n```\n",
            encoding="utf-8")
    except OSError:
        pass
    # the run is over: stamp the finish time before anything renders a report
    info["finished_at"] = datetime.now(UTC).isoformat()
    if args.mode == "live":
        # one report per run: written next to the run JSON, appended to Notion,
        # and pushed to Slack only when the run itself went wrong
        prev = previous_run(state_dir)
        info["run_report"] = run_report_markdown(info, info.get("row_counts"), prev,
                                                 info.get("ramp"))
        try:
            Path("run-report.md").write_text(info["run_report"], encoding="utf-8")
        except OSError:
            pass
        info["alert"] = run_alert(state_dir, info)
        info["run_report"] = run_report_markdown(info, info.get("row_counts"), prev,
                                                 info.get("ramp"))
        try:
            Path("run-report.md").write_text(info["run_report"], encoding="utf-8")
        except OSError:
            pass
        info["notion"] = notion_append(f"SIM run {run_id_of(info)}", info["run_report"])
        if info["alert"] and not args.no_notify:
            lines = [f"*AgencyOS SIM run {run_id_of(info)} - {info['alert']['reason']}*"]
            for e in info["events"]:
                if e.get("error"):
                    lines.append(f"`{e.get('endpoint')}` {e.get('status')} {e.get('error_code') or ''}"
                                 f" {(e.get('response') or '')[:120]}")
            info["slack"] = notify_slack("\n".join(lines[:12]))
    if args.mode == "matrix":
        info["matrix_report"] = matrix_report_markdown(info)
        try:
            Path("matrix-report.md").write_text(info["matrix_report"], encoding="utf-8")
        except OSError:
            pass
        info["notion"] = notion_append(f"SIM permission matrix {run_id_of(info)}",
                                       info["matrix_report"])
        if (info.get("matrix") or {}).get("new_mismatches") and not args.no_notify:
            lines = ["*AgencyOS permission matrix - new mismatches*"]
            for r in (info["matrix"]["new_mismatches"])[:10]:
                lines.append(f"`{r['endpoint']}` {r['role']} expected {r['want']} got {r['got']}")
            info["slack"] = notify_slack("\n".join(lines[:12]))
    if args.mode in ("live", "probe", "seed", "matrix"):
        append_history(state_dir, info)

    # instant alert: a new error, or a p95 that doubled against the stored baseline
    if args.mode in ("live", "probe") and not info.get("fatal"):
        rep = build_report(state_dir, 24)
        if rep["alerts"]:
            deliver("AgencyOS SIM alert", report_markdown(rep))

    if args.out:
        Path(args.out).write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(json.dumps(info["summary"]))
    if args.mode == "matrix":
        print(info.get("matrix_report", ""))
        new = (info.get("matrix") or {}).get("new_mismatches") or []
        return 1 if (info.get("fatal") or new) else 0
    if info.get("fatal"):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
