# AgencyOS simulation report - 2026-12-12T20:41Z

Window: last 24h - 2 bursts, 341 requests (57 writes), error rate 4.1%, cold starts 0

Runs fired: 2 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 36 | 0 | 0 |
| crm | 48 | 0 | 0 |
| finance | 6 | 0 | 0 |
| hr | 42 | 0 | 8 |
| identity | 69 | 0 | 0 |
| notifications | 18 | 6 | 0 |
| portal | 42 | 6 | 0 |
| projects | 6 | 6 | 0 |
| settings | 30 | 12 | 0 |
| taskmanagement | 1 | 1 | 0 |
| tenant | 43 | 26 | 6 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 8 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 6 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `GET /api/subscriptions/my-usage` | 6 | 0.0% | 501 | 16626 | 16626 | - |
| `GET /api/notifications` | 6 | 0.0% | 721 | 1942 | 1942 | - |
| `GET /api/notifications/unread-count` | 6 | 0.0% | 435 | 1189 | 1189 | - |
| `POST /api/identity/auth/login` | 25 | 0.0% | 659 | 1166 | 2215 | - |
| `POST /api/tasks` | 1 | 0.0% | 965 | 965 | 965 | - |
| `POST /api/projects` | 2 | 0.0% | 580 | 917 | 917 | - |
| `GET /api/crm/client-portal/access` | 6 | 0.0% | 642 | 894 | 894 | - |
| `GET /api/crm/client-portal/me` | 6 | 0.0% | 486 | 860 | 860 | - |
| `POST /api/notifications/{id}/read` | 6 | 0.0% | 512 | 793 | 793 | - |
| `POST /api/projects/{id}/members` | 4 | 0.0% | 630 | 748 | 748 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 17 | 35.3% | 531 | 711 | 732 | - |
| `GET /api/subscriptions/my-modules` | 6 | 0.0% | 450 | 698 | 698 | - |
| `GET /api/crm/client-portal/requests` | 6 | 0.0% | 416 | 689 | 689 | - |
| `GET /api/hr/employees` | 24 | 33.3% | 376 | 688 | 720 | - |
| `GET /api/crm/client-portal/approvals` | 6 | 0.0% | 458 | 687 | 687 | - |
| `GET /api/crm/clients` | 24 | 0.0% | 561 | 684 | 702 | - |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 26 | 0.0% | 459 | 660 | 836 | - |
| `GET /api/hr/attendance` | 6 | 0.0% | 415 | 625 | 625 | - |
| `POST /api/crm/client-portal/requests/{id}/comments` | 6 | 0.0% | 400 | 617 | 617 | - |
| `GET /api/identity/context` | 38 | 0.0% | 424 | 616 | 646 | - |

## Top 10 slowest (p95)
- `GET /api/subscriptions/my-usage` p95 16626ms (n=6)
- `GET /api/notifications` p95 1942ms (n=6)
- `GET /api/notifications/unread-count` p95 1189ms (n=6)
- `POST /api/identity/auth/login` p95 1166ms (n=25)
- `GET /api/crm/client-portal/access` p95 894ms (n=6)
- `GET /api/crm/client-portal/me` p95 860ms (n=6)
- `POST /api/notifications/{id}/read` p95 793ms (n=6)
- `GET /api/tenant/agencies/{id}/team-members` p95 711ms (n=17)
- `GET /api/subscriptions/my-modules` p95 698ms (n=6)
- `GET /api/crm/client-portal/requests` p95 689ms (n=6)

## What this window did not cover

0 stories ran against 35 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
