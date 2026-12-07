# AgencyOS simulation report - 2026-12-07T08:42Z

Window: last 24h - 4 bursts, 220 requests (31 writes), error rate 6.8%, cold starts 0

## Alerts
- new error: POST /api/crm/leads | 403 | FORBIDDEN (x2)
- new error: POST /api/finance/invoices | 403 | FORBIDDEN (x3)
- new error: POST /api/projects | 403 | FORBIDDEN (x5)
- new error: GET /api/finance/invoices | 403 | FORBIDDEN (x2)
- new error: GET /api/dashboard/owner | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks/{id}/comments | 403 | FORBIDDEN (x1)
- new error: GET /api/reports/monthly | 403 | FORBIDDEN (x1)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/content/approvals/queue` | 8 | 0.0% | 571 | 1222 | 1222 | - |
| `GET /api/tasks` | 20 | 0.0% | 562 | 1118 | 1143 | - |
| `POST /api/identity/auth/login` | 45 | 0.0% | 657 | 938 | 1099 | - |
| `POST /api/tasks/{id}/status` | 2 | 0.0% | 482 | 848 | 848 | - |
| `GET /api/crm/clients` | 15 | 0.0% | 754 | 829 | 884 | - |
| `GET /api/content/kanban` | 2 | 0.0% | 749 | 751 | 751 | - |
| `GET /api/finance/invoices` | 5 | 40.0% | 558 | 706 | 706 | - |
| `GET /api/dashboard/owner` | 9 | 11.1% | 629 | 695 | 695 | - |
| `GET /api/identity/context` | 48 | 0.0% | 474 | 667 | 1034 | - |
| `POST /api/projects` | 10 | 50.0% | 592 | 635 | 635 | - |
| `GET /api/mentions/members` | 23 | 0.0% | 476 | 610 | 637 | - |
| `POST /api/crm/leads` | 7 | 28.6% | 473 | 603 | 603 | - |
| `GET /api/timetracking/entries` | 7 | 0.0% | 581 | 601 | 601 | - |
| `GET /api/projects` | 6 | 0.0% | 557 | 592 | 592 | - |
| `POST /api/projects/{id}/members` | 7 | 0.0% | 488 | 552 | 552 | - |
| `POST /api/tasks/{id}/comments` | 1 | 100.0% | 538 | 538 | 538 | - |
| `POST /api/tasks` | 1 | 0.0% | 525 | 525 | 525 | - |
| `POST /api/finance/invoices` | 3 | 100.0% | 471 | 482 | 482 | - |
| `GET /api/reports/monthly` | 1 | 100.0% | 431 | 431 | 431 | - |

## Top 10 slowest (p95)
- `GET /api/content/approvals/queue` p95 1222ms (n=8)
- `GET /api/tasks` p95 1118ms (n=20)
- `POST /api/identity/auth/login` p95 938ms (n=45)
- `GET /api/crm/clients` p95 829ms (n=15)
- `GET /api/finance/invoices` p95 706ms (n=5)
- `GET /api/dashboard/owner` p95 695ms (n=9)
- `GET /api/identity/context` p95 667ms (n=48)
- `POST /api/projects` p95 635ms (n=10)
- `GET /api/mentions/members` p95 610ms (n=23)
- `POST /api/crm/leads` p95 603ms (n=7)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.create"]}
- POST /api/finance/invoices | 403 | FORBIDDEN x3: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.create"}
- POST /api/projects | 403 | FORBIDDEN x5: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
- GET /api/finance/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- GET /api/dashboard/owner | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Only the agency owner can open this dashboard."}
- POST /api/tasks/{id}/comments | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"This task is outside your data scope."}
- GET /api/reports/monthly | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}