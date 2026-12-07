# AgencyOS simulation report - 2026-12-07T11:07Z

Window: last 24h - 6 bursts, 636 requests (232 writes), error rate 9.4%, cold starts 0

## Alerts
- new error: POST /api/crm/leads | 403 | FORBIDDEN (x2)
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

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/dashboard/owner` | 10 | 10.0% | 629 | 1221 | 1221 | - |
| `GET /api/tasks` | 36 | 5.6% | 519 | 1113 | 1143 | - |
| `POST /api/identity/auth/login` | 65 | 0.0% | 680 | 909 | 1012 | - |
| `POST /api/projects` | 30 | 16.7% | 552 | 849 | 853 | - |
| `GET /api/crm/clients` | 30 | 0.0% | 694 | 829 | 884 | - |
| `GET /api/content/approvals/queue` | 25 | 4.0% | 512 | 787 | 1222 | - |
| `GET /api/content/kanban` | 17 | 11.8% | 634 | 749 | 751 | - |
| `GET /api/finance/invoices` | 8 | 25.0% | 515 | 706 | 706 | - |
| `GET /api/identity/context` | 71 | 0.0% | 500 | 662 | 984 | - |
| `GET /api/reports/monthly` | 3 | 33.3% | 501 | 633 | 633 | - |
| `POST /api/crm/leads` | 27 | 7.4% | 503 | 603 | 679 | - |
| `POST /api/tasks/{id}/status` | 26 | 0.0% | 512 | 603 | 848 | - |
| `GET /api/timetracking/entries` | 15 | 0.0% | 557 | 600 | 601 | - |
| `GET /api/mentions/members` | 103 | 0.0% | 488 | 596 | 637 | - |
| `POST /api/content` | 5 | 100.0% | 523 | 596 | 596 | - |
| `GET /api/projects` | 21 | 0.0% | 530 | 592 | 613 | - |
| `POST /api/tasks/{id}/submit-review` | 13 | 0.0% | 542 | 580 | 594 | - |
| `POST /api/tasks` | 18 | 11.1% | 547 | 567 | 677 | - |
| `POST /api/finance/invoices` | 12 | 100.0% | 511 | 550 | 666 | - |
| `POST /api/projects/{id}/members` | 36 | 0.0% | 520 | 547 | 652 | - |

## Top 10 slowest (p95)
- `GET /api/dashboard/owner` p95 1221ms (n=10)
- `GET /api/tasks` p95 1113ms (n=36)
- `POST /api/identity/auth/login` p95 909ms (n=65)
- `POST /api/projects` p95 849ms (n=30)
- `GET /api/crm/clients` p95 829ms (n=30)
- `GET /api/content/approvals/queue` p95 787ms (n=25)
- `GET /api/content/kanban` p95 749ms (n=17)
- `GET /api/finance/invoices` p95 706ms (n=8)
- `GET /api/identity/context` p95 662ms (n=71)
- `POST /api/crm/leads` p95 603ms (n=27)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.create"]}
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