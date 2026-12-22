# AgencyOS simulation report - 2026-12-22T05:16Z

Window: last 24h - 22 bursts, 8070 requests (2419 writes), error rate 1.1%, cold starts 12

Runs fired: 22 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 360 | 0 | 0 |
| content | 160 | 86 | 17 |
| crm | 941 | 71 | 51 |
| finance | 170 | 103 | 0 |
| hr | 402 | 0 | 0 |
| identity | 2178 | 15 | 1 |
| notifications | 171 | 57 | 0 |
| other | 209 | 38 | 0 |
| portal | 990 | 390 | 0 |
| projects | 671 | 544 | 18 |
| reports | 5 | 0 | 0 |
| settings | 360 | 120 | 0 |
| taskmanagement | 338 | 294 | 0 |
| tenant | 1039 | 628 | 0 |
| timetracking | 84 | 73 | 2 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 34 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/crm/leads` | 403 | 17 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/projects` | 403 | 17 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 17 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/timetracking/entries` | 503 | 2 |  |
| `POST /api/projects` | 400 | 1 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"ClientAccountId does not exist in this agency.","message":"ClientAccountId do |
| `POST /api/identity/auth/login` | 503 | 1 | Deploying 223d06f3a, back in a moment. |

## Alerts
- new error: POST /api/timetracking/entries | 503 |  (x2)

## What the runs did, in order

```
2026-12-21 05:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 05:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 06:43Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=faea01fb-b39e-4e7e-a87e-45f02d31bbf2
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=c117482b-58ce-4377-91db-caa584d8ea98
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=106028e7-72a2-4446-8ff8-0ee2b99f0ec5
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=68921577-959e-4516-85ab-a5de9d435225
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=fa5a8582-ae06-4c27-b4bb-60ea6bcfd69d
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=28edd4d5-13e5-4ce5-8bf2-c7e03b753033
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=94af29c9-ef1a-4fe9-8499-3ca19b3d4975
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=717c0d5f-ddf5-4050-9d34-b4933cbc9eb2
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=346cd718-808f-4a8e-8f1b-8bfa7e2eeb08
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=b3014ced-65c4-4ded-850f-ebd968baec20
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=9571e7ee-7198-4fee-9ac9-156ec46b88c8
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=c321f59b-d22a-497e-8e3f-b3e2215c7ba4
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=bf263f04-7147-44e5-bc01-f10db99265ee
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=d4a623fa-2cda-4668-bb26-bc33a7a460e5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=588aee7a-c10e-47ea-a307-47a63d59f9f3
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=308c2cce-608c-49bd-b3b3-cc4abb4df04f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=adfbf849-fd73-489d-831d-febbd51990a5
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=26dfb584-d70f-4ca9-85e5-e3eb228ae0a6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 06:43Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=3f5959d8-b9f1-4a76-a920-d160a94fa90e
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=dfeadc3b-c467-4f4b-99de-b5fafb34d02b
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 07:49Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6196acfa-a73a-454c-8aa6-76243e9baad7
    create agency: agencyId=b1677c6b-1fd5-4133-bbf9-715bfcea8c78
    context: agencyId=b1677c6b-1fd5-4133-bbf9-715bfcea8c78, role=['OWNER']
    invite: invitationId=1bdfa3f4-243c-4ca5-80e8-6fa639128452
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 07:49Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=0746d71a-b8db-42bb-9ece-50a080bb3fc7
    create agency: agencyId=0fef6da2-5819-4c46-8f48-7a41fb852e65
    context: agencyId=0fef6da2-5819-4c46-8f48-7a41fb852e65, role=['OWNER']
    invite: invitationId=10ad956a-5786-491e-8704-7e4295d7ee61
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 07:49Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=0b1ca8a9-e2ec-426e-b8ba-b5d883746cac
    create agency: agencyId=e18b85d3-e98e-4ca8-9663-9ac0c2e54c07
    context: agencyId=e18b85d3-e98e-4ca8-9663-9ac0c2e54c07, role=['OWNER']
    invite: invitationId=431dc737-b151-4f53-b17a-15b8db643cee
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 07:49Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=879778a3-4cd5-45fa-b7e4-d06a131b801f
    create agency: agencyId=f1814e7c-6e31-442d-9f82-41b5949bf04f
    context: agencyId=f1814e7c-6e31-442d-9f82-41b5949bf04f, role=['OWNER']
    invite: invitationId=3cf6300f-d992-464d-9f04-d207b4366db4
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 07:49Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=9fe4384a-258f-475b-b674-fe057b1768fe
    create agency: agencyId=88fed12a-dc0d-414a-8e60-4420bbfca4d8
    context: agencyId=88fed12a-dc0d-414a-8e60-4420bbfca4d8, role=['OWNER']
    invite: invitationId=4bd11148-fc15-48ea-b055-83191cbf7cf3
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 07:49Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 07:49Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 07:49Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 07:49Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 07:49Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 08:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=de03f192-00bd-4a86-a04f-15fe281560f1, name=SIM-campaign-1797843218
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843218
    campaign metrics (created): points=0
2026-12-21 08:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=bd245ead-6c50-43aa-a4e2-f1da329b8bcd, name=SIM-campaign-1797843222
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843222
    campaign metrics (created): points=0
2026-12-21 08:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=0f1d4766-d24d-40d8-a446-25e826b2fe36, name=SIM-campaign-1797843226
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843226
    campaign metrics (created): points=0
2026-12-21 08:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=3b601900-565b-49aa-b61c-4e3c385cf623, name=SIM-campaign-1797843229
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843229
    campaign metrics (created): points=0
2026-12-21 08:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=975407ed-d7fb-43fc-ac57-c33d3cd0cf22, name=SIM-campaign-1797843233
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843233
    campaign metrics (created): points=0
2026-12-21 08:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=4bd43d28-837c-4ed3-a73b-d2f590bc149e, name=SIM-campaign-1797843236
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843236
    campaign metrics (created): points=0
2026-12-21 08:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=4907c361-18d9-4ec2-8773-6b1c57d303bf, name=SIM-campaign-1797843240
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843240
    campaign metrics (created): points=0
2026-12-21 08:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=66314e8e-7b85-4e25-b448-a08b3c0c92c6, name=SIM-campaign-1797843244
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843244
    campaign metrics (created): points=0
2026-12-21 08:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=accff8c6-1068-41f5-ab2d-471837527236, name=SIM-campaign-1797843247
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843247
    campaign metrics (created): points=0
2026-12-21 08:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=195b97e6-9a8d-44d0-8d0b-0837787ae295, name=SIM-campaign-1797843251
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797843251
    campaign metrics (created): points=0
2026-12-21 09:47Z - Delta Sparks - ai_chat
    capability turn: seconds=60.91, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.72, replyType=answer, expected=action_result
    act decision turn: seconds=61.95, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.62, replyType=answer, expected=answer/unverified_answer
2026-12-21 10:48Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 10:48Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 11:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 12:47Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=222e56bd-e630-44cf-a9f7-3cd31c3a4548
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=44d6ba05-3054-4677-b26d-38fdec2b15e2
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=7691b241-1d2e-41b7-9556-2c9ffb8f6d8e
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=ba48f208-2ff5-4ba8-8eeb-6a6db7cf8a7c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=bd61fcfa-5d39-4e65-a43e-395b4abe581b
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=ee2d4ec9-9961-4eda-9e2d-9e8bfe2a4f95
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=1b297482-9ec3-4c98-a105-719b12cc0fdd
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=79357e5e-b086-4b6c-b1c3-c32bc55074b0
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=e0cf1612-0a8c-40ea-b936-7a57989b95b5
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=71db6a8a-72a4-48cc-82a2-2d3fb42fc360
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=8767c53f-50c9-4fdc-a32f-6c3cb9342042
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=834aecbc-5788-46ab-8491-f0fd870a6db9
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=cc5b8bfe-5065-407f-ab7d-2c7d86571ecc
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=45b5233f-d832-407a-b452-f6c36f1b784f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=307f873b-5277-4693-89db-85fe61db2816
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=3335b3ed-dea9-425c-80d5-46cb74e025a7
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=8e65c42a-81fa-4703-970b-1ef0d514b1cd
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=33a70ece-0315-4618-8b40-b42389c8345c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 12:47Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=20694b12-648b-47b0-9d5f-c261f20da770
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=7ba2c8f5-028b-4070-b642-c16b1ea20e64
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-21 13:49Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=73b791be-fd8b-4ee5-8310-11c5558ed960
    create agency: agencyId=8787e70a-9744-4dac-910f-d3ceaf96d64e
    context: agencyId=8787e70a-9744-4dac-910f-d3ceaf96d64e, role=['OWNER']
    invite: invitationId=cc6db9aa-9381-4da8-8777-ab163b56256d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 13:49Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=9070aa39-688a-4d4a-b0d3-e1659b8326ed
    create agency: agencyId=d15c0548-ab4f-4b4b-ace1-44c5d6406362
    context: agencyId=d15c0548-ab4f-4b4b-ace1-44c5d6406362, role=['OWNER']
    invite: invitationId=7107a9f5-4811-4893-aa12-86ddf9def46b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 13:49Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=cc70d63d-ffe7-4828-a8c1-87769e1b8234
    create agency: agencyId=9132bec5-e853-4432-8758-12c85ec0fe6d
    context: agencyId=9132bec5-e853-4432-8758-12c85ec0fe6d, role=['OWNER']
    invite: invitationId=905453d8-fc70-49a2-a91f-378cfca7e530
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 13:49Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1e7fbfee-9c50-493c-8176-20a97534eb26
    create agency: agencyId=788c8197-d3c3-4365-8371-9ce9a2cbe0f6
    context: agencyId=788c8197-d3c3-4365-8371-9ce9a2cbe0f6, role=['OWNER']
    invite: invitationId=07d2d71b-fbd2-4b89-96ae-f7f6d99619cc
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 13:49Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=9d696e4d-546f-46f1-af98-977bac0c736e
    create agency: agencyId=63438804-7f04-4516-9705-397a1554d44b
    context: agencyId=63438804-7f04-4516-9705-397a1554d44b, role=['OWNER']
    invite: invitationId=a4668fa0-7f17-464a-9bcf-4b30c8184140
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-21 13:49Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 13:49Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 13:49Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 13:49Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 13:49Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-21 14:49Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=546ce88a-8fd9-441a-9f7a-fc09be386907, name=SIM-campaign-1797864888
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864888
    campaign metrics (created): points=0
2026-12-21 14:49Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=396c318b-f039-4562-9f92-9be285293a44, name=SIM-campaign-1797864892
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864892
    campaign metrics (created): points=0
2026-12-21 14:49Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=5aaf0cd3-75fe-43a5-8554-8df5a8c9ba8a, name=SIM-campaign-1797864896
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864896
    campaign metrics (created): points=0
2026-12-21 14:49Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=b54eb6be-aef4-40ca-bf9a-f3bfb5005043, name=SIM-campaign-1797864901
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864901
    campaign metrics (created): points=0
2026-12-21 14:49Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=6f2a1110-ea85-458f-b238-92369c165a3f, name=SIM-campaign-1797864904
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864904
    campaign metrics (created): points=0
2026-12-21 14:49Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=16591778-c552-4439-a5cd-0a20afc2379c, name=SIM-campaign-1797864908
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864908
    campaign metrics (created): points=0
2026-12-21 14:49Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=d9b170dd-0096-4a41-8203-ca528b67515c, name=SIM-campaign-1797864912
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864912
    campaign metrics (created): points=0
2026-12-21 14:49Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=6c41e318-dc7b-4d23-ae20-ca4d559ca985, name=SIM-campaign-1797864917
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864917
    campaign metrics (created): points=0
2026-12-21 14:49Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=8672297f-16d1-4726-a319-631a739a7f9e, name=SIM-campaign-1797864921
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864921
    campaign metrics (created): points=0
2026-12-21 14:49Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=00ae05f5-3c9d-413f-9e57-87164342de21, name=SIM-campaign-1797864925
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797864925
    campaign metrics (created): points=0
2026-12-21 16:00Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:00Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:30Z - Cairo Canvas - permission
2026-12-21 16:30Z - Delta Sparks - permission
2026-12-21 16:30Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:30Z - Falcon Frame - permission
2026-12-21 16:30Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 16:30Z - Nile & Co. Creative - permission
2026-12-21 16:30Z - Oasis Nine - permission
2026-12-21 16:30Z - Palm Line Agency - permission
2026-12-21 16:30Z - Sahara Studio - permission
2026-12-21 16:30Z - Mosaic House - permission
2026-12-21 23:47Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-21 23:47Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 00:49Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=45c53b97-b80c-46b5-9e16-270d6f5eb823
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=e4e46203-b711-4744-bf88-85f7820f7bda
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=172696f0-d19c-466f-b42b-5589565d762c
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=19ee2b31-cc89-49c1-8099-8d953f28234d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=0efe06fe-f1c1-4458-8970-dea1a3984b40
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=c77d3ca7-88a2-47f4-87dd-feaffad8eeaf
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=0cee3b68-3634-4281-8033-c0e3a2fd3a6c
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=b3fb02d1-570d-4a18-a6c7-75d1d2b4c228
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=1f24fbed-58e1-4114-a1fc-317c31a552d7
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=9b8c1570-34c1-4937-97d4-e8b6ea3b6fa9
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=e41ceb22-3e24-4b3c-9476-bb730fdb56a0
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=96a75288-4c92-4872-a27f-20bd755776de
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=83ea2209-c86a-4720-afd0-b099343a79ee
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=632a14e8-cf24-4fb2-89c4-f35615a7b02a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=db94324d-fa1a-4277-8f46-f4a5d4a1fdd4
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=52588f28-eda6-4a74-8450-de10db5d8455
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=00cb71fd-3271-43a1-83ff-0551acc8214f
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=420119ca-8b8b-4bc9-8cfc-7477c39ef0c2
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 00:49Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=5cd0d1b3-69d7-4d7b-968e-3d0d80a3c478
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=ad573300-a227-4eca-99b1-7f39460e257f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 01:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=8cc60986-bcaf-42f3-b5bb-ff6f6a37bf0e
    create agency: agencyId=560aa0a4-bd9f-4665-b689-e96dba2154ef
    context: agencyId=560aa0a4-bd9f-4665-b689-e96dba2154ef, role=['OWNER']
    invite: invitationId=60f1fe10-6a07-430d-88bf-6d8612efb5ce
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 01:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=8301a326-aac8-4b20-b9ba-b84c4060219d
    create agency: agencyId=de16938c-0207-49b8-8e7f-f7025b87e36c
    context: agencyId=de16938c-0207-49b8-8e7f-f7025b87e36c, role=['OWNER']
    invite: invitationId=65cf378b-ccd5-4dac-a6b8-4b5d9b0fca7b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 01:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1e884010-73cb-4d2d-a69b-c66e495e4ecd
    create agency: agencyId=1a94df08-c7e6-455a-aa51-3f18485c08cc
    context: agencyId=1a94df08-c7e6-455a-aa51-3f18485c08cc, role=['OWNER']
    invite: invitationId=4bb25d82-e624-4331-9a67-0ee411f8a28d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 01:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1fba39e2-eec5-4c45-88d3-4afed6b4cef9
    create agency: agencyId=16434cfc-51fd-4b35-9788-707d1e47175e
    context: agencyId=16434cfc-51fd-4b35-9788-707d1e47175e, role=['OWNER']
    invite: invitationId=efbe68c7-d958-4fa8-b8a2-971528bc959a
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 01:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=373e8d77-ec8d-4c98-82fe-3223c14504b8
    create agency: agencyId=0a5259fa-6518-47b7-8381-78796760b219
    context: agencyId=0a5259fa-6518-47b7-8381-78796760b219, role=['OWNER']
    invite: invitationId=32127a57-94b1-4b0d-8c28-cc52d59a9eac
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 01:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 01:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 01:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 01:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 01:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 02:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=170a2a28-6a29-45c8-ba5b-5de3ac3aafb4, name=SIM-campaign-1797908054
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908054
    campaign metrics (created): points=0
2026-12-22 02:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=c303bd08-aea6-48c8-862b-e1298abd3b59, name=SIM-campaign-1797908059
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908059
    campaign metrics (created): points=0
2026-12-22 02:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=811d243b-611c-480d-9fcc-f2058644c868, name=SIM-campaign-1797908063
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908063
    campaign metrics (created): points=0
2026-12-22 02:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=311e220f-33e1-4b63-8d5b-d540165f7f76, name=SIM-campaign-1797908068
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908068
    campaign metrics (created): points=0
2026-12-22 02:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=6bdee394-d588-4e5f-804b-fc289185daf2, name=SIM-campaign-1797908073
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908073
    campaign metrics (created): points=0
2026-12-22 02:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=728d1c0e-cc2f-4188-8d46-45dcb76ddb55, name=SIM-campaign-1797908077
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908077
    campaign metrics (created): points=0
2026-12-22 02:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=4d46b610-772a-4e2e-aa19-a71ed638d1c8, name=SIM-campaign-1797908082
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908082
    campaign metrics (created): points=0
2026-12-22 02:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=d77a912b-bc00-464b-a61c-08d1ecbf338e, name=SIM-campaign-1797908086
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908086
    campaign metrics (created): points=0
2026-12-22 02:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=846ddc42-40db-4bd6-bfac-2786a0d583af, name=SIM-campaign-1797908090
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908090
    campaign metrics (created): points=0
2026-12-22 02:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=84a7f9da-3db5-4fa2-b5d8-1e9362666ce6, name=SIM-campaign-1797908094
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797908094
    campaign metrics (created): points=0
2026-12-22 03:49Z - Nile & Co. Creative - ai_chat
    capability turn: seconds=60.9, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.72, replyType=answer, expected=action_result
    act decision turn: seconds=61.79, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.59, replyType=answer, expected=answer/unverified_answer
2026-12-22 04:49Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 04:49Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 05:04Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 05:04Z - Delta Sparks - hr
2026-12-22 05:04Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 05:04Z - Falcon Frame - hr
2026-12-22 05:04Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 05:04Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 05:04Z - Oasis Nine - hr
2026-12-22 05:04Z - Palm Line Agency - hr
2026-12-22 05:04Z - Sahara Studio - hr
2026-12-22 05:04Z - Mosaic House - hr
```

## Findings
- Delta Sparks: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Delta Sparks: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Nile & Co. Creative: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- permission story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 8 | 0.0% | 60894 | 61952 | 61952 | x1.00 |
| `POST /api/tenant/agencies` | 15 | 0.0% | 2174 | 2928 | 3031 | x0.94 |
| `GET /api/projects` | 127 | 0.0% | 942 | 1211 | 1278 | x1.00 |
| `GET /api/finance/invoices` | 7 | 0.0% | 860 | 1121 | 1121 | x1.32 |
| `GET /api/content/kanban` | 24 | 0.0% | 626 | 1096 | 1199 | x1.03 |
| `GET /api/timetracking/entries` | 11 | 0.0% | 604 | 1062 | 1062 | x0.97 |
| `GET /api/crm/client-portal/access` | 60 | 0.0% | 802 | 988 | 1036 | x1.05 |
| `GET /api/crm/client-portal/requests` | 90 | 0.0% | 584 | 961 | 1014 | x1.09 |
| `GET /api/identity/profile` | 120 | 0.0% | 552 | 940 | 1014 | x1.03 |
| `GET /api/tenant/agencies/{id}/team-members` | 396 | 0.0% | 586 | 934 | 1166 | x1.00 |
| `GET /api/notifications` | 57 | 0.0% | 646 | 922 | 942 | x1.10 |
| `GET /api/crm/clients` | 375 | 0.0% | 643 | 897 | 1016 | x1.02 |
| `POST /api/identity/auth/login` | 828 | 0.1% | 687 | 869 | 1102 | x0.92 |
| `POST /api/timetracking/entries` | 73 | 2.7% | 601 | 868 | 916 | x1.00 |
| `POST /api/projects` | 193 | 9.3% | 565 | 829 | 881 | x1.07 |
| `POST /api/finance/payments` | 17 | 0.0% | 644 | 812 | 818 | x1.07 |
| `GET /api/crm/client-portal/approvals` | 120 | 0.0% | 571 | 810 | 916 | x1.08 |
| `GET /api/reports/monthly` | 5 | 0.0% | 685 | 795 | 795 | x0.79 |
| `POST /api/tasks` | 105 | 0.0% | 573 | 784 | 871 | x0.98 |
| `GET /api/crm/client-portal/me` | 180 | 0.0% | 538 | 778 | 877 | x1.04 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 61952ms (n=8)
- `POST /api/tenant/agencies` p95 2928ms (n=15)
- `GET /api/projects` p95 1211ms (n=127)
- `GET /api/finance/invoices` p95 1121ms (n=7)
- `GET /api/content/kanban` p95 1096ms (n=24)
- `GET /api/timetracking/entries` p95 1062ms (n=11)
- `GET /api/crm/client-portal/access` p95 988ms (n=60)
- `GET /api/crm/client-portal/requests` p95 961ms (n=90)
- `GET /api/identity/profile` p95 940ms (n=120)
- `GET /api/tenant/agencies/{id}/team-members` p95 934ms (n=396)

## New errors
- POST /api/timetracking/entries | 503 |  x2: 

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

172 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
