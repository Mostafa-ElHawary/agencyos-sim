# AgencyOS simulation report - 2027-01-02T09:14Z

Window: last 24h - 4 bursts, 1796 requests (563 writes), error rate 0.7%, cold starts 0

Runs fired: 4 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 72 | 0 | 0 |
| content | 33 | 20 | 4 |
| crm | 203 | 16 | 8 |
| finance | 38 | 24 | 0 |
| hr | 90 | 0 | 0 |
| identity | 463 | 5 | 0 |
| notifications | 36 | 12 | 0 |
| other | 62 | 10 | 0 |
| portal | 274 | 122 | 0 |
| projects | 152 | 120 | 0 |
| settings | 80 | 24 | 0 |
| taskmanagement | 78 | 68 | 0 |
| tenant | 195 | 126 | 0 |
| timetracking | 20 | 16 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 4 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 4 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 4 | {"error":"FORBIDDEN","permissions":["leads.create"]} |

## What the runs did, in order

```
2027-01-02 05:27Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 05:27Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2027-01-02 06:47Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=7c25be81-c58e-4cb5-b627-1e44859ff412
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=c95a3a88-0550-4df2-825b-0059a37545d5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=7f088c8e-91e5-4484-842e-07c7f94cb6bb
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=70490e07-e0b3-41db-88bf-d52501cc930a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=4e70ee1d-3cd1-441c-bcfc-d65ac826f8cc
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=121ca5a0-fdb3-4ae6-8166-96226cb4ded5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=d763a534-eb42-474f-bf10-f6f33378e22c
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=eb2ec9d2-f940-4834-974b-b6530d3cbe61
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=b715463c-6aa0-4ac9-80fd-64a3325c7b40
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=e1a85ae0-a26c-4b18-a321-58bf5a8104e7
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=3457b9d7-2b94-4a93-9aea-e37e783be125
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=bc146a16-cafb-4a2a-a74e-c4638b8e3980
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=5101ebf3-cf25-4b31-abf5-179039f29d65
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=a389a04e-9c27-4502-a902-9517f1bdb361
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=80659664-a1c0-458b-8248-813a5ecd69ed
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=cb973f1f-3ca4-4571-ad7c-410ae0150a64
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=3320023d-169c-4bbb-809a-48484521b954
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=3270bd17-073e-474b-8652-486d976c6346
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 06:47Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=6759eb1c-2510-47b4-bcae-5372eda7023e
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=52c00647-a7b4-4065-a3f2-d92804445d89
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2027-01-02 07:49Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1199ff84-3583-4943-9a91-522cf95639d4
    create agency: agencyId=09e21241-c4b5-4b3a-9f93-6d65ff9782f1
    context: agencyId=09e21241-c4b5-4b3a-9f93-6d65ff9782f1, role=['OWNER']
    invite: invitationId=457a2cca-d72c-4ebb-838c-f901a1fe6a35
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2027-01-02 07:49Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b7d89b10-3273-45f5-b75e-7be7b5a154bb
    create agency: agencyId=7586d299-5fe1-40c9-a549-935165e824d7
    context: agencyId=7586d299-5fe1-40c9-a549-935165e824d7, role=['OWNER']
    invite: invitationId=5a959ea2-b56a-480e-ae93-93b8978e82d0
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2027-01-02 07:49Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=15fa5585-a631-487f-8d7a-051318ec0f17
    create agency: agencyId=9eafe273-19db-4fe2-9a7e-59ab07552df8
    context: agencyId=9eafe273-19db-4fe2-9a7e-59ab07552df8, role=['OWNER']
    invite: invitationId=ef73a1ce-8831-403c-a099-d5d0d3fc9e17
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2027-01-02 07:49Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1a0c64c3-ae33-4cb8-b956-d4a83ccaff39
    create agency: agencyId=82201608-dcf1-4d52-8cba-cd3e70e05e57
    context: agencyId=82201608-dcf1-4d52-8cba-cd3e70e05e57, role=['OWNER']
    invite: invitationId=2cf47bcf-49a1-45a3-bf81-09790627d02a
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2027-01-02 07:49Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=adbe0ff6-5b1b-4b53-a005-a142435c48e9
    create agency: agencyId=1365f6d4-d935-44e8-b5cf-ea68f1d86873
    context: agencyId=1365f6d4-d935-44e8-b5cf-ea68f1d86873, role=['OWNER']
    invite: invitationId=25d61e61-f8e6-4fe5-8f31-30ac01104a59
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2027-01-02 07:49Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2027-01-02 07:49Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2027-01-02 07:49Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2027-01-02 07:49Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2027-01-02 07:49Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2027-01-02 08:46Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=0765c190-5ef7-4ad8-be6d-4e46466833ab, name=SIM-campaign-1798879897
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879897
    campaign metrics (created): points=0
2027-01-02 08:46Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=e7da7590-5c51-4abd-bac5-ec89e24392d3, name=SIM-campaign-1798879901
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879901
    campaign metrics (created): points=0
2027-01-02 08:46Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=ca834992-7ece-4d1d-8c59-41d605601e0a, name=SIM-campaign-1798879904
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879904
    campaign metrics (created): points=0
2027-01-02 08:46Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=3c8233fb-13c1-4221-b615-0f6da50f47a4, name=SIM-campaign-1798879907
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879907
    campaign metrics (created): points=0
2027-01-02 08:46Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=9894ba36-6502-4c90-b7a8-020cb1dd696c, name=SIM-campaign-1798879910
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879910
    campaign metrics (created): points=0
2027-01-02 08:46Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=6292c930-7a0c-40f2-ac48-165d07d84e4f, name=SIM-campaign-1798879913
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879913
    campaign metrics (created): points=0
2027-01-02 08:46Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=96b8b520-d8f5-4712-9f5b-bab231e14c2e, name=SIM-campaign-1798879916
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879916
    campaign metrics (created): points=0
2027-01-02 08:46Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=58219163-2ce9-490d-a088-d0ca22e1f8db, name=SIM-campaign-1798879919
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879919
    campaign metrics (created): points=0
2027-01-02 08:46Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=3258b271-f8eb-468e-a6ce-54fe20b87ef8, name=SIM-campaign-1798879922
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879922
    campaign metrics (created): points=0
2027-01-02 08:46Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=46b8ce97-ceb8-428d-8640-7a89bcb85609, name=SIM-campaign-1798879925
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798879925
    campaign metrics (created): points=0
```

## Findings
- client holds no read permission here, so no screen was opened as them

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/tenant/agencies` | 5 | 0.0% | 3043 | 3741 | 3741 | - |
| `GET /api/timetracking/entries` | 4 | 0.0% | 798 | 1221 | 1221 | - |
| `GET /api/projects` | 32 | 0.0% | 943 | 1156 | 1226 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 64 | 0.0% | 640 | 1077 | 1134 | - |
| `GET /api/finance/invoices` | 2 | 0.0% | 992 | 1065 | 1065 | - |
| `POST /api/finance/invoices/{id}/send` | 4 | 0.0% | 678 | 1014 | 1014 | - |
| `GET /api/tasks` | 10 | 0.0% | 543 | 955 | 955 | - |
| `GET /api/crm/client-portal/access` | 12 | 0.0% | 766 | 900 | 926 | - |
| `POST /api/identity/auth/login` | 178 | 0.0% | 589 | 854 | 5452 | - |
| `GET /api/crm/clients` | 81 | 0.0% | 627 | 847 | 888 | - |
| `GET /api/crm/client-portal/requests` | 22 | 0.0% | 458 | 847 | 910 | - |
| `POST /api/tasks` | 24 | 0.0% | 533 | 757 | 770 | - |
| `GET /api/identity/profile` | 32 | 0.0% | 465 | 747 | 1099 | - |
| `POST /api/identity/auth/register/owner` | 5 | 0.0% | 479 | 743 | 743 | - |
| `POST /api/finance/payments` | 4 | 0.0% | 467 | 739 | 739 | - |
| `GET /api/notifications` | 12 | 0.0% | 614 | 730 | 1016 | - |
| `POST /api/projects` | 40 | 0.0% | 581 | 729 | 814 | - |
| `POST /api/timetracking/entries` | 16 | 0.0% | 576 | 727 | 843 | - |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 116 | 0.0% | 521 | 724 | 763 | - |
| `POST /api/tasks/{id}/submit-review` | 8 | 0.0% | 515 | 722 | 722 | - |

## Top 10 slowest (p95)
- `POST /api/tenant/agencies` p95 3741ms (n=5)
- `GET /api/projects` p95 1156ms (n=32)
- `GET /api/tenant/agencies/{id}/team-members` p95 1077ms (n=64)
- `GET /api/tasks` p95 955ms (n=10)
- `GET /api/crm/client-portal/access` p95 900ms (n=12)
- `POST /api/identity/auth/login` p95 854ms (n=178)
- `GET /api/crm/clients` p95 847ms (n=81)
- `GET /api/crm/client-portal/requests` p95 847ms (n=22)
- `POST /api/tasks` p95 757ms (n=24)
- `GET /api/identity/profile` p95 747ms (n=32)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

40 stories ran against 70 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
