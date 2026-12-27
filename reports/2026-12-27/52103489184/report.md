# AgencyOS simulation report - 2026-12-27T11:44Z

Window: last 24h - 5 bursts, 1090 requests (246 writes), error rate 0.4%, cold starts 0

Runs fired: 5 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 90 | 0 | 0 |
| content | 9 | 6 | 1 |
| crm | 152 | 5 | 3 |
| finance | 26 | 11 | 0 |
| hr | 84 | 0 | 0 |
| identity | 264 | 4 | 0 |
| notifications | 45 | 15 | 0 |
| other | 8 | 4 | 0 |
| portal | 105 | 15 | 0 |
| projects | 55 | 46 | 0 |
| reports | 1 | 0 | 0 |
| settings | 75 | 30 | 0 |
| taskmanagement | 25 | 23 | 0 |
| tenant | 147 | 82 | 0 |
| timetracking | 8 | 5 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `POST /api/crm/leads` | 403 | 2 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `GET /api/crm/clients/{id}` | 403 | 1 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 1 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |

## What the runs did, in order

```
2026-12-26 15:27Z - Palm Line Agency - ai_chat
2026-12-26 19:51Z - Cairo Canvas - signup
2026-12-26 19:51Z - Delta Sparks - signup
2026-12-26 19:51Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b73703dc-d8fd-48e2-aa23-7eb5096fd50e
    create agency: agencyId=118ee165-4f98-4d04-a9d2-cfb64db94be2
    context: agencyId=118ee165-4f98-4d04-a9d2-cfb64db94be2, role=['OWNER']
    invite: invitationId=126132fc-789c-4deb-a0e7-9e03461a6c36
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 19:51Z - Falcon Frame - signup
2026-12-26 19:51Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=be597f08-0a1f-49f6-a0b9-b15f6f568e0e
    create agency: agencyId=aa76a5e1-55a9-4e6d-b322-26a0f466bdb9
    context: agencyId=aa76a5e1-55a9-4e6d-b322-26a0f466bdb9, role=['OWNER']
    invite: invitationId=0ba131c6-92de-4354-adeb-3d343d73ed1a
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 19:51Z - Nile & Co. Creative - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=5e6867f1-801a-41c7-aea0-b82b9a046156
    create agency: agencyId=ae33c716-9813-43cf-80ff-00860fe583bc
    context: agencyId=ae33c716-9813-43cf-80ff-00860fe583bc, role=['OWNER']
    invite: invitationId=3dfd6cd1-88d9-4fba-a40a-3da9475fcf92
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 19:51Z - Oasis Nine - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6cd9da07-0656-4031-b187-7d0f91f66e2b
    create agency: agencyId=bba8679f-5650-499c-a048-ffb02c5f9648
    context: agencyId=bba8679f-5650-499c-a048-ffb02c5f9648, role=['OWNER']
    invite: invitationId=98ebc072-1c17-459c-bf98-e9161316b69f
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 19:51Z - Palm Line Agency - signup
2026-12-26 19:51Z - Sahara Studio - signup
2026-12-26 19:51Z - Mosaic House - signup
2026-12-26 23:17Z - Cairo Canvas - hr
2026-12-26 23:17Z - Delta Sparks - hr
2026-12-26 23:17Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-26 23:17Z - Falcon Frame - hr
2026-12-26 23:17Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-26 23:17Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-26 23:17Z - Oasis Nine - hr
2026-12-26 23:17Z - Palm Line Agency - hr
2026-12-26 23:17Z - Sahara Studio - hr
2026-12-26 23:17Z - Mosaic House - hr
2026-12-27 03:47Z - Nile & Co. Creative - ai_chat
    capability turn: seconds=1.08, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=1.95, replyType=answer, expected=action_result
    act decision turn: seconds=0.53, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.74, replyType=answer, expected=answer/unverified_answer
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
```

## Findings
- Nile & Co. Creative: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Nile & Co. Creative: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- permission story skipped for 3 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 3 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 3055 | 3150 | 3150 | x1.08 |
| `POST /api/ai/chat` | 4 | 0.0% | 1075 | 1945 | 1945 | x2.28 |
| `GET /api/projects` | 9 | 0.0% | 1126 | 1224 | 1224 | x1.08 |
| `GET /api/timetracking/entries` | 3 | 0.0% | 568 | 1071 | 1071 | - |
| `GET /api/crm/client-portal/access` | 15 | 0.0% | 864 | 932 | 959 | x1.04 |
| `GET /api/reports/monthly` | 1 | 0.0% | 899 | 899 | 899 | - |
| `GET /api/crm/client-portal/approvals` | 15 | 0.0% | 737 | 889 | 921 | x1.19 |
| `GET /api/crm/clients` | 72 | 0.0% | 684 | 879 | 1000 | x1.22 |
| `GET /api/tenant/agencies/{id}/team-members` | 61 | 0.0% | 597 | 869 | 909 | x1.03 |
| `POST /api/identity/auth/login` | 104 | 0.0% | 658 | 840 | 979 | x1.20 |
| `GET /api/identity/profile` | 15 | 0.0% | 764 | 815 | 825 | x0.97 |
| `GET /api/hr/employees` | 39 | 0.0% | 532 | 814 | 4701 | x1.26 |
| `GET /api/crm/client-portal/requests` | 15 | 0.0% | 738 | 811 | 1113 | x1.03 |
| `GET /api/subscriptions/my-overview` | 15 | 0.0% | 551 | 808 | 963 | x1.42 |
| `POST /api/crm/leads` | 5 | 40.0% | 520 | 774 | 774 | - |
| `GET /api/notifications` | 15 | 0.0% | 692 | 761 | 864 | x1.07 |
| `GET /api/crm/client-portal/me` | 15 | 0.0% | 683 | 757 | 764 | x1.05 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 74 | 0.0% | 550 | 748 | 780 | x0.77 |
| `POST /api/identity/auth/register/owner` | 4 | 0.0% | 653 | 723 | 723 | x1.19 |
| `POST /api/tasks` | 8 | 0.0% | 656 | 722 | 722 | - |

## Top 10 slowest (p95)
- `GET /api/projects` p95 1224ms (n=9)
- `GET /api/crm/client-portal/access` p95 932ms (n=15)
- `GET /api/crm/client-portal/approvals` p95 889ms (n=15)
- `GET /api/crm/clients` p95 879ms (n=72)
- `GET /api/tenant/agencies/{id}/team-members` p95 869ms (n=61)
- `POST /api/identity/auth/login` p95 840ms (n=104)
- `GET /api/identity/profile` p95 815ms (n=15)
- `GET /api/hr/employees` p95 814ms (n=39)
- `GET /api/crm/client-portal/requests` p95 811ms (n=15)
- `GET /api/subscriptions/my-overview` p95 808ms (n=15)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

32 stories ran against 62 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
