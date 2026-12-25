# AgencyOS simulation report - 2026-12-25T12:08Z

Window: last 24h - 14 bursts, 4146 requests (1121 writes), error rate 1.4%, cold starts 0

Runs fired: 14 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 252 | 0 | 3 |
| content | 79 | 41 | 8 |
| crm | 500 | 32 | 17 |
| finance | 91 | 46 | 1 |
| hr | 298 | 0 | 7 |
| identity | 1062 | 5 | 8 |
| notifications | 89 | 29 | 2 |
| other | 93 | 17 | 1 |
| portal | 481 | 151 | 8 |
| projects | 304 | 248 | 0 |
| reports | 1 | 0 | 0 |
| settings | 227 | 82 | 3 |
| taskmanagement | 154 | 136 | 0 |
| tenant | 481 | 302 | 2 |
| timetracking | 38 | 32 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 9 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 8 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 8 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/identity/auth/login` | 503 | 7 | Deploying d427a9a9af71, back in a moment. |
| `PUT /api/crm/client-portal/access/{id}/permissions` | 401 | 3 |  |
| `GET /api/hr/settings` | 503 | 2 |  |
| `GET /api/hr/leaves` | 503 | 2 | Deploying d427a9a9af71, back in a moment. |
| `GET /api/hr/attendance` | 503 | 2 | Deploying d427a9a9af71, back in a moment. |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 503 | 2 | Deploying d427a9a9af71, back in a moment. |
| `POST /api/crm/client-portal/access/{id}/enable` | 401 | 2 |  |
| `GET /api/identity/context` | 503 | 1 | Deploying b72fb494ad52, back in a moment. |
| `GET /api/subscriptions/my-seats` | 503 | 1 |  |
| `GET /api/subscriptions/plans` | 503 | 1 | Deploying fc53cc2892e3, back in a moment. |
| `GET /api/subscriptions/my-modules` | 503 | 1 | Deploying fc53cc2892e3, back in a moment. |
| `GET /api/identity/profile` | 503 | 1 | Deploying fc53cc2892e3, back in a moment. |
| `GET /api/identity/profile/settings` | 503 | 1 | Deploying fc53cc2892e3, back in a moment. |
| `GET /api/hr/employees` | 503 | 1 | Deploying fc53cc2892e3, back in a moment. |
| `POST /api/finance/invoices` | 404 | 1 | {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-323c3d0fa00bbecd4ffc4acd47554e52-8c64101c916499b9-00 |
| `POST /api/campaigns` | 500 | 1 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner ex |
| `GET /api/notifications` | 401 | 1 |  |

## Alerts
- new error: GET /api/subscriptions/my-seats | 503 |  (x1)
- new error: GET /api/subscriptions/plans | 503 |  (x1)
- new error: GET /api/subscriptions/my-modules | 503 |  (x1)
- new error: GET /api/identity/profile | 503 |  (x1)
- new error: GET /api/identity/profile/settings | 503 |  (x1)
- new error: POST /api/campaigns | 500 | Internal Server Error (x1)
- new error: GET /api/notifications | 401 |  (x1)
- new error: GET /api/notifications/unread-count | 401 |  (x1)
- new error: GET /api/identity/profile | 401 |  (x1)
- new error: POST /api/crm/client-portal/access/{id}/enable | 401 |  (x2)
- new error: PUT /api/crm/client-portal/access/{id}/permissions | 401 |  (x3)
- new error: POST /api/crm/client-portal/approvals | 401 |  (x1)
- new error: POST /api/crm/client-portal/requests/{id}/comments | 401 |  (x1)
- new error: POST /api/crm/client-portal/access/{id}/disable | 401 |  (x1)

## What the runs did, in order

```
2026-12-24 14:54Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=dfcd509e-14af-4c41-ac25-53b00d5ee249, name=SIM-campaign-1798124321
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124321
    campaign metrics (created): points=0
2026-12-24 14:54Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=b7ebd9df-8738-45ed-acae-19742c6db492, name=SIM-campaign-1798124324
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124324
    campaign metrics (created): points=0
2026-12-24 14:54Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=615ee974-0324-4da3-9870-183b7a31f9d4, name=SIM-campaign-1798124327
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124327
    campaign metrics (created): points=0
2026-12-24 14:54Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=af5b0a05-efc4-42c1-a57f-33f4682876d9, name=SIM-campaign-1798124330
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124330
    campaign metrics (created): points=0
2026-12-24 14:54Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=daa6cb38-d460-4ee3-97c9-f2c9697060e4, name=SIM-campaign-1798124333
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124333
    campaign metrics (created): points=0
2026-12-24 14:54Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=7fa5fc0f-d277-4530-8f86-62d1a199f98c, name=SIM-campaign-1798124336
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124336
    campaign metrics (created): points=0
2026-12-24 14:54Z - Oasis Nine - campaigns
    list campaigns: rows=0
    blocked: create campaign: POST /api/campaigns -> 500 Internal Server Error {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner ex
2026-12-24 14:54Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=288165d8-203e-43d8-b96d-63f23885f70a, name=SIM-campaign-1798124341
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124341
    campaign metrics (created): points=0
2026-12-24 14:54Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=b72e4c94-a2db-4c43-9373-0f174ff927f2, name=SIM-campaign-1798124344
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124344
    campaign metrics (created): points=0
2026-12-24 14:54Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=6c9320cc-bf95-4815-976f-c84aca009de6, name=SIM-campaign-1798124347
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798124347
    campaign metrics (created): points=0
2026-12-24 16:02Z - Cairo Canvas - permission
2026-12-24 16:02Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 16:02Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 16:02Z - Falcon Frame - permission
2026-12-24 16:02Z - Gulf Reach Media - permission
2026-12-24 16:02Z - Nile & Co. Creative - permission
2026-12-24 16:02Z - Oasis Nine - permission
2026-12-24 16:02Z - Palm Line Agency - permission
2026-12-24 16:02Z - Sahara Studio - permission
2026-12-24 16:02Z - Mosaic House - permission
2026-12-24 17:00Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:00Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:36Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 17:44Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-24 18:48Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=67d5a959-166b-465d-8e76-b67095281823
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=4948ed16-1446-4670-b90b-170cc701581e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=945743c5-ba12-4947-bb12-966196287e64
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=8036d588-5f5e-4d90-bd2d-677c56328d0e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=a8846131-4a06-402d-be5e-e85b03020d8a
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=b9a84fe7-ae55-4ada-a00f-44caf6afb372
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=6df24e23-22dd-4537-8724-f1211aa80d05
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=ca3049d2-b3ab-485d-a198-8717532829d3
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=7477acec-c528-4915-a487-7f1e18e721f6
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=b293b6cb-afd6-4d49-a4fb-0560106bcfb7
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: detail=GET /api/identity/profile -> 401  
    client raises a request: who=paebcab6a@portal001.test, requestId=aafe590a-5cdd-4af3-bd9f-3110ba520f85
    client reads the thread: comments=1
    client sees its access is off: status=Active
    restore the seeded client: detail=enable failed: POST /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/enable -> 401  ; permissions failed: PUT /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/permissions -> 401  ; status now Active
    blocked: enable access: POST /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/enable -> 401  
    blocked: grant view and approve: PUT /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/permissions -> 401  
    blocked: create approval: POST /api/crm/client-portal/approvals?clientAccountId=aebcab6a-61f8-464c-bbd7-3228634376e1 -> 401  
    blocked: agency_comment: POST /api/crm/client-portal/requests/aafe590a-5cdd-4af3-bd9f-3110ba520f85/comments -> 401  
    blocked: narrow access: PUT /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/permissions -> 401  
    blocked: disable access: POST /api/crm/client-portal/access/aebcab6a-61f8-464c-bbd7-3228634376e1/disable -> 401  
    after revocation: listing its approvals -> STILL ALLOWED
    after revocation: listing its requests -> STILL ALLOWED
2026-12-24 18:48Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=d7569996-e620-4b7b-974d-28aa59f4a0d2
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=9d60131b-cc75-480a-a036-b773959ffcbb
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=2a64e921-e613-4a73-b74b-737f6d178567
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=18eae969-ab40-4acf-82f7-931031da3937
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=cb1d9169-19e8-43b2-8814-af6c30ec9ea2
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=f5b4cd1e-9c92-42aa-a055-fe6e9b8f192a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 18:48Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=72094693-733f-42a6-8cc6-0c7cebfdee3f
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=7733ae12-ddf0-4957-8854-587febb00988
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-24 19:48Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b2b61065-cbc1-4818-8ccf-c9eece53286f
    create agency: agencyId=7b8c6397-8b87-4cd0-94d4-6efd9262d615
    context: agencyId=7b8c6397-8b87-4cd0-94d4-6efd9262d615, role=['OWNER']
    invite: invitationId=7c7e52bc-0a46-4a45-a18c-834fc7a25ef5
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-24 19:48Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=972a380e-9c51-46eb-b2d8-1833066b6076
    create agency: agencyId=6cab5348-dae3-4ed4-bf4f-5b62c8b3bddd
    context: agencyId=6cab5348-dae3-4ed4-bf4f-5b62c8b3bddd, role=['OWNER']
    invite: invitationId=7d590b50-ca5c-4149-aed6-2452bc0b1c5a
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-24 19:48Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=da3a5389-918e-41f2-8eac-e1507682fd9f
    create agency: agencyId=a0b43dad-d759-4aec-83da-73e119e0a77f
    context: agencyId=a0b43dad-d759-4aec-83da-73e119e0a77f, role=['OWNER']
    invite: invitationId=65e76547-816f-427d-9b9d-a6befa9be5e0
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-24 19:48Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=bbeb196c-8b32-4fda-9058-b64e0da40e61
    create agency: agencyId=ec6e0947-5c4e-432f-9cea-ca6b04debcc0
    context: agencyId=ec6e0947-5c4e-432f-9cea-ca6b04debcc0, role=['OWNER']
    invite: invitationId=9b381ed5-4d9f-4f39-ad65-986757073b22
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-24 19:48Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=570b34c9-e88d-464f-bceb-d5655982d713
    create agency: agencyId=2b2b7af9-8fe7-4aa9-b595-9c7ace9ccea0
    context: agencyId=2b2b7af9-8fe7-4aa9-b595-9c7ace9ccea0, role=['OWNER']
    invite: invitationId=c5f3518e-b89c-4c48-b154-989be9f8cfeb
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-24 19:48Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-24 19:48Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-24 19:48Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-24 19:48Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-24 19:48Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-24 21:46Z - Falcon Frame - ai_chat
2026-12-25 02:02Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=6bdb8b94-ac0d-49d8-bd79-97a26b3600b9, name=SIM-campaign-1798164270
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798164270
    campaign metrics (created): points=0
2026-12-25 02:02Z - Delta Sparks - campaigns
2026-12-25 02:02Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=231f7780-0469-4a2f-89f0-f5f6a2839abf, name=SIM-campaign-1798164275
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798164275
    campaign metrics (created): points=0
2026-12-25 02:02Z - Falcon Frame - campaigns
2026-12-25 02:02Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=52dfd39a-09d5-4f09-ab5a-37c736b8d727, name=SIM-campaign-1798164279
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798164279
    campaign metrics (created): points=0
2026-12-25 02:02Z - Nile & Co. Creative - campaigns
2026-12-25 02:02Z - Oasis Nine - campaigns
2026-12-25 02:02Z - Palm Line Agency - campaigns
2026-12-25 02:02Z - Sahara Studio - campaigns
2026-12-25 02:02Z - Mosaic House - campaigns
2026-12-25 09:45Z - Delta Sparks - ai_chat
    capability turn: seconds=0.92, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.57, replyType=answer, expected=action_result
    act decision turn: seconds=0.6, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.83, replyType=answer, expected=answer/unverified_answer
```

## Findings
- Delta Sparks: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Delta Sparks: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Oasis Nine: the owner could not create a campaign: POST /api/campaigns -> 500 Internal Server Error {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner ex
- campaigns story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- client holds no read permission here, so no screen was opened as them
- permission 'portal access' survived its own revocation in Nile & Co. Creative: paebcab6a@portal001.test (Client) still completed listing its approvals (GET /api/crm/client-portal/approvals) after the owner cleared the override
- permission 'portal access' survived its own revocation in Nile & Co. Creative: paebcab6a@portal001.test (Client) still completed listing its requests (GET /api/crm/client-portal/requests) after the owner cleared the override
- permission story skipped for 7 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- portal access was disabled for paebcab6a@portal001.test in Nile & Co. Creative but the client's own view still reports status 'Active'
- the client's request thread in Nile & Co. Creative shows 1 of the 2 comments written on it

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 5 | 0.0% | 2367 | 3098 | 3098 | x0.93 |
| `GET /api/projects` | 56 | 0.0% | 909 | 1255 | 1290 | x1.02 |
| `GET /api/finance/invoices` | 3 | 0.0% | 742 | 1134 | 1134 | x1.01 |
| `GET /api/reports/monthly` | 1 | 0.0% | 995 | 995 | 995 | x1.34 |
| `GET /api/crm/client-portal/access` | 42 | 0.0% | 733 | 971 | 1110 | x1.03 |
| `GET /api/tenant/agencies/{id}/team-members` | 174 | 0.0% | 606 | 919 | 1022 | x1.05 |
| `POST /api/ai/chat` | 4 | 0.0% | 825 | 917 | 917 | x0.02 |
| `GET /api/content/kanban` | 17 | 0.0% | 592 | 907 | 1167 | x0.83 |
| `POST /api/identity/auth/login` | 413 | 1.7% | 626 | 880 | 1040 | x1.05 |
| `GET /api/crm/client-portal/requests` | 52 | 0.0% | 623 | 876 | 919 | x1.02 |
| `GET /api/crm/clients` | 216 | 0.0% | 595 | 874 | 922 | x1.04 |
| `POST /api/timetracking/entries` | 32 | 0.0% | 606 | 865 | 878 | x1.10 |
| `GET /api/crm/client-portal/approvals` | 61 | 0.0% | 644 | 843 | 853 | x1.06 |
| `POST /api/tasks` | 48 | 0.0% | 559 | 820 | 880 | x1.09 |
| `GET /api/identity/profile` | 62 | 3.2% | 591 | 811 | 978 | x1.03 |
| `GET /api/notifications` | 30 | 3.3% | 579 | 793 | 960 | x1.02 |
| `GET /api/crm/client-portal/me` | 81 | 0.0% | 580 | 792 | 837 | x1.06 |
| `POST /api/identity/auth/register/owner` | 5 | 0.0% | 603 | 789 | 789 | x0.86 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 292 | 0.7% | 458 | 768 | 928 | x1.09 |
| `POST /api/finance/payments` | 7 | 0.0% | 610 | 766 | 766 | x1.01 |

## Top 10 slowest (p95)
- `POST /api/tenant/agencies` p95 3098ms (n=5)
- `GET /api/projects` p95 1255ms (n=56)
- `GET /api/crm/client-portal/access` p95 971ms (n=42)
- `GET /api/tenant/agencies/{id}/team-members` p95 919ms (n=174)
- `GET /api/content/kanban` p95 907ms (n=17)
- `POST /api/identity/auth/login` p95 880ms (n=413)
- `GET /api/crm/client-portal/requests` p95 876ms (n=52)
- `GET /api/crm/clients` p95 874ms (n=216)
- `POST /api/timetracking/entries` p95 865ms (n=32)
- `GET /api/crm/client-portal/approvals` p95 843ms (n=61)

## New errors
- GET /api/subscriptions/my-seats | 503 |  x1: 
- GET /api/subscriptions/plans | 503 |  x1: Deploying fc53cc2892e3, back in a moment.
- GET /api/subscriptions/my-modules | 503 |  x1: Deploying fc53cc2892e3, back in a moment.
- GET /api/identity/profile | 503 |  x1: Deploying fc53cc2892e3, back in a moment.
- GET /api/identity/profile/settings | 503 |  x1: Deploying fc53cc2892e3, back in a moment.
- POST /api/campaigns | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"An error occurred while saving the entity changes. See the inner exception for details.","message":"An error occurred while saving the entity chang
- GET /api/notifications | 401 |  x1: 
- GET /api/notifications/unread-count | 401 |  x1: 
- GET /api/identity/profile | 401 |  x1: 
- POST /api/crm/client-portal/access/{id}/enable | 401 |  x2: 
- PUT /api/crm/client-portal/access/{id}/permissions | 401 |  x3: 
- POST /api/crm/client-portal/approvals | 401 |  x1: 
- POST /api/crm/client-portal/requests/{id}/comments | 401 |  x1: 
- POST /api/crm/client-portal/access/{id}/disable | 401 |  x1: 

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

82 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
