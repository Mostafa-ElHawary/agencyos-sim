# AgencyOS simulation report - 2026-12-14T11:39Z

Window: last 24h - 4 bursts, 1415 requests (404 writes), error rate 4.9%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 22 | 12 | 3 |
| crm | 168 | 12 | 9 |
| finance | 31 | 18 | 0 |
| hr | 99 | 0 | 26 |
| identity | 402 | 0 | 0 |
| notifications | 36 | 12 | 0 |
| other | 19 | 10 | 0 |
| portal | 84 | 12 | 0 |
| projects | 128 | 111 | 12 |
| reports | 1 | 0 | 0 |
| settings | 60 | 24 | 0 |
| taskmanagement | 63 | 51 | 0 |
| tenant | 216 | 130 | 20 |
| timetracking | 14 | 12 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 26 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 20 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `POST /api/projects/{id}/members` | 403 | 9 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/crm/clients/{id}` | 403 | 6 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 3 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 3 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 3 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## Alerts
- p95 doubled: GET /api/mentions/members 487ms -> 1149ms (x2.36)
- p95 doubled: POST /api/crm/client-portal/requests/{id}/comments 523ms -> 1329ms (x2.54)
- p95 doubled: GET /api/crm/client-portal/approvals 591ms -> 1201ms (x2.03)
- p95 doubled: GET /api/crm/client-portal/tasks 476ms -> 1089ms (x2.29)
- p95 doubled: GET /api/crm/client-portal/access 833ms -> 3095ms (x3.72)
- p95 doubled: GET /api/subscriptions/my-seats 465ms -> 1115ms (x2.4)
- p95 doubled: GET /api/subscriptions/plans 528ms -> 1162ms (x2.2)
- p95 doubled: GET /api/identity/profile/settings 450ms -> 1416ms (x3.15)
- p95 doubled: PUT /api/identity/profile/settings 563ms -> 1262ms (x2.24)

## Findings
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 10 | 0.0% | 2294 | 3153 | 3153 | - |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 724 | 3095 | 3252 | x3.72 |
| `POST /api/tasks/{id}/status` | 3 | 0.0% | 522 | 1894 | 1894 | x3.94 |
| `GET /api/identity/profile` | 12 | 0.0% | 585 | 1420 | 1678 | x1.85 |
| `GET /api/identity/profile/settings` | 24 | 0.0% | 425 | 1416 | 1434 | x3.15 |
| `POST /api/crm/client-portal/requests/{id}/comments` | 12 | 0.0% | 458 | 1329 | 1949 | x2.54 |
| `GET /api/crm/client-portal/requests/{id}` | 12 | 0.0% | 533 | 1317 | 1595 | x1.93 |
| `PUT /api/identity/profile/settings` | 24 | 0.0% | 431 | 1262 | 1302 | x2.24 |
| `GET /api/crm/client-portal/approvals` | 12 | 0.0% | 498 | 1201 | 1209 | x2.03 |
| `GET /api/subscriptions/plans` | 12 | 0.0% | 504 | 1162 | 1200 | x2.20 |
| `GET /api/mentions/members` | 28 | 0.0% | 442 | 1149 | 1617 | x2.36 |
| `GET /api/subscriptions/my-seats` | 12 | 0.0% | 434 | 1115 | 1378 | x2.40 |
| `GET /api/crm/client-portal/tasks` | 12 | 0.0% | 444 | 1089 | 1369 | x2.29 |
| `GET /api/subscriptions/my-modules` | 12 | 0.0% | 461 | 1064 | 1723 | x1.52 |
| `GET /api/crm/client-portal/me` | 12 | 0.0% | 643 | 1063 | 1239 | x1.58 |
| `GET /api/subscriptions/my-usage` | 12 | 0.0% | 484 | 1060 | 1348 | x1.90 |
| `GET /api/subscriptions/my-overview` | 12 | 0.0% | 485 | 976 | 1396 | x1.74 |
| `GET /api/crm/client-portal/requests` | 12 | 0.0% | 515 | 959 | 1467 | x1.61 |
| `GET /api/subscriptions/me` | 12 | 0.0% | 444 | 928 | 1415 | x1.86 |
| `GET /api/finance/portal/invoices` | 12 | 0.0% | 464 | 918 | 1649 | x1.92 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 3153ms (n=10)
- `GET /api/crm/client-portal/access` p95 3095ms (n=12)
- `GET /api/identity/profile` p95 1420ms (n=12)
- `GET /api/identity/profile/settings` p95 1416ms (n=24)
- `POST /api/crm/client-portal/requests/{id}/comments` p95 1329ms (n=12)
- `GET /api/crm/client-portal/requests/{id}` p95 1317ms (n=12)
- `PUT /api/identity/profile/settings` p95 1262ms (n=24)
- `GET /api/crm/client-portal/approvals` p95 1201ms (n=12)
- `GET /api/subscriptions/plans` p95 1162ms (n=12)
- `GET /api/mentions/members` p95 1149ms (n=28)

## What this window did not cover

0 stories ran against 57 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
