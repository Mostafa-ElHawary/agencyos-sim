# AgencyOS simulation report - 2026-12-13T19:52Z

Window: last 24h - 1 bursts, 321 requests (96 writes), error rate 2.2%, cold starts 0

Runs fired: 1 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 18 | 0 | 0 |
| content | 3 | 2 | 0 |
| crm | 45 | 4 | 5 |
| finance | 5 | 2 | 0 |
| hr | 15 | 0 | 0 |
| identity | 91 | 4 | 0 |
| notifications | 9 | 3 | 0 |
| other | 1 | 0 | 0 |
| portal | 21 | 3 | 0 |
| projects | 32 | 28 | 2 |
| settings | 15 | 6 | 0 |
| taskmanagement | 16 | 12 | 0 |
| tenant | 46 | 28 | 0 |
| timetracking | 4 | 4 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `POST /api/projects/{id}/members` | 403 | 2 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `POST /api/crm/leads` | 403 | 1 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## Findings
- client holds no read permission here, so no screen was opened as them
- signup story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 4 | 0.0% | 1360 | 1587 | 1587 | - |
| `GET /api/crm/client-portal/access` | 3 | 0.0% | 762 | 833 | 833 | x0.93 |
| `GET /api/projects` | 4 | 0.0% | 711 | 817 | 817 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 14 | 0.0% | 619 | 792 | 989 | x1.11 |
| `GET /api/crm/clients` | 21 | 19.0% | 573 | 774 | 805 | x1.13 |
| `GET /api/identity/profile` | 3 | 0.0% | 603 | 767 | 767 | x1.46 |
| `POST /api/tasks` | 5 | 0.0% | 496 | 743 | 743 | x0.77 |
| `POST /api/identity/auth/register/owner` | 4 | 0.0% | 619 | 710 | 710 | - |
| `POST /api/identity/auth/login` | 36 | 0.0% | 635 | 694 | 876 | x0.60 |
| `GET /api/crm/client-portal/requests/{id}` | 3 | 0.0% | 560 | 681 | 681 | x1.11 |
| `GET /api/crm/client-portal/me` | 3 | 0.0% | 636 | 674 | 674 | x0.78 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 20 | 0.0% | 465 | 660 | 723 | x1.00 |
| `POST /api/projects` | 7 | 0.0% | 509 | 616 | 616 | x0.67 |
| `GET /api/subscriptions/my-modules` | 3 | 0.0% | 580 | 609 | 609 | x0.87 |
| `GET /api/notifications` | 3 | 0.0% | 606 | 608 | 608 | x0.31 |
| `POST /api/timetracking/entries` | 4 | 0.0% | 572 | 598 | 598 | - |
| `GET /api/crm/client-portal/requests` | 3 | 0.0% | 496 | 596 | 596 | x0.87 |
| `GET /api/crm/client-portal/approvals` | 3 | 0.0% | 480 | 591 | 591 | x0.86 |
| `POST /api/tasks/{id}/comments` | 3 | 0.0% | 517 | 564 | 564 | - |
| `PUT /api/identity/profile/settings` | 6 | 0.0% | 423 | 563 | 563 | x0.96 |

## Top 10 slowest (p95)
- `GET /api/tenant/agencies/{id}/team-members` p95 792ms (n=14)
- `GET /api/crm/clients` p95 774ms (n=21)
- `POST /api/tasks` p95 743ms (n=5)
- `POST /api/identity/auth/login` p95 694ms (n=36)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 660ms (n=20)
- `POST /api/projects` p95 616ms (n=7)
- `PUT /api/identity/profile/settings` p95 563ms (n=6)
- `GET /api/crm/clients/{id}` p95 539ms (n=20)
- `GET /api/hr/employees` p95 515ms (n=6)
- `POST /api/projects/{id}/members` p95 509ms (n=21)

## What this window did not cover

0 stories ran against 53 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
