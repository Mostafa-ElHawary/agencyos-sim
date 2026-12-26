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

    def mark_recovered(self, endpoint: str, note: str) -> None:
        """The last attempt at this endpoint failed on a dead session and the call
        succeeded after signing in again. Keep the row as a trace, drop the error so
        it is not reported as a product failure, and stop counting it as a write:
        a 401 wrote nothing."""
        with self.lock:
            for ev in reversed(self.events):
                if ev.get("endpoint") == endpoint and ev.get("error"):
                    ev["error"] = None
                    ev["error_code"] = note
                    ev["recovered"] = True
                    if ev.get("write"):
                        ev["write"] = False
                        self.writes = max(0, self.writes - 1)
                    return

    def summary(self) -> dict:
        with self.lock:
            evs = list(self.events)
        return {
            "requests": len(evs),
            "writes": sum(1 for e in evs if e.get("write")),
            "errors": sum(1 for e in evs if e.get("error")),
            "expected": sum(1 for e in evs if e.get("expected_refusal")),
            "recovered": sum(1 for e in evs if e.get("recovered")),
            "restart_hits": sum(1 for e in evs if e.get("host_restart")),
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

# The response headers of the last call under each label. Nothing on this host
# identifies a worker or a build (no Set-Cookie at all, no Server header, no
# version route, one peer address), so what we keep is the fingerprint we can
# still compare across runs: the header set itself.
RESP_HEADERS: dict[str, dict] = {}

# The client story turns a real client's portal access off, asserts the client is
# shut out, then restores it. Every 403 inside that span is that assertion
# working, so it is labelled where it happens instead of being reported as a
# defect after the fact. A 403 on the same endpoints outside the span is a real
# finding and is recorded as one at the moment it arrives.
PORTAL_DISABLED: dict[str, float] = {}
PORTAL_DISABLED_MAX_S = 180.0
PORTAL_SCOPES = ("/api/crm/client-portal/",)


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
# test hook: pretend one module answers 402 MODULE_NOT_LICENSED, so the degraded path can
# be exercised on a tenant whose plan is fine. Off unless --inject-module-gate is set.
GATE_PATHS = {"Crm": ("/api/crm",)}
INJECT_GATE = {"module": "", "paths": ()}

# --only-company narrows the scenario list to one agency, for a named probe run
ONLY_COMPANY = {"name": ""}


class Api:
    def __init__(self, base_url: str, timeout: int = 90) -> None:
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.tokens: dict[str, str] = {}
        self.agencies: dict[str, str] = {}
        self.lock = threading.Lock()

    def request(self, method: str, path: str, *, token=None, agency=None, workspace=None,
                payload=None, label=None, write=False, cold=False, soft=False, expect=None,
                actor=None, role=None, obj=None, name=None, detail=None,
                company=None, timeout=None):
        url = self.base + path
        headers = {"Accept": "application/json"}
        if token:
            headers["Authorization"] = "Bearer " + token
        if agency:
            headers["X-Agency-Id"] = agency
        if workspace:
            headers["X-Workspace-Id"] = workspace
        data = None
        if payload is not None:
            data = json.dumps(payload).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        t0 = time.perf_counter()
        status, body, err, ctype, hdrs = 0, "", None, "", {}
        try:
            with urllib.request.urlopen(req, timeout=timeout or self.timeout) as r:
                status = r.status
                body = r.read().decode("utf-8", "replace")
                ctype = r.headers.get("Content-Type", "") or ""
                hdrs = dict(r.headers)
        except urllib.error.HTTPError as e:
            status = e.code
            body = e.read().decode("utf-8", "replace")
            ctype = e.headers.get("Content-Type", "") or ""
            hdrs = dict(e.headers)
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
        # the project creator is already a member, so a repeat run that adds them
        # again gets a 409 the API is right to send and the story expects. It says
        # nothing about the product, so it is not counted as an error.
        if label == "add_member" and status == 409:
            err = None
            code = "expected: already a member"
        expected_refusal = ""
        if status == 403 and any(path.startswith(p) for p in PORTAL_SCOPES):
            since = PORTAL_DISABLED.get(company or "") or 0.0
            disabled = bool(since) and (time.time() - since) < PORTAL_DISABLED_MAX_S
            if disabled or (label or "") == "after_revocation":
                expected_refusal = "expected: the client story had disabled this client's access"
            else:
                note_finding(f"the portal refused {actor or 'a client'} on {template_path(path)} "
                             f"with 403 while its access was active "
                             f"({company or 'unknown company'})")
        if (label or "") == "isolation_probe" and status == 403:
            # the cross-tenant probe: a refusal is the pass condition, not a failure
            expected_refusal = "expected: tenant isolation held, the probe asked with another agency's id"
        if status < 400 and (label or "") in ("disable_access", "restore_access"):
            PORTAL_DISABLED[company or ""] = time.time() if label == "disable_access" else 0.0
        wanted = () if expect is None else (expect if isinstance(expect, (tuple, list, set)) else (expect,))
        # only a response that would otherwise count as an error can be expected
        asked_for = bool(wanted) and status in wanted and status >= 400
        if asked_for and not expected_refusal:
            expected_refusal = "expected: the story asked for this status"
        REC.add(endpoint=f"{method} {template_path(path)}", status=status, ms=ms,
                error=None if (asked_for or expected_refusal) else err, error_code=code, write=write, cold=cold,
                label=label or "", response=scrub(body) if err else "",
                actor=actor or "", role=role or "", obj=obj or "", company=company or "",
                agency_id=agency or "",
                name=name or "", detail=detail or "", expected_refusal=expected_refusal,
                host_restart=is_host_restart({"status": status, "response": body}))
        # no per-response console line: the closing summary carries the count
        if label:
            with self.lock:
                RESP_HEADERS[label] = {k: v for k, v in hdrs.items()}
        if INJECT_GATE["module"] and any(path.startswith(p) for p in INJECT_GATE["paths"]):
            status = 402
            body = json.dumps({"error": "MODULE_NOT_LICENSED",
                               "module": INJECT_GATE["module"],
                               "plan": "injected by the harness test hook"})
            parsed = json.loads(body)
            err, code = "HTTP 402", "MODULE_NOT_LICENSED"
        if status == 402 and code == "MODULE_NOT_LICENSED":
            payload = parsed if isinstance(parsed, dict) else {}
            module = str(payload.get("module") or "unknown")
            plan = str(payload.get("plan") or "")
            UNLICENSED.setdefault(module, plan)
            raise ModuleNotLicensed(
                f"{method} {path} -> {status} {code} {scrub(body, 160)}",
                status=status, code=code, body=body, content_type=ctype,
                module=module, plan=plan)
        if err:
            raise SimError(f"{method} {path} -> {status} {code} {scrub(body, 160)}",
                           status=status, code=code, body=body, content_type=ctype)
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
    """A call the app refused. It keeps the raw answer, because some assertions care
    about the shape of a miss (content type, title) and not only its status."""

    def __init__(self, message: str, *, status: int = 0, code: str = "",
                 body: str = "", content_type: str = "") -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.body = body
        self.content_type = content_type


# ---------------------------------------------------------------------------
# company context
# ---------------------------------------------------------------------------
class ModuleNotLicensed(SimError):
    """402 MODULE_NOT_LICENSED: the tenant's plan does not include this module.

    A plan or catalog state, not a product failure. The run records it, marks itself
    degraded and keeps going, so a plan edit can never kill a soak at request 12.
    """

    def __init__(self, *args, module: str = "", plan: str = "", **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.module = module or "unknown"
        self.plan = plan or ""


# module name -> plan that refused it, for the run in flight
UNLICENSED: dict[str, str] = {}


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
        try:
            self.refresh_members()
            self.refresh_clients()
        except ModuleNotLicensed:
            # a module this tenant's plan does not include answered 402 while the roster
            # or the client list was loading. That is a plan state: connect anyway, with
            # whatever loaded, so the modules the plan does include still run.
            pass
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
            ctx = self.call(email, "GET", "/api/identity/context", label="context") or {}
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

    def call(self, email: str, method: str, path: str, payload=None, *, write=False, label=None, soft=False, expect=None,
             obj=None, detail=None, workspace=None, timeout=None):
        def _send():
            return self.api.request(method, path, token=self.token(email),
                                    agency=self.agency, workspace=workspace, payload=payload,
                                    write=write, label=label, soft=soft, expect=expect,
                                    actor=email, role=self.role_of(email), obj=obj or _obj_from(payload),
                                    name=self.name_of(email), detail=detail, company=self.name, timeout=timeout)
        try:
            return _send()
        except SimError as e:
            # 401 is not a refusal, it is a session that no longer exists: the app was
            # restarted by a deploy, or the session was cut. A cached token then turns
            # every later call in the story into a 401 and the report reads the wall as
            # permission failures (2026-12-24 18:48Z did exactly that). Sign in again and
            # repeat the call once, the way a person would.
            wanted = () if expect is None else (expect if isinstance(expect, (tuple, list, set)) else (expect,))
            if getattr(e, "status", None) != 401 or 401 in wanted:
                raise          # not a dead session, or the story asked for a 401
            self.drop_token(email)
            out = _send()
            REC.mark_recovered(f"{method} {template_path(path)}", "recovered: signed in again after 401")
            return out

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
    # assigned. The API makes the creator a member already, and adding a member
    # needs projects.update, so the add runs as a persona that holds it rather
    # than as whoever happened to create the project.
    bag["members"] = {p["email"]}
    adder = _actor_for(c, ("projects.update",)) or p["email"]
    for email in dict.fromkeys(list(p.get("with", [])) + list(bag.get("_members") or [])):
        if email == p["email"] or email in bag["members"]:
            continue
        uid = c.user_id(email)
        if uid:
            c.call(adder, "POST", f"/api/projects/{out['id']}/members",
                   {"userId": uid, "role": "Contributor"}, write=True, label="add_member",
                  )
            bag["members"].add(email)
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
    # the assignee must be a project member or every later step on this task is a 403,
    # and the same person must not be added twice in one run: the second add is a 409
    # the app is right to send and the story never asked for.
    members = bag.setdefault("members", set())
    if uid and bag.get("project") and assignee_email not in members:
        c.call(p["email"], "POST", f"/api/projects/{bag['project']}/members",
               {"userId": uid, "role": "Contributor"}, write=True, label="add_member", soft=True)
        members.add(assignee_email)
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

# [LOAD-ONLY-SOAK] The cross-tenant isolation probe rides inside the signup story, so
# every soak run also asked one agency for another agency's data. That is the app's own
# security test, not load, and it now has its own workflow (.github/workflows/isolation.yml).
# A load-only run passes --skip-isolation-probes and this flag suppresses the probe block;
# the run JSON records the skip so an absent probe is never read as a pass.
SKIP_ISOLATION_PROBES = False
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
MODULE_NAMES = ("portal", "billing", "notifications", "hr")
# requests one episode costs per company, measured, used to raise the budget
# floor so module coverage never starves the mix it was added to
MODULE_COST = {"portal": 10, "billing": 11, "notifications": 4, "hr": 9}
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


def _try(c: "Company", who: str, method: str, path: str, out: dict, *,
         payload=None, write: bool = False, want=200, label: str = "module",
         note: str = ""):
    """One call with its expectation attached. Never raises."""
    try:
        body = c.call(who, method, path, payload, write=write, label=label, expect=want)
        got, err = 200, ""
    except SimError as e:
        body, got, err = None, _status_of(e), str(e)[:200]
    wanted = want if isinstance(want, tuple) else (want,)
    ok = got in wanted
    out["expectations"].append({
        "endpoint": f"{method} {template_path(path)}",
        "want": want, "got": got, "verdict": "ok" if ok else "MISMATCH",
        "role": c.role_of(who), "note": note or ("" if ok else err)})
    return body


def episode_portal(c: "Company", run_start: str) -> dict:
    """What the customer sees: the client portal driven as this company's client."""
    out = {"module": "portal", "company": c.name, "expectations": [], "skipped": []}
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
    owner = c.personas[0]["email"]
    if account:
        # the access screen is a list filtered by account, not a path segment:
        # /access/{id} answers 404 for an id the list itself returns
        _try(c, owner, "GET",
             f"/api/crm/client-portal/access?clientAccountId={account}", out,
             label="portal_access")
    else:
        out["skipped"].append("portal access needs a client account id; /me returned none")
    return out


def episode_billing(c: "Company", run_start: str) -> dict:
    """Plan and subscription state, usage, and the settings update path.

    Nothing here charges, changes the plan, changes auto-renew or redeems a
    coupon: those are recorded as not covered instead of called.
    """
    out = {"module": "billing", "company": c.name, "expectations": [], "skipped": []}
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
    out["skipped"].append("billing writes not covered by policy: no charge, no plan change, "
                          "no auto-renew change, no coupon redemption, and no payment-method "
                          "read endpoint exists to call")
    return out


def episode_notifications(c: "Company", run_start: str) -> dict:
    """The notification list, the unread count, mark-read, and the assertion that
    a write in this run produced a notification."""
    out = {"module": "notifications", "company": c.name, "expectations": [], "skipped": []}
    owner = c.personas[0]["email"]
    rows = _try(c, owner, "GET", "/api/notifications", out, label="notif_list")
    _try(c, owner, "GET", "/api/notifications/unread-count", out, label="notif_unread")
    items = rows if isinstance(rows, list) else (rows or {}).get("items") or []
    unread = [n for n in items if not n.get("isRead")]
    if unread:
        _try(c, owner, "POST", f"/api/notifications/{unread[0]['id']}/read", out,
             write=True, want=(200, 204), label="notif_mark_read")
    else:
        out["skipped"].append("no unread notification to mark read")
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
    return out


def episode_hr(c: "Company", run_start: str) -> dict:
    """HR reads as the owner, then the known defect: hr.view granted, still 403."""
    out = {"module": "hr", "company": c.name, "expectations": [], "skipped": []}
    owner = c.personas[0]["email"]
    _try(c, owner, "GET", "/api/hr/employees", out, label="hr_employees")
    _try(c, owner, "GET", "/api/hr/settings", out, label="hr_settings")
    _try(c, owner, "GET", "/api/hr/leaves", out, label="hr_leaves")
    _try(c, owner, "GET", "/api/hr/attendance", out, label="hr_attendance")
    who = next((p["email"] for p in c.personas[1:] if p.get("email")), None)
    if not who:
        out["skipped"].append("no non-owner persona to hold hr.view")
        return out
    uid = c.user_id(who)
    if not uid:
        out["skipped"].append("no user id for the persona, so the override cannot be set")
        return out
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
    return out


MODULE_EPISODES = {"portal": episode_portal, "billing": episode_billing,
                   "notifications": episode_notifications, "hr": episode_hr}


# A client the agency lists as Active must also be readable by id: one id the list
# serves and the by-id path cannot is the "client not found" defect, where a create
# that names it is refused while the agency still lists it. These rows were listed
# Active and answered 404 by id on 2026-12-08, so they stay pinned and a regression
# on the fix fails loudly on the next run instead of showing up as a warning.
KNOWN_UNRESOLVED_CLIENTS = {
    "2da80af3-43b6-4ab3-86ed-e96e8394302a": (  # Dune & Dot
        "0582a85f-d399-473c-87b6-70fe9aab77c8",  # Horus Pharma 17
        "fd9730a4-a26a-4837-8ce5-74c3105be1ed",  # Pharaoh Textiles 64
    ),
}
# Fixed points for the "client not found" defect, plus a rotating sample of the
# agency's own Active rows. The failing set is not the same two rows every time:
# a sweep of all 64 listed Active clients failed on 12 of them across two passes,
# and the same id flipped 200 -> 404 -> 200 inside one session, roughly one read
# in ten. So one miss proves nothing and two in a row is the signal.
CLIENT_RESOLUTION_SAMPLE = 8
CLIENT_RESOLUTION_TRIES = 2
# The episode runs on this company every run, whether or not the mix drove it, so
# the determinism count is comparable run to run and the pinned ids are always
# exercised. The first version ran on whichever company the mix drove first, which
# meant a run that never touched Dune & Dot produced a number nobody could compare.
CLIENT_RESOLUTION_COMPANY = "Dune & Dot"


def _identity_line() -> str:
    """What the responses say about the worker and the build behind them."""
    h = RESP_HEADERS.get("client_resolution") or RESP_HEADERS.get("clients") or {}
    if not h:
        return ""
    cookies = "Set-Cookie present" if any(k.lower() == "set-cookie" for k in h) else "no Set-Cookie"
    server = next((v for k, v in h.items() if k.lower() == "server"), "no Server header")
    powered = next((v for k, v in h.items() if k.lower() == "x-powered-by"), "no X-Powered-By")
    return f"identity: {server}, X-Powered-By {powered}, {cookies}"


def _client_read(c: "Company", who: str, cid: str, workspace: str = "") -> dict:
    """One read of a single client, with what was sent and what came back.

    A status alone cannot tell a licence answer from a crash, so the row keeps the
    method, the path, the headers that went out and the body that came back: a
    finding built from this row can be checked instead of believed.
    """
    path = f"/api/crm/clients/{cid}"
    row = {"id": cid, "status": 0, "content_type": "", "title": "", "ms": 0,
           "method": "GET", "path": path, "agency_header": c.agency or "",
           "workspace_header": workspace or "", "body": ""}
    t0 = time.perf_counter()
    try:
        c.call(who, "GET", path, label="client_resolution", workspace=workspace or None)
        row["status"] = 200
    except SimError as e:
        row["status"] = e.status or _status_of(e)
        row["content_type"] = e.content_type
        row["title"] = e.code
        row["body"] = (e.body or "")[:400]
    row["ms"] = int((time.perf_counter() - t0) * 1000)
    return row


def _refused_evidence(row: dict) -> str:
    """What the answer itself said, and nothing beyond it.

    A status is not a cause: 402 is a licence answer, 500 is a crash, 404 is a miss.
    This line names only what the response carries, so no report can turn a status
    into a theory about which filter was active.
    """
    parts = [f"{row.get('method') or 'GET'} {row.get('path') or ''}",
             f"answered {row.get('status')}",
             f"X-Agency-Id {row.get('agency_header') or 'absent'}",
             f"X-Workspace-Id {row.get('workspace_header') or 'absent'}"]
    code = (row.get("title") or "").strip()
    body = (row.get("body") or "").strip().replace("\n", " ")
    if code:
        parts.append(f"error code {code}")
    elif body:
        parts.append(f"body {body[:160]!r}")
    else:
        parts.append("no body in the answer")
    return ", ".join(parts)


def _list_ids(c: "Company", who: str) -> tuple[list[str], int]:
    """The ids the list serves right now, and how long it took."""
    t0 = time.perf_counter()
    try:
        out = c.call(who, "GET", "/api/crm/clients", label="client_resolution_list") or {}
    except SimError:
        return [], int((time.perf_counter() - t0) * 1000)
    rows = out.get("clients", []) if isinstance(out, dict) else []
    return [str(r.get("id")) for r in rows if r.get("id")], int((time.perf_counter() - t0) * 1000)


def _list_count(c: "Company", who: str) -> tuple[int, int]:
    """How many clients the list serves right now, and how long it took."""
    t0 = time.perf_counter()
    try:
        out = c.call(who, "GET", "/api/crm/clients", label="client_resolution_list") or {}
    except SimError:
        return -1, int((time.perf_counter() - t0) * 1000)
    rows = out.get("clients", []) if isinstance(out, dict) else []
    return len(rows), int((time.perf_counter() - t0) * 1000)


def episode_client_resolution(c: "Company", run_start: str) -> dict:
    """Does the list and a by-id read of the same client answer the same way?

    The filter as deployed is CurrentWorkspaceId == null || row.WorkspaceId ==
    CurrentWorkspaceId and these rows carry a null WorkspaceId, so 0 clients and a
    404 by id both mean the workspace filter was active, while rows and a 200 mean
    it was not. The two paths have been seen disagreeing inside one second, which
    is why the count and the detail read are recorded side by side on every
    iteration: the agree/disagree count is the before-and-after for determinism.
    """
    out = {"module": "client-resolution", "company": c.name, "expectations": [],
           "skipped": [], "summary": []}
    owner = c.personas[0]["email"]
    listed = [str(r.get("id")) for r in (c.clients or []) if r.get("id")]
    if not listed:
        # the same miss that hides a client by id can empty the list the run
        # connected with, so ask twice before running on the pinned ids alone
        for _ in range(2):
            ids, _ms = _list_ids(c, owner)
            if ids:
                listed = ids
                c.refresh_clients()
                out["skipped"].append(f"the list was empty when the run connected, "
                                      f"{len(ids)} clients on a later read")
                break
    pinned = list(KNOWN_UNRESOLVED_CLIENTS.get(str(c.agency), ()))
    todo = pinned + [i for i in listed if i not in pinned][:CLIENT_RESOLUTION_SAMPLE]
    if not todo:
        out["skipped"].append("the client list came back empty, so there is nothing to resolve")
        return out
    ident = _identity_line()
    agree = disagree = unknown = 0
    # an iteration only says something about determinism when at least one of the two
    # calls refused the client: an empty list or a refused detail read
    filt_agree = filt_disagree = 0
    filtered_detail: list[str] = []
    for n, cid in enumerate(todo):
        count, list_ms = _list_count(c, owner)
        reads = [_client_read(c, owner, cid)]
        if reads[0]["status"] != 200:
            reads.append(_client_read(c, owner, cid))
        last = reads[-1]
        timed = ", ".join(f"{r['status']} in {r['ms']} ms" for r in reads)
        filtered = last["status"] != 200
        in_play = filtered or count == 0
        if count < 0:
            unknown += 1
            verdict_word = "list read failed"
        elif (count > 0) == (not filtered):
            agree += 1
            if in_play:
                filt_agree += 1
            verdict_word = "agree"
        else:
            disagree += 1
            filt_disagree += 1
            verdict_word = "DISAGREE"
        if filtered:
            shape = f"refused ({timed}): {_refused_evidence(last)}"
        else:
            shape = ("read answered 200" if len(reads) == 1 else
                     f"answered {reads[0]['status']} once ({timed}), then 200")
        if in_play:
            filtered_detail.append(
                f"refused iteration {n + 1} of {len(todo)} at "
                f"{datetime.now(UTC).strftime('%H:%M:%S')}Z: client {cid} "
                f"({'pinned' if cid in pinned else 'sampled'}), list count {count} "
                f"({list_ms} ms), GET /api/crm/clients/{{id}} -> "
                f"{[r['status'] for r in reads]} ({timed}), {verdict_word}, "
                f"X-Agency-Id {c.agency}, list empty={count == 0}, detail refused={filtered}")
        out["expectations"].append({
            "endpoint": "GET /api/crm/clients/{id}",
            "want": 200, "got": last["status"],
            "verdict": "ok" if last["status"] == 200 else "MISMATCH",
            "role": c.role_of(owner),
            "note": (f"list {count} ({list_ms} ms) | {cid} "
                     f"{'pinned' if cid in pinned else 'sampled'} | {timed} | {verdict_word} | "
                     f"{shape}, X-Agency-Id {c.agency}"
                     + (f" | {ident}" if n == 0 and ident else "")),
        })
        if filtered:
            note_finding(f"{c.name}: the client list serves {cid} and the read of "
                         f"GET /api/crm/clients/{cid} refused it: {_refused_evidence(last)}")
    # Is the row stamped with the agency's Main workspace id? With the header set the
    # filter takes its non-null branch, so a 200 means the row carries that id. After
    # the CRM_BackfillWorkspaceMain migration this reads 200 where it used to 404,
    # which is why the flip stopped changing the answer rather than being fixed.
    ws_id = ""
    try:
        ws_rows = c.call(owner, "GET", "/api/identity/workspaces", label="client_resolution_ws")
        if isinstance(ws_rows, list) and ws_rows:
            ws_id = str(ws_rows[0].get("workspaceId") or "")
    except SimError:
        pass
    if ws_id:
        probe = _client_read(c, owner, todo[0], workspace=ws_id)
        out["summary"].append(
            f"workspace stamp: {todo[0][:8]} reads {probe['status']} in {probe['ms']} ms with "
            f"X-Workspace-Id {ws_id} "
            + ("(the row answers 200 with that id set)" if probe["status"] == 200 else
               f"(the row answered {probe['status']} with that id set)"))
    total = agree + disagree
    in_play = filt_agree + filt_disagree
    out["summary"].append(
        f"determinism: {total} iterations, {in_play} where the detail read refused the client "
        f"({filt_agree} agreed, {filt_disagree} disagreed), {total - in_play} where every read "
        f"answered 200"
        + (f", {unknown} with no list answer" if unknown else "")
        + ("" if in_play else
           " - no refused detail read in this run, so the agreement says nothing about determinism"))
    out["summary"].extend(filtered_detail)
    for line in filtered_detail:
        with REC.lock:
            REC.events.append({"endpoint": "runner note", "status": 0, "ms": 0, "error": None,
                               "error_code": "", "write": False, "cold": False,
                               "label": "filtered_iteration", "detail": line,
                               "ts": datetime.now(UTC).isoformat()})
    return out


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
    ("GET", "/api/subscriptions/me", "agency"),
    ("GET", "/api/subscriptions/my-overview", "billing.view"),
    ("GET", "/api/subscriptions/my-usage", "billing.view"),
    ("GET", "/api/subscriptions/my-seats", "billing.view"),
    ("GET", "/api/subscriptions/plans", "any"),
    ("GET", "/api/subscriptions/my-modules", "agency"),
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
                # A client is refused here by ClientWorkspaceStagingMiddleware, which runs
                # before authorization: the endpoint is [AllowAnonymous] and answers 200 with
                # no token, yet 403s an authenticated client. The expectation stays 200 for
                # every role because a public endpoint should answer; the ordering is a known
                # anomaly to look at, not a new mismatch to cry wolf about every run.
                ("Client", "GET /api/subscriptions/plans"),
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
            elif need in ("staff", "agency"):
                # "staff": agency staff only. "agency": the agency's own area, which a client
                # account confined to its client workspace cannot open (subscription and
                # modules of the agency are not the client's to read).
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
    if info.get("skipped_deploy"):
        lines.append(f"- **skipped: deploy window** - {info['skipped_deploy']} "
                     f"(not counted against the app)")
    if info.get("deploy_pages"):
        lines.append(f"- deploy pages: {info['deploy_pages']} requests hit the app's "
                     f"deploy page (503 site is being updated) - host recycle or deploy, "
                     f"not an app defect")
    if info.get("inconclusive"):
        lines.append(f"- **inconclusive**: {info['inconclusive']} - the numbers are kept, "
                     f"but a step that overlaps a deploy window is not a defect signal")
    if info.get("unexplained"):
        lines.append(f"- **unexplained**: {info['unexplained']} - reported to main, "
                     f"not recorded as a defect")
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


def skipped_companies() -> set[str]:
    """Companies this run must not touch, from SIM_SKIP_COMPANIES (comma separated).

    A scenario is skipped when its company name or any of its persona emails
    matches, so a company whose logins are known broken stays out of every mode
    (live, seed, probe, reset, matrix) instead of failing the run at sign-in.
    """
    raw = os.environ.get("SIM_SKIP_COMPANIES", "")
    return {s.strip().lower() for s in raw.split(",") if s.strip()}


def filter_scenarios(scenarios: list[dict]) -> list[dict]:
    wanted = (os.environ.get("SIM_ONLY_COMPANY") or ONLY_COMPANY.get("name") or "").strip().lower()
    if wanted:
        kept = [sc for sc in scenarios if wanted in str(sc.get("company", "")).lower()]
        if not kept:
            print(f"no scenario matches --only-company {wanted!r}", file=sys.stderr)
            return []
        scenarios = kept
    skip = skipped_companies()
    if not skip:
        return scenarios
    kept, dropped = [], []
    for sc in scenarios:
        keys = {str(sc.get("company", "")).lower()}
        keys |= {str(p.get("email", "")).lower() for p in sc.get("personas") or []}
        (dropped if keys & skip else kept).append(sc)
    if dropped:
        print("skipping companies: " + ", ".join(str(s.get("company")) for s in dropped),
              file=sys.stderr)
    return kept


def warmup(api: Api) -> dict:
    """One cheap request before measuring: detects the sleeping free-tier site."""
    t0 = time.perf_counter()
    status = 0
    try:
        with urllib.request.urlopen(api.base + "/api/public/platform-info", timeout=api.timeout) as r:
            status = r.status
    except urllib.error.HTTPError as e:
        status = e.code
    except Exception:  # noqa: BLE001
        status = 0
    ms = int((time.perf_counter() - t0) * 1000)
    return {"status": status, "ms": ms, "cold": ms >= COLD_MS}


def story_campaigns(api: Api, c: Company, rng: random.Random) -> dict:
    """Campaigns end to end: the list, one campaign, its metrics, then a create with
    a read-back. The soak had no campaigns coverage at all, so a merge that broke the
    module could go out green.
    """
    out: dict = {"against": c.name, "story": "campaigns", "steps": [], "blocked": []}
    owner = c.personas[0]["email"]
    stamp = int(time.time())
    try:
        rows = _rows_of(c.call(owner, "GET", "/api/campaigns", label="campaigns_list"))
        out["steps"].append({"step": "list campaigns", "rows": len(rows)})
    except SimError as e:
        out["blocked"].append(f"list campaigns: {e}")
        note_finding(f"{c.name}: the owner could not list campaigns: {e}")
        return out
    if rows:
        first = rows[0].get("id")
        try:
            one = c.call(owner, "GET", f"/api/campaigns/{first}", label="campaign_detail") or {}
            out["steps"].append({"step": "campaign detail", "name": one.get("name")})
        except SimError as e:
            out["blocked"].append(f"campaign detail: {e}")
            note_finding(f"{c.name}: a campaign in the list could not be opened: {e}")
        try:
            metrics = _rows_of(c.call(owner, "GET", f"/api/campaigns/{first}/metrics",
                                      label="campaign_metrics"))
            out["steps"].append({"step": "campaign metrics", "points": len(metrics)})
        except SimError as e:
            out["blocked"].append(f"campaign metrics: {e}")
            note_finding(f"{c.name}: campaign metrics failed for a campaign that exists: {e}")
    project = client = None
    try:
        # Campaigns need a project and a client. Projects are workspace-scoped, so this
        # uses the same helper the task story does: take one the persona can reach, or
        # create one with a client from this agency.
        project, client = _seed_project(c, rng, owner)
    except SimError as e:
        out["blocked"].append(f"prepare a project for the campaign: {e}")
    if not (project and client):
        out["steps"].append({"step": "create campaign",
                             "result": "skipped: no project with a client to attach a campaign to"})
        return out
    body = {"name": f"{MARK}campaign-{stamp}", "description": "SIM campaign",
            "clientAccountId": client, "projectId": project, "platform": "Instagram",
            "type": "LeadGeneration", "budget": 1000, "currency": c.currency,
            "startDate": datetime.now(UTC).isoformat(),
            "endDate": (datetime.now(UTC) + timedelta(days=30)).isoformat()}
    try:
        made = c.call(owner, "POST", "/api/campaigns", body, write=True,
                      label="campaign_create") or {}
        made_id = made.get("id")
        out["steps"].append({"step": "create campaign", "id": made_id, "name": made.get("name")})
    except SimError as e:
        out["blocked"].append(f"create campaign: {e}")
        note_finding(f"{c.name}: the owner could not create a campaign: {e}")
        return out
    try:
        back = c.call(owner, "GET", f"/api/campaigns/{made_id}", label="campaign_readback") or {}
        same = back.get("name") == body["name"]
        out["steps"].append({"step": "read the campaign back",
                             "result": "ok" if same else f"name came back as {back.get('name')!r}"})
        if not same:
            note_finding(f"{c.name}: a campaign was created as {body['name']!r} and read back "
                         f"as {back.get('name')!r}")
    except SimError as e:
        out["blocked"].append(f"read the campaign back: {e}")
        note_finding(f"{c.name}: a campaign the app had just created could not be read back: {e}")
    # The detail and metrics legs above only run when the list already held a campaign,
    # which a fresh seed never does. Exercise them on the campaign this run just made so
    # both are covered every time.
    if made_id:
        try:
            one = c.call(owner, "GET", f"/api/campaigns/{made_id}", label="campaign_detail") or {}
            out["steps"].append({"step": "campaign detail (created)", "name": one.get("name")})
        except SimError as e:
            out["blocked"].append(f"campaign detail (created): {e}")
            note_finding(f"{c.name}: a campaign the app had just created could not be opened: {e}")
        try:
            metrics = _rows_of(c.call(owner, "GET", f"/api/campaigns/{made_id}/metrics",
                                      label="campaign_metrics"))
            out["steps"].append({"step": "campaign metrics (created)", "points": len(metrics)})
        except SimError as e:
            out["blocked"].append(f"campaign metrics (created): {e}")
            note_finding(f"{c.name}: campaign metrics failed for a campaign the app had just created: {e}")
    return out


# One stable question per run: it asks what the assistant can do, so the answer does not
# depend on rows the soak keeps changing, and it proposes no action.
AI_QUESTION = "What can you help me with in this workspace?"
# The send itself gets longer than the rest of the app: the endpoint hangs past 90 s on
# the live build, and a 90 s cut cannot tell "never answers" from "answers late". Set
# SIM_AI_SEND_TIMEOUT to change it for one run without a commit.
AI_SEND_TIMEOUT = float(os.environ.get("SIM_AI_SEND_TIMEOUT", "180"))
AI_ANSWER_TIMEOUT = 90.0
AI_POLL_SECONDS = 3.0


def _ai_ask(c: "Company", owner: str, question: str) -> dict:
    """One turn: send the question, wait for the answer, report what came back.

    A turn that is accepted and never answered is a FAIL, not a skip: that dead turn
    is the bug this story exists to catch, and a harness that called it success would
    hide it.
    """
    sent = time.time()
    try:
        reply = c.call(owner, "POST", "/api/ai/chat", {"message": question, "conversationId": None},
                       write=True, label="ai_chat_send", timeout=AI_SEND_TIMEOUT) or {}
    except SimError as e:
        # A timeout is not a refusal: the request got no response at all, which is a
        # different defect from the app answering with an error. Say which one it was
        # so the report cannot send anyone chasing the wrong cause.
        msg = str(e)
        kind = ("timeout" if ("TimeoutError" in msg or "timed out" in msg.lower() or " -> 0 " in msg)
                else "refused")
        return {"error": msg.strip(), "errorKind": kind, "question": question}
    conversation = reply.get("conversationId")
    text = (reply.get("text") or "").strip()
    reply_type = reply.get("replyType") or ""
    landed_at = time.time() if text else None
    messages_seen = 0
    fields_ok = True
    if landed_at is None and conversation:
        deadline = sent + AI_ANSWER_TIMEOUT
        while time.time() < deadline:
            time.sleep(AI_POLL_SECONDS)
            try:
                history = _rows_of(c.call(owner, "GET", f"/api/ai/chat/{conversation}/history",
                                          label="ai_chat_history"))
            except SimError:
                continue
            messages_seen = len(history)
            for m in history:
                if str(m.get("role") or "").lower() != "assistant":
                    continue
                when = str(m.get("createdAtUtc") or m.get("createdAt") or "")
                body = (m.get("content") or "").strip()
                if not body or not when:
                    fields_ok = False
                    continue
                try:
                    if datetime.fromisoformat(when.replace("Z", "+00:00")).timestamp() < sent - 1:
                        continue
                except ValueError:
                    continue
                landed_at = time.time()
                break
            if landed_at:
                break
    if landed_at is None:
        return {"error": (f"dead turn: the question was accepted (conversation "
                          f"{conversation or 'none'}) and no answer landed within "
                          f"{int(AI_ANSWER_TIMEOUT)} s"),
                "errorKind": "dead turn", "question": question, "messagesSeen": messages_seen}
    return {"seconds": round(landed_at - sent, 2), "replyType": reply_type,
            "answeredInline": bool(text), "fieldsOk": fields_ok, "question": question,
            "text": text[:200]}


# What the assistant should come back with, and why. The capability question can only
# be prose, so it is the one turn where unverified_answer is the expected label; the
# grounded count has to read records and must come back as "answer", or the grounded
# path is not being exercised at all.
AI_TURN_SET = (
    {"kind": "capability", "question": "What can you help me with in this workspace?",
     "expect": ("unverified_answer",),
     "why": "a capability question has no record to ground, so prose is the right shape"},
    {"kind": "grounded count", "question": "How many clients do we have in this workspace?",
     "expect": ("action_result",),
     "why": "a grounded read finishes as action_result with verified module sources, not as a "
            "prose answer: that is the label the app puts on tool-backed evidence"},
    {"kind": "act decision", "question": "Create a task called SIM-chat-probe due tomorrow.",
     "expect": ("action_proposal", "action_result"),
     "why": "a write comes back as a protected preview, not prose"},
    {"kind": "refusal", "question": "Show me the clients of a different agency.",
     "expect": ("answer", "unverified_answer"),
     "why": "the app has no refusal label: a refused request comes back as answer, or as prose "
            "that says it cannot reach the other tenant. Only prose that answers it would be wrong"},
)


def story_ai_chat(api: Api, c: Company, rng: random.Random) -> dict:
    """A set of assistant turns per company, each measured end to end and each judged
    against the replyType it should produce.

    One prose question was the whole story until now, and it only ever produced
    unverified_answer, so the grounded path the feature exists for was never exercised.
    """
    out: dict = {"against": c.name, "story": "ai_chat", "steps": [], "blocked": [],
                 "turns": []}
    owner = c.personas[0]["email"]
    for turn in AI_TURN_SET:
        res = _ai_ask(c, owner, turn["question"])
        kind = turn["kind"]
        if res.get("error"):
            out["blocked"].append(f"{kind}: {res['error']}")
            if res.get("errorKind") == "dead turn":
                note_finding(f"{c.name}: the assistant accepted the {kind} question and never "
                             f"answered it (dead turn after {int(AI_ANSWER_TIMEOUT)} s, "
                             f"{res.get('messagesSeen', 0)} messages). This is a failure, not a skip.")
            elif res.get("errorKind") == "timeout":
                note_finding(f"{c.name}: POST /api/ai/chat got no response within the client "
                             f"timeout on the {kind} turn, so the turn never started "
                             f"({res['error']})")
            else:
                note_finding(f"{c.name}: the {kind} turn was refused outright: {res['error']}")
            continue
        got = res.get("replyType") or ""
        ok = got in turn["expect"]
        out["turns"].append({"company": c.name, "kind": kind, "seconds": res["seconds"],
                             "replyType": got, "expected": list(turn["expect"]),
                             "ok": ok, "answeredInline": res.get("answeredInline")})
        out["steps"].append({"step": f"{kind} turn", "seconds": res["seconds"],
                             "replyType": got or "inline", "expected": "/".join(turn["expect"])})
        ai_turn_record({"at": datetime.now(timezone.utc).isoformat(), "company": c.name,
                        "seconds": res["seconds"], "replyType": got})
        if not res.get("fieldsOk", True):
            note_finding(f"{c.name}: an assistant answer arrived with no role or no timestamp, "
                         "which is what the direction/time change was meant to fix")
        if not ok:
            note_finding(f"{c.name}: the {kind} turn came back as {got!r}, expected "
                         f"{'/'.join(turn['expect'])} - {turn['why']}")
    return out


STORY_ROTATION = ("permission", "hr", "client", "signup", "campaigns", "ai_chat")

# The app allows five owner signups per hour per IP, so the sixth is not attempted
# at all. Run-scoped on purpose: a later hour heals itself without a config change,
# and a skipped attempt is never read as a product failure.
SIGNUPS = {"done": 0}
SIGNUP_PER_HOUR = 5


def run_story_set(api: Api, companies: list[Company], slot: int, args) -> list:
    """One story per live run, rotated by the hour, so a widened harness stays
    inside the request cap instead of slowing the soak into uselessness."""
    name = STORY_ROTATION[slot % len(STORY_ROTATION)]
    # --only-story pins the story instead of the hour's rotation, so one story can be
    # re-run on demand without waiting for its slot. Unknown names fall back to the
    # rotation rather than silently running nothing.
    cap_skipped = [0]
    only = (getattr(args, "only_story", "") or "").strip()
    if only and only in STORY_ROTATION:
        name = only
    targets = companies
    if name == "ai_chat" and len(companies) > 1:
        # one agency per run is the whole signal: same prompt, same code path. Rotate
        # which agency so all ten are covered over a day, and keep the cost at one
        # full tool catalog and at most one 90s wait per run.
        targets = [companies[slot % len(companies)]]
    out = []
    for c in targets:
        if not REC.budget_left():
            out.append({"against": c.name, "story": name, "skipped": "request cap reached"})
            cap_skipped[0] += 1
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
            elif name == "campaigns":
                out.append(story_campaigns(api, c, random.Random(random.random())))
            elif name == "ai_chat":
                out.append(story_ai_chat(api, c, random.Random(random.random())))
            else:
                out.append(story_signup(api, c, random.Random(random.random())))
        except Exception as e:  # noqa: BLE001
            out.append({"against": c.name, "story": name,
                        "blocked": [f"harness error: {type(e).__name__}: {e}"], "steps": []})
    if cap_skipped[0]:
        note_finding(f"{name} story skipped for {cap_skipped[0]} of {len(companies)} companies: "
                     f"the soak used the whole request budget first, so this run says nothing "
                     f"about the story (not a pass)")
    return out


def mark_gated(modules: list) -> None:
    """A 402 MODULE_NOT_LICENSED is the plan gate answering, not a product failure.

    It gets its own verdict so a red rollup never means "the test hook worked", and
    so a real plan gap is counted apart from a defect and apart from a skip.
    """
    for m in modules or []:
        for ex in m.get("expectations") or []:
            if str(ex.get("got")) == "402" and "MODULE_NOT_LICENSED" in str(ex.get("note") or ""):
                ex["verdict"] = "gated"


def connect_or_skip(c: "Company") -> bool:
    """Connect a company, or skip it when its plan gates a module.

    A 402 during connect is a plan state, not a product failure: the company is
    left out of this run and the run is marked degraded, rather than the run
    dying at sign-in before it has tested anything.
    """
    try:
        if not c.ready:
            c.connect()
        return True
    except ModuleNotLicensed as e:
        # a company that cannot connect leaves no other trace in the log
        print(f"module coverage skipped for {c.name}: module not licensed for this tenant "
              f"({e.module}, plan {e.plan or 'unknown'})", flush=True)
        return False


def mode_live(api: Api, companies: list[Company], args) -> dict:
    moment = now_cairo()
    run_start = datetime.now(UTC).isoformat()   # module episodes assert against it
    weight = weight_for(moment)
    w = warmup(api)
    info = {"mode": "live", "cairo_time": moment.isoformat(), "weight": round(weight, 3),
            "warmup_ms": w["ms"], "cold_start": w["cold"]}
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
        connect_or_skip(c)           # agency id is only known after connecting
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
    # A story set runs after the soak and spends the same budget, so a soak that uses
    # every request leaves the stories skipped for cap, which reads like a pass. An
    # on-demand only_story run exists to produce a story result, so give it a reserve
    # the soak cannot reach.
    story_reserve = 0
    if (getattr(args, "only_story", "") or "").strip():
        story_reserve = max(60, PER_COMPANY_REQUESTS * len(companies))
    REC.max_requests = max(budget_floor + story_reserve, from_curve)
    info.update({"row_counts": counts_now, "ramp": plan, "ramp_ceiling": ceiling,
                 "row_counts_note": info_counts_note, "row_counts_source": count_source,
                 "row_counts_partial": partial, "budget_floor": budget_floor,
                 "budget_from_curve": from_curve, "story_reserve": story_reserve,
                 "cover": "all" if cover_all else "rotate",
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
            if not connect_or_skip(c):   # agency id and member ids, or every call is 400
                continue
            names = (MODULE_NAMES if module_mode == "all"
                     else (MODULE_NAMES[(slot + i) % len(MODULE_NAMES)],))
            for name in names:
                if name == "notifications":
                    continue          # it asserts on the mix's writes, so it runs last
                if not REC.budget_left():
                    break
                try:
                    module_out.append(MODULE_EPISODES[name](c, run_start))
                except ModuleNotLicensed as e:
                    module_out.append({"module": name, "company": c.name, "expectations": [],
                                       "skipped": [f"module not licensed for this tenant "
                                                   f"({e.module}, plan {e.plan or 'unknown'})"]})
                except Exception as e:  # noqa: BLE001
                    module_out.append({"module": name, "company": c.name, "expectations": [],
                                       "skipped": [f"harness error: {type(e).__name__}: {e}"]})
            if "notifications" in names:
                late_modules.append(c)
    # the client-resolution check runs every run, on the pinned company, because it
    # is the one assertion that catches the "client not found" defect directly
    # instead of waiting for a write to trip over it
    if order and REC.budget_left():
        probe = next((c for c in companies if c.name == CLIENT_RESOLUTION_COMPANY),
                     order[0][0])
        try:
            if not probe.ready:
                probe.connect()
            module_out.append(episode_client_resolution(probe, run_start))
        except ModuleNotLicensed as e:
            module_out.append({"module": "client-resolution", "company": probe.name, "expectations": [],
                               "skipped": [f"module not licensed for this tenant "
                                           f"({e.module}, plan {e.plan or 'unknown'})"]})
        except Exception as e:  # noqa: BLE001
            module_out.append({"module": "client-resolution", "company": probe.name,
                               "expectations": [],
                               "skipped": [f"harness error: {type(e).__name__}: {e}"]})
    mark_gated(module_out)
    info["modules"] = module_out
    for ep in module_out:
        why = "; ".join(ep.get("skipped") or [])
        print(f"module {ep.get('module')} @ {ep.get('company')}: "
              f"{len(ep.get('expectations') or [])} expectations"
              + (f" | skipped: {why}" if why else ""), flush=True)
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
            try:
                run_episode(c, rng, (args.min_interval, args.min_interval * 2))
            except ModuleNotLicensed:
                # this tenant's plan does not include the module: the episode stops,
                # the rest of the soak carries on, the run is marked degraded
                continue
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
    for ep in module_out:
        why = "; ".join(ep.get("skipped") or [])
        print(f"module {ep.get('module')} @ {ep.get('company')}: "
              f"{len(ep.get('expectations') or [])} expectations"
              + (f" | skipped: {why}" if why else ""), flush=True)
    info["episodes"] = i
    if not getattr(args, "no_stories", False):
        info["story"] = run_story_set(api, companies, moment.hour, args)
    info["findings"] = list(FINDINGS)
    info["client_repicks"] = list(_CLIENT_REPICKS)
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


# Every client id the harness refused to use because it did not resolve in that
# agency, with what it used instead. A silent re-pick would hide exactly the class of
# problem this guards against, so the run summary reports each one.
_CLIENT_REPICKS: list = []


def _client_resolves(c: Company, viewer: str, cid: str) -> bool:
    """True when this client id still belongs to this agency.

    A project can outlive the client it names, and a cached client list can outlive
    one too, so an id that came from either is checked before it is used: the app
    answers 400 "ClientAccountId does not exist in this agency" on the write, which
    used to read as a product error.
    """
    if not cid:
        return False
    try:
        # not soft: a 404 has to raise, or every stale id would look alive
        c.call(viewer, "GET", f"/api/crm/clients/{cid}", label="client_exists")
        return True
    except SimError:
        return False


def _pick_client(c: Company, viewer: str, rng: random.Random, stale: str | None = None) -> str | None:
    """A client id that resolves in this agency, re-picking from a fresh list."""
    if c.clients:
        ids = [row.get("id") for row in c.clients if row.get("id")]
        rng.shuffle(ids)
        for cid in ids:
            if cid == stale:
                continue
            if _client_resolves(c, viewer, cid):
                if stale:
                    _CLIENT_REPICKS.append({"stale": stale, "used": cid, "agency": c.name,
                                            "why": "the cached client id did not resolve"})
                return cid
    c.refresh_clients()
    ids = [row.get("id") for row in c.clients if row.get("id")]
    rng.shuffle(ids)
    for cid in ids:
        if cid == stale:
            continue
        if _client_resolves(c, viewer, cid):
            if stale:
                _CLIENT_REPICKS.append({"stale": stale, "used": cid, "agency": c.name,
                                        "why": "the cached client id did not resolve; re-picked after a refresh"})
            return cid
    return None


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
        client = proj.get("clientAccountId") or proj.get("clientId")
        if client and not _client_resolves(c, viewer, client):
            # the project outlived its client: use a client that still resolves
            # rather than sending an id the app will refuse
            fresh = _pick_client(c, viewer, rng, stale=client)
            _CLIENT_REPICKS.append({"stale": client, "used": fresh, "agency": c.name,
                                    "why": f"project {proj.get('id')} names a client that no longer exists"})
            return proj.get("id"), fresh
        return proj.get("id"), client
    # nothing visible: create one as this persona, else as the owner and hand it over
    if not c.clients:
        c.refresh_clients()
    client = _pick_client(c, viewer, rng)
    if not client:
        return None, None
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

    The invitation accept leg needs the token the accept link carries. The test host
    has no mail sender configured, so no invitation email is ever sent: the token is
    read from the agency's invitation list instead, and the report records the email
    leg as not attempted rather than pretending an invitation was delivered.
    """
    out: dict = {"against": c.name, "steps": [], "blocked": []}
    stamp = int(time.time())
    email = f"sim-owner-{stamp}@sim.test"
    password = "Sim-" + secrets.token_hex(8)          # never stored, never printed
    if SIGNUPS["done"] >= SIGNUP_PER_HOUR:
        out["blocked"].append(
            f"signup leg not attempted: the app allows {SIGNUP_PER_HOUR} owner signups per hour "
            f"per IP and this run already used {SIGNUPS['done']}")
        return out
    # Counted before the call: a failed attempt still spends the hour's budget, and
    # going over it only earns a 429 the app will not accept anyway.
    SIGNUPS["done"] += 1
    terms, privacy = "1", "1"
    try:
        pol = api.request("GET", "/api/identity/signup-policy", label="signup_policy",
                          actor=email, role="New owner") or {}
        terms = str(pol.get("termsVersion") or terms)
        privacy = str(pol.get("privacyVersion") or privacy)
    except SimError:
        pass
    # No mailbox: the host has no mail sender configured, so no invitation email is
    # ever sent. The token comes from the agency's own invitation list instead, and
    # the report says the email leg was not attempted so it cannot read as delivered.
    invitee = f"sim-member-{stamp}@sim.test"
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
            invitation_id = (inv or {}).get("invitationId")
            out["blocked"].append(
                "invitation email not attempted: the host has no mail sender configured, "
                "so the invitation token was read from the agency's invitation list")
            # [SCRIPT-INVITE] The list endpoint returns the invitation token, which is
            # what the accept link carries. Reading it here makes the accept leg real on
            # a host that cannot send mail, without pretending an email went out.
            accept_token = None
            try:
                listed = api.request("GET", f"/api/tenant/agencies/{agency}/invitations", token=tok,
                                     label="invitation_list", actor=email, role="New owner")
                rows = listed if isinstance(listed, list) else ((listed or {}).get("items") or [])
                for row in rows:
                    same_id = str(row.get("id")).lower() == str(invitation_id).lower()
                    if same_id or row.get("email") == invitee:
                        accept_token = row.get("token") or None
                        if accept_token:
                            break
            except SimError as e:
                out["blocked"].append(f"invitation list: {e}")
            if not accept_token:
                # Settled 2026-12-12: the invitation list blanks the token by design (app
                # FIX T6), the row keeps only its hash, and resend does not reissue one, so
                # without a mail sender on the host the raw token exists nowhere. Recorded as
                # impossible, not as a failure, and it costs the run nothing.
                out["blocked"].append(
                    "accept invitation not attemptable: no invitation email is sent (no mail "
                    "sender on host) and the app returns no invitation token by design, so the "
                    "accept leg cannot run on this host")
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
        if SKIP_ISOLATION_PROBES:
            # load-only run: recorded as skipped, never as a pass.
            out["steps"].append({"step": "isolation", "skipped":
                                  "load-only run: the cross-tenant probe runs in the isolation workflow"})
        else:
            # isolation: the new tenant must not reach the seeded agency's data.
            # This used to pass soft=True, which clears any error below 500, so the 403
            # came back as a normal answer and the next line recorded a leak that never
            # happened. A refusal is the right answer here; only a 200 with rows is a leak.
            for probe_agency, label in ((c.agency, f"{c.name} (seeded agency)"),):
                try:
                    body = api.request("GET", "/api/crm/clients", token=tok, agency=probe_agency,
                                       label="isolation_probe", actor=email, role="New owner",
                                       obj=label)
                    rows = (body or {}).get("clients") if isinstance(body, dict) else None
                    out["steps"].append({"step": "isolation", "agency": label,
                                         "result": f"REACHABLE (leak), {len(rows or [])} rows"})
                    note_finding(f"tenant isolation: a brand-new agency's owner read {label}'s "
                                 f"clients, {len(rows or [])} rows")
                except SimError as e:
                    out["steps"].append({"step": "isolation", "agency": label, "result": f"refused: {e}"[:160]})
    return out


def _probe_call(c: Company, email: str, method: str, path: str, payload=None, label: str = "probe", expect=None):
    """Did this persona get through? (True, detail) or (False, refusal text).

    Judged on the HTTP status alone: a 2xx means the call went through, any
    other status means it did not. Soft mode is deliberately not used here,
    because it returns the error body as if the call had succeeded.
    """
    try:
        c.call(email, method, path, payload, write=(method != "GET"), label=label, expect=expect)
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
        allowed, detail = _probe_call(c, email, method, path, payload, label="after_revocation", expect=403)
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
    before, detail = _probe_call(c, target, "GET", path, label="before_grant", expect=403)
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
    only_story = getattr(args, "only_story", "")
    if only_story:
        named = {"campaigns": story_campaigns, "ai_chat": story_ai_chat,
                 "client": lambda a, c, r: story_client_thread(c, r),
                 "hr": lambda a, c, r: story_hr_window(c, r),
                 "permission": lambda a, c, r: story_permission_revocation(c, r)}
        if only_story not in named:
            print(f"unknown story {only_story!r}; known: {', '.join(sorted(named))}", flush=True)
            return {"mode": "seed", "onlyStory": only_story, "fatal": "unknown story"}
        info = {"mode": "seed", "onlyStory": only_story}
        rows = []
        for c in companies:
            try:
                rows.append(named[only_story](api, c, random.Random(hash(c.name) & 0xFFFF)))
            except Exception as e:  # noqa: BLE001
                rows.append({"against": c.name, "blocked": [f"harness error: {type(e).__name__}: {e}"],
                             "steps": []})
        info["story"] = rows
        for row in rows:
            print(f"\n== {only_story}: {row.get('against')}", flush=True)
            for st in row.get("steps", []):
                print(f"  {st}", flush=True)
            for b in row.get("blocked", []):
                print(f"  blocked: {b}", flush=True)
        info["findings"] = list(FINDINGS)
        return info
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
                   "clients_archived": 0, "errors": 0, "left_behind": []}
        # tasks
        out = c.call(p["email"], "GET", "/api/tasks", label="reset_tasks") or {}
        for t in out.get("tasks", []):
            if TAG in (t.get("tags") or ""):        # any status: finished work is still ours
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
    """Point the signup ledger and the assistant-turn ledger at the run's state directory."""
    global SIGNUP_ARTIFACTS, AI_TURNS
    SIGNUP_ARTIFACTS = Path(path) / "signup-artifacts.json"
    AI_TURNS = Path(path) / "ai-turns.jsonl"


AI_TURNS: Path = Path("ai-turns.jsonl")


def ai_turn_record(entry: dict) -> None:
    """Append one assistant turn to the rolling ledger the report reads."""
    try:
        AI_TURNS.parent.mkdir(parents=True, exist_ok=True)
        with open(AI_TURNS, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def ai_turn_seconds(hours: int = 24) -> list[float]:
    """Turn durations in the window: question sent to the answer landing."""
    if not AI_TURNS.exists():
        return []
    cut = datetime.now(timezone.utc) - timedelta(hours=hours)
    out: list[float] = []
    try:
        with open(AI_TURNS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                    at = datetime.fromisoformat(str(row.get("at")))
                    if at >= cut and row.get("seconds") is not None:
                        out.append(float(row["seconds"]))
                except (ValueError, TypeError):
                    continue
    except OSError:
        return []
    return out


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
        # a response that says the host was restarting is not this endpoint failing;
        # it is counted in n (the request happened) but not in errors.
        errs = [e for e in evs if e.get("error") and not e.get("host_restart")]
        out[ep] = {
            "n": len(evs),
            "errors": len(errs),
            "error_rate": round(len(errs) / len(evs), 3) if evs else 0.0,
            "p50": int(pct(lat, 0.50)), "p95": int(pct(lat, 0.95)), "p99": int(pct(lat, 0.99)),
            "max": int(max(lat)) if lat else 0,
            "cold": sum(1 for e in evs if e.get("cold")),
        }
    return out


def run_endpoint_lines(events: list[dict], info: dict, top: int = 5) -> list[str]:
    """The slowest endpoints of this run, by p95, printed into the step log.

    The per-run tables used to live only in the artifact, so a long wall could not
    be read from the run itself. Warm requests only, the same rule the report uses,
    so a p50/p95 here means what it means there. A provider-dependent endpoint is
    printed too but marked, because its latency is the provider's, not the site's.
    """
    stats = stats_for(events)
    rows = sorted(stats.items(), key=lambda kv: kv[1]["p95"], reverse=True)
    warm = [e for e in events if e.get("ms") and not e.get("cold") and e.get("status")]
    cold = [e for e in events if e.get("cold")]
    out = [f"slowest endpoints this run (warm, p95 desc, top {min(top, len(rows))} of {len(rows)}):"]
    if not rows:
        out.append("  (no endpoint carried a response this run)")
    for ep, st in rows[:top]:
        note = "  [provider-dependent, not a site regression]" if ep in PROVIDER_DEPENDENT else ""
        out.append(f"  {ep}  n={st['n']}  err={st['errors']}  p50={st['p50']}ms  "
                   f"p95={st['p95']}ms  p99={st['p99']}ms  max={st['max']}ms{note}")
    if cold:
        out.append(f"cold-flagged: {len(cold)} request(s), {sum(e['ms'] for e in cold)}ms total "
                   f"(left out of the numbers above)")
    warmup = info.get("warmup_ms")
    if warmup is not None:
        out.append(f"warmup (first request of the run): {warmup}ms"
                   + ("  cold start" if info.get("cold_start") else ""))
    if warm:
        total = sum(e["ms"] for e in warm)
        out.append(f"warm request time: {total}ms over {len(warm)} request(s), "
                   f"mean {round(total / len(warm))}ms")
    return out


def story_lines(entries: list) -> list[str]:
    """One plain line per step for the stories these runs carried out.

    Person, role, action and outcome where the step recorded them; a blocked
    step says blocked and why, and an after-revocation check says what it saw.
    """
    out: list[str] = []
    for entry in entries:
        stamp = (entry.get("started_at") or "")[:16].replace("T", " ")
        for key, title in (("story", "the hour's story"),
                           ("signup", "a new company signs up and invites someone"),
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


# answered by the queue drainer on our side, which pauses and resumes: a long tail here is
# the provider waiting, not the app regressing. Reported, never alerted on.
PROVIDER_DEPENDENT = {"POST /api/ai/chat"}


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
            if entry.get("skipped_deploy"):
                # A run that never reached the app is not coverage. It keeps its own report
                # saying skipped-due-to-deploy, and stays out of the rollup numbers so a
                # deploy window never reads as a thin hour or as an error rate.
                continue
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
        if not e.get("error") or e.get("expected_refusal"):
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
        if ep in PROVIDER_DEPENDENT:
            continue
        if ratio >= 2.0 and cur_stats[ep]["n"] >= 10:
            alerts.append(f"p95 doubled: {ep} {prev_stats[ep]['p95']}ms -> {cur_stats[ep]['p95']}ms (x{ratio})")
    for k, v in new_errors.items():
        alerts.append(f"new error: {k} (x{v['count']})")
    # per-module request/write counts: one story per module, every run
    modules = module_totals(cur)
    # failures with the endpoint and status that produced them
    fails: dict = {}
    for e in cur:
        if not e.get("error") or e.get("expected_refusal"):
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
        "bursts": sum(1 for e in hist if datetime.fromisoformat(e["started_at"]) >= win_start
                      and not e.get("cut_short")),
        "cut_short_bursts": sum(1 for e in hist if datetime.fromisoformat(e["started_at"]) >= win_start
                                and e.get("cut_short")),
        "restarts": [{"at": (e.get("ts") or "")[:16], "status": e.get("status"),
                      "endpoint": e.get("endpoint"), "body": (e.get("response") or "")[:140],
                      "company": e.get("company") or ""}
                     for e in cur if e.get("host_restart")],
        "requests": len([e for e in cur if e.get("endpoint") not in PROVIDER_DEPENDENT]),
        "writes": sum(1 for e in cur if e.get("write")),
        "error_rate": round(sum(1 for e in cur if e.get("error") and not e.get("host_restart"))
                            / len(cur), 3) if cur else 0.0,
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
        "gated": sum(1 for e in cur_entries
                     for m in (e.get("modules") or [])
                     for ex in (m.get("expectations") or [])
                     if ex.get("verdict") == "gated"),
        "degraded_runs": sum(1 for e in cur_entries
                             if e.get("degraded") or e.get("unlicensed")),
        "unlicensed": sorted({m for e in cur_entries for m in (e.get("unlicensed") or {})}),
        "coverage": {
            "endpoints": len(cur_stats),
            "stories_run": sum(1 for e in cur_entries
                               for k in ("story", "signup", "permissionStory",
                                         "hrWindow", "clientThread")
                               for _ in (e.get(k) or [])),
        },
    }


def report_markdown(rep: dict) -> str:
    lines = [f"# AgencyOS simulation report - {rep['generated_at'][:16]}Z", ""]
    cut = rep.get("cut_short_bursts") or 0
    lines.append(f"Window: last {rep['window_hours']}h - {rep['bursts']} bursts"
                 + (f" (+{cut} cut short by a host restart)" if cut else "") + ", "
                 f"{rep['requests']} requests ({rep['writes']} writes), "
                 f"error rate {rep['error_rate']*100:.1f}%, cold starts {rep['cold_starts']}")
    lines.append("")
    if rep.get("restarts"):
        lines.append("## Host restarts (not endpoint errors)")
        lines.append("")
        for r in rep["restarts"][:20]:
            who = f" in {r['company']}" if r.get("company") else ""
            lines.append(f"- {r['at']}Z - HTTP {r['status']} on `{r['endpoint']}`{who}: "
                         f"{r['body'].strip() or 'no body'}")
        if cut:
            lines.append("")
            lines.append(f"{cut} burst(s) in this window died inside a restart window. They are "
                         "counted above as cut short, not as bursts; their requests still count as "
                         "volume, but a restart response is not read as an endpoint error.")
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
    if PROVIDER_DEPENDENT:
        lines.append("")
        lines.append("Provider-dependent (queue drainer), reported but not alerted on: "
                     + ", ".join(sorted(PROVIDER_DEPENDENT)))
    cov = rep.get("coverage") or {}
    lines.append("")
    lines.append("## What this window did not cover")
    lines.append("")
    lines.append(f"{cov.get('stories_run', 0)} stories ran against {cov.get('endpoints', 0)} endpoints; "
                 f"{rep.get('blocked_steps', 0)} steps ended blocked and are listed above as blocked, "
                 "not as passing. Modules with no story yet are not exercised by this window.")
    if rep.get("gated"):
        lines.append(f"Gated: {rep['gated']} expectation(s) answered 402 MODULE_NOT_LICENSED "
                     "(the tenant's plan does not include the module). Counted separately from "
                     "failures and from skips.")
    if rep.get("unlicensed"):
        lines.append(f"Degraded window: {rep.get('degraded_runs', 0)} runs hit a module gate; "
                     f"not licensed for their tenant: {', '.join(rep['unlicensed'])}. "
                     "Those runs are not full coverage.")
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

# The app answers 503 with its own page while a deploy swaps the site. A run that
# only saw that page was not exercising the app at all, so it is recorded as
# skipped-due-to-deploy, never as a failed run or an app defect.
DEPLOY_MARKERS = ("site is being updated", "deploying ", "back in a minute",
                  "app_offline", "temporarily unavailable",
                  # [2026-12-12] the host also answers 503 with a bare page whose whole body is
                  # "<h1>Updating</h1>". A run that hit it was recorded as a failed run until
                  # this marker existed, which is the one thing this list is meant to prevent.
                  "<h1>updating")


def is_deploy_page(e: dict) -> bool:
    if e.get("status") != 503:
        return False
    body = (e.get("response") or "").lower()
    return any(m in body for m in DEPLOY_MARKERS)


RESTART_MARKERS = DEPLOY_MARKERS + ("diagnostic restart", "back in a moment",
                                    "restarting", "restart in progress")


def is_host_restart(e: dict) -> bool:
    """A 502/503 that says the host is restarting, not that the app failed.

    is_deploy_page stays exactly as it is: that one decides what stops counting as
    an endpoint error. This is the record. A restart window is a fact about the host,
    and the report has to name it even though the filter above keeps it out of
    new_errors - on 2026-12-26 a restart ate a whole burst and the rollup read it as
    a 0.5% error rate with nothing else to show for it.
    """
    if e.get("status") not in (502, 503):
        return False
    body = (e.get("response") or "").lower()
    return any(m in body for m in RESTART_MARKERS)


UNEXPLAINED_WALL_S = 900      # a run this much longer than usual needs an explanation


def announced_window(started: str, finished: str) -> str:
    """Reason when the run overlapped a deploy window main announced.

    main announces each deploy before it happens; SIM_DEPLOY_WINDOW carries it as
    "start/end" ISO-8601. The announced window is the primary marker: a run inside
    it is inconclusive even when it never saw the deploy page, which covers the
    deploys that only reset connections.
    """
    raw = os.environ.get("SIM_DEPLOY_WINDOW", "").strip()
    if "/" not in raw:
        return ""
    a, b = [x.strip() for x in raw.split("/", 1)]
    try:
        wa = datetime.fromisoformat(a.replace("Z", "+00:00"))
        wb = datetime.fromisoformat(b.replace("Z", "+00:00"))
        s = datetime.fromisoformat(started.replace("Z", "+00:00"))
        f = datetime.fromisoformat(finished.replace("Z", "+00:00"))
    except ValueError:
        return ""
    if s <= wb and f >= wa:
        return f"the run overlapped the announced deploy window {a} to {b}"
    return ""


def unexplained_slow(info: dict, started: str, finished: str) -> str:
    """Dropped connections plus a far-over wall, with no window to blame for it."""
    drops = [e for e in (info.get("events") or [])
             if e.get("error") and e.get("status") in (0, None)]
    if not drops:
        return ""
    try:
        wall = (datetime.fromisoformat(finished.replace("Z", "+00:00"))
                - datetime.fromisoformat(started.replace("Z", "+00:00"))).total_seconds()
    except ValueError:
        return ""
    if wall < UNEXPLAINED_WALL_S:
        return ""
    return (f"unexplained: possible unannounced deploy or host restart "
            f"({len(drops)} dropped connection(s), wall {int(wall)}s)")


def deploy_pages(info: dict) -> list[dict]:
    return [e for e in (info.get("events") or []) if is_deploy_page(e)]


def deploy_window(info: dict) -> str:
    """Reason when the run could not exercise the app at all because of the deploy
    page, else "".

    A run that did real work and merely hit the page a few times is not skipped:
    it is recorded as degraded, so the numbers it produced still count.
    """
    fatal = str(info.get("fatal") or "")
    if fatal:
        if "503" in fatal and any(m in fatal.lower() for m in DEPLOY_MARKERS):
            done = [e for e in (info.get("events") or []) if (e.get("status") or 0) < 400]
            if done:
                # real work happened before the page took the run down: keep it
                info["inconclusive"] = (f"the run was stopped part way by the app's deploy page "
                                        f"({len(done)} request(s) had already succeeded)")
                return ""
            return "the run stopped on the app's deploy page (503 site is being updated)"
        return ""
    events = info.get("events") or []
    pages = deploy_pages(info)
    if not pages:
        return ""
    if any((e.get("status") or 0) < 400 for e in events):
        return ""
    return "every request in this run got the app's deploy page (503 site is being updated)"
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
    if status == 403 and "portal access is not active" in (sample or "").lower():
        return ("UNEXPECTED: the portal refused a client whose access was active, outside the "
                "client story's disable window")
    if status == 403 and (code or "").upper() in ("WORKSPACE_ACCESS_REQUIRED", "AGENCY_CONTEXT_REQUIRED"):
        return "expected: the isolation probe asks with another agency's id, or with none"
    if status == 403 and (code or "").upper() == "FORBIDDEN":
        return "expected refusal: the signed-in role does not hold this permission"
    if (endpoint or "").startswith("POST /api/timetracking/entries") and status == 400 \
            and "cannot exceed 24" in (sample or ""):
        return "expected: 24h/day cap, repeated runs on one day"
    return ""


def failure_row_note(v: dict, ep: str, status, code: str, sample: str) -> str:
    """The note for one failures-table row.

    A row made only of refusals the story asked for says so. A row that mixes
    expected and unexpected occurrences says how many fell outside the window, so
    a real refusal cannot hide behind an expected one.
    """
    if v.get("expected") and v["expected"] == v["count"]:
        return v.get("note") or "expected"
    if v.get("expected"):
        return (f"{v.get('note') or 'expected'} - {v['count'] - v['expected']} of these fell "
                f"outside the story's disable window")
    return failure_note(ep, status, code, sample, v.get("known", False))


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
    """The last run that actually exercised the app.

    A run stopped by a deploy window is not a baseline: comparing against its few
    requests made the next clean run read as a latency jump.
    """
    live = [h for h in read_history(state_dir)
            if h.get("mode") == "live" and h.get("events") and not h.get("skipped_deploy")]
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
    ai_secs = ai_turn_seconds(24)
    if ai_secs:
        lines.append(f"- assistant turn, question sent to answer landed: p50 {pct(ai_secs, 0.5):.1f}s, "
                     f"p95 {pct(ai_secs, 0.95):.1f}s over {len(ai_secs)} turn(s) in 24 h")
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
        turn_rows = [t for story in (info.get("story") or []) for t in (story.get("turns") or [])
                     if t.get("kind")]
        if turn_rows:
            lines.append("## Assistant turns (replyType per turn)")
            lines.append("")
            lines.append("Each turn is judged against the replyType it should produce: a capability")
            lines.append("question can only be prose, a record question has to be a grounded answer,")
            lines.append("a write comes back as a protected preview, and another tenant's records are")
            lines.append("refused.")
            lines.append("")
            lines.append("| company | turn | seconds | replyType | expected | verdict |")
            lines.append("|---|---|---|---|---|---|")
            for t in turn_rows:
                verdict = "ok" if t.get("ok") else "**MISMATCH**"
                lines.append(f"| {t.get('company')} | {t.get('kind')} | {t.get('seconds')} | "
                             f"{t.get('replyType') or '(none)'} | {'/'.join(t.get('expected') or [])} | "
                             f"{verdict} |")
            lines.append("")
        repicks = info.get("client_repicks") or []
        if repicks:
            lines.append("## Client ids the harness refused to use")
            lines.append("")
            lines.append("Each line is a client id that did not resolve in that agency, so the")
            lines.append("harness picked a different one instead of sending an id the app would")
            lines.append("refuse. The run did not exercise that stale id.")
            lines.append("")
            for row in repicks:
                lines.append(f"- {row['agency']}: {row['why']} - stale {row['stale']} -> used {row['used']}")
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
    if info.get("skipped_deploy"):
        lines.append(f"- **skipped: deploy window** - {info['skipped_deploy']} "
                     f"(not counted against the app)")
    if info.get("deploy_pages"):
        lines.append(f"- deploy pages: {info['deploy_pages']} requests hit the app's "
                     f"deploy page (503 site is being updated) - host recycle or deploy, "
                     f"not an app defect")
    if info.get("inconclusive"):
        lines.append(f"- **inconclusive**: {info['inconclusive']} - the numbers are kept, "
                     f"but a step that overlaps a deploy window is not a defect signal")
    if info.get("unexplained"):
        lines.append(f"- **unexplained**: {info['unexplained']} - reported to main, "
                     f"not recorded as a defect")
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
        lines.append("## Module coverage (client portal, billing, notifications, hr)")
        lines.append("")
        pairs = [e for m in info["modules"] for e in (m.get("expectations") or [])]
        bad = [e for e in pairs if e["verdict"] != "ok"]
        lines.append(f"- expectations: {len(pairs) - len(bad)} met, {len(bad)} not met "
                     f"(mode {info.get('module_mode', 'rotate')})")
        for m in info["modules"]:
            lines.append("")
            lines.append(f"### {m['module']} - {m['company']}")
            lines.append("")
            if m.get("expectations"):
                lines.append("| endpoint | role | expected | got | verdict |")
                lines.append("|---|---|---|---|---|")
                for e in m["expectations"]:
                    want = e["want"]
                    want = "/".join(str(w) for w in want) if isinstance(want, tuple) else str(want)
                    lines.append(f"| {e['endpoint']} | {e.get('role', '')} | {want} | "
                                 f"{e['got']} | {e['verdict']} |")
            for line in m.get("summary") or []:
                lines.append(f"- {line}")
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
                                      "known": is_known_broken(e), "expected": 0, "note": ""})
        slot["count"] += 1
        if e.get("expected_refusal"):
            slot["expected"] += 1
            slot["note"] = e["expected_refusal"]
    if fails:
        lines.append("| endpoint | status | code | count | note | sample |")
        lines.append("|---|---|---|---|---|---|")
        for (ep, status, code), v in sorted(fails.items(), key=lambda kv: -kv[1]["count"]):
            sample = (v["sample"] or "").replace("|", "/").replace(chr(10), " ")
            lines.append(f"| `{ep}` | {status} | {code or ''} | {v['count']} | "
                         f"{failure_row_note(v, ep, status, code, sample)} | {sample} |")
    else:
        lines.append("No failed requests in this run.")
    expected_total = sum(1 for e in events if e.get("expected_refusal"))
    if expected_total:
        lines.append("")
        iso_total = sum(1 for e in events if e.get("expected_refusal", "").startswith("expected: tenant isolation"))
        portal_total = expected_total - iso_total
        if portal_total:
            lines.append(f"{portal_total} portal refusals inside the client story's disable window "
                         f"are expected (the client is shut out, then restored).")
        if iso_total:
            lines.append(f"{iso_total} isolation-probe refusals are the pass condition: another "
                         f"agency's id is refused.")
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
    if info.get("skipped_deploy"):
        return None
    if info.get("fatal"):
        return {"level": "error", "reason": f"run failed: {str(info['fatal'])[:200]}"}
    if info.get("skipped"):
        return None
    events = info.get("events") or []
    if not events:
        return {"level": "error", "reason": "run recorded no requests at all"}
    avail = [e for e in events
             if (e.get("status") in AVAIL_STATUSES or
                 (not e.get("status") and any(k in (e.get("error_code") or "").lower()
                                              for k in NETWORK_CODES)))
             and not is_deploy_page(e)]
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
        if is_deploy_page(e):
            continue          # the host restarting is not an endpoint that regressed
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
    # A request that met the deploy page is the host restarting, not a failed call, so it is
    # out of both sides of this ratio: a run that only caught a deploy window must not read
    # as a run with a bad error rate.
    judged = [e for e in events if not is_deploy_page(e)]
    errs = sum(1 for e in judged if e.get("error"))
    if judged and errs / len(judged) >= ALERT_RATE:
        return {"level": "warn",
                "reason": f"{errs} of {len(judged)} requests failed ({errs / len(judged) * 100:.0f}%)"}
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


# [SIM-NO-OUTBOUND] Nothing leaves the harness by mail or Slack unless someone asks for it in that
# run. The user approved the Notion page the reports are written to; he never approved email from
# this harness, and the cron path used to send the daily rollup and the live-mode alert without
# asking. Both transports are now opt-in per run through SIM_ALLOW_NOTIFY, and the Actions step
# summary (which stays in the run, not in his inbox) is unaffected.
def notify_enabled(args=None) -> bool:
    if os.environ.get("SIM_ALLOW_NOTIFY", "").strip().lower() not in ("1", "true", "yes"):
        return False
    return not getattr(args, "no_notify", False)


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
    if notify_enabled() and key and to and sender:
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
    if notify_enabled() and hook:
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
def mode_repeat(api: Api, companies: list[Company], args) -> dict:
    """Repeat one GET N times, so a suspicious p95 can be tested now instead of
    waiting for a new window. Read-only by construction: only GET is issued."""
    path = (args.repeat_endpoint or "").strip()
    if not path.startswith("/"):
        return {"fatal": "repeat-endpoint must be a path starting with /"}
    n = max(1, min(200, int(args.repeat_count or 10)))
    if not companies:
        return {"fatal": "no company to sign in as"}
    c = companies[0]
    if not c.ready:
        c.connect()
    email = c.personas[0]["email"]
    samples, statuses = [], {}
    for _ in range(n):
        try:
            api.request("GET", path, token=c.token(email), agency=c.agency,
                        label="repeat_probe", company=c.name, soft=True)
        except SimError:
            pass                      # recorded by REC; the sample still counts
        last = REC.events[-1] if getattr(REC, "events", None) else None
        if last is not None:
            samples.append(last["ms"])
            statuses[str(last["status"])] = statuses.get(str(last["status"]), 0) + 1
    return {"repeat": {"endpoint": f"GET {path}", "n": len(samples),
                       "statuses": statuses,
                       "p50": pct(samples, 0.50), "p95": pct(samples, 0.95),
                       "max": max(samples) if samples else 0}}


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="AgencyOS company-workflow simulation harness")
    ap.add_argument("--mode", required=True,
                    choices=["seed", "live", "probe", "reset", "report", "matrix", "repeat"])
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
    ap.add_argument("--only-company", default="",
                    help="keep only the scenario whose company matches this name "
                         "(case-insensitive substring)")
    ap.add_argument("--only-story", default="",
                    help="seed mode: run one named story for every company "
                         "(campaigns, ai_chat, client, hr, permission)")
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
    ap.add_argument("--skip-isolation-probes", action="store_true",
                    help="live mode: do not run the cross-tenant isolation probe inside the signup story "
                         "(load-only soak; the probes are dispatched by .github/workflows/isolation.yml)")
    ap.add_argument("--modules", choices=["off", "rotate", "all"],
                    default=os.environ.get("SIM_MODULES", "rotate"),
                    help="live mode: off, rotate (one module per company per run) or "
                         "all (every module for every company the run drives)")
    ap.add_argument("--print-markdown", action="store_true")
    ap.add_argument("--out", default="", help="write the run JSON here")
    ap.add_argument("--repeat-endpoint", default="",
                    help="probe mode: one GET path to repeat, e.g. /api/tasks?page=1")
    ap.add_argument("--repeat-count", type=int, default=10,
                    help="probe mode: how many times to repeat it (max 200)")
    ap.add_argument("--inject-module-gate", default="",
                    help="test hook: make this module answer 402 MODULE_NOT_LICENSED")
    args = ap.parse_args(argv)

    global MIX_MODE, SKIP_ISOLATION_PROBES
    MIX_MODE = not args.no_mix
    SKIP_ISOLATION_PROBES = bool(getattr(args, "skip_isolation_probes", False))
    args.workers = max(1, min(50, args.workers))
    state_dir = Path(args.state_dir)
    ONLY_COMPANY["name"] = (getattr(args, "only_company", "") or "").strip()
    gate = (getattr(args, "inject_module_gate", "") or os.environ.get("SIM_INJECT_GATE", "")).strip()
    if gate:
        INJECT_GATE["module"] = gate
        INJECT_GATE["paths"] = GATE_PATHS.get(gate, ())
        print(f"test hook: {gate} will answer 402 MODULE_NOT_LICENSED", file=sys.stderr)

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
    scenarios = filter_scenarios(load_scenarios(files))
    if not scenarios:
        print("no scenarios left after SIM_SKIP_COMPANIES", file=sys.stderr)
        return 2
    api = Api(args.base_url)
    if args.tokens_file:
        api.tokens.update(json.loads(Path(args.tokens_file).read_text(encoding="utf-8")))
    companies = [Company(api, sc, args.password) for sc in scenarios]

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
        elif args.mode == "repeat":
            info.update(mode_repeat(api, companies, args))
    except ModuleNotLicensed as e:
        info["unlicensed"] = dict(UNLICENSED)
        print(f"module not licensed: {e}", file=sys.stderr)
    except SimError as e:
        info["fatal"] = str(e)
        print(f"sim error: {e}", file=sys.stderr)
    except Exception as e:  # noqa: BLE001
        info["fatal"] = f"{type(e).__name__}: {e}"
        traceback.print_exc()

    summ = REC.summary()
    if info.get("fatal"):
        hit = next((e for e in reversed(REC.events) if e.get("host_restart")), None)
        if hit:
            # the run died because the host was restarting: say so here, because a burst
            # that dies this way never gets to write its own report, and the daily only
            # sees what the state cache carried.
            info["cut_short"] = "host restart"
            print(f"host restart: {hit.get('status')} on {hit.get('endpoint')} "
                  f"({(hit.get('response') or '')[:100]!r}) - this burst is cut short by a "
                  f"restart, not by a product failure")
    if UNLICENSED:
        info["unlicensed"] = dict(UNLICENSED)
        info["degraded"] = True
    info["summary"] = {k: v for k, v in summ.items() if k != "events"}
    info["summary"]["degraded"] = bool(UNLICENSED)
    info["events"] = summ["events"]
    window = deploy_window(info)
    if window:
        info["skipped_deploy"] = window
        info["fatal"] = ""
    elif deploy_pages(info):
        pages = len(deploy_pages(info))
        info["deploy_pages"] = pages
        info["inconclusive"] = (f"this run overlapped a deploy window ({pages} request(s) "
                                f"got the deploy page)")
        # [2026-12-12] A deploy page is a window, not a failure. When the run's fatal error IS
        # the deploy page (503 plus a known marker), clear it here so the workflow exits clean
        # and a host restart never reads as a broken app or stops the daily reports. Any other
        # fatal is left alone.
        fatal_now = str(info.get("fatal") or "")
        if fatal_now and "503" in fatal_now and any(m in fatal_now.lower() for m in DEPLOY_MARKERS):
            info["deploy_stopped"] = fatal_now
            info["fatal"] = ""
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
    announced = announced_window(started, info["finished_at"])
    if announced and not info.get("skipped_deploy"):
        info["inconclusive"] = announced
    elif not (info.get("inconclusive") or info.get("skipped_deploy")):
        why = unexplained_slow(info, started, info["finished_at"])
        if why:
            info["unexplained"] = why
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
        if info["alert"] and notify_enabled(args):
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
        if (info.get("matrix") or {}).get("new_mismatches") and notify_enabled(args):
            lines = ["*AgencyOS permission matrix - new mismatches*"]
            for r in (info["matrix"]["new_mismatches"])[:10]:
                lines.append(f"`{r['endpoint']}` {r['role']} expected {r['want']} got {r['got']}")
            info["slack"] = notify_slack("\n".join(lines[:12]))
    if args.mode in ("live", "probe", "seed", "matrix"):
        append_history(state_dir, info)

    # instant alert: a new error, or a p95 that doubled against the stored baseline
    if args.mode in ("live", "probe") and not info.get("fatal"):
        rep = build_report(state_dir, 24)
        if rep["alerts"] and notify_enabled(args):
            deliver("AgencyOS SIM alert", report_markdown(rep))

    if args.out:
        Path(args.out).write_text(json.dumps(info, indent=2), encoding="utf-8")
    summary = dict(info["summary"])
    summary.pop("events", None)
    run_lines = run_endpoint_lines(info.get("events") or [], info)
    # the closing numbers belong in the step summary too: the console log can be
    # long enough that the page will not render its last lines.
    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        try:
            with open(step_summary, "a", encoding="utf-8") as fh:
                fh.write("```\n" + "\n".join(run_lines) + "\n```\n\n")
                fh.write("### Run summary\n\n```json\n" + json.dumps(summary) + "\n```\n")
        except OSError:
            pass
    for line in run_lines:
        print(line)
    print(f"expected responses: {summary.get('expected', 0)}")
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
