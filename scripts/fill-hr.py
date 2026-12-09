#!/usr/bin/env python3
"""Add-only HR coverage for seeded staff personas: link an employee record when missing,
then seed personal rows through the persona's own session (leave request, attendance).
No deletes, no permission changes, no new logins."""
import json, os, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import runner

BASE = os.environ.get("SIM_BASE_URL", "https://agencyos-test.runasp.net")
MY = ["/api/hr/my/leaves", "/api/hr/my/attendance", "/api/hr/my/payslips", "/api/hr/my/compensation"]


def probe(api, tok, ag):
    out = {}
    for p in MY:
        try:
            r = api.request("GET", p, token=tok, agency=ag)
            out[p.split("/")[-1]] = len(r) if isinstance(r, list) else "ok"
        except runner.SimError as e:
            out[p.split("/")[-1]] = f"{e.status}"
    return out


def main():
    sc = json.load(open(sys.argv[1]))
    pw = os.environ["SIM_PASSWORD"]
    api = runner.Api(BASE, timeout=60)
    personas = sc["personas"]
    owner = next(p["email"] for p in personas if p["role"] == "Owner")
    otok = api.login(owner, pw)
    ag = api.request("GET", "/api/identity/context", token=otok)["tenant"]["tenantId"]
    staff = [p for p in personas if p["role"] not in ("Owner", "Client")]
    tm = api.request("GET", f"/api/tenant/agencies/{ag}/team-members?page=1&pageSize=200", token=otok, agency=ag)
    members = {m["email"].lower(): m for m in tm.get("members", [])}
    emps = {e["userId"] for e in api.request("GET", "/api/hr/employees", token=otok, agency=ag)}
    now = datetime.now(timezone.utc)
    print(f"{'account':30} {'role':20} {'linked':>11} " + " ".join(f"{x:>12}" for x in ("leaves", "attendance", "payslips", "compensation")))
    for i, p in enumerate(staff):
        tok = api.login(p["email"], pw)
        ctx = api.request("GET", "/api/identity/context", token=tok)
        m = {"userId": ctx["user"]["userId"], "fullName": ctx["user"].get("userName")}
        before = probe(api, tok, ag)
        was = before["leaves"] != "404"
        if m["userId"] not in emps:
            try:
                api.request("POST", "/api/hr/employees", token=otok, agency=ag, write=True, payload={
                    "userId": m["userId"], "fullName": m.get("fullName") or p["role"], "position": p["role"],
                    "employmentType": "FullTime", "weeklyCapacityHours": 40,
                    "joinDate": (now - timedelta(days=60)).isoformat(), "baseSalaryMonthly": 0, "currency": "USD"})
            except runner.SimError as e:
                print("employee", p["email"], e.status, str(e)[:100])
        b2 = probe(api, tok, ag)
        if b2["leaves"] != "404":
            for k, lt in enumerate(("Annual", "Sick")):
                d = now + timedelta(days=14 + 7 * k + i)
                try:
                    api.request("POST", "/api/hr/leaves", token=tok, agency=ag, write=True, payload={
                        "leaveType": lt, "startDate": d.isoformat(), "endDate": (d + timedelta(days=1)).isoformat(),
                        "reason": "SIM seeded personal leave request"})
                except runner.SimError as e:
                    print("leave", p["email"], e.status, str(e)[:140])
            for path in ("/api/hr/attendance/check-in", "/api/hr/attendance/check-out"):
                try:
                    api.request("POST", path, token=tok, agency=ag, write=True, payload={})
                except runner.SimError as e:
                    print("attendance", p["email"], path.split("/")[-1], e.status, str(e)[:100])
        a = probe(api, tok, ag)
        print(f"{p['email']:30} {p['role']:20} {('yes' if was else 'no>yes'):>11} " +
              " ".join(f"{str(b2[x]) + '>' + str(a[x]):>12}" for x in ("leaves", "attendance", "payslips", "compensation")))


main()
