#!/usr/bin/env python3
"""Give every scenario persona something to see on its own screens.

Add-only: nothing is deleted or archived. For each staff persona of one company
(scenarios/<name>.json): make it a member of at least MIN_PROJECTS SIM projects,
give it two SIM tasks assigned to it, and log two time entries as the persona.
Prints the counts each account can see before and after. HR records are not
written here: the Team Member role holds no HR keys, and that is a product call.

  SIM_PASSWORD=... python3 scripts/fill-personas.py scenarios/dune-and-dot.json
"""
import json, os, random, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import runner

BASE = os.environ.get("SIM_BASE_URL", "https://agencyos-test.runasp.net")
MIN_PROJECTS = 3
COUNT_PATHS = ["/api/projects", "/api/tasks", "/api/timetracking/entries", "/api/content/kanban"]
CLIENT_PATHS = ["/api/crm/client-portal/requests", "/api/crm/client-portal/approvals",
                "/api/crm/client-portal/tasks", "/api/finance/portal/invoices"]


def n(x):
    if isinstance(x, list):
        return len(x)
    if isinstance(x, dict):
        for k in ("totalCount", "total"):
            if isinstance(x.get(k), int):
                return x[k]
        for v in x.values():
            if isinstance(v, list):
                return len(v)
    return -1


def counts(api, tok, ag, paths):
    out = {}
    for p in paths:
        try:
            out[p] = n(api.request("GET", p, token=tok, agency=ag))
        except runner.SimError as e:
            out[p] = f"{e.status}"
    return out


def main():
    sc = json.load(open(sys.argv[1]))
    pw = os.environ["SIM_PASSWORD"]
    api = runner.Api(BASE, timeout=60)
    rng = random.Random(7)
    personas = sc["personas"]
    owner = next(p["email"] for p in personas if p["role"] == "Owner")
    otok = api.login(owner, pw)
    ag = api.request("GET", "/api/identity/context", token=otok)["tenant"]["tenantId"]
    staff = [p for p in personas if p["role"] not in ("Owner", "Client")]
    client = next((p["email"] for p in personas if p["role"] == "Client"), None)
    tokens = {p["email"]: api.login(p["email"], pw) for p in staff}
    before = {p["email"]: counts(api, tokens[p["email"]], ag, COUNT_PATHS) for p in staff}
    if client:
        ctok = api.login(client, pw)
        cbefore = counts(api, ctok, ag, CLIENT_PATHS)
    tm = api.request("GET", f"/api/tenant/agencies/{ag}/team-members?page=1&pageSize=200",
                     token=otok, agency=ag)
    uid = {m["email"].lower(): m["userId"] for m in tm.get("members", [])}
    projs = [p for p in api.request("GET", "/api/projects", token=otok, agency=ag).get("projects", [])
             if str(p.get("name", "")).startswith("SIM")]
    if not projs:
        print("no SIM projects to attach to"); return
    added = tasks = times = 0
    for i, p in enumerate(staff):
        u = uid.get(p["email"].lower())
        if not u:
            print("no user id for", p["email"]); continue
        mine = []
        for k in range(MIN_PROJECTS):
            pr = projs[(i * MIN_PROJECTS + k) % len(projs)]
            try:
                api.request("POST", f"/api/projects/{pr['id']}/members",
                            token=otok, agency=ag, payload={"userId": u, "role": "Contributor"}, write=True)
                added += 1
            except runner.SimError as e:
                if e.status != 409:
                    print("member", p["email"], e.status, e.code)
            mine.append(pr)
        for k in range(2):
            pr = mine[k % len(mine)]
            try:
                t = api.request("POST", "/api/tasks", token=otok, agency=ag, write=True, payload={
                    "title": f"SIM-persona {p['role']} task {rng.randint(100, 999)}",
                    "projectId": pr["id"], "assigneeUserId": u, "priority": "Medium",
                    "dueDate": (datetime.now(timezone.utc) + timedelta(days=rng.randint(2, 9))).isoformat(),
                    "estimatedHours": 3, "description": "SIM simulated task", "tags": "SIM"})
                tasks += 1
                api.request("POST", "/api/timetracking/entries", token=tokens[p["email"]], agency=ag,
                            write=True, payload={
                                "entryDate": datetime.now(timezone.utc).isoformat(), "hours": 1,
                                "entryType": "Billable", "description": "SIM time on simulated task",
                                "taskId": t["id"], "projectId": pr["id"]})
                times += 1
            except runner.SimError as e:
                print("task/time", p["email"], e.status, e.code, str(e)[:100])
    print(f"added {added} memberships, {tasks} tasks, {times} time entries")
    print(f"{'account':34} {'role':20} " + " ".join(f"{x.split('/')[-1]:>9}" for x in COUNT_PATHS))
    for p in staff:
        a = counts(api, tokens[p["email"]], ag, COUNT_PATHS)
        b = before[p["email"]]
        print(f"{p['email']:34} {p['role']:20} " + " ".join(f"{str(b[x])+'>'+str(a[x]):>9}" for x in COUNT_PATHS))
    if client:
        ca = counts(api, ctok, ag, CLIENT_PATHS)
        print("client", client, {x.split('/')[-1]: f"{cbefore[x]}>{ca[x]}" for x in CLIENT_PATHS})


main()
