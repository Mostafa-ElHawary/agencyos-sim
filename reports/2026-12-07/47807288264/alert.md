# AgencyOS simulation report - 2026-12-07T11:10Z

Window: last 24h - 7 bursts, 724 requests (269 writes), error rate 9.4%, cold starts 0

## Alerts
- new error: POST /api/crm/leads | 403 | FORBIDDEN (x4)
- new error: POST /api/finance/invoices | 403 | FORBIDDEN (x3)
- new error: POST /api/projects | 403 | FORBIDDEN (x5)
- new error: GET /api/finance/invoices | 403 | FORBIDDEN (x2)
- new error: GET /api/dashboard/owner | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks/{id}/comments | 403 | FORBIDDEN (x15)
- new error: GET /api/reports/monthly | 403 | FORBIDDEN (x1)
- new error: POST /api/content | 400 | Bad Request (x1)
- new error: POST /api/finance/invoices | 500 | Internal Server Error (x9)
- new error: GET /api/content/kanban | 403 | FORBIDDEN (x2)
- new error: POST /api/timetracking/entries | 403 | Forbidden (x10)
- new error: GET /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 500 | Internal Server Error (x4)
- new error: GET /api/content/approvals/queue | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 403 | FORBIDDEN (x4)
- new error: GET /api/crm/leads | 403 | FORBIDDEN (x2)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/dashboard/owner` | 12 | 8.3% | 661 | 1119 | 1221 | - |
| `GET /api/tasks` | 40 | 5.0% | 534 | 1113 | 1143 | - |
| `POST /api/identity/auth/login` | 77 | 0.0% | 694 | 938 | 1012 | - |
| `POST /api/projects` | 30 | 16.7% | 552 | 849 | 853 | - |
| `GET /api/crm/clients` | 32 | 0.0% | 696 | 829 | 912 | - |
| `GET /api/content/approvals/queue` | 25 | 4.0% | 512 | 787 | 1222 | - |
| `GET /api/content/kanban` | 19 | 10.5% | 634 | 751 | 780 | - |
| `GET /api/finance/invoices` | 10 | 20.0% | 515 | 706 | 706 | - |
| `GET /api/identity/context` | 75 | 0.0% | 504 | 662 | 984 | - |
| `GET /api/reports/monthly` | 3 | 33.3% | 501 | 633 | 633 | - |
| `POST /api/tasks` | 26 | 7.7% | 556 | 624 | 677 | - |
| `GET /api/projects` | 25 | 0.0% | 540 | 623 | 636 | - |
| `POST /api/crm/leads` | 29 | 13.8% | 505 | 603 | 679 | - |
| `POST /api/tasks/{id}/status` | 32 | 0.0% | 520 | 603 | 848 | - |
| `POST /api/content` | 9 | 100.0% | 567 | 603 | 603 | - |
| `GET /api/timetracking/entries` | 17 | 0.0% | 558 | 600 | 601 | - |
| `POST /api/timetracking/entries` | 28 | 35.7% | 516 | 591 | 810 | - |
| `POST /api/tasks/{id}/submit-review` | 17 | 0.0% | 548 | 591 | 594 | - |
| `GET /api/mentions/members` | 118 | 0.0% | 490 | 577 | 637 | - |
| `POST /api/tasks/{id}/review/decision` | 15 | 0.0% | 526 | 577 | 589 | - |

## Top 10 slowest (p95)
- `GET /api/dashboard/owner` p95 1119ms (n=12)
- `GET /api/tasks` p95 1113ms (n=40)
- `POST /api/identity/auth/login` p95 938ms (n=77)
- `POST /api/projects` p95 849ms (n=30)
- `GET /api/crm/clients` p95 829ms (n=32)
- `GET /api/content/approvals/queue` p95 787ms (n=25)
- `GET /api/content/kanban` p95 751ms (n=19)
- `GET /api/finance/invoices` p95 706ms (n=10)
- `GET /api/identity/context` p95 662ms (n=75)
- `POST /api/tasks` p95 624ms (n=26)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","permissions":["clients.create"]}
- POST /api/finance/invoices | 403 | FORBIDDEN x3: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.create"}
- POST /api/projects | 403 | FORBIDDEN x5: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
- GET /api/finance/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- GET /api/dashboard/owner | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Only the agency owner can open this dashboard."}
- POST /api/tasks/{id}/comments | 403 | FORBIDDEN x15: {"error":"FORBIDDEN","message":"This task is outside your data scope."}
- GET /api/reports/monthly | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- POST /api/content | 400 | Bad Request x1: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist in this agency.","instance":{"Value":"/api/content","HasValue":true}}
- POST /api/finance/invoices | 500 | Internal Server Error x9: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/kanban | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/timetracking/entries | 403 | Forbidden x10: {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Only members assigned to this task can log time on it.","message":"Only members assigned to this task can log time on it.","instance":{"Value":"/api/timetracki
- GET /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"tasks.view"}
- POST /api/content | 500 | Internal Server Error x4: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/approvals/queue | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"This project is outside your data scope."}
- POST /api/content | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.create"}
- GET /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.view"]}