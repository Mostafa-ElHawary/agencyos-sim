# AgencyOS simulation report - 2026-12-07T08:39Z

Window: last 24h - 3 bursts, 187 requests (28 writes), error rate 8.0%, cold starts 0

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
| `POST /api/identity/auth/login` | 35 | 0.0% | 653 | 938 | 1099 | - |
| `POST /api/tasks/{id}/status` | 2 | 0.0% | 482 | 848 | 848 | - |
| `GET /api/crm/clients` | 13 | 0.0% | 752 | 772 | 783 | - |
| `GET /api/content/kanban` | 2 | 0.0% | 749 | 751 | 751 | - |
| `GET /api/finance/invoices` | 5 | 40.0% | 558 | 706 | 706 | - |
| `GET /api/dashboard/owner` | 9 | 11.1% | 629 | 695 | 695 | - |
| `POST /api/projects` | 9 | 55.6% | 592 | 635 | 635 | - |
| `POST /api/crm/leads` | 7 | 28.6% | 473 | 603 | 603 | - |
| `GET /api/timetracking/entries` | 7 | 0.0% | 581 | 601 | 601 | - |
| `GET /api/identity/context` | 34 | 0.0% | 457 | 592 | 1034 | - |
| `GET /api/projects` | 6 | 0.0% | 557 | 592 | 592 | - |
| `GET /api/mentions/members` | 19 | 0.0% | 450 | 577 | 596 | - |
| `POST /api/tasks/{id}/comments` | 1 | 100.0% | 538 | 538 | 538 | - |
| `POST /api/tasks` | 1 | 0.0% | 525 | 525 | 525 | - |
| `POST /api/projects/{id}/members` | 5 | 0.0% | 483 | 497 | 497 | - |
| `POST /api/finance/invoices` | 3 | 100.0% | 471 | 482 | 482 | - |
| `GET /api/reports/monthly` | 1 | 100.0% | 431 | 431 | 431 | - |

## Top 10 slowest (p95)
- `GET /api/content/approvals/queue` p95 1222ms (n=8)
- `GET /api/tasks` p95 1118ms (n=20)
- `POST /api/identity/auth/login` p95 938ms (n=35)
- `GET /api/crm/clients` p95 772ms (n=13)
- `GET /api/finance/invoices` p95 706ms (n=5)
- `GET /api/dashboard/owner` p95 695ms (n=9)
- `POST /api/projects` p95 635ms (n=9)
- `POST /api/crm/leads` p95 603ms (n=7)
- `GET /api/timetracking/entries` p95 601ms (n=7)
- `GET /api/identity/context` p95 592ms (n=34)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.create"]}
- POST /api/finance/invoices | 403 | FORBIDDEN x3: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.create"}
- POST /api/projects | 403 | FORBIDDEN x5: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
- GET /api/finance/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- GET /api/dashboard/owner | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Only the agency owner can open this dashboard."}
- POST /api/tasks/{id}/comments | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"This task is outside your data scope."}
- GET /api/reports/monthly | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
