# AgencyOS simulation report - 2026-12-08T16:38Z

Window: last 24h - 35 bursts, 4496 requests (1477 writes), error rate 5.8%, cold starts 8

Runs fired: 35 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 204 | 0 | 20 |
| content | 106 | 54 | 17 |
| crm | 407 | 43 | 50 |
| finance | 105 | 69 | 10 |
| hr | 186 | 0 | 28 |
| identity | 1332 | 1 | 5 |
| notifications | 89 | 27 | 8 |
| other | 44 | 0 | 0 |
| portal | 325 | 91 | 33 |
| projects | 595 | 528 | 77 |
| reports | 3 | 0 | 0 |
| settings | 184 | 68 | 0 |
| taskmanagement | 272 | 215 | 0 |
| tenant | 618 | 360 | 11 |
| timetracking | 26 | 21 | 3 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `POST /api/projects/{id}/members` | 403 | 45 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/crm/clients/{id}` | 403 | 32 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 20 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `GET /api/hr/employees` | 403 | 16 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `POST /api/content/{id}/submit-review` | 403 | 14 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 9 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `GET /api/crm/clients/{id}` | 404 | 9 | {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-6092b29f362c88a32995be0396be89de-8817e18572796738-00 |
| `GET /api/crm/client-portal/approvals` | 403 | 7 | {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active. |
| `GET /api/crm/client-portal/requests` | 403 | 7 | {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active. |
| `POST /api/projects` | 404 | 6 | {"error":"Client not found in this agency."} |
| `POST /api/projects` | 400 | 6 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientAccountId does not exist in this agency.","message":"ClientAccountId do |
| `GET /api/crm/client-portal/me` | 400 | 6 | {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."} |
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 6 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `GET /api/tenant/agencies/None/team-members` | 404 | 5 |  |
| `GET /api/mentions/members` | 400 | 5 | {"error":"MISSING_AGENCY_CONTEXT"} |
| `GET /api/crm/client-portal/requests` | 400 | 4 | {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."} |
| `GET /api/crm/client-portal/approvals` | 400 | 4 | {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."} |
| `GET /api/crm/client-portal/tasks` | 400 | 4 | {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."} |
| `GET /api/finance/portal/invoices` | 400 | 4 | {"error":"MISSING_AGENCY_CONTEXT"} |
| `GET /api/subscriptions/me` | 400 | 4 | {"error":"MISSING_AGENCY_CONTEXT"} |

## Alerts
- new error: POST /api/projects/{id}/members | 403 | FORBIDDEN (x45)
- new error: POST /api/content/{id}/submit-review | 403 | FORBIDDEN (x14)
- new error: POST /api/timetracking/entries | 400 | Bad Request (x3)
- new error: POST /api/projects | 404 | Client not found in this agency. (x6)
- new error: GET /api/crm/clients/{id} | 404 | Not Found (x9)
- new error: POST /api/projects | 400 | Bad Request (x6)
- new error: GET /api/crm/clients/{id} | 403 | FORBIDDEN (x32)
- new error: POST /api/finance/invoices | 404 | Not Found (x1)
- new error: GET /api/crm/client-portal/me | 400 | MISSING_AGENCY_CONTEXT (x6)
- new error: GET /api/crm/client-portal/requests | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/crm/client-portal/approvals | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/crm/client-portal/tasks | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/finance/portal/invoices | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/subscriptions/me | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/subscriptions/my-overview | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/subscriptions/my-usage | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/subscriptions/my-seats | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/subscriptions/my-modules | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/notifications | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/notifications/unread-count | 400 | MISSING_AGENCY_CONTEXT (x4)
- new error: GET /api/hr/employees | 400 | MISSING_AGENCY_CONTEXT (x3)
- new error: GET /api/hr/settings | 400 | MISSING_AGENCY_CONTEXT (x3)
- new error: GET /api/hr/leaves | 400 | MISSING_AGENCY_CONTEXT (x3)
- new error: GET /api/hr/attendance | 400 | MISSING_AGENCY_CONTEXT (x3)
- new error: GET /api/tenant/agencies/None/team-members | 404 |  (x5)
- new error: GET /api/mentions/members | 400 | MISSING_AGENCY_CONTEXT (x5)
- new error: POST /api/finance/expenses | 409 | Project is required. An expense must belong to a project of a client. (x2)
- new error: POST /api/finance/invoices | 400 | Bad Request (x1)
- new error: GET /api/finance/portal/invoices | 403 | FORBIDDEN (x2)
- new error: GET /api/tenant/agencies/{id}/team-members | 403 | FORBIDDEN (x6)
- new error: GET /api/hr/employees | 403 | FORBIDDEN (x16)
- new error: GET /api/crm/client-portal/approvals | 403 | Forbidden (x7)
- new error: GET /api/crm/client-portal/requests | 403 | Forbidden (x7)
- new error: POST /api/crm/client-portal/requests | 404 | CLIENT_NOT_FOUND (x1)

## Findings
- client holds no read permission here, so no screen was opened as them
- tenant isolation: a brand-new agency's owner read Cairo Canvas (seeded agency)'s clients

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/crm/client-portal/approvals/{id}/decision` | 7 | 0.0% | 485 | 16979 | 16979 | x25.04 |
| `POST /api/tenant/agencies` | 1 | 0.0% | 1885 | 1885 | 1885 | - |
| `POST /api/tasks` | 79 | 0.0% | 568 | 917 | 969 | x1.47 |
| `POST /api/timetracking/entries` | 21 | 14.3% | 688 | 916 | 940 | x1.55 |
| `POST /api/projects` | 172 | 18.6% | 503 | 872 | 978 | x1.03 |
| `POST /api/tasks/{id}/comments` | 47 | 0.0% | 573 | 815 | 944 | x1.51 |
| `POST /api/identity/auth/register/owner` | 1 | 0.0% | 808 | 808 | 808 | x1.91 |
| `GET /api/identity/profile` | 48 | 0.0% | 556 | 800 | 834 | - |
| `POST /api/identity/auth/login` | 550 | 0.0% | 606 | 798 | 942 | x0.88 |
| `POST /api/finance/invoices/{id}/send` | 10 | 0.0% | 527 | 792 | 792 | - |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 358 | 0.0% | 470 | 790 | 930 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 253 | 2.4% | 518 | 787 | 867 | - |
| `GET /api/crm/clients` | 178 | 0.0% | 578 | 786 | 817 | x0.89 |
| `POST /api/finance/invoices` | 37 | 5.4% | 565 | 778 | 818 | x1.17 |
| `GET /api/crm/client-portal/access` | 29 | 0.0% | 578 | 764 | 954 | - |
| `POST /api/content` | 40 | 0.0% | 552 | 756 | 823 | x1.25 |
| `POST /api/finance/payments` | 10 | 0.0% | 615 | 739 | 739 | - |
| `GET /api/notifications` | 31 | 12.9% | 573 | 739 | 851 | - |
| `POST /api/crm/client-portal/requests/{id}/comments` | 28 | 0.0% | 533 | 739 | 764 | x1.06 |
| `GET /api/crm/client-portal/me` | 63 | 9.5% | 491 | 732 | 747 | x1.09 |

## Top 10 slowest (p95)
- `POST /api/crm/client-portal/approvals/{id}/decision` p95 16979ms (n=7)
- `POST /api/tasks` p95 917ms (n=79)
- `POST /api/timetracking/entries` p95 916ms (n=21)
- `POST /api/projects` p95 872ms (n=172)
- `POST /api/tasks/{id}/comments` p95 815ms (n=47)
- `GET /api/identity/profile` p95 800ms (n=48)
- `POST /api/identity/auth/login` p95 798ms (n=550)
- `POST /api/finance/invoices/{id}/send` p95 792ms (n=10)
- `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` p95 790ms (n=358)
- `GET /api/tenant/agencies/{id}/team-members` p95 787ms (n=253)

## New errors
- POST /api/projects/{id}/members | 403 | FORBIDDEN x45: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"}
- POST /api/content/{id}/submit-review | 403 | FORBIDDEN x14: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"}
- POST /api/timetracking/entries | 400 | Bad Request x3: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for one day cannot exceed 24.","instance":{"Value":"/api/timetracking/entries","Has
- POST /api/projects | 404 | Client not found in this agency. x6: {"error":"Client not found in this agency."}
- GET /api/crm/clients/{id} | 404 | Not Found x9: {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-6092b29f362c88a32995be0396be89de-8817e18572796738-00"}
- POST /api/projects | 400 | Bad Request x6: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientAccountId does not exist in this agency.","message":"ClientAccountId does not exist in this agency.","instance":{"Value":"/api/projects","HasValue":tru
- GET /api/crm/clients/{id} | 403 | FORBIDDEN x32: {"error":"FORBIDDEN","permissions":["clients.view"]}
- POST /api/finance/invoices | 404 | Not Found x1: {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-e33b9dabc71aa650e7048bce6469b979-fbe348c2b2925a1f-00"}
- GET /api/crm/client-portal/me | 400 | MISSING_AGENCY_CONTEXT x6: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/crm/client-portal/requests | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/crm/client-portal/approvals | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/crm/client-portal/tasks | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/finance/portal/invoices | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/subscriptions/me | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/subscriptions/my-overview | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/subscriptions/my-usage | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/subscriptions/my-seats | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/subscriptions/my-modules | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/notifications | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/notifications/unread-count | 400 | MISSING_AGENCY_CONTEXT x4: {"error":"MISSING_AGENCY_CONTEXT"}
- GET /api/hr/employees | 400 | MISSING_AGENCY_CONTEXT x3: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/hr/settings | 400 | MISSING_AGENCY_CONTEXT x3: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/hr/leaves | 400 | MISSING_AGENCY_CONTEXT x3: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/hr/attendance | 400 | MISSING_AGENCY_CONTEXT x3: {"error":"MISSING_AGENCY_CONTEXT","message":"Header \u0027X-Agency-Id\u0027 is required for licensed endpoints."}
- GET /api/tenant/agencies/None/team-members | 404 |  x5: 
- GET /api/mentions/members | 400 | MISSING_AGENCY_CONTEXT x5: {"error":"MISSING_AGENCY_CONTEXT"}
- POST /api/finance/expenses | 409 | Project is required. An expense must belong to a project of a client. x2: {"error":"Project is required. An expense must belong to a project of a client."}
- POST /api/finance/invoices | 400 | Bad Request x1: {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientAccountId does not exist in this agency.","message":"ClientAccountId does not exist in this agency.","instance":{"Value":"/api/finance/invoices","HasVa
- GET /api/finance/portal/invoices | 403 | FORBIDDEN x2: {"error":"FORBIDDEN","message":"Invoice access is not enabled for your portal account."}
- GET /api/tenant/agencies/{id}/team-members | 403 | FORBIDDEN x6: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
- GET /api/hr/employees | 403 | FORBIDDEN x16: {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
- GET /api/crm/client-portal/approvals | 403 | Forbidden x7: {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active.","instance":{"Value":"/api/crm/client-portal/approvals","HasValue":true}}
- GET /api/crm/client-portal/requests | 403 | Forbidden x7: {"type":"https://httpstatuses.io/403","title":"Forbidden","status":403,"detail":"Your portal access is not active.","message":"Your portal access is not active.","instance":{"Value":"/api/crm/client-portal/requests","HasValue":true}}
- POST /api/crm/client-portal/requests | 404 | CLIENT_NOT_FOUND x1: {"error":"CLIENT_NOT_FOUND"}

## What this window did not cover

0 stories ran against 66 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
