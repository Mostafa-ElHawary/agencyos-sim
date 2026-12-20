# AgencyOS simulation report - 2026-12-20T05:45Z

Window: last 24h - 25 bursts, 9953 requests (2975 writes), error rate 1.2%, cold starts 14

Runs fired: 25 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 450 | 0 | 0 |
| content | 191 | 109 | 22 |
| crm | 1178 | 87 | 66 |
| finance | 212 | 131 | 0 |
| hr | 504 | 0 | 0 |
| identity | 2690 | 19 | 0 |
| notifications | 225 | 75 | 0 |
| other | 279 | 56 | 0 |
| portal | 1133 | 427 | 0 |
| projects | 847 | 679 | 22 |
| reports | 4 | 0 | 0 |
| settings | 439 | 150 | 0 |
| taskmanagement | 416 | 367 | 0 |
| tenant | 1293 | 788 | 0 |
| timetracking | 108 | 87 | 5 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 44 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/crm/leads` | 403 | 22 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/projects` | 403 | 22 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 22 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/timetracking/entries` | 400 | 5 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for |

## What the runs did, in order

```
2026-12-19 05:49Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 05:49Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 06:47Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=4a543b61-3837-478b-9ac4-2a0cb1f97039
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=68b4cc76-c1f8-48c9-b6cc-0a126e57f862
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=55c1e87b-e2ea-4359-984c-f57bbb4dbdd3
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=f8e73e7d-b7d7-4f2f-ab0e-ea871a9b1e58
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=e325499f-be36-4157-89db-6a1a35b9e5ff
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=8dd3bce3-f6a4-407e-a87d-19f6def63e81
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=02239fc1-7762-43c5-805d-2ea3c2cee8de
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=ea098909-8f17-4dbd-8601-a646785397d6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=c814db1d-a75d-42c7-8c45-109c2d8fa7da
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=8ccc71be-3a20-491e-a96b-3a426063b299
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=3445e763-b668-4453-a0e9-6a003c989622
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=76416482-bb00-4ba6-9c38-b840cf30ae37
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=9ae87ca2-9cc1-4785-8be1-449e5ab66754
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=16adbdaa-4afc-466e-9180-75e4a0867f55
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=240cc901-eb4f-4532-86ea-e1e67f69b5b6
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=edc5fdb9-e24a-48ed-8f29-7ebc400ece08
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=f901d1ec-fde0-44d2-abdc-8906cc3d5ca0
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=f1777a8f-e0a0-400b-ba13-47429e79db8e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 06:47Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=4b0955e7-769f-4da6-93e8-5f47b4c51ab2
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=8edaf722-23b4-47dc-8e46-92bc8dec71ea
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 07:17Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=80918db6-332a-46ca-b30e-74e533b526ad
    create agency: agencyId=8f424065-4ef5-42ea-9125-7d2d84a7ca93
    context: agencyId=8f424065-4ef5-42ea-9125-7d2d84a7ca93, role=['OWNER']
    invite: invitationId=058fd296-3fe1-4297-8c9a-a8c20b364fd7
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 07:17Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=7cefe511-3bab-4d6f-b83c-f6001df7c23f
    create agency: agencyId=76fb82fc-c94e-4068-ba0d-cf29eccfdc1d
    context: agencyId=76fb82fc-c94e-4068-ba0d-cf29eccfdc1d, role=['OWNER']
    invite: invitationId=6ba2a9ca-d382-45fb-acc0-da2be0f386e9
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 07:17Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=ee401478-394f-434b-aa99-4fc8ca289b29
    create agency: agencyId=9fd8c883-a6fb-4b18-b0dd-493e4c66e4a0
    context: agencyId=9fd8c883-a6fb-4b18-b0dd-493e4c66e4a0, role=['OWNER']
    invite: invitationId=25a8ea22-e6d7-432d-90d2-6ab9da4b6158
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 07:17Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=7f0ec346-c2cf-4022-be56-566ddfc018ad
    create agency: agencyId=9eb73e39-0d41-42e3-9047-dbeb2448961d
    context: agencyId=9eb73e39-0d41-42e3-9047-dbeb2448961d, role=['OWNER']
    invite: invitationId=16ad8991-c9ec-4371-951f-4617e8de2662
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 07:17Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=3d565daf-db4f-45b9-8796-60c5fc30ac76
    create agency: agencyId=851a2e1e-354b-472c-88a4-cf012eacbe72
    context: agencyId=851a2e1e-354b-472c-88a4-cf012eacbe72, role=['OWNER']
    invite: invitationId=1b328817-2154-481d-ad08-64382574ddb7
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 07:17Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 07:17Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 07:17Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 07:17Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 07:17Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 08:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=88a11390-eb3e-475b-87db-1cc3878d9074, name=SIM-campaign-1797670449
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670449
    campaign metrics (created): points=0
2026-12-19 08:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=fa8fbb90-1112-4492-a67c-c0bc49dd60ee, name=SIM-campaign-1797670454
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670454
    campaign metrics (created): points=0
2026-12-19 08:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=c7a3bf5f-0fe1-490b-9e90-0ddac7870c87, name=SIM-campaign-1797670458
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670458
    campaign metrics (created): points=0
2026-12-19 08:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=3e81025f-e2e0-4a8c-8b68-5df14a6744e6, name=SIM-campaign-1797670462
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670462
    campaign metrics (created): points=0
2026-12-19 08:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=c8ba8a74-68ea-4f8e-b5e3-48102797d73f, name=SIM-campaign-1797670466
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670466
    campaign metrics (created): points=0
2026-12-19 08:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=c6e947a8-fd8f-49c5-a354-6c4c8573bc74, name=SIM-campaign-1797670470
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670470
    campaign metrics (created): points=0
2026-12-19 08:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=2db72bb6-7e65-4941-8e9a-86c0fed8cdb7, name=SIM-campaign-1797670474
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670474
    campaign metrics (created): points=0
2026-12-19 08:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=473677be-9570-4964-a85c-57f9725a1598, name=SIM-campaign-1797670478
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670478
    campaign metrics (created): points=0
2026-12-19 08:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=9ff91f87-eb73-4e85-b2c0-54011ee3682e, name=SIM-campaign-1797670482
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670482
    campaign metrics (created): points=0
2026-12-19 08:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=9273532b-f79e-4818-acc8-193dee19bdfb, name=SIM-campaign-1797670486
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797670486
    campaign metrics (created): points=0
2026-12-19 09:47Z - Delta Sparks - ai_chat
    capability turn: seconds=60.65, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.46, replyType=answer, expected=action_result
    act decision turn: seconds=61.47, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.55, replyType=answer, expected=answer/unverified_answer
2026-12-19 10:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 10:47Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 11:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 12:48Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=00836857-7551-498d-be72-d437a6612998
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=6713d659-b287-4449-bc7b-43f1f2a58780
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=1b7729bc-ac3a-4bed-912d-b39464eea5e3
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=1d6c729f-d14d-46ee-9365-aa06f8145ddb
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=0c0fa309-01f6-4e6f-8735-9607dc54ec0f
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=86642e7e-07f8-4c4c-9e7d-11341a8d38bb
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=8092780e-1bd7-43e8-a6db-666e1d224b39
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=8044bc32-a93c-4ea7-92a8-2959a48225af
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=308da7b4-9602-4f06-a5b8-5e066893933f
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=63f48263-49a8-44de-9529-1ef0bcc3aa6b
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=5fd934cf-9520-4fbc-a107-32350f72531a
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=048de624-7754-4414-b5fc-4f7a66c887d8
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=95b3d684-483d-405a-9628-ffba18268b64
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=986c1fb0-04e0-4a71-922d-2ff7dc29eeb6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=50b08bed-eff3-43b3-81e7-28fcbbf82068
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=b6d4e007-ab20-4547-83c6-0045cd830dfa
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=bf54cabb-bd90-4e27-aa00-22969db554c2
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=57e595b4-b673-4511-9263-6a2e8609e8cf
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 12:48Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=72197ad6-c505-4e39-bcb8-9f8a54de453e
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=29b7a64a-a302-4732-8ef2-086a47c6b82e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 13:45Z - Cairo Canvas - signup
2026-12-19 13:45Z - Delta Sparks - signup
2026-12-19 13:45Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=7949e0db-2253-40f2-8e3d-6a36d7cf93cc
    create agency: agencyId=2c4b29f1-fe9f-4948-acbd-301897e8b432
    context: agencyId=2c4b29f1-fe9f-4948-acbd-301897e8b432, role=['OWNER']
    invite: invitationId=4c52d686-2ae2-4ff8-a7d4-922d0fefc898
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 13:45Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=ddfe6041-f7e0-4105-b259-5cfd8d7aa945
    create agency: agencyId=3e9326dc-ce7a-4b43-b1d5-f0aec0007be3
    context: agencyId=3e9326dc-ce7a-4b43-b1d5-f0aec0007be3, role=['OWNER']
    invite: invitationId=c3f43c22-3da5-475e-94a2-35077be44853
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 13:45Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=d0a4a1f2-72de-412d-8d87-906c18e9e7bd
    create agency: agencyId=d3fa07e0-4e89-40db-a1a1-c8a39e09d887
    context: agencyId=d3fa07e0-4e89-40db-a1a1-c8a39e09d887, role=['OWNER']
    invite: invitationId=e1e317fd-3e8f-4494-aa3c-bcb19e4f7337
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 13:45Z - Nile & Co. Creative - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=41bf814b-c1d5-4918-ab42-7eb7e73606f5
    create agency: agencyId=6715f0ac-5ebf-4285-bc2a-9e1d3fb92d23
    context: agencyId=6715f0ac-5ebf-4285-bc2a-9e1d3fb92d23, role=['OWNER']
    invite: invitationId=51b9ee4f-d922-4688-89cb-a5217b794664
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 13:45Z - Oasis Nine - signup
2026-12-19 13:45Z - Palm Line Agency - signup
2026-12-19 13:45Z - Sahara Studio - signup
2026-12-19 13:45Z - Mosaic House - signup
2026-12-19 14:47Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=99b23f64-9e24-4145-9075-cb85b703fe5f, name=SIM-campaign-1797691934
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691934
    campaign metrics (created): points=0
2026-12-19 14:47Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=f59541a1-c3c7-47c4-af7e-ef059f8d6fc4, name=SIM-campaign-1797691938
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691938
    campaign metrics (created): points=0
2026-12-19 14:47Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=3e17799b-44e1-418f-99eb-f8128e0e26a7, name=SIM-campaign-1797691941
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691941
    campaign metrics (created): points=0
2026-12-19 14:47Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=6772dd92-7130-4a06-b24a-05d459e0abd7, name=SIM-campaign-1797691945
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691945
    campaign metrics (created): points=0
2026-12-19 14:47Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=73da74ea-5bbf-4518-8a85-59eefdab204c, name=SIM-campaign-1797691948
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691948
    campaign metrics (created): points=0
2026-12-19 14:47Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=93e81c1b-33f1-4251-9dff-2c9f9831c932, name=SIM-campaign-1797691952
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691952
    campaign metrics (created): points=0
2026-12-19 14:47Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=9cdb88f3-4e7a-4710-a6b4-bb9608f36e0d, name=SIM-campaign-1797691956
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691956
    campaign metrics (created): points=0
2026-12-19 14:47Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=73cfbdc5-88b6-4b7d-b3ab-edf06910bd0c, name=SIM-campaign-1797691960
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691960
    campaign metrics (created): points=0
2026-12-19 14:47Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=651e75f1-25ab-43a9-b9d4-c790ab1a1065, name=SIM-campaign-1797691964
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691964
    campaign metrics (created): points=0
2026-12-19 14:47Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=63563009-138b-4852-8ccd-34e6417eeb5c, name=SIM-campaign-1797691968
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797691968
    campaign metrics (created): points=0
2026-12-19 15:48Z - Palm Line Agency - ai_chat
    capability turn: seconds=60.65, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.44, replyType=answer, expected=action_result
    act decision turn: seconds=61.68, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.59, replyType=answer, expected=answer/unverified_answer
2026-12-19 16:48Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 16:48Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:59Z - Cairo Canvas - hr
2026-12-19 17:59Z - Delta Sparks - hr
2026-12-19 17:59Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:59Z - Falcon Frame - hr
2026-12-19 17:59Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:59Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 17:59Z - Oasis Nine - hr
2026-12-19 17:59Z - Palm Line Agency - hr
2026-12-19 17:59Z - Sahara Studio - hr
2026-12-19 17:59Z - Mosaic House - hr
2026-12-19 18:48Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=525303c4-e7ee-4157-a959-67215a020322
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=af975c20-d704-4ece-8587-caaa275ecf8c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=437320e1-ee6e-4fba-88c3-35bbfde9f118
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=0c7aaa21-d28a-448f-9706-831cf4a8512b
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=bf4db66a-f34b-4bb3-b776-86994c836d95
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=2609c958-cbf1-445f-b73c-f7085c34a452
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=5e68f186-f165-43fd-874d-ba411e931bed
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=4ebe35fc-52b2-44d8-a447-da1fa09ba7ca
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=08d63ae4-ddfa-4080-a8b0-cd657944a1eb
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=bee098d2-1f06-4d15-875a-cb92d0d3af4a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=cde298d0-5358-4381-bbc7-05e6c927202a
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=8612f318-a0b9-46fc-867d-1ecf74f166aa
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=515ba92f-7599-47bf-9084-652a5a04451e
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=5ae8d5a2-1b12-4815-96f6-443220c80d59
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=bfd9f78d-5d42-4c83-9542-effe12e33673
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=c058b013-3f22-47f0-96f0-7e9b772e10a2
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=11f91788-8705-448c-b3ae-f604434dea9f
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=d4ecb677-06cc-4ea6-85b8-2a273043865f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 18:48Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=b228d58a-0998-4e91-89c8-02b1e20ec259
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=8e13fb6f-8218-439d-b647-e0d869b21a13
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-19 19:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=242cbeba-31a8-4a08-b8cf-49f4e718db69
    create agency: agencyId=18d6b7c4-985f-489d-bc03-25ac736c558c
    context: agencyId=18d6b7c4-985f-489d-bc03-25ac736c558c, role=['OWNER']
    invite: invitationId=d3620db3-114f-4845-a3a6-0a55a46c0a8d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 19:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=c382c198-286e-414a-b0e9-62723ffe575e
    create agency: agencyId=d0b03de9-2798-4fb1-8eae-368e0b73f73c
    context: agencyId=d0b03de9-2798-4fb1-8eae-368e0b73f73c, role=['OWNER']
    invite: invitationId=4cada2ec-e00d-40d9-816d-907f31a3098d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 19:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=796880af-c235-4d31-a777-0e477b83ec32
    create agency: agencyId=5e910bb7-4d01-44bc-8b82-62c1808e5a37
    context: agencyId=5e910bb7-4d01-44bc-8b82-62c1808e5a37, role=['OWNER']
    invite: invitationId=e75de84c-2d73-4af5-bc44-9e7af047c370
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 19:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b8bab085-3418-455d-8fef-35fc562f01a5
    create agency: agencyId=0ea1d524-4418-471f-bbc2-4045db4739d0
    context: agencyId=0ea1d524-4418-471f-bbc2-4045db4739d0, role=['OWNER']
    invite: invitationId=44a46ba1-d62b-46ce-8156-244378810073
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 19:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=80bb61b3-bd5c-4edb-b600-2a725614865d
    create agency: agencyId=79b49d66-5c03-404e-98ab-1d7ab28a5046
    context: agencyId=79b49d66-5c03-404e-98ab-1d7ab28a5046, role=['OWNER']
    invite: invitationId=79b18b4f-6aa0-4a70-8c6c-f9b7630dc894
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-19 19:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 19:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 19:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 19:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 19:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-19 20:47Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=1ba82d1d-1d50-448b-b94c-03b7f7ec982d, name=SIM-campaign-1797713624
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713624
    campaign metrics (created): points=0
2026-12-19 20:47Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=86887d79-da3d-49bd-8f07-490300fa28de, name=SIM-campaign-1797713629
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713629
    campaign metrics (created): points=0
2026-12-19 20:47Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=9c0c56b1-6178-4f3b-8d33-5fc1606158ee, name=SIM-campaign-1797713633
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713633
    campaign metrics (created): points=0
2026-12-19 20:47Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=55e30e59-6913-4ff7-9360-c4a5038f38cd, name=SIM-campaign-1797713637
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713637
    campaign metrics (created): points=0
2026-12-19 20:47Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=e0835f05-3c36-440e-b073-84cd0975b433, name=SIM-campaign-1797713640
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713640
    campaign metrics (created): points=0
2026-12-19 20:47Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=d3c11548-d985-41b2-9cbe-e88199ab174c, name=SIM-campaign-1797713644
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713644
    campaign metrics (created): points=0
2026-12-19 20:47Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=eeb34d81-53b1-44ca-baf5-c464a03a822a, name=SIM-campaign-1797713648
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713648
    campaign metrics (created): points=0
2026-12-19 20:47Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=3d173a3f-dbfc-4300-abeb-98a1a9522286, name=SIM-campaign-1797713652
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713652
    campaign metrics (created): points=0
2026-12-19 20:47Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=b2d40c6a-992c-4084-96aa-b64ee2545c76, name=SIM-campaign-1797713655
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713655
    campaign metrics (created): points=0
2026-12-19 20:47Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=2d9b877c-da19-491c-9496-3cbf4c35bf44, name=SIM-campaign-1797713659
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797713659
    campaign metrics (created): points=0
2026-12-19 21:05Z - Falcon Frame - ai_chat
    capability turn: seconds=60.77, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.71, replyType=answer, expected=action_result
    act decision turn: seconds=61.94, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.7, replyType=answer, expected=answer/unverified_answer
2026-12-19 22:49Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 22:49Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-19 23:49Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 00:20Z - Cairo Canvas - client
2026-12-20 00:20Z - Delta Sparks - client
2026-12-20 00:20Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=fbb246e8-acb6-460a-baa7-ade73fe61ed6
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=3b0c1d77-b100-46f6-876e-34aa82744559
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 00:20Z - Falcon Frame - client
2026-12-20 00:20Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=a085fb8d-d7e9-4f9e-9d0e-7f79e0776a4b
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=f22f5d41-cda8-42c5-b3a7-c30ff9bf6ac7
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 00:20Z - Nile & Co. Creative - client
2026-12-20 00:20Z - Oasis Nine - client
2026-12-20 00:20Z - Palm Line Agency - client
2026-12-20 00:20Z - Sahara Studio - client
2026-12-20 00:20Z - Mosaic House - client
2026-12-20 01:48Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=e3d6840b-f2de-4006-aaa8-9dc3e9d295fe
    create agency: agencyId=7454b6a7-e45d-431e-942c-f7a5575ef78d
    context: agencyId=7454b6a7-e45d-431e-942c-f7a5575ef78d, role=['OWNER']
    invite: invitationId=f9d26858-6b2e-4e7a-9d4f-45195dd9a155
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 01:48Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=0317a48f-4d65-4e32-a010-12643696d04c
    create agency: agencyId=22ad80e1-b8f6-4e06-add9-1dfe7853287d
    context: agencyId=22ad80e1-b8f6-4e06-add9-1dfe7853287d, role=['OWNER']
    invite: invitationId=4619d32e-b0d9-47a2-ad1c-6c9877538752
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 01:48Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=a22cf07a-f2a8-4f7a-9680-3c2d654825f5
    create agency: agencyId=bc92c998-08cf-4e62-b353-c23001d5c05f
    context: agencyId=bc92c998-08cf-4e62-b353-c23001d5c05f, role=['OWNER']
    invite: invitationId=b0d0ba81-1b7e-4b31-b1b1-e96b9c5de0bd
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 01:48Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=81478d5c-6037-4029-98b5-a93b25f97efe
    create agency: agencyId=c116c225-f015-424c-b636-5e57d9851f1e
    context: agencyId=c116c225-f015-424c-b636-5e57d9851f1e, role=['OWNER']
    invite: invitationId=efe75232-8957-4521-9d3c-9db595822ad7
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 01:48Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=7c7b3fa6-87fc-417d-a192-b8cce787f124
    create agency: agencyId=3b541994-26c3-4f64-8357-cbb2842959df
    context: agencyId=3b541994-26c3-4f64-8357-cbb2842959df, role=['OWNER']
    invite: invitationId=6028d34b-4bfd-4dc8-9dc1-aed114d83b8f
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 01:48Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 01:48Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 01:48Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 01:48Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 01:48Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 02:46Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=5f610e4d-6ad5-4cd7-8e16-e2f5eed63afc, name=SIM-campaign-1797735145
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735145
    campaign metrics (created): points=0
2026-12-20 02:46Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=da0ac829-c68a-454c-8d53-9ff55d41b71a, name=SIM-campaign-1797735149
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735149
    campaign metrics (created): points=0
2026-12-20 02:46Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=b5fadbc6-59c7-4ebd-87bf-647a485474aa, name=SIM-campaign-1797735153
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735153
    campaign metrics (created): points=0
2026-12-20 02:46Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=38205eae-ec28-460a-981a-e2e5003e847b, name=SIM-campaign-1797735156
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735156
    campaign metrics (created): points=0
2026-12-20 02:46Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=c3687937-dea2-4ba6-8123-952f519613d5, name=SIM-campaign-1797735159
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735159
    campaign metrics (created): points=0
2026-12-20 02:46Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=7acb88d0-6590-4fe6-a2e7-edcf72683782, name=SIM-campaign-1797735163
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735163
    campaign metrics (created): points=0
2026-12-20 02:46Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=179b7d75-706f-49fe-b9fa-a2f1dfb5c417, name=SIM-campaign-1797735167
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735167
    campaign metrics (created): points=0
2026-12-20 02:46Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=6758b325-b987-459b-87d7-4a3c2f12b157, name=SIM-campaign-1797735170
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735170
    campaign metrics (created): points=0
2026-12-20 02:46Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=42820a42-3c33-4eb9-b62d-c1572e094065, name=SIM-campaign-1797735174
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735174
    campaign metrics (created): points=0
2026-12-20 02:46Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=165cc4e9-b1d6-4179-b905-a1088528c710, name=SIM-campaign-1797735177
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797735177
    campaign metrics (created): points=0
2026-12-20 03:48Z - Nile & Co. Creative - ai_chat
    capability turn: seconds=60.94, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.59, replyType=answer, expected=action_result
    act decision turn: seconds=61.71, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.66, replyType=answer, expected=answer/unverified_answer
2026-12-20 04:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 04:47Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
```

## Findings
- Delta Sparks: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Delta Sparks: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Falcon Frame: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Falcon Frame: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Falcon Frame: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Nile & Co. Creative: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Palm Line Agency: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Palm Line Agency: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Palm Line Agency: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- client story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- hr story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 16 | 0.0% | 60698 | 61705 | 61938 | x1.00 |
| `POST /api/tenant/agencies` | 19 | 0.0% | 2027 | 2606 | 2705 | x1.01 |
| `GET /api/content/kanban` | 32 | 0.0% | 614 | 1160 | 1230 | x1.02 |
| `GET /api/projects` | 168 | 0.0% | 920 | 1139 | 1261 | x1.06 |
| `POST /api/finance/invoices/{id}/send` | 22 | 0.0% | 818 | 1004 | 1007 | x1.03 |
| `POST /api/identity/auth/login` | 1018 | 0.0% | 810 | 980 | 1107 | x1.02 |
| `GET /api/finance/invoices` | 6 | 0.0% | 821 | 980 | 980 | x1.11 |
| `GET /api/crm/client-portal/access` | 75 | 0.0% | 784 | 977 | 1049 | x1.04 |
| `GET /api/tenant/agencies/{id}/team-members` | 486 | 0.0% | 613 | 972 | 1119 | x1.08 |
| `GET /api/identity/profile` | 139 | 0.0% | 583 | 965 | 1044 | x1.06 |
| `GET /api/timetracking/entries` | 21 | 0.0% | 560 | 913 | 918 | x0.87 |
| `POST /api/timetracking/entries` | 87 | 5.7% | 614 | 900 | 945 | x1.10 |
| `GET /api/crm/clients` | 470 | 0.0% | 661 | 881 | 982 | x1.05 |
| `POST /api/identity/auth/register/owner` | 19 | 0.0% | 582 | 863 | 918 | x0.98 |
| `GET /api/crm/client-portal/requests` | 107 | 0.0% | 580 | 847 | 942 | x1.09 |
| `POST /api/tasks` | 130 | 0.0% | 566 | 844 | 928 | x1.15 |
| `GET /api/notifications` | 75 | 0.0% | 634 | 844 | 962 | x1.10 |
| `GET /api/tasks` | 49 | 0.0% | 584 | 835 | 1234 | x0.85 |
| `POST /api/tasks/{id}/submit-review` | 43 | 0.0% | 675 | 817 | 854 | x1.03 |
| `GET /api/reports/monthly` | 4 | 0.0% | 787 | 788 | 788 | x1.11 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 61705ms (n=16)
- `POST /api/tenant/agencies` p95 2606ms (n=19)
- `GET /api/content/kanban` p95 1160ms (n=32)
- `GET /api/projects` p95 1139ms (n=168)
- `POST /api/finance/invoices/{id}/send` p95 1004ms (n=22)
- `POST /api/identity/auth/login` p95 980ms (n=1018)
- `GET /api/finance/invoices` p95 980ms (n=6)
- `GET /api/crm/client-portal/access` p95 977ms (n=75)
- `GET /api/tenant/agencies/{id}/team-members` p95 972ms (n=486)
- `GET /api/identity/profile` p95 965ms (n=139)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

214 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
