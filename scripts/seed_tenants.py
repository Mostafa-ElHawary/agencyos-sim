#!/usr/bin/env python3
"""Seed ten agencies: the two that exist stay, eight more get a full team and a
real client list, each with its own scenario profile.

Idempotent: every step looks for what it needs and creates only what is missing,
so running it twice changes nothing.

Why the database and not the invitation API: inviting a person with a role
produces a Team Member with 9 permissions and no workspace (docs/known-defects.md
#1), so memberships, role assignments and workspace rows are written straight to
the database and each login is cloned from a seeded account so it carries the
same password. That is the workaround for defect 1, not the intended path.

usage: python3 scripts/seed_tenants.py [agency-number ...]
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import runner  # noqa: E402

BASE_URL = os.environ.get("SIM_BASE_URL", "https://agencyos-test.runasp.net")
DB_VAULT = Path("/home/sandbox/.vault/monsterasp-test-db-db83347-02b4f8")
DSN_BASE = "host=db83347.public.databaseasp.net port=5432 dbname=db83347 sslmode=prefer"
TEMPLATE_EMAIL = "owner@agency001.test"
PASSWORD = Path("/home/sandbox/.vault/agencyos-test-agency-001-owner-185794/password").read_text().strip()

ROLES = (("owner", "Owner", 1), ("ops", "Operations Manager", 2), ("pm", "Project Manager", 2),
         ("am", "Account Manager", 2), ("lead", "Team Lead", 2), ("designer", "Designer", 2),
         ("video", "Video Editor", 2), ("copy", "Copywriter", 2), ("media", "Media Buyer", 2),
         ("finance", "Finance Manager", 2), ("client", "Client", 3))

AGENCIES = (
    {"number": 3, "name": "Aswan Atelier", "slug": "aswan-atelier", "city": "Aswan",
     "profile": "content_heavy", "clients": 9,
     "chain": "Content shop: briefs become drafts, drafts go through review and client approval, "
              "and the same people bill the retainer."},
    {"number": 4, "name": "Tanta Threads", "slug": "tanta-threads", "city": "Tanta",
     "profile": "finance_heavy", "clients": 8,
     "chain": "Finance-first shop: invoices, payment runs and expenses dominate the day."},
    {"number": 5, "name": "Mansoura Mark", "slug": "mansoura-mark", "city": "Mansoura",
     "profile": "crm_heavy", "clients": 10,
     "chain": "Sales-led shop: the pipeline moves faster than delivery, so leads dominate."},
    {"number": 6, "name": "Port Said Pixels", "slug": "port-said-pixels", "city": "Port Said",
     "profile": "client_portal", "clients": 7,
     "chain": "Client-portal shop: the client account reads its own projects and invoices."},
    {"number": 7, "name": "Luxor Loop", "slug": "luxor-loop", "city": "Luxor",
     "profile": "time_heavy", "clients": 8,
     "chain": "Studio shop: hours are the product, so time entries dominate."},
    {"number": 8, "name": "Suez Signal", "slug": "suez-signal", "city": "Suez",
     "profile": "task_heavy", "clients": 9,
     "chain": "Delivery shop: task creation, comments, moves and completion dominate."},
    {"number": 9, "name": "Ismailia Ink", "slug": "ismailia-ink", "city": "Ismailia",
     "profile": "team_collab", "clients": 8,
     "chain": "Collaborative shop: several people work the same project and talk on it."},
    {"number": 10, "name": "Faiyum Frame", "slug": "faiyum-frame", "city": "Faiyum",
     "profile": "mixed_volume", "clients": 10,
     "chain": "Full-service shop at volume: every module in one pass, the highest row growth."},
)

INDUSTRIES = ("Retail", "Real Estate", "Hospitality", "Healthcare", "Education",
              "FMCG", "Automotive", "Technology")


def psql(sql: str) -> list[list[str]]:
    env = dict(os.environ)
    env["PGPASSWORD"] = (DB_VAULT / "password").read_text().strip()
    user = (DB_VAULT / "username").read_text().strip()
    dsn = f"{DSN_BASE} user={user}"
    p = subprocess.run(["psql", dsn, "-v", "ON_ERROR_STOP=1", "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, env=env, timeout=180)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or p.stdout)[:400])
    return [line.split("|") for line in p.stdout.splitlines() if line.strip()]


def q(value: str) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def email_for(number: int, key: str) -> str:
    return f"{key}@agency{number:03d}.test"


def ensure_user(email: str, full_name: str, tz: str) -> str:
    rows = psql(f'select "Id" from identity."Users" where "Email" = {q(email)}')
    if rows:
        return rows[0][0]
    uid = str(uuid.uuid4())
    psql(f'''insert into identity."Users" (
      "Id","FullName","TimeZoneId","PreferredLanguage","IsVerified","VerifiedAtUtc",
      "IsMfaConfigured","MfaType","HasAcceptedTerms","TermsAcceptedAtUtc","TermsVersion",
      "HasAcceptedPrivacyPolicy","PrivacyPolicyAcceptedAtUtc","PrivacyPolicyVersion",
      "AccountStatus","CreatedAtUtc","IsDeleted","RegistrationType","IsOnboardingCompleted",
      "OnboardingCompletedAtUtc","UserName","NormalizedUserName","Email","NormalizedEmail",
      "EmailConfirmed","PasswordHash","SecurityStamp","ConcurrencyStamp",
      "PhoneNumberConfirmed","TwoFactorEnabled","LockoutEnabled","AccessFailedCount",
      "PasswordChangedAtUtc")
    select {q(uid)},{q(full_name)},{q(tz)},'en',true,now(),false,0,true,now(),t."TermsVersion",
      true,now(),t."PrivacyPolicyVersion",t."AccountStatus",now(),false,t."RegistrationType",
      true,now(),{q(email)},upper({q(email)}),{q(email)},upper({q(email)}),true,
      t."PasswordHash",t."SecurityStamp",gen_random_uuid()::text,false,false,true,0,
      t."PasswordChangedAtUtc"
    from identity."Users" t where t."Email" = {q(TEMPLATE_EMAIL)}''')
    return uid


def ensure_membership(agency: str, uid: str, role_name: str, mtype: int) -> str:
    role = psql(f'select "Id" from tenant."AgencyRoles" where "AgencyId"={q(agency)} '
                f'and "Name"={q(role_name)}')
    if not role:
        raise RuntimeError(f"agency {agency} has no role {role_name}")
    rid = role[0][0]
    rows = psql(f'select "Id" from tenant."AgencyMemberships" where "AgencyId"={q(agency)} '
                f'and "UserId"={q(uid)} and "IsDeleted"=false')
    if rows:
        mid = rows[0][0]
    else:
        mid = str(uuid.uuid4())
        psql(f'''insert into tenant."AgencyMemberships" ("Id","UserId","Type","Status",
          "JobPosition","JoinedAtUtc","InvitationAcceptedAtUtc","AgencyRoleId",
          "ActiveTasksCount","WeeklyCapacityHours","AllocatedHours","CreatedAtUtc","IsDeleted",
          "AgencyId","CanCreateWorkspaces")
        values ({q(mid)},{q(uid)},{mtype},2,{q(role_name)},now(),now(),{q(rid)},0,40,0,now(),
          false,{q(agency)},false)''')
    wm_role = "Owner" if mtype == 1 else "Member"
    psql(f'''insert into tenant."WorkspaceMembers" ("Id","WorkspaceId","AgencyMembershipId",
      "Role","AssignedAtUtc","CreatedAtUtc","IsDeleted","AgencyId")
    select gen_random_uuid(), w."Id", {q(mid)}, {q(wm_role)}, now(), now(), false, {q(agency)}
    from tenant."Workspaces" w
    where w."AgencyId" = {q(agency)}
      and not exists (select 1 from tenant."WorkspaceMembers" m2
                      where m2."WorkspaceId" = w."Id" and m2."AgencyMembershipId" = {q(mid)})''')
    return mid


def ensure_clients(agency: str, want: int, city: str, owner_uid: str) -> int:
    have = int(psql(f'select count(*) from crm."ClientAccounts" where "AgencyId"={q(agency)} '
                    f'and "IsDeleted"=false')[0][0])
    made = 0
    for i in range(have + 1, want + 1):
        industry = INDUSTRIES[i % len(INDUSTRIES)]
        name = f"{city} Client {i:02d}"
        psql(f'''insert into crm."ClientAccounts" ("Id","CompanyName","Industry","HealthScore",
          "Status","CreatedAtUtc","IsDeleted","AgencyId","City","Country","Email",
          "AccountManagerUserId")
        values (gen_random_uuid(),{q(name)},{q(industry)},75,'Active',now(),false,{q(agency)},
          {q(city)},'EG',{q(f"client{i:02d}@{city.lower().replace(' ', '')}.test")},{q(owner_uid)})''')
        made += 1
    return have + made


def ensure_agency(spec: dict) -> tuple[str, str]:
    rows = psql(f'select "Id" from tenant."Agencies" where "Name" = {q(spec["name"])}')
    owner_email = email_for(spec["number"], "owner")
    owner_uid = ensure_user(owner_email, f"SIM {spec['name']} Owner", "Africa/Cairo")
    if rows:
        return rows[0][0], owner_uid
    api = runner.Api(BASE_URL)
    tok = api.login(owner_email, PASSWORD)
    made = api.request("POST", "/api/tenant/agencies", token=tok,
                       payload={"name": spec["name"], "country": "EG",
                                "timeZoneId": "Africa/Cairo", "currency": "EGP"},
                       write=True, label="create_agency") or {}
    agency = made.get("agencyId") or made.get("id")
    if not agency:
        raise RuntimeError(f"agency create returned {json.dumps(made)[:200]}")
    return agency, owner_uid


def write_scenario(spec: dict) -> Path:
    personas = [{"key": key, "email": email_for(spec["number"], key), "role": role}
                for key, role, _ in ROLES]
    doc = {"company": spec["name"], "agency_number": spec["number"], "size": "large",
           "currency": "EGP", "timezone": "Africa/Cairo", "profile": spec["profile"],
           "flow": [spec["profile"]], "chain": spec["chain"], "personas": personas,
           "clients": spec["clients"],
           "notes": ("Seeded by scripts/seed_tenants.py. Team memberships and role "
                     "assignments are written to the database because inviting with a role "
                     "is defect 1 (docs/known-defects.md); the logins carry the seeded password.")}
    path = ROOT / "scenarios" / f"{spec['slug']}.json"
    path.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    return path


def main(argv: list[str]) -> int:
    wanted = {int(a) for a in argv if a.isdigit()}
    for spec in AGENCIES:
        if wanted and spec["number"] not in wanted:
            continue
        print(f"== agency {spec['number']}: {spec['name']} ({spec['profile']})")
        try:
            agency, owner_uid = ensure_agency(spec)
            print(f"   agency id {agency}")
            for key, role, mtype in ROLES:
                uid = ensure_user(email_for(spec["number"], key),
                                  f"SIM {spec['name']} {role}", "Africa/Cairo")
                ensure_membership(agency, uid, role, mtype)
            print(f"   team: {len(ROLES)} memberships in place")
            total = ensure_clients(agency, spec["clients"], spec["city"], owner_uid)
            print(f"   clients: {total}")
            print(f"   scenario: {write_scenario(spec).name}")
        except Exception as e:  # noqa: BLE001
            print(f"   FAILED: {type(e).__name__}: {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
