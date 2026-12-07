# AgencyOS simulation report - 2026-12-07T12:17Z

Window: last 24h - 10 bursts, 1086 requests (441 writes), error rate 7.6%, cold starts 0

## Alerts
- new error: POST /api/crm/leads | 403 | FORBIDDEN (x4)
- new error: POST /api/finance/invoices | 403 | FORBIDDEN (x3)
- new error: POST /api/projects | 403 | FORBIDDEN (x5)
- new error: GET /api/finance/invoices | 403 | FORBIDDEN (x2)
- new error: GET /api/dashboard/owner | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks/{id}/comments | 403 | FORBIDDEN (x15)
- new error: GET /api/reports/monthly | 403 | FORBIDDEN (x1)
- new error: POST /api/content | 400 | Bad Request (x1)
- new error: POST /api/finance/invoices | 500 | Internal Server Error (x15)
- new error: GET /api/content/kanban | 403 | FORBIDDEN (x2)
- new error: POST /api/timetracking/entries | 403 | Forbidden (x10)
- new error: GET /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 500 | Internal Server Error (x10)
- new error: GET /api/content/approvals/queue | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 403 | FORBIDDEN (x4)
- new error: GET /api/crm/leads | 403 | FORBIDDEN (x2)
- new error: POST /api/identity/auth/register/owner | 400 | Bad Request (x2)

## What the runs did, in order

```
2026-12-07 12:11Z - Cairo Canvas - a new company signs up and invites someone
    blocked: register: POST /api/identity/auth/register/owner -> 400 Bad Request {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"CURRENT_TERMS_AND_PRIVACY_CONSENT_REQUIRED","message":"CURRENT_TERMS_AND_PRIV
2026-12-07 12:11Z - Nile & Co. Creative - a new company signs up and invites someone
    blocked: register: POST /api/identity/auth/register/owner -> 400 Bad Request {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"CURRENT_TERMS_AND_PRIVACY_CONSENT_REQUIRED","message":"CURRENT_TERMS_AND_PRIV
2026-12-07 12:11Z - Cairo Canvas - permission grant and revocation
    blocked: the app returned no user id for s6x1@agency002.test
2026-12-07 12:11Z - Nile & Co. Creative - permission grant and revocation
    blocked: the app returned no user id for s0x1@agency001.test
2026-12-07 12:11Z - Cairo Canvas - HR visibility for a period, then removed
    blocked: the app returned no user id for s2x1@agency002.test
2026-12-07 12:11Z - Nile & Co. Creative - HR visibility for a period, then removed
    blocked: the app returned no user id for s0x1@agency001.test
2026-12-07 12:11Z - Cairo Canvas - one client through a project
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    enable access: who=owner@agency002.test
    grant view and approve: who=owner@agency002.test
    agency sends a deliverable for approval: who=owner@agency002.test, approvalId=f985f90d-99f4-4bc2-947f-c619a33e7c95
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=1e292139-f063-4366-a839-968fd4621ad5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=owner@agency002.test
    after revocation: reading its own portal access -> STILL ALLOWED
    after revocation: listing its approvals -> STILL ALLOWED
    after revocation: listing its requests -> STILL ALLOWED
2026-12-07 12:11Z - Nile & Co. Creative - one client through a project
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    enable access: who=owner@agency001.test
    grant view and approve: who=owner@agency001.test
    agency sends a deliverable for approval: who=owner@agency001.test, approvalId=a6c828c8-7d41-4d77-80e2-b4247874fef1
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=24419630-cdd8-4652-bd72-0847b9005589
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=owner@agency001.test
    after revocation: reading its own portal access -> STILL ALLOWED
    after revocation: listing its approvals -> STILL ALLOWED
    after revocation: listing its requests -> STILL ALLOWED
```

## Findings
- permission 'portal access' survived its own revocation in Cairo Canvas: p3a47b4d1@portal002.test (Client) still completed listing its approvals (GET /api/crm/client-portal/approvals) after the owner cleared the override
- permission 'portal access' survived its own revocation in Cairo Canvas: p3a47b4d1@portal002.test (Client) still completed listing its requests (GET /api/crm/client-portal/requests) after the owner cleared the override
- permission 'portal access' survived its own revocation in Cairo Canvas: p3a47b4d1@portal002.test (Client) still completed reading its own portal access (GET /api/crm/client-portal/me) after the owner cleared the override
- permission 'portal access' survived its own revocation in Nile & Co. Creative: paebcab6a@portal001.test (Client) still completed listing its approvals (GET /api/crm/client-portal/approvals) after the owner cleared the override
- permission 'portal access' survived its own revocation in Nile & Co. Creative: paebcab6a@portal001.test (Client) still completed listing its requests (GET /api/crm/client-portal/requests) after the owner cleared the override
- permission 'portal access' survived its own revocation in Nile & Co. Creative: paebcab6a@portal001.test (Client) still completed reading its own portal access (GET /api/crm/client-portal/me) after the owner cleared the override

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/dashboard/owner` | 18 | 5.6% | 629 | 1213 | 1221 | - |
| `GET /api/tasks` | 52 | 3.8% | 519 | 1101 | 1118 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 5 | 0.0% | 669 | 1074 | 1074 | - |
| `GET /api/crm/clients` | 38 | 0.0% | 696 | 912 | 1436 | - |
| `POST /api/identity/auth/login` | 110 | 0.0% | 686 | 909 | 1012 | - |
| `POST /api/projects` | 30 | 16.7% | 552 | 849 | 853 | - |
| `GET /api/content/approvals/queue` | 25 | 4.0% | 512 | 787 | 1222 | - |
| `GET /api/content/kanban` | 25 | 8.0% | 612 | 751 | 780 | - |
| `POST /api/crm/client-portal/access/{id}/enable` | 2 | 0.0% | 547 | 733 | 733 | - |
| `POST /api/crm/client-portal/approvals` | 2 | 0.0% | 626 | 703 | 703 | - |
| `POST /api/crm/client-portal/requests/{id}/comments` | 4 | 0.0% | 592 | 695 | 695 | - |
| `POST /api/crm/client-portal/approvals/{id}/decision` | 2 | 0.0% | 546 | 678 | 678 | - |
| `GET /api/crm/client-portal/me` | 6 | 0.0% | 441 | 669 | 669 | - |
| `POST /api/crm/client-portal/requests` | 2 | 0.0% | 440 | 668 | 668 | - |
| `POST /api/finance/invoices` | 20 | 90.0% | 522 | 666 | 709 | - |
| `POST /api/tasks` | 50 | 4.0% | 548 | 647 | 1224 | - |
| `GET /api/identity/context` | 112 | 0.0% | 489 | 639 | 1034 | - |
| `GET /api/reports/monthly` | 3 | 33.3% | 501 | 633 | 633 | - |
| `POST /api/tasks/{id}/status` | 50 | 0.0% | 513 | 627 | 848 | - |
| `POST /api/timetracking/entries` | 40 | 25.0% | 514 | 627 | 1396 | - |

## Top 10 slowest (p95)
- `GET /api/dashboard/owner` p95 1213ms (n=18)
- `GET /api/tasks` p95 1101ms (n=52)
- `GET /api/tenant/agencies/{id}/team-members` p95 1074ms (n=5)
- `GET /api/crm/clients` p95 912ms (n=38)
- `POST /api/identity/auth/login` p95 909ms (n=110)
- `POST /api/projects` p95 849ms (n=30)
- `GET /api/content/approvals/queue` p95 787ms (n=25)
- `GET /api/content/kanban` p95 751ms (n=25)
- `GET /api/crm/client-portal/me` p95 669ms (n=6)
- `POST /api/finance/invoices` p95 666ms (n=20)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","permissions":["clients.create"]}
- POST /api/finance/invoices | 403 | FORBIDDEN x3: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.create"}
- POST /api/projects | 403 | FORBIDDEN x5: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
- GET /api/finance/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- GET /api/dashboard/owner | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Only the agency owner can open this dashboard."}
- POST /api/tasks/{id}/comments | 403 | FORBIDDEN x15: {"error":"FORBIDDEN","message":"This task is outside your data scope."}
- GET /api/reports/monthly | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- POST /api/content | 400 | Bad Request x1: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist in this agency.","instance":{"Value":"/api/content","HasValue":true}}
- POST /api/finance/invoices | 500 | Internal Server Error x15: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/kanban | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/timetracking/entries | 403 | Forbidden x10: {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Only members assigned to this task can log time on it.","message":"Only members assigned to this task can log time on it.","instance":{"Value":"/api/timetracki
- GET /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"tasks.view"}
- POST /api/content | 500 | Internal Server Error x10: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/approvals/queue | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"This project is outside your data scope."}
- POST /api/content | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.create"}
- GET /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.view"]}
- POST /api/identity/auth/register/owner | 400 | Bad Request x2: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"CURRENT_TERMS_AND_PRIVACY_CONSENT_REQUIRED","message":"CURRENT_TERMS_AND_PRIVACY_CONSENT_REQUIRED","instance":{"Value":"/api/identity/auth/register/owner","H

## What this window did not cover

8 stories ran against 40 endpoints; 6 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.