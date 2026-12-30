# AgencyOS simulation report - 2026-12-30T05:17Z

Window: last 24h - 24 bursts, 9754 requests (2897 writes), error rate 0.8%, cold starts 0

Runs fired: 24 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 432 | 0 | 0 |
| content | 197 | 110 | 22 |
| crm | 1132 | 88 | 44 |
| finance | 213 | 132 | 0 |
| hr | 510 | 0 | 0 |
| identity | 2672 | 17 | 0 |
| notifications | 216 | 72 | 0 |
| other | 282 | 56 | 4 |
| portal | 1074 | 402 | 0 |
| projects | 826 | 660 | 0 |
| reports | 3 | 0 | 0 |
| settings | 420 | 144 | 0 |
| taskmanagement | 428 | 374 | 0 |
| tenant | 1257 | 754 | 0 |
| timetracking | 108 | 88 | 8 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 22 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 22 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 22 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/timetracking/entries` | 400 | 8 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for |
| `POST /api/ai/chat` | 0 | 4 |  |

## What the runs did, in order

```
2026-12-29 05:47Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 05:47Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 06:41Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=a46bf414-48db-476e-8381-e99becf01665
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=ff3bdc9d-7ce2-4a4e-b904-c8271268c7db
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=5301b7d1-b038-4e6d-ab10-3089fb88b3ff
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=3d2edca0-7d47-4472-bfa6-24c8a90538a1
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=7ac14dc0-57e0-4232-8b11-0cabe8f44083
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=414589ae-7954-4164-9439-c15a4d124f3f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=f6c0f6d5-3d67-41a6-91fa-8829a1abdbf2
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=93b63f6c-9728-437a-a286-8c392cf43ae7
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=565ce742-8fbe-46e8-97dd-dce6a6a34f05
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=7f3ab5f9-08e4-4836-a871-c96ff1eed9c5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=8ef9fc0e-f29d-4830-b935-7900b4e619a8
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=b8e7ed45-3856-4e46-aaa3-7a2c35046677
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=8c6695a9-40d6-43dd-8289-fd0888425cbe
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=d589e8ac-9928-4f9a-abc5-4e4b1e597fe0
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=1f632c8e-7873-4ac6-9a50-f88d2cc830e4
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=36d52b7b-2f3f-42ed-b1f8-0cde2f593133
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=c5627391-905d-465a-b6e6-297e382b30c9
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=b4202f3d-60d3-4385-8362-d9f46c9e9eba
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 06:41Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=68766881-d30f-4a83-9989-acf3717a9d41
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=5dd7e478-3245-491e-af71-79953ec805c3
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 07:46Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=15bc41bc-b90b-4b68-87d2-525b25e6d185
    create agency: agencyId=840d8c8d-ed95-42d1-9176-97c294a30dec
    context: agencyId=840d8c8d-ed95-42d1-9176-97c294a30dec, role=['OWNER']
    invite: invitationId=1dc408c5-59b3-4c06-bf65-d4c6d1474957
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 07:46Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=50e3968e-fb68-4cbf-8a8b-148f0a55f342
    create agency: agencyId=38d5760a-9085-46db-9e01-32d2b267b161
    context: agencyId=38d5760a-9085-46db-9e01-32d2b267b161, role=['OWNER']
    invite: invitationId=49d83207-bde2-42df-8a02-f24fdeb7bb07
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 07:46Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b63694d8-c8e5-4000-b4b4-533ce0ac6154
    create agency: agencyId=b428e617-a065-4c7a-892a-949f1e8feeb3
    context: agencyId=b428e617-a065-4c7a-892a-949f1e8feeb3, role=['OWNER']
    invite: invitationId=cb656f67-415d-4fd8-83c3-e13f5e3ef657
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 07:46Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=61188a2c-b686-4ea0-bdc4-b950d27f68a8
    create agency: agencyId=c9a10060-84d4-4db7-9963-e2847cf2def1
    context: agencyId=c9a10060-84d4-4db7-9963-e2847cf2def1, role=['OWNER']
    invite: invitationId=1958873b-427b-4b38-982a-71acef7ccfd2
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 07:46Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b57e3a36-b12b-40c3-a3e3-feced70d61ec
    create agency: agencyId=79e1cb6b-a98f-4c6f-a4e1-ebe3abb8e54e
    context: agencyId=79e1cb6b-a98f-4c6f-a4e1-ebe3abb8e54e, role=['OWNER']
    invite: invitationId=3feb69b8-3cc4-443f-b5e6-c2ffe96773e3
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 07:46Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 07:46Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 07:46Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 07:46Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 07:46Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 08:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=c5576bc7-ee5c-4d30-b9cb-f736a8785133, name=SIM-campaign-1798534447
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534447
    campaign metrics (created): points=0
2026-12-29 08:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=b72438d5-ecc9-4287-80ba-c0422241dc2e, name=SIM-campaign-1798534451
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534451
    campaign metrics (created): points=0
2026-12-29 08:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=6691d660-bfc2-42a6-9482-a4c41c69c466, name=SIM-campaign-1798534455
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534455
    campaign metrics (created): points=0
2026-12-29 08:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=570cb3ff-ed6d-40c6-944e-53165c46e959, name=SIM-campaign-1798534459
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534459
    campaign metrics (created): points=0
2026-12-29 08:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=0a98054b-30d0-40c0-ad89-443a93a4e2ba, name=SIM-campaign-1798534462
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534462
    campaign metrics (created): points=0
2026-12-29 08:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=086faf73-270f-4acb-ad98-67637322fc02, name=SIM-campaign-1798534466
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534466
    campaign metrics (created): points=0
2026-12-29 08:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=f2d5541f-a4f8-4d4c-a830-fafd2755e114, name=SIM-campaign-1798534470
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534470
    campaign metrics (created): points=0
2026-12-29 08:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=06d06118-26c4-470b-8def-3d0c1ed31a47, name=SIM-campaign-1798534474
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534474
    campaign metrics (created): points=0
2026-12-29 08:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=28704d4b-2ba3-4af7-a3c3-90c649299b60, name=SIM-campaign-1798534478
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534478
    campaign metrics (created): points=0
2026-12-29 08:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=12230e21-3e06-48e3-999b-efde065ea3bd, name=SIM-campaign-1798534482
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798534482
    campaign metrics (created): points=0
2026-12-29 09:48Z - Delta Sparks - ai_chat
    capability turn: seconds=109.65, replyType=unverified_answer, expected=unverified_answer
    grounded count turn: seconds=72.33, replyType=unverified_answer, expected=action_result
    act decision turn: seconds=79.54, replyType=unverified_answer, expected=action_proposal/action_result
    refusal turn: seconds=70.22, replyType=unverified_answer, expected=answer/unverified_answer
2026-12-29 10:48Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 10:48Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 11:54Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 13:07Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=69e397f6-f8eb-4e9a-92ca-0d723cf79d59
    create agency: agencyId=58e45d1a-4b97-4ad2-949a-f3d8447a7884
    context: agencyId=58e45d1a-4b97-4ad2-949a-f3d8447a7884, role=['OWNER']
    invite: invitationId=b3f9dc8f-64de-4e23-b24b-66d9184fe8bb
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 13:07Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=237d3041-974e-4553-8790-0e7ba5c1d6e6
    create agency: agencyId=26b6319c-9a6c-41c6-9e17-96515bcb4e77
    context: agencyId=26b6319c-9a6c-41c6-9e17-96515bcb4e77, role=['OWNER']
    invite: invitationId=4dda6199-7fd7-42e4-9b3e-c743d9593677
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 13:07Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=8b6fe650-0204-43c8-b980-3a03aa33a0a3
    create agency: agencyId=b82ea0ca-020b-4604-961f-3a5ce4d63700
    context: agencyId=b82ea0ca-020b-4604-961f-3a5ce4d63700, role=['OWNER']
    invite: invitationId=16c0878f-c6d7-4150-afc9-2e5df8062f0b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 13:07Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b99e7616-eece-4358-9758-8e1e5109fa76
    create agency: agencyId=b1f7327e-a4de-4a55-afc5-86d9a15cff84
    context: agencyId=b1f7327e-a4de-4a55-afc5-86d9a15cff84, role=['OWNER']
    invite: invitationId=7e633768-9841-498b-b152-f35c9f858c5e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 13:07Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=4ac1e9b9-8022-47bf-99ae-81306a155852
    create agency: agencyId=ba327229-b0fd-471e-9677-9e427ecb03fd
    context: agencyId=ba327229-b0fd-471e-9677-9e427ecb03fd, role=['OWNER']
    invite: invitationId=2a83a34a-9ed2-41ab-b85f-968b29dc152b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 13:07Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 13:07Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 13:07Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 13:07Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 13:07Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 14:49Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=25db6623-12ed-47f9-9171-d1d12cf680f6, name=SIM-campaign-1798556045
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556045
    campaign metrics (created): points=0
2026-12-29 14:49Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=d4a36b61-5638-4810-a492-3c4a621e3a2c, name=SIM-campaign-1798556048
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556048
    campaign metrics (created): points=0
2026-12-29 14:49Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=1f0a2249-32ec-4eca-858a-7a9f46f754cb, name=SIM-campaign-1798556051
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556051
    campaign metrics (created): points=0
2026-12-29 14:49Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=db1a5485-5459-4af6-bba9-fc6bd5ab8080, name=SIM-campaign-1798556055
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556055
    campaign metrics (created): points=0
2026-12-29 14:49Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=8862c5ef-b642-4db1-aefd-271f2820067f, name=SIM-campaign-1798556058
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556058
    campaign metrics (created): points=0
2026-12-29 14:49Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=bc50469d-4a27-42ed-83db-ecb673b95c1f, name=SIM-campaign-1798556061
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556061
    campaign metrics (created): points=0
2026-12-29 14:49Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=41830687-2a23-4b58-86ec-51f29cc7d2a6, name=SIM-campaign-1798556064
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556064
    campaign metrics (created): points=0
2026-12-29 14:49Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=d5ce795e-7045-4551-b774-e50b58fe398d, name=SIM-campaign-1798556068
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556068
    campaign metrics (created): points=0
2026-12-29 14:49Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=14b199d3-3228-46bc-ad88-727a03976ed0, name=SIM-campaign-1798556071
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556071
    campaign metrics (created): points=0
2026-12-29 14:49Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=fbdd7af2-c274-46aa-9688-25667a0c5df1, name=SIM-campaign-1798556074
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798556074
    campaign metrics (created): points=0
2026-12-29 15:47Z - Palm Line Agency - ai_chat
    capability turn: seconds=97.22, replyType=unverified_answer, expected=unverified_answer
    grounded count turn: seconds=41.94, replyType=unverified_answer, expected=action_result
    act decision turn: seconds=47.42, replyType=unverified_answer, expected=action_proposal/action_result
    refusal turn: seconds=27.3, replyType=unverified_answer, expected=answer/unverified_answer
2026-12-29 16:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 16:47Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 17:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 18:49Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=84585db7-23a2-4d35-b04b-83d4dfb6d904
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=a38d3ff0-a144-4d5c-9282-28d45c8b5f89
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=192ff4ea-7a0f-4104-ba80-494916a2642a
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=2b9b9240-dbe1-47d0-a70e-e70aa927480c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=f47ebe2e-cb3e-4ef7-bed3-442c9e75b2de
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=3275baa9-ccbd-4ef8-b874-5fa2453d186a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=c77e0102-d0aa-40f8-ad38-5e6076461921
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=221dde20-844d-4354-9c53-8323b8a862a4
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=bba7ef63-e276-4438-98f9-ce2da876bdd4
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=a01a7d24-f24a-420a-88d1-848efb5cac89
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=cace853f-7ca7-4d04-93ec-240c6f7a14ec
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=bfe240c1-b916-43e3-a7ed-b0cd6023cc0a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=60ae0090-d532-443c-8080-646e25485411
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=b8aacf37-becf-411c-92c2-53eea816ae6e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=3156d907-9464-4356-8aeb-3b4ffc5c266b
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=b4c88b47-019d-4abe-bfdb-12f263e1c4e8
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=ff931ed3-88d9-4d07-bb2f-94bb2b3b9970
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=5d321a84-4985-453c-b485-c75be9d673ca
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 18:49Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=122e7be3-f0a8-4e0b-aa8f-f6ca1d6e0c81
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=a774b5f0-5efa-4c27-9f6c-e8bc51c342a3
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 19:29Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1fc8ad13-cbeb-43ad-bfd9-9088ad539f50
    create agency: agencyId=4c4a5883-178a-4404-9c07-cd551baab4c8
    context: agencyId=4c4a5883-178a-4404-9c07-cd551baab4c8, role=['OWNER']
    invite: invitationId=62b78c59-8eb0-4af1-be35-6815ed9428bf
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 19:29Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=5cba1626-2b52-4bd7-b76f-b3ba10023d92
    create agency: agencyId=7c57b746-0830-431f-980b-769f7f157cf6
    context: agencyId=7c57b746-0830-431f-980b-769f7f157cf6, role=['OWNER']
    invite: invitationId=8e3a5e1f-1bd5-4996-80a0-c6d8bc0ca871
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 19:29Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=998634d2-d076-417b-8432-3df84a7d5fde
    create agency: agencyId=46613f63-5d9a-4d8c-9375-0f3f88bff83e
    context: agencyId=46613f63-5d9a-4d8c-9375-0f3f88bff83e, role=['OWNER']
    invite: invitationId=0a0300f6-6072-4aec-84ea-cc8a11fd9fbe
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 19:29Z - Falcon Frame - signup
2026-12-29 19:29Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=75cd6e6a-bf38-40b7-8827-ee7fdb09933e
    create agency: agencyId=03578c04-1a64-411a-8a5f-6c6db763206b
    context: agencyId=03578c04-1a64-411a-8a5f-6c6db763206b, role=['OWNER']
    invite: invitationId=01d73843-8a55-4899-a078-95d68b79b26b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 19:29Z - Nile & Co. Creative - signup
2026-12-29 19:29Z - Oasis Nine - signup
2026-12-29 19:29Z - Palm Line Agency - signup
2026-12-29 19:29Z - Sahara Studio - signup
2026-12-29 19:29Z - Mosaic House - signup
2026-12-29 20:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=23dc1ad5-abc8-4653-917b-c054ca932d44, name=SIM-campaign-1798577672
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577672
    campaign metrics (created): points=0
2026-12-29 20:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=d0828909-391d-4f6c-9fc1-4f5889a04a12, name=SIM-campaign-1798577677
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577677
    campaign metrics (created): points=0
2026-12-29 20:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=5c317db4-d696-42fe-b3e6-b79280c10868, name=SIM-campaign-1798577682
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577682
    campaign metrics (created): points=0
2026-12-29 20:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=aa780a10-cd6e-4131-a5c8-d29557c70253, name=SIM-campaign-1798577686
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577686
    campaign metrics (created): points=0
2026-12-29 20:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=bf8ac121-e0a8-40f5-8a0c-a5cde1533986, name=SIM-campaign-1798577690
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577690
    campaign metrics (created): points=0
2026-12-29 20:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=1c92d2ac-6ac4-4720-a2ec-ddf02cc1aac1, name=SIM-campaign-1798577695
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577695
    campaign metrics (created): points=0
2026-12-29 20:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=bfadfdf3-c2cd-446b-8719-39f3349fd687, name=SIM-campaign-1798577699
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577699
    campaign metrics (created): points=0
2026-12-29 20:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=51ada297-4bc2-4c4c-8235-7f5f3b22825e, name=SIM-campaign-1798577704
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577704
    campaign metrics (created): points=0
2026-12-29 20:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=a0b3c768-2b2e-4244-86ab-22f4c24c5f41, name=SIM-campaign-1798577708
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577708
    campaign metrics (created): points=0
2026-12-29 20:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=017b2fd4-0e00-497a-ab20-0686ba28257c, name=SIM-campaign-1798577713
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798577713
    campaign metrics (created): points=0
2026-12-29 21:46Z - Falcon Frame - ai_chat
    grounded count turn: seconds=66.68, replyType=unverified_answer, expected=action_result
    act decision turn: seconds=104.24, replyType=answer, expected=action_proposal/action_result
    blocked: capability: POST /api/ai/chat -> 0
    blocked: refusal: POST /api/ai/chat -> 0
2026-12-29 22:48Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 22:48Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 23:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 00:42Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=9f221051-2642-4adf-9d93-923301ed4a1c
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=27b57d9b-4b7a-4b7a-851e-2c1f5ac4932d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=0a6727ba-c752-484a-99bc-191ee23156ae
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=83650662-e520-4cc3-8948-e1057b0da006
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=278b002f-b01f-4aa9-9955-4396bd66fb97
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=588c6dc8-a586-4361-bcea-509644866968
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=06420515-4052-4daf-9e04-c04a8771efd2
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=42859ce8-a159-4534-94ec-4b067583cc95
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=d07569f0-41ce-48e5-a773-16ff2f1e085a
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=f132ae8e-ee19-4846-a130-b99d94582c88
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=fcb8ca94-e5ed-41fb-a40b-03a85a5b5c0a
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=5fa9460e-b894-4332-8894-c1232fd41ec3
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=58a32a14-b262-4b12-b215-f4ee064c0d3d
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=0a4bfb46-1aa8-41e3-9781-ba4d16b72bc0
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=d288d82f-9d86-44cb-b4a3-51ee8b4ae3fc
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=ef5da05c-5398-45e3-9cc7-ab3298b20934
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=fb06d2b5-fdae-43d2-9e08-858a7b15f41d
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=f5810d76-d794-40df-87e2-fe80cc81a71f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 00:42Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=89c4239c-b67a-4482-92c4-241dfa02caef
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=0628b912-034b-418f-b02a-06937febcc19
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-30 01:04Z - Cairo Canvas - signup
2026-12-30 01:04Z - Delta Sparks - signup
2026-12-30 01:04Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=8f502a0d-3d9d-41ca-b3be-a48ab9b07ed3
    create agency: agencyId=a543f4bb-4d9b-476a-9834-342375ce6acc
    context: agencyId=a543f4bb-4d9b-476a-9834-342375ce6acc, role=['OWNER']
    invite: invitationId=5cf36146-e365-451e-a257-ec43cc454c76
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-30 01:04Z - Falcon Frame - signup
2026-12-30 01:04Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6ec07f8a-edf1-4eba-ae42-c91ec04a5f22
    create agency: agencyId=b3226c28-46dd-4602-ac35-47043ae2e3d7
    context: agencyId=b3226c28-46dd-4602-ac35-47043ae2e3d7, role=['OWNER']
    invite: invitationId=9c5b098a-433c-460b-88ee-6d9a2ece1b11
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-30 01:04Z - Nile & Co. Creative - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=c38f02e6-4c54-450e-9023-169038abe0ce
    create agency: agencyId=a01d28e1-0172-464c-a762-a43849e0e2f7
    context: agencyId=a01d28e1-0172-464c-a762-a43849e0e2f7, role=['OWNER']
    invite: invitationId=6d1fa752-76eb-4de7-a6f1-8bea3b70010e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-30 01:04Z - Oasis Nine - signup
2026-12-30 01:04Z - Palm Line Agency - signup
2026-12-30 01:04Z - Sahara Studio - signup
2026-12-30 01:04Z - Mosaic House - signup
2026-12-30 02:47Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=638ac1ee-23d3-449e-a5a7-f75836a3fd27, name=SIM-campaign-1798599146
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599146
    campaign metrics (created): points=0
2026-12-30 02:47Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=0fe4c81c-943e-4474-9064-33dfbaa6db5e, name=SIM-campaign-1798599150
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599150
    campaign metrics (created): points=0
2026-12-30 02:47Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=cc85127d-ef65-4877-b93f-c7babf8b612a, name=SIM-campaign-1798599153
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599153
    campaign metrics (created): points=0
2026-12-30 02:47Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=3d5dce15-bb88-4f97-b9c3-729fa97cedee, name=SIM-campaign-1798599156
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599156
    campaign metrics (created): points=0
2026-12-30 02:47Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=fe1020da-3e6e-407d-aaeb-c2d6ebc38ba3, name=SIM-campaign-1798599158
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599158
    campaign metrics (created): points=0
2026-12-30 02:47Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=5d277cd5-7dec-4072-a247-841e3f1d063e, name=SIM-campaign-1798599161
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599161
    campaign metrics (created): points=0
2026-12-30 02:47Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=27708dc3-bdd5-4348-a953-27f794a08556, name=SIM-campaign-1798599164
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599164
    campaign metrics (created): points=0
2026-12-30 02:47Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=c6900840-01e6-4f6b-84e2-c8454a00cac0, name=SIM-campaign-1798599167
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599167
    campaign metrics (created): points=0
2026-12-30 02:47Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=15cc1062-4933-42d4-aafc-9fcd02f1d319, name=SIM-campaign-1798599170
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599170
    campaign metrics (created): points=0
2026-12-30 02:47Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=ccedcb73-9f43-4f9e-b336-d2f0f5e454f3, name=SIM-campaign-1798599173
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798599173
    campaign metrics (created): points=0
2026-12-30 03:47Z - Nile & Co. Creative - ai_chat
    grounded count turn: seconds=51.79, replyType=unverified_answer, expected=action_result
    refusal turn: seconds=128.09, replyType=unverified_answer, expected=answer/unverified_answer
    blocked: capability: POST /api/ai/chat -> 0
    blocked: act decision: POST /api/ai/chat -> 0
2026-12-30 04:41Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-30 04:41Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
```

## Findings
- Delta Sparks: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Delta Sparks: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Falcon Frame: POST /api/ai/chat got no response within the client timeout on the capability turn, so the turn never started (POST /api/ai/chat -> 0)
- Falcon Frame: POST /api/ai/chat got no response within the client timeout on the refusal turn, so the turn never started (POST /api/ai/chat -> 0)
- Falcon Frame: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Falcon Frame: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: POST /api/ai/chat got no response within the client timeout on the act decision turn, so the turn never started (POST /api/ai/chat -> 0)
- Nile & Co. Creative: POST /api/ai/chat got no response within the client timeout on the capability turn, so the turn never started (POST /api/ai/chat -> 0)
- Nile & Co. Creative: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Palm Line Agency: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Palm Line Agency: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- signup story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- signup story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 16 | 25.0% | 72329 | 109654 | 128094 | x1.20 |
| `POST /api/tenant/agencies` | 17 | 0.0% | 3047 | 3886 | 4281 | x1.10 |
| `GET /api/projects` | 166 | 0.0% | 979 | 1475 | 1550 | x1.00 |
| `GET /api/content/kanban` | 36 | 0.0% | 590 | 1417 | 1647 | x1.07 |
| `GET /api/finance/invoices` | 9 | 0.0% | 705 | 1170 | 1170 | x1.15 |
| `GET /api/reports/monthly` | 3 | 0.0% | 774 | 1078 | 1078 | x1.14 |
| `GET /api/tenant/agencies/{id}/team-members` | 486 | 0.0% | 594 | 964 | 1145 | x0.96 |
| `GET /api/crm/client-portal/access` | 72 | 0.0% | 717 | 930 | 956 | x0.89 |
| `GET /api/crm/clients` | 454 | 0.0% | 597 | 889 | 1006 | x0.95 |
| `GET /api/tasks` | 54 | 0.0% | 581 | 884 | 981 | x1.08 |
| `GET /api/crm/client-portal/approvals` | 132 | 0.0% | 595 | 853 | 924 | x0.98 |
| `GET /api/crm/client-portal/requests` | 102 | 0.0% | 585 | 847 | 919 | x0.99 |
| `GET /api/identity/profile` | 132 | 0.0% | 606 | 846 | 908 | x0.92 |
| `GET /api/notifications` | 72 | 0.0% | 605 | 822 | 947 | x0.95 |
| `POST /api/identity/auth/login` | 1015 | 0.0% | 584 | 811 | 1023 | x0.97 |
| `POST /api/timetracking/entries` | 88 | 9.1% | 601 | 805 | 860 | x0.84 |
| `GET /api/timetracking/entries` | 20 | 0.0% | 557 | 802 | 1403 | x0.60 |
| `GET /api/crm/client-portal/me` | 192 | 0.0% | 592 | 792 | 957 | x1.00 |
| `POST /api/projects` | 220 | 0.0% | 544 | 778 | 911 | x0.86 |
| `POST /api/tasks` | 132 | 0.0% | 539 | 776 | 1046 | x0.99 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 109654ms (n=16)
- `POST /api/tenant/agencies` p95 3886ms (n=17)
- `GET /api/projects` p95 1475ms (n=166)
- `GET /api/content/kanban` p95 1417ms (n=36)
- `GET /api/finance/invoices` p95 1170ms (n=9)
- `GET /api/tenant/agencies/{id}/team-members` p95 964ms (n=486)
- `GET /api/crm/client-portal/access` p95 930ms (n=72)
- `GET /api/crm/clients` p95 889ms (n=454)
- `GET /api/tasks` p95 884ms (n=54)
- `GET /api/crm/client-portal/approvals` p95 853ms (n=132)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

204 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
