# AgencyOS simulation report - 2026-12-28T05:20Z

Window: last 24h - 4 bursts, 888 requests (188 writes), error rate 0.3%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 7 | 5 | 1 |
| crm | 122 | 4 | 2 |
| finance | 18 | 6 | 0 |
| hr | 69 | 0 | 0 |
| identity | 222 | 4 | 0 |
| notifications | 36 | 12 | 0 |
| other | 3 | 0 | 0 |
| portal | 84 | 12 | 0 |
| projects | 35 | 30 | 0 |
| reports | 1 | 0 | 0 |
| settings | 60 | 24 | 0 |
| taskmanagement | 19 | 17 | 0 |
| tenant | 133 | 70 | 0 |
| timetracking | 7 | 4 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 1 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 1 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 1 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## What the runs did, in order

```
2026-12-27 10:53Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 10:53Z - Palm Line Agency - permission
2026-12-27 10:53Z - Sahara Studio - permission
2026-12-27 10:53Z - Mosaic House - permission
2026-12-27 17:14Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 17:14Z - Delta Sparks - hr
2026-12-27 17:14Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 17:14Z - Falcon Frame - hr
2026-12-27 17:14Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-27 17:14Z - Nile & Co. Creative - hr
2026-12-27 17:14Z - Oasis Nine - hr
2026-12-27 17:14Z - Palm Line Agency - hr
2026-12-27 17:14Z - Sahara Studio - hr
2026-12-27 17:14Z - Mosaic House - hr
2026-12-27 21:46Z - Falcon Frame - ai_chat
2026-12-28 01:52Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=05f05e54-21c5-490b-9d96-b6e6d345597f
    create agency: agencyId=aa14f030-efde-4958-91e4-a3af2a5916d6
    context: agencyId=aa14f030-efde-4958-91e4-a3af2a5916d6, role=['OWNER']
    invite: invitationId=e83dd85e-b264-411a-8634-1b14255a5378
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 01:52Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=80e40223-8123-4dbc-beea-49d66dbb197d
    create agency: agencyId=e3cb0b29-7e34-4354-8af2-07475b7a5157
    context: agencyId=e3cb0b29-7e34-4354-8af2-07475b7a5157, role=['OWNER']
    invite: invitationId=ebed3a7d-9e87-4d88-8e06-bb200cab88a0
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 01:52Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=bdd54e68-65fd-412f-9965-5c2b2a4a90c1
    create agency: agencyId=ffcc0cdf-f661-45fa-9518-4b436a289c29
    context: agencyId=ffcc0cdf-f661-45fa-9518-4b436a289c29, role=['OWNER']
    invite: invitationId=d594f4b2-62eb-4f50-9752-55e277cc6272
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 01:52Z - Falcon Frame - signup
2026-12-28 01:52Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b1acb332-fa38-4719-b92f-53908c683867
    create agency: agencyId=619b4d59-ded6-42ec-acad-0a8e382f3522
    context: agencyId=619b4d59-ded6-42ec-acad-0a8e382f3522, role=['OWNER']
    invite: invitationId=427343d9-8a02-440e-b765-d5ec70909b1c
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 01:52Z - Nile & Co. Creative - signup
2026-12-28 01:52Z - Oasis Nine - signup
2026-12-28 01:52Z - Palm Line Agency - signup
2026-12-28 01:52Z - Sahara Studio - signup
2026-12-28 01:52Z - Mosaic House - signup
```

## Findings
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- permission story skipped for 3 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 2865 | 3621 | 3621 | x1.15 |
| `GET /api/projects` | 5 | 0.0% | 1155 | 1224 | 1224 | x1.06 |
| `GET /api/timetracking/entries` | 3 | 0.0% | 568 | 1071 | 1071 | - |
| `GET /api/reports/monthly` | 1 | 0.0% | 899 | 899 | 899 | - |
| `GET /api/crm/clients` | 61 | 0.0% | 572 | 879 | 908 | x1.02 |
| `GET /api/tenant/agencies/{id}/team-members` | 59 | 0.0% | 558 | 847 | 875 | x0.97 |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 701 | 840 | 864 | x0.90 |
| `GET /api/identity/profile` | 12 | 0.0% | 639 | 811 | 1080 | x1.00 |
| `POST /api/identity/auth/login` | 86 | 0.0% | 635 | 803 | 930 | x1.09 |
| `GET /api/crm/client-portal/requests` | 12 | 0.0% | 656 | 765 | 774 | x0.94 |
| `GET /api/crm/client-portal/approvals` | 12 | 0.0% | 645 | 750 | 751 | x0.84 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 62 | 0.0% | 538 | 737 | 757 | x0.97 |
| `POST /api/tasks` | 6 | 0.0% | 576 | 722 | 722 | x1.08 |
| `GET /api/tasks` | 2 | 0.0% | 645 | 700 | 700 | - |
| `GET /api/notifications` | 12 | 0.0% | 574 | 696 | 706 | x0.91 |
| `POST /api/timetracking/entries` | 4 | 0.0% | 677 | 690 | 690 | x1.00 |
| `POST /api/projects` | 10 | 0.0% | 603 | 687 | 687 | x1.01 |
| `GET /api/crm/client-portal/me` | 12 | 0.0% | 586 | 683 | 768 | x0.90 |
| `GET /api/crm/client-portal/requests/{id}` | 12 | 0.0% | 538 | 675 | 680 | x1.03 |
| `POST /api/tasks/{id}/comments` | 4 | 0.0% | 614 | 662 | 662 | x1.07 |

## Top 10 slowest (p95)
- `GET /api/projects` p95 1224ms (n=5)
- `GET /api/crm/clients` p95 879ms (n=61)
- `GET /api/tenant/agencies/{id}/team-members` p95 847ms (n=59)
- `GET /api/crm/client-portal/access` p95 840ms (n=12)
- `GET /api/identity/profile` p95 811ms (n=12)
- `POST /api/identity/auth/login` p95 803ms (n=86)
- `GET /api/crm/client-portal/requests` p95 765ms (n=12)
- `GET /api/crm/client-portal/approvals` p95 750ms (n=12)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 737ms (n=62)
- `POST /api/tasks` p95 722ms (n=6)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

31 stories ran against 59 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
