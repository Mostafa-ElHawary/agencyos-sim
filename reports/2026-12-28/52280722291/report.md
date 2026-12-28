# AgencyOS simulation report - 2026-12-28T10:59Z

Window: last 24h - 5 bursts, 1264 requests (300 writes), error rate 0.5%, cold starts 0

Runs fired: 5 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 90 | 0 | 0 |
| content | 17 | 10 | 2 |
| crm | 170 | 8 | 4 |
| finance | 27 | 12 | 0 |
| hr | 84 | 0 | 0 |
| identity | 336 | 4 | 0 |
| notifications | 45 | 15 | 0 |
| other | 10 | 4 | 0 |
| portal | 105 | 15 | 0 |
| projects | 72 | 60 | 0 |
| reports | 1 | 0 | 0 |
| settings | 75 | 30 | 0 |
| taskmanagement | 39 | 34 | 0 |
| tenant | 188 | 100 | 0 |
| timetracking | 9 | 8 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 2 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 2 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 2 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## What the runs did, in order

```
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
2026-12-28 09:09Z - Delta Sparks - ai_chat
    capability turn: seconds=1.06, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.39, replyType=answer, expected=action_result
    act decision turn: seconds=1.84, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.41, replyType=answer, expected=answer/unverified_answer
2026-12-28 10:49Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 10:49Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
```

## Findings
- Delta Sparks: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Delta Sparks: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 2865 | 3621 | 3621 | x1.15 |
| `POST /api/ai/chat` | 4 | 0.0% | 1062 | 1844 | 1844 | x0.95 |
| `GET /api/projects` | 12 | 0.0% | 963 | 1137 | 1171 | x0.93 |
| `GET /api/content/kanban` | 2 | 0.0% | 525 | 1104 | 1104 | x1.99 |
| `GET /api/tenant/agencies/{id}/team-members` | 84 | 0.0% | 532 | 908 | 1031 | x1.04 |
| `GET /api/crm/client-portal/access` | 15 | 0.0% | 678 | 891 | 911 | x0.96 |
| `GET /api/timetracking/entries` | 1 | 0.0% | 837 | 837 | 837 | x0.78 |
| `GET /api/reports/monthly` | 1 | 0.0% | 834 | 834 | 834 | x0.93 |
| `GET /api/crm/clients` | 81 | 0.0% | 561 | 823 | 908 | x0.94 |
| `GET /api/identity/profile` | 15 | 0.0% | 611 | 811 | 1080 | x1.00 |
| `GET /api/crm/client-portal/approvals` | 15 | 0.0% | 585 | 808 | 3524 | x0.91 |
| `POST /api/tasks/{id}/complete` | 4 | 0.0% | 511 | 773 | 773 | x1.40 |
| `GET /api/crm/client-portal/me` | 15 | 0.0% | 525 | 768 | 1011 | x1.01 |
| `GET /api/tasks` | 5 | 0.0% | 602 | 759 | 759 | x1.08 |
| `POST /api/identity/auth/login` | 128 | 0.0% | 579 | 754 | 807 | x0.90 |
| `GET /api/crm/client-portal/requests` | 15 | 0.0% | 618 | 738 | 774 | x0.91 |
| `POST /api/timetracking/entries` | 8 | 0.0% | 558 | 737 | 737 | x1.07 |
| `GET /api/notifications` | 15 | 0.0% | 513 | 713 | 868 | x0.94 |
| `POST /api/tasks/{id}/comments` | 8 | 0.0% | 529 | 685 | 685 | x1.03 |
| `POST /api/projects` | 20 | 0.0% | 533 | 678 | 698 | x0.99 |

## Top 10 slowest (p95)
- `GET /api/projects` p95 1137ms (n=12)
- `GET /api/tenant/agencies/{id}/team-members` p95 908ms (n=84)
- `GET /api/crm/client-portal/access` p95 891ms (n=15)
- `GET /api/crm/clients` p95 823ms (n=81)
- `GET /api/identity/profile` p95 811ms (n=15)
- `GET /api/crm/client-portal/approvals` p95 808ms (n=15)
- `GET /api/crm/client-portal/me` p95 768ms (n=15)
- `GET /api/tasks` p95 759ms (n=5)
- `POST /api/identity/auth/login` p95 754ms (n=128)
- `GET /api/crm/client-portal/requests` p95 738ms (n=15)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

32 stories ran against 61 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
