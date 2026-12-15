# AgencyOS simulation report - 2026-12-15T20:14Z

Window: last 24h - 8 bursts, 3133 requests (1019 writes), error rate 3.6%, cold starts 0

Runs fired: 8 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 132 | 0 | 0 |
| content | 63 | 31 | 9 |
| crm | 387 | 31 | 24 |
| finance | 71 | 47 | 0 |
| hr | 135 | 0 | 20 |
| identity | 800 | 10 | 9 |
| notifications | 66 | 22 | 0 |
| other | 138 | 37 | 0 |
| portal | 344 | 132 | 20 |
| projects | 344 | 281 | 31 |
| reports | 4 | 0 | 0 |
| settings | 130 | 44 | 0 |
| taskmanagement | 145 | 128 | 0 |
| tenant | 353 | 226 | 0 |
| timetracking | 38 | 30 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `POST /api/projects/{id}/members` | 403 | 23 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/hr/employees` | 403 | 20 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `GET /api/crm/clients/{id}` | 403 | 16 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 8 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 8 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 8 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/identity/auth/register/owner` | 503 | 5 | Deploying 51493199d603, back in a moment. |
| `GET /api/identity/signup-policy` | 503 | 4 | Deploying 51493199d603, back in a moment. |
| `POST /api/content` | 400 | 1 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientId does not exist in this agency.","message":"ClientId does not exist i |

## Alerts
- p95 doubled: POST /api/identity/auth/register/owner 781ms -> 10294ms (x13.18)
- new error: POST /api/identity/auth/register/owner | 503 |  (x5)
- new error: GET /api/identity/signup-policy | 503 |  (x4)

## What the runs did, in order

```
2026-12-15 05:49Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 05:49Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-15 06:40Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=03458b33-4906-43c1-b1f4-c36f28f07897
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=99c0ac3c-b5c3-4c01-8d8b-4acc2790ca0c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=eeb0ef44-f523-4d4e-8338-d10b6d880b91
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=35c1d5e2-1764-48c8-af2a-f1c2c46247d6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=22277b1d-7d2a-4029-a347-1205a93cfa9d
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=8b604352-83b9-46f4-b3ab-e1bbdb9b38aa
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=52e3c33c-18cd-4dbc-8a95-78ba49386578
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=bb02544a-b00d-4170-b87b-77d2ae54ec52
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=6c198d52-a0be-42fd-a118-3715f5416838
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=1b00359c-9ad3-49e7-a5ed-2e702a331ae9
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=65ee880c-beee-4684-a0a6-8b204bbfab18
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=cc837113-4a5d-48a6-9cfa-60182911c26e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=c1b3e6f7-50d7-4466-a71b-e4f6c5dd61ee
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=2f2bc3a1-5db9-4b32-95e4-a7a96aabcb93
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=98875aee-a5db-4db8-8dbd-dd4d53cc0369
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=4799a6de-bcd4-4d0a-9c76-93f75c2e354d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=281dacd7-b5fe-46ad-992a-6a6a53d71073
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=5a433613-bf2f-468c-81ae-069aa32a2e65
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 06:40Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=de847f5d-462f-4d36-a1e5-98c81f065d34
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=1070d9af-8892-4300-9049-e07e1ec59a66
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-15 07:40Z - Cairo Canvas - the hour's story
    blocked: register: POST /api/identity/auth/register/owner -> 503  Deploying 51493199d603, back in a moment.
2026-12-15 07:40Z - Delta Sparks - the hour's story
    blocked: register: POST /api/identity/auth/register/owner -> 503  Deploying 51493199d603, back in a moment.
2026-12-15 07:40Z - Dune & Dot - the hour's story
    blocked: register: POST /api/identity/auth/register/owner -> 503  Deploying 51493199d603, back in a moment.
2026-12-15 07:40Z - Falcon Frame - the hour's story
    blocked: register: POST /api/identity/auth/register/owner -> 503  Deploying 51493199d603, back in a moment.
2026-12-15 07:40Z - Gulf Reach Media - the hour's story
    blocked: register: POST /api/identity/auth/register/owner -> 503  Deploying 51493199d603, back in a moment.
2026-12-15 07:40Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 07:40Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 07:40Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 07:40Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 07:40Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 08:39Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=c9067be4-eaea-4978-b667-8fb9ba6d653d, name=SIM-campaign-1797324272
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324272
    campaign metrics (created): points=0
2026-12-15 08:39Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=72aa7ab5-9415-48a1-b0aa-ac87de28f4cb, name=SIM-campaign-1797324275
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324275
    campaign metrics (created): points=0
2026-12-15 08:39Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=8ea8ce56-58df-4915-8a23-af2144d66966, name=SIM-campaign-1797324277
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324277
    campaign metrics (created): points=0
2026-12-15 08:39Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=0f5b44cd-992a-4361-93a1-61cadd17b338, name=SIM-campaign-1797324279
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324279
    campaign metrics (created): points=0
2026-12-15 08:39Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=88a9c90a-16d5-4c5a-87fd-556023066c85, name=SIM-campaign-1797324282
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324282
    campaign metrics (created): points=0
2026-12-15 08:39Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=5529f64f-8b7b-477f-882f-032a86180ba9, name=SIM-campaign-1797324284
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324284
    campaign metrics (created): points=0
2026-12-15 08:39Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=c9b145c5-9270-49b5-962c-beab621c7ed4, name=SIM-campaign-1797324287
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324287
    campaign metrics (created): points=0
2026-12-15 08:39Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=48c0a1a2-bd8a-49a9-aaa8-9b0a9b34d902, name=SIM-campaign-1797324289
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324289
    campaign metrics (created): points=0
2026-12-15 08:39Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=686a8c8d-f680-4731-828f-4169fc8d877a, name=SIM-campaign-1797324291
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324291
    campaign metrics (created): points=0
2026-12-15 08:39Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=0d43cc37-9d9d-4b9c-9aad-2882efd549df, name=SIM-campaign-1797324293
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797324293
    campaign metrics (created): points=0
2026-12-15 09:17Z - Cairo Canvas - ai_chat
2026-12-15 09:17Z - Delta Sparks - ai_chat
2026-12-15 09:17Z - Dune & Dot - ai_chat
    question answered: seconds=2.21, replyType=unverified_answer
2026-12-15 09:17Z - Falcon Frame - ai_chat
    question answered: seconds=2.12, replyType=unverified_answer
2026-12-15 09:17Z - Gulf Reach Media - ai_chat
    question answered: seconds=2.16, replyType=unverified_answer
2026-12-15 09:17Z - Nile & Co. Creative - ai_chat
    question answered: seconds=2.17, replyType=unverified_answer
2026-12-15 09:17Z - Oasis Nine - ai_chat
    question answered: seconds=2.11, replyType=unverified_answer
2026-12-15 09:17Z - Palm Line Agency - ai_chat
    question answered: seconds=84.94, replyType=unverified_answer
2026-12-15 09:17Z - Sahara Studio - ai_chat
    question answered: seconds=25.8, replyType=unverified_answer
2026-12-15 09:17Z - Mosaic House - ai_chat
2026-12-15 09:39Z - Cairo Canvas - ai_chat
    question answered: seconds=25.45, replyType=unverified_answer
2026-12-15 09:39Z - Delta Sparks - ai_chat
    question answered: seconds=24.92, replyType=unverified_answer
2026-12-15 09:39Z - Dune & Dot - ai_chat
    question answered: seconds=27.33, replyType=unverified_answer
2026-12-15 09:39Z - Falcon Frame - ai_chat
    question answered: seconds=25.57, replyType=unverified_answer
2026-12-15 09:39Z - Gulf Reach Media - ai_chat
    question answered: seconds=30.01, replyType=unverified_answer
2026-12-15 09:39Z - Nile & Co. Creative - ai_chat
    question answered: seconds=28.35, replyType=unverified_answer
2026-12-15 09:39Z - Oasis Nine - ai_chat
    question answered: seconds=6.59, replyType=unverified_answer
2026-12-15 09:39Z - Palm Line Agency - ai_chat
    question answered: seconds=4.82, replyType=unverified_answer
2026-12-15 09:39Z - Sahara Studio - ai_chat
    question answered: seconds=8.6, replyType=unverified_answer
2026-12-15 09:39Z - Mosaic House - ai_chat
    question answered: seconds=4.66, replyType=unverified_answer
2026-12-15 19:57Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=931d265a-fd66-4a8f-8aca-8e558fb8db89
    create agency: agencyId=d5e55004-9afc-4b13-ad1d-595d9ff607b2
    context: agencyId=d5e55004-9afc-4b13-ad1d-595d9ff607b2, role=['Owner']
    invite: invitationId=585fe7f2-bf28-4bd4-8bb8-ddff563a6271
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-15 19:57Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=f20fb612-4969-4169-9e5c-126977180f5f
    create agency: agencyId=976c2962-f353-4d3e-9f0c-f4dd1ff99b5d
    context: agencyId=976c2962-f353-4d3e-9f0c-f4dd1ff99b5d, role=['Owner']
    invite: invitationId=4262f65e-2201-4b45-8775-f51204203383
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-15 19:57Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=73fd7f32-ea8c-4b95-946f-614495f220af
    create agency: agencyId=4298d7b5-a39a-45d6-8740-9fceef6d05f4
    context: agencyId=4298d7b5-a39a-45d6-8740-9fceef6d05f4, role=['Owner']
    invite: invitationId=47b7b2c3-d0ee-4595-9aa9-df93030b87b8
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-15 19:57Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6eb18b64-e70c-461c-a32c-f081b18700f4
    create agency: agencyId=3309acc6-af15-4cc0-95ce-65b1b8bf7382
    context: agencyId=3309acc6-af15-4cc0-95ce-65b1b8bf7382, role=['Owner']
    invite: invitationId=887dcda8-e5f1-445f-a40b-f78a999a1eec
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-15 19:57Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=46205dcf-1b95-4d76-b76e-71380da8c1e8
    create agency: agencyId=f8d9304e-ab63-488a-9a42-fedfa2954d4b
    context: agencyId=f8d9304e-ab63-488a-9a42-fedfa2954d4b, role=['Owner']
    invite: invitationId=53f7a1e7-789b-407b-a822-4d692e154b62
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-15 19:57Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 19:57Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 19:57Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 19:57Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 19:57Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-15 20:03Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=af8f4569-bf19-413c-8ad7-dbf7ba4e7ec7, name=SIM-campaign-1797365272
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365272
    campaign metrics (created): points=0
2026-12-15 20:03Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=88f3651c-0bcf-4a40-aff3-003cd7e46081, name=SIM-campaign-1797365275
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365275
    campaign metrics (created): points=0
2026-12-15 20:03Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=9cfc5093-6ee4-43ca-817e-db7f29b30f40, name=SIM-campaign-1797365278
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365278
    campaign metrics (created): points=0
2026-12-15 20:03Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=e03cbb42-1a4e-43f4-9138-fe79d3ee9fe4, name=SIM-campaign-1797365281
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365281
    campaign metrics (created): points=0
2026-12-15 20:03Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=90063edf-effb-450c-bc85-33a60fc13bc1, name=SIM-campaign-1797365283
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365283
    campaign metrics (created): points=0
2026-12-15 20:03Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=105c600b-86df-44cd-a000-baa8f7e1ec21, name=SIM-campaign-1797365286
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365286
    campaign metrics (created): points=0
2026-12-15 20:03Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=2acf0981-dcdb-48df-8439-55578f5c9e9d, name=SIM-campaign-1797365289
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365289
    campaign metrics (created): points=0
2026-12-15 20:03Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=c0496c05-9239-4936-8077-4aab590e1e2e, name=SIM-campaign-1797365292
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365292
    campaign metrics (created): points=0
2026-12-15 20:03Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=689a9243-9e12-4139-8124-1b15e4dd74c2, name=SIM-campaign-1797365294
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365294
    campaign metrics (created): points=0
2026-12-15 20:03Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=074d5cf5-a1b7-4ba3-92c4-b4560c483908, name=SIM-campaign-1797365298
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797365298
    campaign metrics (created): points=0
```

## Findings
- client holds no read permission here, so no screen was opened as them

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 17 | 0.0% | 8602 | 30005 | 84942 | x9.75 |
| `POST /api/identity/auth/register/owner` | 10 | 50.0% | 468 | 10294 | 10294 | x13.18 |
| `POST /api/tenant/agencies` | 5 | 0.0% | 1422 | 1658 | 1658 | x0.50 |
| `GET /api/crm/client-portal/access` | 22 | 0.0% | 647 | 886 | 962 | x0.94 |
| `POST /api/identity/auth/login` | 322 | 0.0% | 700 | 883 | 1007 | x0.95 |
| `GET /api/tenant/agencies/{id}/team-members` | 122 | 0.0% | 507 | 828 | 961 | x0.93 |
| `GET /api/projects` | 63 | 0.0% | 601 | 820 | 832 | x0.86 |
| `POST /api/finance/invoices/{id}/send` | 8 | 0.0% | 702 | 792 | 792 | x0.05 |
| `POST /api/timetracking/entries` | 30 | 0.0% | 502 | 751 | 874 | x0.94 |
| `GET /api/crm/clients` | 151 | 0.0% | 549 | 750 | 829 | x0.87 |
| `GET /api/timetracking/entries` | 8 | 0.0% | 602 | 734 | 734 | x0.97 |
| `GET /api/identity/profile` | 42 | 0.0% | 367 | 701 | 797 | x0.92 |
| `GET /api/hr/attendance` | 21 | 0.0% | 431 | 700 | 880 | x0.96 |
| `GET /api/subscriptions/plans` | 22 | 0.0% | 453 | 696 | 827 | x1.00 |
| `POST /api/projects` | 84 | 9.5% | 440 | 679 | 823 | x0.95 |
| `POST /api/tasks` | 45 | 0.0% | 470 | 666 | 716 | x0.94 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 216 | 0.0% | 393 | 663 | 837 | x0.90 |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 5 | 0.0% | 556 | 660 | 660 | x0.88 |
| `POST /api/tasks/{id}/submit-review` | 15 | 0.0% | 568 | 648 | 658 | x0.80 |
| `GET /api/reports/monthly` | 4 | 0.0% | 562 | 637 | 637 | x0.72 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 30005ms (n=17)
- `POST /api/identity/auth/register/owner` p95 10294ms (n=10)
- `POST /api/tenant/agencies` p95 1658ms (n=5)
- `GET /api/crm/client-portal/access` p95 886ms (n=22)
- `POST /api/identity/auth/login` p95 883ms (n=322)
- `GET /api/tenant/agencies/{id}/team-members` p95 828ms (n=122)
- `GET /api/projects` p95 820ms (n=63)
- `POST /api/finance/invoices/{id}/send` p95 792ms (n=8)
- `POST /api/timetracking/entries` p95 751ms (n=30)
- `GET /api/crm/clients` p95 750ms (n=151)

## New errors
- POST /api/identity/auth/register/owner | 503 |  x5: Deploying 51493199d603, back in a moment.
- GET /api/identity/signup-policy | 503 |  x4: Deploying 51493199d603, back in a moment.

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

80 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
