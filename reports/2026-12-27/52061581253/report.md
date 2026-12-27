# AgencyOS simulation report - 2026-12-27T05:15Z

Window: last 24h - 4 bursts, 676 requests (130 writes), error rate 0.1%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 2 | 1 | 0 |
| crm | 104 | 1 | 1 |
| finance | 17 | 5 | 0 |
| hr | 69 | 0 | 0 |
| identity | 132 | 4 | 0 |
| notifications | 36 | 12 | 0 |
| other | 5 | 4 | 0 |
| portal | 84 | 12 | 0 |
| projects | 20 | 16 | 0 |
| settings | 60 | 24 | 0 |
| taskmanagement | 6 | 6 | 0 |
| tenant | 72 | 44 | 0 |
| timetracking | 1 | 1 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `POST /api/crm/leads` | 403 | 1 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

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
```

## Findings
- Nile & Co. Creative: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Nile & Co. Creative: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 3 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 3055 | 3150 | 3150 | x1.08 |
| `POST /api/ai/chat` | 4 | 0.0% | 1075 | 1945 | 1945 | x2.12 |
| `GET /api/projects` | 4 | 0.0% | 1126 | 1156 | 1156 | x0.89 |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 886 | 932 | 959 | x1.04 |
| `GET /api/crm/client-portal/approvals` | 12 | 0.0% | 740 | 889 | 921 | x1.18 |
| `GET /api/tenant/agencies/{id}/team-members` | 24 | 0.0% | 753 | 869 | 1023 | x0.85 |
| `GET /api/crm/clients` | 52 | 0.0% | 680 | 858 | 961 | x1.01 |
| `GET /api/identity/profile` | 12 | 0.0% | 764 | 815 | 825 | x0.97 |
| `GET /api/hr/employees` | 33 | 0.0% | 530 | 814 | 4701 | x1.20 |
| `GET /api/crm/client-portal/requests` | 12 | 0.0% | 765 | 811 | 1113 | x1.00 |
| `GET /api/subscriptions/my-overview` | 12 | 0.0% | 573 | 808 | 963 | x1.30 |
| `POST /api/crm/leads` | 1 | 100.0% | 774 | 774 | 774 | x1.50 |
| `GET /api/notifications` | 12 | 0.0% | 692 | 761 | 864 | x1.05 |
| `GET /api/crm/client-portal/me` | 12 | 0.0% | 719 | 757 | 764 | x1.02 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 36 | 0.0% | 556 | 757 | 823 | x0.78 |
| `POST /api/identity/auth/login` | 53 | 0.0% | 658 | 735 | 927 | x1.01 |
| `POST /api/identity/auth/register/owner` | 4 | 0.0% | 653 | 723 | 723 | x1.19 |
| `POST /api/timetracking/entries` | 1 | 0.0% | 692 | 692 | 692 | x0.80 |
| `GET /api/hr/attendance` | 12 | 0.0% | 580 | 686 | 731 | x1.13 |
| `POST /api/projects` | 5 | 0.0% | 632 | 683 | 683 | x0.75 |

## Top 10 slowest (p95)
- `GET /api/crm/client-portal/access` p95 932ms (n=12)
- `GET /api/crm/client-portal/approvals` p95 889ms (n=12)
- `GET /api/tenant/agencies/{id}/team-members` p95 869ms (n=24)
- `GET /api/crm/clients` p95 858ms (n=52)
- `GET /api/identity/profile` p95 815ms (n=12)
- `GET /api/hr/employees` p95 814ms (n=33)
- `GET /api/crm/client-portal/requests` p95 811ms (n=12)
- `GET /api/subscriptions/my-overview` p95 808ms (n=12)
- `GET /api/notifications` p95 761ms (n=12)
- `GET /api/crm/client-portal/me` p95 757ms (n=12)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

22 stories ran against 55 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
