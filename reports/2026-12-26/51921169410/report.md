# AgencyOS simulation report - 2026-12-26T08:22Z

Window: last 24h - 4 bursts, 821 requests (185 writes), error rate 0.5%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 9 | 6 | 1 |
| crm | 122 | 4 | 3 |
| finance | 18 | 6 | 0 |
| hr | 60 | 0 | 0 |
| identity | 194 | 4 | 0 |
| notifications | 36 | 12 | 0 |
| other | 11 | 8 | 0 |
| portal | 84 | 12 | 0 |
| projects | 38 | 32 | 0 |
| reports | 1 | 0 | 0 |
| settings | 60 | 24 | 0 |
| taskmanagement | 19 | 17 | 0 |
| tenant | 101 | 56 | 0 |
| timetracking | 4 | 4 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 2 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 1 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 1 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## What the runs did, in order

```
2026-12-25 09:45Z - Delta Sparks - ai_chat
    capability turn: seconds=0.92, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.57, replyType=answer, expected=action_result
    act decision turn: seconds=0.6, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.83, replyType=answer, expected=answer/unverified_answer
2026-12-25 16:58Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-25 16:58Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-25 16:58Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-25 16:58Z - Falcon Frame - permission
2026-12-25 16:58Z - Gulf Reach Media - permission
2026-12-25 16:58Z - Nile & Co. Creative - permission
2026-12-25 16:58Z - Oasis Nine - permission
2026-12-25 16:58Z - Palm Line Agency - permission
2026-12-25 16:58Z - Sahara Studio - permission
2026-12-25 16:58Z - Mosaic House - permission
2026-12-25 21:51Z - Falcon Frame - ai_chat
    capability turn: seconds=0.85, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.62, replyType=answer, expected=action_result
    act decision turn: seconds=0.57, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.6, replyType=answer, expected=answer/unverified_answer
2026-12-26 01:57Z - Cairo Canvas - signup
2026-12-26 01:57Z - Delta Sparks - signup
2026-12-26 01:57Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=d5caf46a-5e1c-4365-8cd0-d38abdf85a63
    create agency: agencyId=b4d38905-b0f4-470d-863e-e30d3b675709
    context: agencyId=b4d38905-b0f4-470d-863e-e30d3b675709, role=['OWNER']
    invite: invitationId=652f6d94-ecf2-4818-b51f-15cdb458d09e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 01:57Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=a3b428a0-94df-4fc7-b1f4-8893b9e610ec
    create agency: agencyId=f53ba930-82d9-4612-abeb-3bcce9bf7231
    context: agencyId=f53ba930-82d9-4612-abeb-3bcce9bf7231, role=['OWNER']
    invite: invitationId=9bb62a1a-dfbb-4f56-b1a6-52b8f5bf2f3c
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 01:57Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=2ff197a7-9997-46a3-984c-8f7ac607e13d
    create agency: agencyId=a4e07c10-f3a8-4d6f-8cca-e1d25f205c2a
    context: agencyId=a4e07c10-f3a8-4d6f-8cca-e1d25f205c2a, role=['OWNER']
    invite: invitationId=c2a58d8d-4978-482c-ab15-7fff25ee464e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 01:57Z - Nile & Co. Creative - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=ec7db5a8-6fed-43f4-94e8-a72587acc5e3
    create agency: agencyId=3bb90a92-2512-4f46-ab61-684e1fb2bfdd
    context: agencyId=3bb90a92-2512-4f46-ab61-684e1fb2bfdd, role=['OWNER']
    invite: invitationId=2d14a760-b61b-423d-9bf4-cd687ee10612
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-26 01:57Z - Oasis Nine - signup
2026-12-26 01:57Z - Palm Line Agency - signup
2026-12-26 01:57Z - Sahara Studio - signup
2026-12-26 01:57Z - Mosaic House - signup
```

## Findings
- Delta Sparks: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Delta Sparks: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Falcon Frame: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Falcon Frame: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Falcon Frame: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- permission story skipped for 7 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 2871 | 2926 | 2926 | x0.94 |
| `GET /api/projects` | 6 | 0.0% | 1073 | 1293 | 1293 | x1.03 |
| `GET /api/tenant/agencies/{id}/team-members` | 41 | 0.0% | 573 | 1022 | 1119 | x1.13 |
| `GET /api/reports/monthly` | 1 | 0.0% | 995 | 995 | 995 | - |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 48 | 0.0% | 564 | 974 | 3227 | x1.30 |
| `POST /api/ai/chat` | 8 | 0.0% | 623 | 917 | 917 | x0.06 |
| `POST /api/projects` | 11 | 0.0% | 593 | 913 | 913 | x1.24 |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 851 | 893 | 1013 | x0.93 |
| `POST /api/timetracking/entries` | 4 | 0.0% | 746 | 865 | 865 | x1.01 |
| `GET /api/crm/clients` | 60 | 0.0% | 664 | 847 | 892 | x0.95 |
| `GET /api/identity/profile` | 12 | 0.0% | 653 | 842 | 1034 | x1.04 |
| `POST /api/tasks` | 6 | 0.0% | 610 | 820 | 820 | x1.03 |
| `GET /api/crm/client-portal/requests` | 12 | 0.0% | 694 | 808 | 876 | x0.93 |
| `POST /api/finance/invoices` | 3 | 0.0% | 575 | 764 | 764 | x1.06 |
| `GET /api/crm/client-portal/approvals` | 12 | 0.0% | 711 | 754 | 840 | x0.89 |
| `POST /api/tasks/{id}/comments` | 4 | 0.0% | 653 | 744 | 744 | x0.95 |
| `GET /api/crm/client-portal/me` | 12 | 0.0% | 718 | 739 | 796 | x0.93 |
| `POST /api/identity/auth/login` | 75 | 0.0% | 619 | 725 | 756 | x0.84 |
| `GET /api/notifications` | 12 | 0.0% | 667 | 725 | 793 | x0.95 |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 4 | 0.0% | 471 | 722 | 722 | x1.30 |

## Top 10 slowest (p95)
- `GET /api/projects` p95 1293ms (n=6)
- `GET /api/tenant/agencies/{id}/team-members` p95 1022ms (n=41)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 974ms (n=48)
- `POST /api/ai/chat` p95 917ms (n=8)
- `POST /api/projects` p95 913ms (n=11)
- `GET /api/crm/client-portal/access` p95 893ms (n=12)
- `GET /api/crm/clients` p95 847ms (n=60)
- `GET /api/identity/profile` p95 842ms (n=12)
- `POST /api/tasks` p95 820ms (n=6)
- `GET /api/crm/client-portal/requests` p95 808ms (n=12)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

22 stories ran against 60 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.

## What these totals exclude (note added 2026-12-26T08:29Z)

Run 51920459541 (schedule, main) died inside a host restart window between 08:15:24Z and 08:17:46Z, when POST /api/identity/auth/login was answered 503 "Diagnostic restart, back in a moment." The old process was killed by the memory guard at 08:17:37Z (working set 438 MB against the 256 MB plan) and the site answered 502/503 until a new process came up at 08:19:14Z. That run's 139 requests are NOT in the totals above, and it is not counted among the four bursts. The numbers above are unchanged; this note records what they exclude.
