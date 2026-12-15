# AgencyOS simulation report - 2026-12-15T08:13Z

Window: last 24h - 14 bursts, 6041 requests (1979 writes), error rate 4.8%, cold starts 0

Runs fired: 14 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 252 | 0 | 0 |
| content | 107 | 54 | 15 |
| crm | 656 | 52 | 41 |
| finance | 126 | 82 | 0 |
| hr | 309 | 0 | 66 |
| identity | 1545 | 10 | 9 |
| notifications | 126 | 42 | 0 |
| other | 112 | 30 | 0 |
| portal | 864 | 372 | 60 |
| projects | 590 | 501 | 55 |
| reports | 5 | 0 | 0 |
| settings | 270 | 84 | 0 |
| taskmanagement | 272 | 232 | 1 |
| tenant | 744 | 468 | 45 |
| timetracking | 63 | 52 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 66 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `POST /api/projects/{id}/members` | 403 | 41 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 40 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `GET /api/crm/clients/{id}` | 403 | 28 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 14 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 14 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 13 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 502 | 5 | {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"Th |
| `POST /api/identity/auth/register/owner` | 503 | 5 | Deploying 51493199d603, back in a moment. |
| `GET /api/identity/signup-policy` | 503 | 4 | Deploying 51493199d603, back in a moment. |
| `POST /api/tasks/{id}/comments` | 503 | 1 | The service is unavailable. |
| `POST /api/content` | 400 | 1 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist i |

## Alerts
- p95 doubled: GET /api/subscriptions/my-modules 370ms -> 1064ms (x2.88)
- p95 doubled: GET /api/identity/profile/settings 347ms -> 798ms (x2.3)
- new error: POST /api/tasks/{id}/comments | 503 |  (x1)
- new error: POST /api/tenant/agencies/{id}/invitations/team-member | 502 | Email Not Sent (x5)
- new error: POST /api/identity/auth/register/owner | 503 |  (x5)
- new error: GET /api/identity/signup-policy | 503 |  (x4)

## Findings
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 7 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/identity/auth/register/owner` | 10 | 50.0% | 545 | 10294 | 10294 | - |
| `POST /api/tenant/agencies` | 5 | 0.0% | 1482 | 3340 | 3340 | - |
| `POST /api/ai/chat` | 20 | 0.0% | 2147 | 3077 | 3153 | - |
| `POST /api/tasks/{id}/status` | 14 | 0.0% | 498 | 1894 | 11287 | - |
| `POST /api/campaigns` | 10 | 0.0% | 589 | 1687 | 1687 | - |
| `GET /api/subscriptions/my-modules` | 42 | 0.0% | 460 | 1064 | 1723 | x2.88 |
| `POST /api/finance/invoices/{id}/send` | 14 | 0.0% | 691 | 1038 | 16416 | - |
| `GET /api/projects` | 89 | 0.0% | 698 | 958 | 1064 | - |
| `GET /api/crm/client-portal/access` | 42 | 0.0% | 706 | 946 | 3252 | x1.49 |
| `POST /api/identity/auth/login` | 609 | 0.0% | 701 | 930 | 1356 | x1.54 |
| `GET /api/tenant/agencies/{id}/team-members` | 276 | 14.5% | 535 | 888 | 1236 | x1.10 |
| `GET /api/reports/monthly` | 5 | 0.0% | 652 | 883 | 883 | - |
| `GET /api/crm/clients` | 260 | 0.0% | 577 | 830 | 1017 | x1.70 |
| `GET /api/subscriptions/plans` | 42 | 0.0% | 482 | 827 | 1200 | x1.90 |
| `POST /api/tasks/{id}/submit-review` | 28 | 0.0% | 563 | 809 | 1032 | - |
| `GET /api/identity/profile/settings` | 84 | 0.0% | 418 | 798 | 1416 | x2.30 |
| `POST /api/timetracking/entries` | 52 | 0.0% | 589 | 798 | 864 | - |
| `GET /api/notifications` | 42 | 0.0% | 582 | 795 | 925 | x1.75 |
| `GET /api/campaigns` | 10 | 0.0% | 590 | 795 | 795 | - |
| `GET /api/tasks` | 40 | 0.0% | 512 | 781 | 984 | - |

## Top 10 slowest (p95)
- `POST /api/identity/auth/register/owner` p95 10294ms (n=10)
- `POST /api/tenant/agencies` p95 3340ms (n=5)
- `POST /api/ai/chat` p95 3077ms (n=20)
- `POST /api/tasks/{id}/status` p95 1894ms (n=14)
- `POST /api/campaigns` p95 1687ms (n=10)
- `GET /api/subscriptions/my-modules` p95 1064ms (n=42)
- `POST /api/finance/invoices/{id}/send` p95 1038ms (n=14)
- `GET /api/projects` p95 958ms (n=89)
- `GET /api/crm/client-portal/access` p95 946ms (n=42)
- `POST /api/identity/auth/login` p95 930ms (n=609)

## New errors
- POST /api/tasks/{id}/comments | 503 |  x1: The service is unavailable.
- POST /api/tenant/agencies/{id}/invitations/team-member | 502 | Email Not Sent x5: {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"The email provider refused the message, so it was not sent.","instance":{"Value":"
- POST /api/identity/auth/register/owner | 503 |  x5: Deploying 51493199d603, back in a moment.
- GET /api/identity/signup-policy | 503 |  x4: Deploying 51493199d603, back in a moment.

## What this window did not cover

0 stories ran against 71 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
