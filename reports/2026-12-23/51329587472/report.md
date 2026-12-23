# AgencyOS simulation report - 2026-12-23T12:14Z

Window: last 24h - 28 bursts, 10631 requests (3272 writes), error rate 0.9%, cold starts 12

Runs fired: 28 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 468 | 0 | 0 |
| content | 210 | 119 | 25 |
| crm | 1226 | 92 | 56 |
| finance | 224 | 143 | 1 |
| hr | 480 | 0 | 0 |
| identity | 2783 | 20 | 3 |
| notifications | 216 | 72 | 0 |
| other | 293 | 56 | 0 |
| portal | 1515 | 639 | 0 |
| projects | 893 | 720 | 9 |
| reports | 8 | 0 | 0 |
| settings | 492 | 156 | 0 |
| taskmanagement | 469 | 409 | 0 |
| tenant | 1254 | 754 | 3 |
| timetracking | 116 | 92 | 2 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 31 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 24 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 23 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/projects` | 403 | 7 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 503 | 3 | Deploying c6c85e20d, back in a moment. |
| `GET /api/crm/clients/{id}` | 503 | 2 |  |
| `GET /api/identity/context` | 503 | 2 |  |
| `POST /api/timetracking/entries` | 400 | 2 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for |
| `GET /api/projects` | 503 | 2 | Deploying c99cbf44e799, back in a moment. |
| `POST /api/content` | 503 | 1 | Deploying c99cbf44e799, back in a moment. |
| `POST /api/finance/invoices` | 503 | 1 | Deploying c99cbf44e799, back in a moment. |
| `POST /api/identity/auth/login` | 503 | 1 | Deploying c99cbf44e799, back in a moment. |

## Alerts
- new error: GET /api/crm/clients/{id} | 503 |  (x2)
- new error: PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides | 503 |  (x3)
- new error: GET /api/projects | 503 |  (x2)
- new error: POST /api/content | 503 |  (x1)
- new error: POST /api/finance/invoices | 503 |  (x1)

## What the runs did, in order

```
2026-12-22 12:49Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=c39f6146-bbab-4041-90f0-364192e746e8
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=5c42bc6d-b147-4579-96a1-f3d1d23f06cd
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=ce8fce65-49ef-43a7-9635-f2d686bccb08
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=26e60c2f-3f30-4069-a760-b8a4e6013581
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=dd4e6c6c-24b5-4392-9226-f6754a5a25f3
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=6f866b0a-b437-4087-a7ae-74fe47c43950
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=57889a18-f830-4668-b6e9-7b519b74c99f
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=b6e95925-be3d-4d07-b775-f6b3195a5453
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=05c8c812-334b-484f-8330-f0f9fe016849
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=1fbce3cf-acb0-4509-bf1c-545f04eac968
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=2a5fb8b1-8da7-40d7-b8fa-913c9ebd7ecf
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=f9278cde-095c-4268-b024-18bfee1e9ee9
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=7fcf93ed-9f43-4562-a8bd-c6895a292352
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=efbdec80-a051-4788-a123-875929004a76
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=3f5b3596-1ecb-44c7-b4bc-76f46791656f
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=8984d38f-381f-46b7-a876-bf51cca06ee6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=4daf5295-cfb7-4427-8e28-f2fcec04882d
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=5047f5be-26bc-45d1-85f1-9de546cc5d10
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 12:49Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=489c467b-cf50-4d46-9c44-ad28f98afec4
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=fdc2987b-c958-4289-a27f-2d0192bade8a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 13:18Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b18bf7ae-0651-4cd2-a11a-edbb6ee728d6
    create agency: agencyId=b97e5190-ca10-46fd-b111-68bc6fab520e
    context: agencyId=b97e5190-ca10-46fd-b111-68bc6fab520e, role=['OWNER']
    invite: invitationId=103d4bba-3579-4f6d-ad9f-e170b8fb2213
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 13:18Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=a3355233-c40f-4d28-922b-d1d6a47203ed
    create agency: agencyId=01ab861f-9ff6-45cf-9554-ff638d838426
    context: agencyId=01ab861f-9ff6-45cf-9554-ff638d838426, role=['OWNER']
    invite: invitationId=c2ac8dd9-e5c0-43a2-86a6-be5ff2af7087
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 13:18Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b5c2a8ce-c644-4727-a290-5a16dcecbf46
    create agency: agencyId=1df1e0fa-e52e-4404-b92d-63c531e83ba7
    context: agencyId=1df1e0fa-e52e-4404-b92d-63c531e83ba7, role=['OWNER']
    invite: invitationId=576e4885-a2c0-4622-b2a8-380c7c7f472d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 13:18Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=752d7aa6-f838-4dd8-8147-5b8c245f871a
    create agency: agencyId=3e768d2c-5cd4-4244-99f4-3e62e450fcb2
    context: agencyId=3e768d2c-5cd4-4244-99f4-3e62e450fcb2, role=['OWNER']
    invite: invitationId=31e26db7-03ae-4509-ab43-dad4d49fc4b3
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 13:18Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=ad94fc92-978e-4626-9d89-ca81d13ef34b
    create agency: agencyId=54821d04-5875-488f-a836-5149c8cd49a0
    context: agencyId=54821d04-5875-488f-a836-5149c8cd49a0, role=['OWNER']
    invite: invitationId=0092aa0a-6255-44fe-87b7-533e95918e71
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 13:18Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 13:18Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 13:18Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 13:18Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 13:18Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 14:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=258f31f9-5116-4532-9035-35e6891499a7, name=SIM-campaign-1797951205
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951205
    campaign metrics (created): points=0
2026-12-22 14:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=e65fd088-5630-4fc1-862a-d752eff319a0, name=SIM-campaign-1797951208
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951208
    campaign metrics (created): points=0
2026-12-22 14:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=a672d98f-89ac-4270-bc5b-1f1144640120, name=SIM-campaign-1797951211
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951211
    campaign metrics (created): points=0
2026-12-22 14:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=723fd175-9260-4c89-81c8-31287847b03f, name=SIM-campaign-1797951213
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951213
    campaign metrics (created): points=0
2026-12-22 14:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=9ff53e61-f115-45aa-994c-9802528b8a0e, name=SIM-campaign-1797951216
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951216
    campaign metrics (created): points=0
2026-12-22 14:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=86aa7861-6c18-42fd-8844-4328e571909e, name=SIM-campaign-1797951219
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951219
    campaign metrics (created): points=0
2026-12-22 14:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=621c3547-43b5-4fc2-8be6-3de8679956e0, name=SIM-campaign-1797951222
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951222
    campaign metrics (created): points=0
2026-12-22 14:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=1b73f0d1-951b-4d6a-9fbe-1972107ca723, name=SIM-campaign-1797951225
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951225
    campaign metrics (created): points=0
2026-12-22 14:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=301b9207-a4dc-489d-81d4-19326bbffae7, name=SIM-campaign-1797951228
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951228
    campaign metrics (created): points=0
2026-12-22 14:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=f10e4cdd-add4-4c9c-8b75-4041d664ba5a, name=SIM-campaign-1797951230
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797951230
    campaign metrics (created): points=0
2026-12-22 15:47Z - Palm Line Agency - ai_chat
    capability turn: seconds=60.65, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.53, replyType=answer, expected=action_result
    act decision turn: seconds=61.74, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.42, replyType=answer, expected=answer/unverified_answer
2026-12-22 16:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 16:47Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 18:05Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=a9b33bf8-b34a-4994-9d4b-592fbd283cc1
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=6df7b744-5e4e-4ad2-bddf-b21b931b0872
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=13b8c0ec-5536-4eac-b582-b204691523a2
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=a7059d03-73f5-494b-bde4-3280416f14cd
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=43626f2a-ce32-441d-8997-1e6608f65bd9
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=c735452c-9515-4854-8552-7a33ec6954e4
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=f7edec79-8e92-454c-8b32-9126afc4d115
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=350c3666-423e-43c7-8a9a-1ae3e394b2d4
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=e3afcc0d-21ad-413c-a3e3-c36f64aef762
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=f2e0e130-63f2-4e19-ae44-0139575e37cd
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=07a1e6b7-a4c3-441c-b5d3-a737d7e72776
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=151440c5-8192-4c90-878f-c34815ec2d82
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=50a30ee5-7cdd-4d2f-9b27-5667e3efc07a
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=017b3bac-31e0-40b6-8385-94957827db95
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=4e2007ff-a4d3-4fc2-ae00-6345c6c63a2e
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=4702c50d-d5a1-488b-9675-67adc16cbe50
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=fe980b6d-c02e-4dc1-b845-601f3a5d71db
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=1168d12f-2cd3-4920-aca2-53b2095c7cb9
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 18:05Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=8595c9a6-0f98-4852-a891-aedb358412ce
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=752756f3-da7f-4196-8654-5ce79182a9fb
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-22 19:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=c98df467-eb5b-4737-a75a-70b9e4d964d1
    create agency: agencyId=3adbbb49-06f8-43c1-9eb9-1b8c09b6f697
    context: agencyId=3adbbb49-06f8-43c1-9eb9-1b8c09b6f697, role=['OWNER']
    invite: invitationId=9077a921-b903-4a83-ba5d-da5d6f74c112
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 19:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=a213b0e9-aa44-4f75-964b-884ee6d2a257
    create agency: agencyId=8a109c35-8b97-4100-9e25-ca646f555401
    context: agencyId=8a109c35-8b97-4100-9e25-ca646f555401, role=['OWNER']
    invite: invitationId=0ce212c9-e1a1-4ae0-a1a3-799e1b136fd6
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 19:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=34dbda10-adb8-40d4-8f2f-74bfe47de671
    create agency: agencyId=6222da14-1a6d-4c43-b0b9-edf8bab788bc
    context: agencyId=6222da14-1a6d-4c43-b0b9-edf8bab788bc, role=['OWNER']
    invite: invitationId=65696817-4958-430a-8908-0270549a357c
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 19:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=cb8e9858-af2a-4e05-a498-cc28d1a9d009
    create agency: agencyId=16063bea-510a-4669-9ceb-cc39497a116a
    context: agencyId=16063bea-510a-4669-9ceb-cc39497a116a, role=['OWNER']
    invite: invitationId=65721624-76e8-4ff4-9f85-ba74aebe32fa
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 19:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=cf4ba4ee-f176-47d8-a5c0-9ee1fce916bd
    create agency: agencyId=7a885615-7a15-435b-a258-87a744ae5622
    context: agencyId=7a885615-7a15-435b-a258-87a744ae5622, role=['OWNER']
    invite: invitationId=f4c3a793-4b7a-4ef5-8aef-990c3471675d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-22 19:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 19:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 19:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 19:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 19:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-22 20:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=093adcfa-91ac-47b8-80e3-e4f5286cd794, name=SIM-campaign-1797972811
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972811
    campaign metrics (created): points=0
2026-12-22 20:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=73ab85fc-db22-4794-bbef-c5c81a226232, name=SIM-campaign-1797972816
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972816
    campaign metrics (created): points=0
2026-12-22 20:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=728c2ba9-8117-4933-bc72-41a93a84ff5d, name=SIM-campaign-1797972819
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972819
    campaign metrics (created): points=0
2026-12-22 20:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=cc418578-aa85-4d9b-9ccc-492c2689c854, name=SIM-campaign-1797972823
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972823
    campaign metrics (created): points=0
2026-12-22 20:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=1687c66d-6eb9-4da4-9529-725d2b033343, name=SIM-campaign-1797972827
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972827
    campaign metrics (created): points=0
2026-12-22 20:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=c4f32f83-ecfa-4b0f-9f99-dc61975eaebf, name=SIM-campaign-1797972830
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972830
    campaign metrics (created): points=0
2026-12-22 20:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=40940b3d-1007-42d6-a819-26f0cbffc8e0, name=SIM-campaign-1797972834
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972834
    campaign metrics (created): points=0
2026-12-22 20:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=c7f58a27-dd39-4902-85d1-b3f58a41cc44, name=SIM-campaign-1797972837
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972837
    campaign metrics (created): points=0
2026-12-22 20:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=026c7ed8-9d0e-41f0-b447-03dbeb80bd3f, name=SIM-campaign-1797972841
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972841
    campaign metrics (created): points=0
2026-12-22 20:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=261ce987-557d-42c1-8267-95e7bdd99b5c, name=SIM-campaign-1797972845
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797972845
    campaign metrics (created): points=0
2026-12-22 21:48Z - Falcon Frame - ai_chat
    capability turn: seconds=0.84, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.45, replyType=answer, expected=action_result
    act decision turn: seconds=1.92, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.41, replyType=answer, expected=answer/unverified_answer
2026-12-22 23:03Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:03Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-22 23:47Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 00:47Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=7b83d053-6a30-45c3-8fd4-1536e2e3914a
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=bf3b8cab-f57c-4faa-9cfb-2ecbe65f7bfa
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=560a0bc2-e496-4416-a088-2e53b1e5410e
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=d2e36a99-023a-4450-a19a-6d52d034d29d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=cfc9f67b-5224-4908-b006-feb21e805437
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=15328552-ca28-4042-9445-d4c2159065e5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=c0668f86-35ac-4678-b84a-13b530c008d1
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=ec075021-ddd6-4102-9da2-d5fe9cfddea8
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=e8857a44-74ba-4e6a-9a76-c037f63554d0
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=3a09cd3a-08fc-4683-9cb8-25ccd6a48611
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=1b4fa514-bd96-43c4-9ff4-4eff52da8596
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=ea1bee5f-a24d-4215-a913-61a29f74e411
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=e95fed52-b1b3-4d83-801a-8553770f4f82
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=b743eab9-328a-454b-85ed-fe59e89b9587
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=ecce1087-9986-4217-b985-58db742407d0
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=ea94ea93-383b-4fa3-9079-48b01b3aed67
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=1d8cbcd3-2640-4cb0-ab7b-acdb6e163790
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=2e98907e-d776-44d6-a06d-3105f849d9b5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:47Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=afdcffea-a62d-4feb-a3e7-1b0067865042
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=d6f9551f-df9b-40a3-8c3b-6946548e4b6f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:56Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=61b2ca6a-1c13-4a97-9278-554277ea14a6
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=c45ddad9-4606-4b84-bc3d-cd4069f7ef57
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 00:56Z - Delta Sparks - client
2026-12-23 00:56Z - Dune & Dot - client
2026-12-23 00:56Z - Falcon Frame - client
2026-12-23 00:56Z - Gulf Reach Media - client
2026-12-23 00:56Z - Nile & Co. Creative - client
2026-12-23 00:56Z - Oasis Nine - client
2026-12-23 00:56Z - Palm Line Agency - client
2026-12-23 00:56Z - Sahara Studio - client
2026-12-23 00:56Z - Mosaic House - client
2026-12-23 01:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=2bf4b6bb-3def-477d-9b30-da4ffbe18795
    create agency: agencyId=d344bcef-4829-49ae-8dfd-68089b2b384b
    context: agencyId=d344bcef-4829-49ae-8dfd-68089b2b384b, role=['OWNER']
    invite: invitationId=bd42fd4f-6dba-464b-a5f7-593abfc6354b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 01:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=06911038-c7a4-4103-8921-fd8a126fb916
    create agency: agencyId=e3e313fd-77fe-4bec-8f81-1843f9e891a5
    context: agencyId=e3e313fd-77fe-4bec-8f81-1843f9e891a5, role=['OWNER']
    invite: invitationId=4a50171b-9a00-472a-8e6f-3e08d3b922ae
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 01:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=5ed0c80e-855b-4925-a7b3-644d55c0de9f
    create agency: agencyId=0fa0cb32-f555-40a5-abbc-8c030bd3f58d
    context: agencyId=0fa0cb32-f555-40a5-abbc-8c030bd3f58d, role=['OWNER']
    invite: invitationId=440341c5-028f-4f04-9675-251ad0b8d125
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 01:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=444f702b-eddc-493e-bb38-592e8882a477
    create agency: agencyId=83cb67d0-5d9f-4fab-b612-031268a42a8a
    context: agencyId=83cb67d0-5d9f-4fab-b612-031268a42a8a, role=['OWNER']
    invite: invitationId=cdc3b674-8ab0-4b1e-a6ea-9a9aebd7310c
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 01:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=d650108a-2aaa-4f83-b0de-3b697c13199f
    create agency: agencyId=4cfabe02-818d-42a1-9ba5-edc597600b26
    context: agencyId=4cfabe02-818d-42a1-9ba5-edc597600b26, role=['OWNER']
    invite: invitationId=8d739e0a-31e3-45ff-85e7-bcf2b3a16671
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 01:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 01:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 01:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 01:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 01:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 02:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=5384dfeb-977a-48e7-b62e-dd79d51758d9, name=SIM-campaign-1797994477
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994477
    campaign metrics (created): points=0
2026-12-23 02:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=c4c2b9f0-093c-459d-b445-dedba7299cf5, name=SIM-campaign-1797994483
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994483
    campaign metrics (created): points=0
2026-12-23 02:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=0412d150-fd18-47da-9d8e-19fdfed62a4c, name=SIM-campaign-1797994487
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994487
    campaign metrics (created): points=0
2026-12-23 02:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=e50c5286-795c-4fa0-8fc0-8707d4eeb04b, name=SIM-campaign-1797994492
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994492
    campaign metrics (created): points=0
2026-12-23 02:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=03bf62ef-fe3e-4854-93c5-d8d29f7f55f0, name=SIM-campaign-1797994496
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994496
    campaign metrics (created): points=0
2026-12-23 02:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=273cd3fc-c76a-482a-8c2a-edef65f947a5, name=SIM-campaign-1797994501
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994501
    campaign metrics (created): points=0
2026-12-23 02:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=5891ce68-3b73-4c55-b37a-a4f797ed528b, name=SIM-campaign-1797994506
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994506
    campaign metrics (created): points=0
2026-12-23 02:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=4814d84d-b4b9-41e5-a578-5eb81d265f42, name=SIM-campaign-1797994510
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994510
    campaign metrics (created): points=0
2026-12-23 02:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=2e5dcddd-6275-430d-bef7-ad1272ff6ac7, name=SIM-campaign-1797994515
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994515
    campaign metrics (created): points=0
2026-12-23 02:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=46e9b003-cecc-4e2e-a23d-fa0fc89104f4, name=SIM-campaign-1797994520
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797994520
    campaign metrics (created): points=0
2026-12-23 03:48Z - Nile & Co. Creative - ai_chat
    capability turn: seconds=0.87, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.45, replyType=answer, expected=action_result
    act decision turn: seconds=1.87, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.46, replyType=answer, expected=answer/unverified_answer
2026-12-23 04:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 04:47Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 05:49Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 06:49Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=954c41ea-7ec4-4714-b7e4-8f0f8de12d56
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=13dc2219-4369-42d6-9524-b7fd651e25c6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=77d87e6e-8ea9-49bd-bdf8-4565cd76a338
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=04c65f4d-2a21-44d8-9e93-88b39f06975f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=1b43be6e-ff3e-4585-993d-183830f8f8d5
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=57e9d4c1-f725-4de0-b74d-f1fe95805adf
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=8cca6e07-433b-4703-98e5-25a846cbcbac
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=8ad194dc-4217-4d07-8de4-71651d18051f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=fa246936-538f-43e3-b426-dd11f034ae34
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=88e46d25-4029-496c-bc78-44d94b0393dd
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=20d9f150-0e67-43f9-b888-d2a4a9119400
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=4467bf57-0400-4a32-a02b-9b7ef8a384f6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=b8989428-95df-48fe-8eee-3bd7e8c4db3b
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=3805fe8e-0173-43a3-b1e1-3915aedac5df
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=72c8aa88-1e7e-4e9d-9a3f-775e6323d9c9
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=f6f80902-c343-4015-a495-46629946de2f
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=148d1f1d-651f-4fb7-932a-5054b616d297
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=3365f096-158d-438c-b26b-f6f85dca34d1
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:49Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=2d0ba355-e499-4571-b94a-459057b3a782
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=709273d5-92eb-45ea-9773-a12b5db7f238
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=49daecb1-1898-49ac-b950-ec3bb2867baf
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=173d1eff-efb1-4b82-9876-d990a8a38274
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=cbd9a0b1-f5e1-4b7e-b18c-d138867c3b1c
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=cf2c1a93-e2e0-4184-9207-e53e9ea8b618
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=ee195896-062d-46d1-95ee-a7ced712ffa9
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=f3c57dd7-6d12-474d-8216-4c6cd98da874
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=e8294fc6-337a-48bb-bf7d-7740079fa4cd
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=bcbe2f86-21e6-4213-808a-612a280f18d4
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=0186e29d-c84b-45df-9645-dd13618105c7
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=7c3ec369-0ded-47fb-abea-a350007979ca
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=619f1466-3595-4efe-bf87-529e32ead36a
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=267be9d0-116e-49a5-9527-6a2efd63483d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=55a9ac89-0932-4625-ac80-dad61e2c78cd
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=7c06c216-2569-4eb1-8e38-053bc7c9df32
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=b896946a-4a02-42f8-8938-eeb231f9d123
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=38c17a01-91ca-44b5-9064-2580e367dd92
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=83a7f002-5372-4f33-af8f-f0e0d7ee75c5
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=12d84d4e-b6aa-4dfe-bebd-90efb49ac569
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 06:57Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=b2a45ec5-dcb8-47a5-adcb-9fa17931e216
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=07d8efb4-1f96-48ff-bd62-445ad3c0f061
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-23 07:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=bcabfbd4-8c8c-433a-ae88-f692d2702ae8
    create agency: agencyId=51e25fec-d596-422f-972e-29d249053221
    context: agencyId=51e25fec-d596-422f-972e-29d249053221, role=['OWNER']
    invite: invitationId=77f1a3fe-1442-4631-9812-91b2020b0f2e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 07:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=d98eafea-09c8-4308-9789-2e3b4ad055be
    create agency: agencyId=7a86b527-46be-4039-9bae-99916301d61f
    context: agencyId=7a86b527-46be-4039-9bae-99916301d61f, role=['OWNER']
    invite: invitationId=31bbb6f3-cf91-4174-9a06-d2a205cd6220
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 07:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=0a901b1a-694a-40fa-b733-f5932def8ac2
    create agency: agencyId=53e6b4d6-c182-41c7-af45-619b4698e997
    context: agencyId=53e6b4d6-c182-41c7-af45-619b4698e997, role=['OWNER']
    invite: invitationId=b1895abd-3cfa-48c5-b23e-a37e43339f34
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 07:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=626a5fb8-121e-47a6-9d0c-c2b4e39e233f
    create agency: agencyId=9d21ae48-42f4-484b-827b-3409cdd1f8c6
    context: agencyId=9d21ae48-42f4-484b-827b-3409cdd1f8c6, role=['OWNER']
    invite: invitationId=d36a04b0-7b96-4113-bd6e-7a24dc0d1838
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 07:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=ad1c296f-4dd1-4505-ba9f-5d0b8e019306
    create agency: agencyId=7920aade-d2a2-4d41-8a07-897384e731b1
    context: agencyId=7920aade-d2a2-4d41-8a07-897384e731b1, role=['OWNER']
    invite: invitationId=7072f3f7-2c1a-4e8a-ab3d-a9fe40a75fea
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-23 07:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 07:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 07:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 07:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 07:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-23 08:49Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=a55e42e1-489a-4af3-83b2-27d208aa25aa, name=SIM-campaign-1798016087
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016087
    campaign metrics (created): points=0
2026-12-23 08:49Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=57a3fe3e-9654-41af-a3b1-df975d5d5bee, name=SIM-campaign-1798016090
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016090
    campaign metrics (created): points=0
2026-12-23 08:49Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=8d8da232-aa6e-425c-8859-a1e8b8d7a68f, name=SIM-campaign-1798016093
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016093
    campaign metrics (created): points=0
2026-12-23 08:49Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=978c8c13-345c-4d2a-b813-ede5f6df042a, name=SIM-campaign-1798016096
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016096
    campaign metrics (created): points=0
2026-12-23 08:49Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=d30c8868-800f-4fba-b29e-905b0d77acec, name=SIM-campaign-1798016099
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016099
    campaign metrics (created): points=0
2026-12-23 08:49Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=33449147-133f-473a-a837-c2ddf8e60a2c, name=SIM-campaign-1798016103
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016103
    campaign metrics (created): points=0
2026-12-23 08:49Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=7496cd17-416c-4b60-8cd1-c8f6a5cb420b, name=SIM-campaign-1798016106
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016106
    campaign metrics (created): points=0
2026-12-23 08:49Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=9e6076e2-f89a-40de-942f-c2243fdd7668, name=SIM-campaign-1798016109
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016109
    campaign metrics (created): points=0
2026-12-23 08:49Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=e2dcc94d-5498-4679-864a-401c9d6d60a4, name=SIM-campaign-1798016112
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016112
    campaign metrics (created): points=0
2026-12-23 08:49Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=055f0658-75b1-4821-95e8-0b4e7783b007, name=SIM-campaign-1798016115
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798016115
    campaign metrics (created): points=0
2026-12-23 09:49Z - Delta Sparks - ai_chat
    capability turn: seconds=1.09, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.54, replyType=answer, expected=action_result
    act decision turn: seconds=1.73, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.49, replyType=answer, expected=answer/unverified_answer
2026-12-23 10:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-23 10:47Z - Mosaic House - permission grant and revocation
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
- Dune & Dot: the override granted to copy for create content could not be cleared: PUT /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members/a0935dea-9ed2-47f7-9ddb-711e3570d852/permission-overrides -> 503  Deploying c6c85e20d
- Falcon Frame: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Falcon Frame: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Falcon Frame: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Nile & Co. Creative: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: the owner could not grant content.create to am for create content: PUT /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members/6757f139-624b-4a15-9567-f53fb9d1a6fa/permission-overrides -> 503  
- Nile & Co. Creative: the owner could not grant finance.create to am for create invoice: PUT /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members/6757f139-624b-4a15-9567-f53fb9d1a6fa/permission-overrides -> 503  Deploying c99cbf44e
- Palm Line Agency: the act decision turn came back as 'answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Palm Line Agency: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Palm Line Agency: the grounded count turn came back as 'answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- client holds no read permission here, so no screen was opened as them
- client story skipped for 9 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 16 | 0.0% | 1085 | 60648 | 61743 | x0.98 |
| `POST /api/tenant/agencies` | 20 | 0.0% | 2120 | 2936 | 2952 | x0.98 |
| `GET /api/projects` | 173 | 1.2% | 816 | 1154 | 1247 | x0.94 |
| `GET /api/content/kanban` | 33 | 0.0% | 494 | 1003 | 1104 | x0.82 |
| `GET /api/timetracking/entries` | 24 | 0.0% | 464 | 979 | 1226 | x0.92 |
| `GET /api/tasks` | 60 | 0.0% | 498 | 937 | 1243 | x0.86 |
| `GET /api/crm/client-portal/access` | 78 | 0.0% | 639 | 891 | 942 | x0.90 |
| `GET /api/tenant/agencies/{id}/team-members` | 480 | 0.0% | 516 | 861 | 1035 | x0.88 |
| `POST /api/timetracking/entries` | 92 | 2.2% | 517 | 839 | 884 | x0.94 |
| `GET /api/finance/invoices` | 3 | 0.0% | 719 | 834 | 834 | x0.74 |
| `GET /api/reports/monthly` | 8 | 0.0% | 682 | 826 | 826 | x1.04 |
| `GET /api/crm/client-portal/requests` | 129 | 0.0% | 510 | 820 | 878 | x0.85 |
| `POST /api/identity/auth/login` | 1071 | 0.1% | 596 | 795 | 911 | x0.89 |
| `GET /api/identity/profile` | 180 | 0.0% | 489 | 795 | 941 | x0.86 |
| `GET /api/crm/clients` | 491 | 0.0% | 535 | 785 | 904 | x0.88 |
| `GET /api/notifications` | 72 | 0.0% | 540 | 771 | 956 | x0.90 |
| `POST /api/identity/auth/register/owner` | 20 | 0.0% | 521 | 771 | 878 | x0.91 |
| `GET /api/campaigns` | 40 | 0.0% | 510 | 767 | 990 | x1.07 |
| `GET /api/crm/client-portal/me` | 282 | 0.0% | 414 | 740 | 842 | x0.95 |
| `GET /api/crm/client-portal/approvals` | 180 | 0.0% | 487 | 736 | 838 | x0.90 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 60648ms (n=16)
- `POST /api/tenant/agencies` p95 2936ms (n=20)
- `GET /api/projects` p95 1154ms (n=173)
- `GET /api/content/kanban` p95 1003ms (n=33)
- `GET /api/timetracking/entries` p95 979ms (n=24)
- `GET /api/tasks` p95 937ms (n=60)
- `GET /api/crm/client-portal/access` p95 891ms (n=78)
- `GET /api/tenant/agencies/{id}/team-members` p95 861ms (n=480)
- `POST /api/timetracking/entries` p95 839ms (n=92)
- `GET /api/reports/monthly` p95 826ms (n=8)

## New errors
- GET /api/crm/clients/{id} | 503 |  x2: 
- PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides | 503 |  x3: Deploying c6c85e20d, back in a moment.
- GET /api/projects | 503 |  x2: Deploying c99cbf44e799, back in a moment.
- POST /api/content | 503 |  x1: Deploying c99cbf44e799, back in a moment.
- POST /api/finance/invoices | 503 |  x1: Deploying c99cbf44e799, back in a moment.

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

204 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
