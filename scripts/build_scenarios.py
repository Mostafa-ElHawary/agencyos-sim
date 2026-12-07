#!/usr/bin/env python3
"""Write one scenario file per company for the ten-company soak, from the real
seeded members already in the database (accounts sheet, tab "Accounts").

Two queries total: every member of the ten agencies with their role, then the
member and client counts. No writes, no new accounts.

usage: python3 scripts/build_scenarios.py
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_VAULT = Path("/home/sandbox/.vault/monsterasp-test-db-db83347-02b4f8")
DSN_BASE = "host=db83347.public.databaseasp.net port=5432 dbname=db83347 sslmode=prefer"

# key -> the role name the database uses; "sales" is a second account manager
ROLE_PLAN = (("owner", "Owner", 0), ("ops", "Operations Manager", 0), ("pm", "Project Manager", 0),
             ("am", "Account Manager", 0), ("sales", "Account Manager", 1), ("lead", "Team Lead", 0),
             ("designer", "Designer", 0), ("video", "Video Editor", 0), ("copy", "Copywriter", 0),
             ("finance", "Finance Manager", 0), ("client", "Client", 0))

PROFILES = {
    3: ("dune-and-dot", "content_heavy", "briefs become drafts, drafts go through review and client approval"),
    4: ("gulf-reach-media", "finance_heavy", "invoices, payment runs and expenses"),
    5: ("palm-line-agency", "crm_heavy", "the pipeline: leads and the projects they become"),
    6: ("delta-sparks", "client_portal", "the client account reading its own projects and invoices"),
    7: ("sahara-studio", "time_heavy", "time entries against tasks"),
    8: ("falcon-frame", "task_heavy", "task creation, comments, moves and completion"),
    9: ("oasis-nine", "team_collab", "several people on one project, talking on it"),
    10: ("tenth-agency", "mixed_volume", "every module in one pass at volume"),
}


def psql(sql: str) -> list[list[str]]:
    env = dict(os.environ)
    env["PGPASSWORD"] = (DB_VAULT / "password").read_text().strip()
    user = (DB_VAULT / "username").read_text().strip()
    p = subprocess.run(["psql", f"{DSN_BASE} user={user}", "-v", "ON_ERROR_STOP=1", "-t", "-A",
                        "-F", "|", "-c", sql], capture_output=True, text=True, env=env, timeout=120)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or p.stdout)[:400])
    return [line.split("|") for line in p.stdout.splitlines() if line.strip()]


def main() -> int:
    rows = psql('''select ou."Email" as owner_email, a."Id", a."Name", r."Name", u."Email"
      from tenant."Agencies" a
      join identity."Users" ou on ou."Id" = a."OwnerUserId"
      join tenant."AgencyMemberships" m on m."AgencyId" = a."Id" and m."IsDeleted" = false
      join tenant."AgencyRoles" r on r."Id" = m."AgencyRoleId"
      join identity."Users" u on u."Id" = m."UserId" and u."IsDeleted" = false
      where ou."Email" ~ '^owner@agency0(0[3-9]|10)[.]test$'
      order by a."Id", r."Name", u."Email"''')
    counts = psql('''select a."Id",
        (select count(*) from tenant."AgencyMemberships" m where m."AgencyId"=a."Id" and m."IsDeleted"=false),
        (select count(*) from crm."ClientAccounts" c where c."AgencyId"=a."Id" and c."IsDeleted"=false)
      from tenant."Agencies" a
      join identity."Users" ou on ou."Id" = a."OwnerUserId"
      where ou."Email" ~ '^owner@agency0(0[3-9]|10)[.]test$' ''')
    by_id: dict[str, dict] = {}
    for owner_email, agency_id, name, role, email in rows:
        slot = by_id.setdefault(agency_id, {"owner_email": owner_email, "name": name,
                                            "roles": {}})
        slot["roles"].setdefault(role, []).append(email)
    counts_by_id = {c[0]: (int(c[1]), int(c[2])) for c in counts if len(c) >= 3}
    for agency_id, slot in by_id.items():
        number = int(slot["owner_email"].split("agency")[1].split(".")[0])
        if number not in PROFILES:
            continue
        slug, profile, exercises = PROFILES[number]
        personas = []
        for key, role, index in ROLE_PLAN:
            emails = slot["roles"].get(role) or []
            if len(emails) > index:
                personas.append({"key": key, "email": emails[index], "role": role})
            else:
                print(f"   {slot['name']}: no {role} #{index + 1} for {key}")
        members, clients = counts_by_id.get(agency_id, (0, 0))
        doc = {"company": slot["name"], "agency_number": number, "size": "large",
               "currency": "EGP", "timezone": "Africa/Cairo", "profile": profile,
               "flow": [profile], "chain": f"{slot['name']}: {exercises}.",
               "personas": personas, "members": members, "clients": clients,
               "notes": ("Real seeded accounts of this company (accounts sheet, tab Accounts); "
                         "read from the database by scripts/build_scenarios.py. No accounts were "
                         "created. Staff sign in as Team Member - defect 1 - so every step goes "
                         "through the owner grant, act, revoke cycle.")}
        path = ROOT / "scenarios" / f"{slug}.json"
        path.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
        print(f"== {slot['name']} [{profile}]: {len(personas)} personas, "
              f"{members} members, {clients} clients -> {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
