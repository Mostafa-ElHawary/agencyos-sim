# AgencyOS simulation report - 2026-12-07T11:13Z

Window: last 24h - 8 bursts, 836 requests (320 writes), error rate 8.6%, cold starts 0

## Alerts
- new error: POST /api/crm/leads | 403 | FORBIDDEN (x4)
- new error: POST /api/finance/invoices | 403 | FORBIDDEN (x3)
- new error: POST /api/projects | 403 | FORBIDDEN (x5)
- new error: GET /api/finance/invoices | 403 | FORBIDDEN (x2)
- new error: GET /api/dashboard/owner | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks/{id}/comments | 403 | FORBIDDEN (x15)
- new error: GET /api/reports/monthly | 403 | FORBIDDEN (x1)
- new error: POST /api/content | 400 | Bad Request (x1)
- new error: POST /api/finance/invoices | 500 | Internal Server Error (x11)
- new error: GET /api/content/kanban | 403 | FORBIDDEN (x2)
- new error: POST /api/timetracking/entries | 403 | Forbidden (x10)
- new error: GET /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 500 | Internal Server Error (x6)
- new error: GET /api/content/approvals/queue | 403 | FORBIDDEN (x1)
- new error: POST /api/tasks | 403 | FORBIDDEN (x2)
- new error: POST /api/content | 403 | FORBIDDEN (x4)
- new error: GET /api/crm/leads | 403 | FORBIDDEN (x2)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/dashboard/owner` | 14 | 7.1% | 629 | 1119 | 1221 | - |
| `GET /api/tasks` | 44 | 4.5% | 519 | 1113 | 1143 | - |
| `POST /api/identity/auth/login` | 89 | 0.0% | 684 | 938 | 1012 | - |
| `POST /api/projects` | 30 | 16.7% | 552 | 849 | 853 | - |
| `GET /api/crm/clients` | 34 | 0.0% | 696 | 829 | 912 | - |
| `GET /api/content/approvals/queue` | 25 | 4.0% | 512 | 787 | 1222 | - |
| `GET /api/content/kanban` | 21 | 9.5% | 627 | 751 | 780 | - |
| `GET /api/identity/context` | 89 | 0.0% | 489 | 662 | 984 | - |
| `POST /api/crm/leads/{id}/stage` | 8 | 0.0% | 382 | 652 | 652 | - |
| `GET /api/reports/monthly` | 3 | 33.3% | 501 | 633 | 633 | - |
| `GET /api/projects` | 29 | 0.0% | 530 | 623 | 636 | - |
| `POST /api/tasks` | 34 | 5.9% | 547 | 618 | 677 | - |
| `POST /api/crm/leads` | 39 | 10.3% | 499 | 603 | 679 | - |
| `POST /api/tasks/{id}/status` | 38 | 0.0% | 512 | 603 | 848 | - |
| `POST /api/content` | 11 | 100.0% | 556 | 603 | 603 | - |
| `GET /api/timetracking/entries` | 19 | 0.0% | 557 | 600 | 601 | - |
| `GET /api/finance/invoices` | 12 | 16.7% | 515 | 594 | 706 | - |
| `POST /api/tasks/{id}/submit-review` | 21 | 0.0% | 542 | 591 | 594 | - |
| `POST /api/timetracking/entries` | 32 | 31.2% | 513 | 580 | 810 | - |
| `POST /api/tasks/{id}/review/decision` | 17 | 0.0% | 526 | 577 | 589 | - |

## Top 10 slowest (p95)
- `GET /api/dashboard/owner` p95 1119ms (n=14)
- `GET /api/tasks` p95 1113ms (n=44)
- `POST /api/identity/auth/login` p95 938ms (n=89)
- `POST /api/projects` p95 849ms (n=30)
- `GET /api/crm/clients` p95 829ms (n=34)
- `GET /api/content/approvals/queue` p95 787ms (n=25)
- `GET /api/content/kanban` p95 751ms (n=21)
- `GET /api/identity/context` p95 662ms (n=89)
- `POST /api/crm/leads/{id}/stage` p95 652ms (n=8)
- `GET /api/projects` p95 623ms (n=29)

## New errors
- POST /api/crm/leads | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","permissions":["clients.create"]}
- POST /api/finance/invoices | 403 | FORBIDDEN x3: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.create"}
- POST /api/projects | 403 | FORBIDDEN x5: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
- GET /api/finance/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- GET /api/dashboard/owner | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Only the agency owner can open this dashboard."}
- POST /api/tasks/{id}/comments | 403 | FORBIDDEN x15: {"error":"FORBIDDEN","message":"This task is outside your data scope."}
- GET /api/reports/monthly | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
- POST /api/content | 400 | Bad Request x1: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist in this agency.","instance":{"Value":"/api/content","HasValue":true}}
- POST /api/finance/invoices | 500 | Internal Server Error x11: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/kanban | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/timetracking/entries | 403 | Forbidden x10: {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Only members assigned to this task can log time on it.","message":"Only members assigned to this task can log time on it.","instance":{"Value":"/api/timetracki
- GET /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"tasks.view"}
- POST /api/content | 500 | Internal Server Error x6: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/content/approvals/queue | 403 | FORBIDDEN x1: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.view"}
- POST /api/tasks | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"This project is outside your data scope."}
- POST /api/content | 403 | FORBIDDEN x4: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.create"}
- GET /api/crm/leads | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","permissions":["clients.view"]}