# AgencyOS simulation report - 2026-12-14T22:25Z

Window: last 24h - 12 bursts, 4847 requests (1538 writes), error rate 4.6%, cold starts 0

Runs fired: 12 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 216 | 0 | 0 |
| content | 80 | 42 | 11 |
| crm | 537 | 40 | 32 |
| finance | 101 | 64 | 0 |
| hr | 258 | 0 | 52 |
| identity | 1244 | 5 | 0 |
| notifications | 108 | 36 | 0 |
| other | 103 | 30 | 0 |
| portal | 632 | 256 | 40 |
| projects | 464 | 390 | 43 |
| reports | 4 | 0 | 0 |
| settings | 220 | 72 | 0 |
| taskmanagement | 215 | 181 | 1 |
| tenant | 618 | 382 | 45 |
| timetracking | 47 | 40 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 52 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 40 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `POST /api/projects/{id}/members` | 403 | 32 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/crm/clients/{id}` | 403 | 22 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 11 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 11 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 10 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 502 | 5 | {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"Th |
| `POST /api/tasks/{id}/comments` | 503 | 1 | The service is unavailable. |

## Alerts
- p95 doubled: POST /api/tasks/{id}/status 481ms -> 11287ms (x23.47)
- new error: POST /api/tasks/{id}/comments | 503 |  (x1)
- new error: POST /api/tenant/agencies/{id}/invitations/team-member | 502 | Email Not Sent (x5)

## Findings
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- hr story skipped for 7 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/finance/invoices/{id}/send` | 11 | 0.0% | 803 | 16416 | 16416 | - |
| `POST /api/tasks/{id}/status` | 11 | 0.0% | 522 | 11287 | 11287 | x23.47 |
| `POST /api/tenant/agencies` | 5 | 0.0% | 1482 | 3340 | 3340 | x2.10 |
| `POST /api/ai/chat` | 20 | 0.0% | 2147 | 3077 | 3153 | - |
| `POST /api/campaigns` | 10 | 0.0% | 589 | 1687 | 1687 | - |
| `GET /api/subscriptions/my-modules` | 36 | 0.0% | 461 | 1064 | 1723 | x1.75 |
| `GET /api/projects` | 74 | 0.0% | 716 | 958 | 1064 | x1.17 |
| `GET /api/content/kanban` | 11 | 0.0% | 493 | 952 | 952 | - |
| `GET /api/crm/client-portal/access` | 36 | 0.0% | 709 | 946 | 3252 | x1.14 |
| `POST /api/identity/auth/login` | 491 | 0.0% | 714 | 934 | 1435 | x1.35 |
| `GET /api/tenant/agencies/{id}/team-members` | 236 | 16.9% | 550 | 889 | 1901 | x1.12 |
| `GET /api/reports/monthly` | 4 | 0.0% | 795 | 883 | 883 | - |
| `GET /api/crm/clients` | 217 | 0.0% | 581 | 860 | 1053 | x1.11 |
| `POST /api/tasks/{id}/submit-review` | 22 | 0.0% | 563 | 809 | 1032 | x1.56 |
| `GET /api/identity/profile/settings` | 72 | 0.0% | 422 | 798 | 1416 | x1.77 |
| `POST /api/timetracking/entries` | 40 | 0.0% | 590 | 798 | 864 | x1.33 |
| `GET /api/notifications` | 36 | 0.0% | 587 | 795 | 925 | x1.31 |
| `GET /api/campaigns` | 10 | 0.0% | 590 | 795 | 795 | - |
| `POST /api/finance/payments` | 11 | 0.0% | 596 | 788 | 788 | - |
| `GET /api/crm/client-portal/requests` | 56 | 35.7% | 494 | 785 | 959 | x1.32 |

## Top 10 slowest (p95)
- `POST /api/finance/invoices/{id}/send` p95 16416ms (n=11)
- `POST /api/tasks/{id}/status` p95 11287ms (n=11)
- `POST /api/tenant/agencies` p95 3340ms (n=5)
- `POST /api/ai/chat` p95 3077ms (n=20)
- `POST /api/campaigns` p95 1687ms (n=10)
- `GET /api/subscriptions/my-modules` p95 1064ms (n=36)
- `GET /api/projects` p95 958ms (n=74)
- `GET /api/content/kanban` p95 952ms (n=11)
- `GET /api/crm/client-portal/access` p95 946ms (n=36)
- `POST /api/identity/auth/login` p95 934ms (n=491)

## New errors
- POST /api/tasks/{id}/comments | 503 |  x1: The service is unavailable.
- POST /api/tenant/agencies/{id}/invitations/team-member | 502 | Email Not Sent x5: {"type":"https://httpstatuses.io/502","title":"Email Not Sent","status":502,"detail":"The email provider refused the message, so it was not sent.","message":"The email provider refused the message, so it was not sent.","instance":{"Value":"

## What this window did not cover

0 stories ran against 71 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
