# AgencyOS simulation report - 2026-12-09T18:54Z

Window: last 24h - 6 bursts, 1030 requests (177 writes), error rate 2.9%, cold starts 0

Runs fired: 6 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 108 | 0 | 0 |
| crm | 152 | 0 | 4 |
| finance | 18 | 0 | 0 |
| hr | 108 | 0 | 12 |
| identity | 189 | 4 | 0 |
| notifications | 54 | 18 | 0 |
| portal | 184 | 53 | 8 |
| projects | 4 | 4 | 0 |
| settings | 98 | 36 | 0 |
| tenant | 115 | 62 | 6 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/hr/employees` | 403 | 12 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 6 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `GET /api/crm/client-portal/approvals` | 403 | 4 | {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active. |
| `GET /api/crm/client-portal/requests` | 403 | 4 | {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active. |
| `GET /api/crm/clients` | 403 | 4 | {"error":"WORKSPACE_ACCESS_REQUIRED"} |

## Alerts
- new error: GET /api/crm/clients | 403 | WORKSPACE_ACCESS_REQUIRED (x4)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/crm/client-portal/access/{id}/enable` | 8 | 0.0% | 442 | 3815 | 3815 | x5.96 |
| `POST /api/tenant/agencies` | 4 | 0.0% | 990 | 2741 | 2741 | x1.45 |
| `POST /api/crm/client-portal/approvals/{id}/decision` | 4 | 0.0% | 745 | 960 | 960 | x0.06 |
| `POST /api/identity/auth/login` | 76 | 0.0% | 604 | 915 | 1856 | x1.15 |
| `POST /api/identity/auth/register/owner` | 4 | 0.0% | 822 | 909 | 909 | x0.71 |
| `GET /api/crm/client-portal/approvals` | 26 | 15.4% | 445 | 828 | 1001 | x1.29 |
| `GET /api/identity/signup-policy` | 4 | 0.0% | 609 | 788 | 788 | x1.37 |
| `GET /api/crm/clients` | 86 | 4.7% | 539 | 756 | 870 | x0.97 |
| `GET /api/tenant/agencies/{id}/team-members` | 53 | 11.3% | 524 | 752 | 879 | x0.95 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 54 | 0.0% | 469 | 751 | 805 | x0.95 |
| `POST /api/crm/client-portal/requests/{id}/comments` | 17 | 0.0% | 469 | 741 | 763 | x1.05 |
| `GET /api/crm/client-portal/access` | 18 | 0.0% | 481 | 724 | 738 | x0.96 |
| `GET /api/notifications` | 18 | 0.0% | 510 | 702 | 714 | x0.95 |
| `GET /api/crm/client-portal/me` | 34 | 0.0% | 446 | 696 | 751 | x0.95 |
| `POST /api/crm/client-portal/requests` | 4 | 0.0% | 624 | 676 | 676 | x0.99 |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 4 | 0.0% | 578 | 672 | 672 | x0.99 |
| `GET /api/hr/leaves` | 18 | 0.0% | 418 | 661 | 1171 | x1.10 |
| `GET /api/crm/client-portal/requests` | 22 | 18.2% | 439 | 660 | 695 | x1.03 |
| `GET /api/crm/client-portal/requests/{id}` | 13 | 0.0% | 478 | 657 | 682 | x0.99 |
| `GET /api/hr/settings` | 18 | 0.0% | 430 | 655 | 747 | x1.01 |

## Top 10 slowest (p95)
- `POST /api/crm/client-portal/access/{id}/enable` p95 3815ms (n=8)
- `POST /api/identity/auth/login` p95 915ms (n=76)
- `GET /api/crm/client-portal/approvals` p95 828ms (n=26)
- `GET /api/crm/clients` p95 756ms (n=86)
- `GET /api/tenant/agencies/{id}/team-members` p95 752ms (n=53)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 751ms (n=54)
- `POST /api/crm/client-portal/requests/{id}/comments` p95 741ms (n=17)
- `GET /api/crm/client-portal/access` p95 724ms (n=18)
- `GET /api/notifications` p95 702ms (n=18)
- `GET /api/crm/client-portal/me` p95 696ms (n=34)

## New errors
- GET /api/crm/clients | 403 | WORKSPACE_ACCESS_REQUIRED x4: {"error":"WORKSPACE_ACCESS_REQUIRED"}

## What this window did not cover

0 stories ran against 44 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
