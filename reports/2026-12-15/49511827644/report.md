# AgencyOS simulation report - 2026-12-15T09:49Z

Window: last 24h - 16 bursts, 6728 requests (2182 writes), error rate 4.6%, cold starts 0

Runs fired: 16 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 288 | 0 | 0 |
| content | 123 | 61 | 17 |
| crm | 746 | 59 | 47 |
| finance | 142 | 93 | 0 |
| hr | 339 | 0 | 66 |
| identity | 1708 | 10 | 9 |
| notifications | 144 | 48 | 0 |
| other | 172 | 47 | 0 |
| portal | 906 | 378 | 60 |
| projects | 667 | 560 | 62 |
| reports | 7 | 0 | 0 |
| settings | 300 | 96 | 0 |
| taskmanagement | 299 | 258 | 1 |
| tenant | 816 | 514 | 45 |
| timetracking | 71 | 58 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 66 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `POST /api/projects/{id}/members` | 403 | 46 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 40 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `GET /api/crm/clients/{id}` | 403 | 32 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 16 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 16 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 15 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 502 | 5 | {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"Th |
| `POST /api/identity/auth/register/owner` | 503 | 5 | Deploying 51493199d603, back in a moment. |
| `GET /api/identity/signup-policy` | 503 | 4 | Deploying 51493199d603, back in a moment. |
| `POST /api/tasks/{id}/comments` | 503 | 1 | The service is unavailable. |
| `POST /api/content` | 400 | 1 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist i |

## Alerts
- p95 doubled: GET /api/subscriptions/my-modules 465ms -> 1064ms (x2.29)
- p95 doubled: POST /api/tasks/{id}/status 522ms -> 1894ms (x3.63)
- p95 doubled: POST /api/ai/chat 3153ms -> 30005ms (x9.52)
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
| `POST /api/ai/chat` | 27 | 0.0% | 2212 | 30005 | 84942 | x9.52 |
| `POST /api/identity/auth/register/owner` | 10 | 50.0% | 545 | 10294 | 10294 | - |
| `POST /api/tenant/agencies` | 5 | 0.0% | 1482 | 3340 | 3340 | - |
| `POST /api/tasks/{id}/status` | 15 | 0.0% | 498 | 1894 | 11287 | x3.63 |
| `GET /api/subscriptions/my-modules` | 48 | 0.0% | 457 | 1064 | 1723 | x2.29 |
| `POST /api/finance/invoices/{id}/send` | 16 | 0.0% | 757 | 1038 | 16416 | x1.85 |
| `GET /api/crm/client-portal/access` | 48 | 0.0% | 714 | 962 | 3252 | x1.17 |
| `GET /api/projects` | 107 | 0.0% | 694 | 936 | 1064 | x1.20 |
| `POST /api/identity/auth/login` | 678 | 0.0% | 718 | 930 | 1338 | x1.20 |
| `GET /api/tenant/agencies/{id}/team-members` | 302 | 13.2% | 533 | 889 | 1236 | x1.15 |
| `GET /api/reports/monthly` | 7 | 0.0% | 637 | 883 | 883 | - |
| `GET /api/content/kanban` | 21 | 0.0% | 503 | 853 | 952 | x1.37 |
| `GET /api/subscriptions/my-overview` | 48 | 0.0% | 480 | 839 | 1396 | x1.66 |
| `GET /api/subscriptions/plans` | 48 | 0.0% | 481 | 827 | 1200 | x1.51 |
| `POST /api/campaigns` | 20 | 0.0% | 565 | 822 | 1687 | - |
| `GET /api/crm/clients` | 298 | 0.0% | 577 | 813 | 1017 | x1.13 |
| `POST /api/timetracking/entries` | 58 | 0.0% | 587 | 798 | 864 | x1.03 |
| `GET /api/notifications` | 48 | 0.0% | 584 | 795 | 925 | x1.34 |
| `POST /api/tasks/{id}/submit-review` | 31 | 0.0% | 582 | 788 | 1032 | x1.40 |
| `GET /api/tasks` | 41 | 0.0% | 510 | 781 | 984 | x1.24 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 30005ms (n=27)
- `POST /api/identity/auth/register/owner` p95 10294ms (n=10)
- `POST /api/tenant/agencies` p95 3340ms (n=5)
- `POST /api/tasks/{id}/status` p95 1894ms (n=15)
- `GET /api/subscriptions/my-modules` p95 1064ms (n=48)
- `POST /api/finance/invoices/{id}/send` p95 1038ms (n=16)
- `GET /api/crm/client-portal/access` p95 962ms (n=48)
- `GET /api/projects` p95 936ms (n=107)
- `POST /api/identity/auth/login` p95 930ms (n=678)
- `GET /api/tenant/agencies/{id}/team-members` p95 889ms (n=302)

## New errors
- POST /api/tasks/{id}/comments | 503 |  x1: The service is unavailable.
- POST /api/tenant/agencies/{id}/invitations/team-member | 502 | Email Not Sent x5: {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"The email provider refused the message, so it was not sent.","instance":{"Value":"
- POST /api/identity/auth/register/owner | 503 |  x5: Deploying 51493199d603, back in a moment.
- GET /api/identity/signup-policy | 503 |  x4: Deploying 51493199d603, back in a moment.

## What this window did not cover

0 stories ran against 71 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
