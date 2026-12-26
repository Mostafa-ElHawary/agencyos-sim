# AgencyOS simulation report - 2026-12-26T11:37Z

Window: last 24h - 3 bursts, 472 requests (79 writes), error rate 0.2%, cold starts 0

Runs fired: 3 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 54 | 0 | 0 |
| content | 1 | 1 | 0 |
| crm | 72 | 0 | 1 |
| finance | 9 | 0 | 0 |
| hr | 45 | 0 | 0 |
| identity | 92 | 4 | 0 |
| notifications | 27 | 9 | 0 |
| other | 4 | 4 | 0 |
| portal | 63 | 9 | 0 |
| projects | 3 | 2 | 0 |
| settings | 45 | 18 | 0 |
| tenant | 61 | 32 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 1 | {"error":"FORBIDDEN","permissions":["clients.view"]} |

## What the runs did, in order

```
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
- Falcon Frame: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Falcon Frame: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Falcon Frame: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- permission story skipped for 7 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 2871 | 2926 | 2926 | x0.94 |
| `GET /api/projects` | 1 | 0.0% | 1137 | 1137 | 1137 | x0.90 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 24 | 0.0% | 554 | 975 | 3227 | x1.27 |
| `GET /api/crm/client-portal/access` | 9 | 0.0% | 752 | 893 | 893 | x0.92 |
| `POST /api/ai/chat` | 4 | 0.0% | 623 | 853 | 853 | x0.93 |
| `GET /api/tenant/agencies/{id}/team-members` | 25 | 0.0% | 536 | 846 | 1119 | x0.92 |
| `GET /api/identity/profile` | 9 | 0.0% | 616 | 842 | 842 | x1.04 |
| `GET /api/crm/client-portal/requests` | 9 | 0.0% | 660 | 787 | 787 | x0.90 |
| `GET /api/crm/client-portal/approvals` | 9 | 0.0% | 616 | 747 | 747 | x0.89 |
| `GET /api/subscriptions/my-usage` | 9 | 0.0% | 525 | 736 | 736 | x1.14 |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 4 | 0.0% | 471 | 722 | 722 | x1.30 |
| `GET /api/crm/client-portal/me` | 9 | 0.0% | 543 | 720 | 720 | x0.90 |
| `GET /api/crm/clients` | 38 | 0.0% | 567 | 719 | 866 | x0.81 |
| `GET /api/notifications` | 9 | 0.0% | 566 | 711 | 711 | x0.93 |
| `POST /api/identity/auth/login` | 36 | 0.0% | 554 | 702 | 727 | x0.79 |
| `GET /api/hr/settings` | 9 | 0.0% | 511 | 698 | 698 | x1.06 |
| `GET /api/crm/client-portal/tasks` | 9 | 0.0% | 439 | 683 | 683 | x1.08 |
| `GET /api/crm/client-portal/requests/{id}` | 9 | 0.0% | 470 | 674 | 674 | x0.93 |
| `GET /api/subscriptions/plans` | 9 | 0.0% | 508 | 665 | 665 | x1.03 |
| `GET /api/hr/employees` | 18 | 0.0% | 469 | 644 | 680 | x1.02 |

## Top 10 slowest (p95)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 975ms (n=24)
- `GET /api/crm/client-portal/access` p95 893ms (n=9)
- `GET /api/tenant/agencies/{id}/team-members` p95 846ms (n=25)
- `GET /api/identity/profile` p95 842ms (n=9)
- `GET /api/crm/client-portal/requests` p95 787ms (n=9)
- `GET /api/crm/client-portal/approvals` p95 747ms (n=9)
- `GET /api/subscriptions/my-usage` p95 736ms (n=9)
- `GET /api/crm/client-portal/me` p95 720ms (n=9)
- `GET /api/crm/clients` p95 719ms (n=38)
- `GET /api/notifications` p95 711ms (n=9)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

21 stories ran against 42 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
