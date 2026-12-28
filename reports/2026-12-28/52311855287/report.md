# AgencyOS simulation report - 2026-12-28T14:09Z

Window: last 24h - 4 bursts, 824 requests (178 writes), error rate 0.4%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 8 | 5 | 1 |
| crm | 123 | 4 | 2 |
| finance | 18 | 6 | 0 |
| hr | 69 | 0 | 0 |
| identity | 193 | 4 | 0 |
| notifications | 36 | 12 | 0 |
| other | 7 | 4 | 0 |
| portal | 84 | 12 | 0 |
| projects | 36 | 30 | 0 |
| settings | 60 | 24 | 0 |
| taskmanagement | 19 | 17 | 0 |
| tenant | 98 | 56 | 0 |
| timetracking | 5 | 4 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 1 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 1 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 1 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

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
| `GET /api/projects` | 6 | 0.0% | 700 | 970 | 970 | x0.79 |
| `GET /api/timetracking/entries` | 1 | 0.0% | 837 | 837 | 837 | x0.78 |
| `GET /api/tenant/agencies/{id}/team-members` | 38 | 0.0% | 500 | 827 | 944 | x0.95 |
| `GET /api/identity/profile` | 12 | 0.0% | 611 | 811 | 1080 | x1.00 |
| `GET /api/crm/client-portal/approvals` | 12 | 0.0% | 580 | 751 | 3524 | x0.84 |
| `POST /api/identity/auth/login` | 75 | 0.0% | 502 | 749 | 803 | x0.89 |
| `GET /api/crm/clients` | 62 | 0.0% | 492 | 737 | 892 | x0.84 |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 652 | 709 | 719 | x0.76 |
| `GET /api/crm/client-portal/requests` | 12 | 0.0% | 531 | 684 | 774 | x0.84 |
| `GET /api/crm/client-portal/requests/{id}` | 12 | 0.0% | 532 | 675 | 680 | x1.03 |
| `GET /api/crm/client-portal/me` | 12 | 0.0% | 525 | 660 | 768 | x0.87 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 48 | 0.0% | 416 | 644 | 757 | x0.86 |
| `GET /api/subscriptions/my-modules` | 12 | 0.0% | 413 | 620 | 673 | x1.10 |
| `GET /api/notifications` | 12 | 0.0% | 499 | 619 | 868 | x0.81 |
| `GET /api/mentions/members` | 19 | 0.0% | 360 | 604 | 709 | x1.07 |
| `POST /api/tasks` | 6 | 0.0% | 479 | 560 | 560 | x0.78 |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 4 | 0.0% | 375 | 559 | 559 | x0.99 |
| `GET /api/subscriptions/me` | 12 | 0.0% | 398 | 558 | 577 | x0.78 |

## Top 10 slowest (p95)
- `GET /api/projects` p95 970ms (n=6)
- `GET /api/tenant/agencies/{id}/team-members` p95 827ms (n=38)
- `GET /api/identity/profile` p95 811ms (n=12)
- `GET /api/crm/client-portal/approvals` p95 751ms (n=12)
- `POST /api/identity/auth/login` p95 749ms (n=75)
- `GET /api/crm/clients` p95 737ms (n=62)
- `GET /api/crm/client-portal/access` p95 709ms (n=12)
- `GET /api/crm/client-portal/requests` p95 684ms (n=12)
- `GET /api/crm/client-portal/requests/{id}` p95 675ms (n=12)
- `GET /api/crm/client-portal/me` p95 660ms (n=12)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

22 stories ran against 60 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
