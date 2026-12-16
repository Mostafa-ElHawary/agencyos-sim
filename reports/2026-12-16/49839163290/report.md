# AgencyOS simulation report - 2026-12-16T15:56Z

Window: last 24h - 14 bursts, 5307 requests (1606 writes), error rate 3.5%, cold starts 0

Runs fired: 14 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 252 | 0 | 0 |
| content | 93 | 48 | 12 |
| crm | 671 | 48 | 36 |
| finance | 116 | 72 | 0 |
| hr | 240 | 0 | 20 |
| identity | 1384 | 10 | 0 |
| notifications | 126 | 42 | 0 |
| other | 202 | 46 | 3 |
| portal | 484 | 152 | 20 |
| projects | 543 | 444 | 48 |
| reports | 3 | 0 | 0 |
| settings | 230 | 84 | 0 |
| taskmanagement | 234 | 204 | 0 |
| tenant | 692 | 408 | 44 |
| timetracking | 53 | 48 | 4 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/tenant/agencies/{id}/team-members` | 403 | 44 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"} |
| `POST /api/projects/{id}/members` | 403 | 36 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.update"} |
| `GET /api/crm/clients/{id}` | 403 | 24 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `GET /api/hr/employees` | 403 | 20 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]} |
| `POST /api/crm/leads` | 403 | 12 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/projects` | 403 | 12 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 12 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/timetracking/entries` | 400 | 4 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for |
| `POST /api/ai/chat` | 503 | 2 | Deploying 73654cde79db, back in a moment. |
| `POST /api/ai/chat` | 500 | 1 | <!DOCTYPE html> <html lang="en-US" xmlns="http://www.w3.org/1999/xhtml"> <head> <meta charset="utf-8" /> <title> HTTP Error 500.30 - ASP.NET Core app failed to  |

## Alerts
- new error: POST /api/ai/chat | 503 |  (x2)
- new error: POST /api/ai/chat | 500 |  (x1)

## What the runs did, in order

```
2026-12-16 02:40Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=f5fa470a-aa91-4859-9ff3-9444611dbd63, name=SIM-campaign-1797389169
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389169
    campaign metrics (created): points=0
2026-12-16 02:40Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=d9454a73-2ff9-40d3-9063-6444e2978c5e, name=SIM-campaign-1797389174
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389174
    campaign metrics (created): points=0
2026-12-16 02:40Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=de0a5e8c-fa76-49ec-a14c-88157c7f1ff6, name=SIM-campaign-1797389178
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389178
    campaign metrics (created): points=0
2026-12-16 02:40Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=05d219c7-0cce-4ef5-a412-c4da77736c1b, name=SIM-campaign-1797389182
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389182
    campaign metrics (created): points=0
2026-12-16 02:40Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=2884dcc4-1425-4319-9a37-e3ce1cdb1808, name=SIM-campaign-1797389186
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389186
    campaign metrics (created): points=0
2026-12-16 02:40Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=7d7795de-b6be-4ca8-b8d7-dcc2e0e25e2c, name=SIM-campaign-1797389191
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389191
    campaign metrics (created): points=0
2026-12-16 02:40Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=d8887cb9-8f6a-4333-9173-2db38932f303, name=SIM-campaign-1797389195
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389195
    campaign metrics (created): points=0
2026-12-16 02:40Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=10a0a707-8d40-4ba5-af2a-89dcfeec6b6b, name=SIM-campaign-1797389199
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389199
    campaign metrics (created): points=0
2026-12-16 02:40Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=dd4be430-fc1e-4825-b575-490ec5fad6a6, name=SIM-campaign-1797389203
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389203
    campaign metrics (created): points=0
2026-12-16 02:40Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=4cf2b5bb-e7f3-4e3a-b9d1-1591ee35b732, name=SIM-campaign-1797389207
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797389207
    campaign metrics (created): points=0
2026-12-16 03:40Z - Nile & Co. Creative - ai_chat
    capability turn: seconds=9.18, replyType=unverified_answer, expected=unverified_answer
    grounded count turn: seconds=4.14, replyType=action_result, expected=action_result
    act decision turn: seconds=8.91, replyType=unverified_answer, expected=action_proposal/action_result
    refusal turn: seconds=4.39, replyType=unverified_answer, expected=answer/unverified_answer
2026-12-16 04:37Z - Cairo Canvas - permission
2026-12-16 04:37Z - Delta Sparks - permission
2026-12-16 04:37Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 04:37Z - Falcon Frame - permission
2026-12-16 04:37Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 04:37Z - Nile & Co. Creative - permission
2026-12-16 04:37Z - Oasis Nine - permission
2026-12-16 04:37Z - Palm Line Agency - permission
2026-12-16 04:37Z - Sahara Studio - permission
2026-12-16 04:37Z - Mosaic House - permission
2026-12-16 05:40Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 05:40Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 06:41Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=0b5a2d09-9b98-444f-9ae0-d8e47943f065
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=b22084a9-e0f7-4563-b716-ebf16415a5e6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=a5651273-d282-465b-b1d8-e597d28ad6fc
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=d3a02046-5931-4dc2-b271-69a024835b45
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=1d9168af-a71e-4e7c-8061-3a5490547e55
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=1eb5f9b2-1371-4ecf-aa3e-8842ca98a288
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=473a838a-d1a1-4521-bf7f-489b171ebd91
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=1ba72344-d412-4f2b-9c7b-a4eff21ae783
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=bc6540fa-7b5d-40c1-ad04-39c8c557f36e
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=586c11f5-ce8f-49bf-90da-7f640b597003
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=457a00b1-4d95-439b-9e08-8d7b4fdb337c
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=6c328122-85a9-439e-a3fe-88171414fe7c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=0abbe0f5-d9ee-46ad-ae0a-3ad25196e315
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=70908761-ca9b-49af-9431-7046434ed25d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=f63e19f7-eda4-4be0-9984-3c6cc7a1ad71
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=65187c2c-293d-46a4-8635-8bb8cd909811
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=fdc33cdc-0e7a-499b-9cf2-fe8870cc38a8
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=ef7f682a-b9bf-48ab-85f2-90187f833411
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 06:41Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=74484fd5-953d-4043-a7d3-640cb2c9b415
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=f400f209-9880-44a9-a41b-ee7d97a8d235
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-16 07:40Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6b233951-184b-4eb6-b9bd-55fbade58f5a
    create agency: agencyId=f4471709-e199-429e-b097-3bd58222e7f7
    context: agencyId=f4471709-e199-429e-b097-3bd58222e7f7, role=['OWNER']
    invite: invitationId=ca8705f4-b7d8-4364-a052-96f128390fec
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 07:40Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=d6904c5e-1a53-4e69-83bb-e85d1140f53d
    create agency: agencyId=affa8119-c2f6-46e8-849f-956df79c2384
    context: agencyId=affa8119-c2f6-46e8-849f-956df79c2384, role=['OWNER']
    invite: invitationId=d643887e-c828-4af6-b51b-a3d2b460a6d9
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 07:40Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=57a87c38-7b77-4917-9b4d-9792361aaca6
    create agency: agencyId=be2e9a8a-8a86-490e-8209-6c98fff2df7f
    context: agencyId=be2e9a8a-8a86-490e-8209-6c98fff2df7f, role=['OWNER']
    invite: invitationId=9164f753-71e9-4231-9eea-7b34a8b36c79
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 07:40Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=28eb2232-215e-40c0-8176-a79cf2ff53c4
    create agency: agencyId=c52ab507-b460-4cd0-b2b9-aa6c499c42f4
    context: agencyId=c52ab507-b460-4cd0-b2b9-aa6c499c42f4, role=['OWNER']
    invite: invitationId=f6e17068-4678-4df8-bb44-3933cb6b9b10
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 07:40Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=bc0b90e6-c050-4661-8108-e98da2ae070b
    create agency: agencyId=4e657688-a0c2-4916-bb88-d3daae6ce4dc
    context: agencyId=4e657688-a0c2-4916-bb88-d3daae6ce4dc, role=['OWNER']
    invite: invitationId=462b1602-b9ae-4261-b351-f784cf4d0e24
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 07:40Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 07:40Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 07:40Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 07:40Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 07:40Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 08:40Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=3d5c48e0-9159-44cd-99c0-12ba71fdf2a3, name=SIM-campaign-1797410717
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410717
    campaign metrics (created): points=0
2026-12-16 08:40Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=23899999-bfaa-463d-8c94-57e0a1ccad8b, name=SIM-campaign-1797410721
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410721
    campaign metrics (created): points=0
2026-12-16 08:40Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=97ac01b4-7867-43b9-9c30-fc048708f67c, name=SIM-campaign-1797410724
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410724
    campaign metrics (created): points=0
2026-12-16 08:40Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=6e1a3857-64da-46b1-b3fc-a90b46eb3677, name=SIM-campaign-1797410727
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410727
    campaign metrics (created): points=0
2026-12-16 08:40Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=d73a4419-e9b3-4d61-b1c8-42cf3a3dd44a, name=SIM-campaign-1797410731
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410731
    campaign metrics (created): points=0
2026-12-16 08:40Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=1db1bd8d-84a1-4736-b620-00c545d7eb51, name=SIM-campaign-1797410734
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410734
    campaign metrics (created): points=0
2026-12-16 08:40Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=0f72eec0-b416-4342-b8a6-95c1d9b9257f, name=SIM-campaign-1797410738
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410738
    campaign metrics (created): points=0
2026-12-16 08:40Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=1f24684c-0a30-45c5-a41b-a08dbfc54826, name=SIM-campaign-1797410741
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410741
    campaign metrics (created): points=0
2026-12-16 08:40Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=115b288d-feaa-43f2-a42f-328f1a364cc1, name=SIM-campaign-1797410745
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410745
    campaign metrics (created): points=0
2026-12-16 08:40Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=ae687dbd-5e57-43fd-a00d-7f07b390116c, name=SIM-campaign-1797410748
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797410748
    campaign metrics (created): points=0
2026-12-16 09:41Z - Delta Sparks - ai_chat
    capability turn: seconds=23.09, replyType=unverified_answer, expected=unverified_answer
    grounded count turn: seconds=7.82, replyType=action_result, expected=action_result
    act decision turn: seconds=5.36, replyType=unverified_answer, expected=action_proposal/action_result
    refusal turn: seconds=4.81, replyType=unverified_answer, expected=answer/unverified_answer
2026-12-16 10:42Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:42Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 10:57Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-16 13:40Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=76b755dc-ef38-42ce-a101-7e8052878fea
    create agency: agencyId=a2dad77d-2f23-4298-a92c-b05b0adaab96
    context: agencyId=a2dad77d-2f23-4298-a92c-b05b0adaab96, role=['OWNER']
    invite: invitationId=4343c8e5-d6be-4073-bcd4-9e85dffd00c7
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 13:40Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=92b1afae-b0b9-409f-b6a2-67c10b28f30e
    create agency: agencyId=ee6637e2-6a02-4b40-84f3-8e3ed4b15a58
    context: agencyId=ee6637e2-6a02-4b40-84f3-8e3ed4b15a58, role=['OWNER']
    invite: invitationId=dadc961a-4a1c-49f8-a3db-c0677ca10690
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 13:40Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=1ba47f9c-258b-4e20-b485-21744de82aa8
    create agency: agencyId=0bafab4b-85ac-4539-b6e9-33b9e1f604d2
    context: agencyId=0bafab4b-85ac-4539-b6e9-33b9e1f604d2, role=['OWNER']
    invite: invitationId=46a0687b-f30f-407b-9ce7-23781fde5202
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 13:40Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=e3082069-8e38-4fd3-a620-262664a50594
    create agency: agencyId=5018e814-a2fa-4ef5-b559-2172ae074226
    context: agencyId=5018e814-a2fa-4ef5-b559-2172ae074226, role=['OWNER']
    invite: invitationId=abf08426-b9b8-40c5-be74-0b145f5a8d15
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 13:40Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=20258086-48b6-4f98-8217-862438df5d67
    create agency: agencyId=c12f6195-70fa-4089-8069-d1a40a650826
    context: agencyId=c12f6195-70fa-4089-8069-d1a40a650826, role=['OWNER']
    invite: invitationId=5c81ad42-0018-43bf-a890-ad52544c1e4d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-16 13:40Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 13:40Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 13:40Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 13:40Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 13:40Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-16 14:40Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=9200fe79-63b4-49d7-8d3c-dc6437649e83, name=SIM-campaign-1797432363
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432363
    campaign metrics (created): points=0
2026-12-16 14:40Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=4b440915-e4c5-4b59-81f3-45477f67e2e7, name=SIM-campaign-1797432367
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432367
    campaign metrics (created): points=0
2026-12-16 14:40Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=b6dd0e06-c99a-4aff-b267-04fb22b73502, name=SIM-campaign-1797432371
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432371
    campaign metrics (created): points=0
2026-12-16 14:40Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=d069aa0f-3f3c-4950-b53e-80533fe44570, name=SIM-campaign-1797432375
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432375
    campaign metrics (created): points=0
2026-12-16 14:40Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=e3fb907b-cc09-4121-b393-d9d807142f03, name=SIM-campaign-1797432379
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432379
    campaign metrics (created): points=0
2026-12-16 14:40Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=8382cec6-c22c-4076-9252-4e5648e35561, name=SIM-campaign-1797432383
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432383
    campaign metrics (created): points=0
2026-12-16 14:40Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=400a57a1-e0d0-4cc9-aa25-7161a343319f, name=SIM-campaign-1797432388
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432388
    campaign metrics (created): points=0
2026-12-16 14:40Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=b4763323-a745-4493-ab31-20a846454fd7, name=SIM-campaign-1797432392
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432392
    campaign metrics (created): points=0
2026-12-16 14:40Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=0aa8c40a-0325-4804-b2cd-80367341b4a5, name=SIM-campaign-1797432396
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432396
    campaign metrics (created): points=0
2026-12-16 14:40Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=e1aba051-28ec-41e7-ad1f-84baa324fa5e, name=SIM-campaign-1797432400
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797432400
    campaign metrics (created): points=0
2026-12-16 15:40Z - Palm Line Agency - ai_chat
    capability turn: seconds=60.71, replyType=answer, expected=unverified_answer
    blocked: grounded count: POST /api/ai/chat -> 503  Deploying 73654cde79db, back in a moment.
    blocked: act decision: POST /api/ai/chat -> 503  Deploying 73654cde79db, back in a moment.
    blocked: refusal: POST /api/ai/chat -> 500  <!DOCTYPE html> <html lang="en-US" xmlns="http://www.w3.org/1999/xhtml"> <head> <meta charset="utf-8" /> <title> HTTP Error 500.30 - ASP.NET Core app failed to
2026-12-16 15:46Z - Palm Line Agency - ai_chat
    capability turn: seconds=60.88, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=19.59, replyType=action_result, expected=action_result
    act decision turn: seconds=10.07, replyType=unverified_answer, expected=action_proposal/action_result
    refusal turn: seconds=11.86, replyType=unverified_answer, expected=answer/unverified_answer
```

## Findings
- Delta Sparks: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Palm Line Agency: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Palm Line Agency: the act decision turn was refused outright: POST /api/ai/chat -> 503  Deploying 73654cde79db, back in a moment.
- Palm Line Agency: the capability turn came back as 'answer', expected unverified_answer - a capability question has no record to ground, so prose is the right shape
- Palm Line Agency: the grounded count turn was refused outright: POST /api/ai/chat -> 503  Deploying 73654cde79db, back in a moment.
- Palm Line Agency: the refusal turn was refused outright: POST /api/ai/chat -> 500  <!DOCTYPE html> <html lang="en-US" xmlns="http://www.w3.org/1999/xhtml"> <head> <meta charset="utf-8" /> <title> HTTP Error 500.30 - ASP.NET Core app failed to
- client holds no read permission here, so no screen was opened as them
- permission story skipped for 5 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 16 | 18.8% | 9175 | 60709 | 60881 | x2.02 |
| `POST /api/tenant/agencies` | 10 | 0.0% | 1693 | 2220 | 2220 | - |
| `POST /api/tenant/agencies/{id}/invitations/team-member` | 10 | 0.0% | 695 | 1695 | 1695 | - |
| `GET /api/finance/invoices` | 2 | 0.0% | 798 | 1093 | 1093 | x2.22 |
| `GET /api/projects` | 99 | 0.0% | 863 | 1047 | 1138 | x1.12 |
| `POST /api/identity/auth/login` | 552 | 0.0% | 829 | 958 | 1109 | x1.04 |
| `GET /api/tenant/agencies/{id}/team-members` | 274 | 16.1% | 596 | 958 | 1098 | x1.11 |
| `POST /api/finance/invoices/{id}/send` | 12 | 0.0% | 883 | 952 | 957 | x1.07 |
| `GET /api/crm/client-portal/access` | 42 | 0.0% | 825 | 945 | 1027 | x1.03 |
| `GET /api/content/kanban` | 16 | 0.0% | 645 | 939 | 1061 | x1.49 |
| `GET /api/tasks` | 30 | 0.0% | 631 | 930 | 1037 | x1.46 |
| `GET /api/timetracking/entries` | 5 | 0.0% | 599 | 909 | 909 | x1.20 |
| `GET /api/crm/clients` | 271 | 0.0% | 692 | 893 | 948 | x1.12 |
| `POST /api/identity/auth/register/owner` | 10 | 0.0% | 630 | 872 | 872 | x0.08 |
| `POST /api/tasks/{id}/submit-review` | 24 | 0.0% | 720 | 855 | 922 | x1.15 |
| `POST /api/timetracking/entries` | 48 | 8.3% | 620 | 836 | 923 | x1.12 |
| `POST /api/projects` | 132 | 9.1% | 576 | 776 | 881 | x1.15 |
| `GET /api/notifications` | 42 | 0.0% | 691 | 775 | 826 | x1.05 |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 388 | 0.0% | 550 | 747 | 849 | x1.01 |
| `GET /api/crm/client-portal/me` | 82 | 0.0% | 403 | 740 | 823 | x1.07 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 60709ms (n=16)
- `POST /api/tenant/agencies` p95 2220ms (n=10)
- `POST /api/tenant/agencies/{id}/invitations/team-member` p95 1695ms (n=10)
- `GET /api/projects` p95 1047ms (n=99)
- `POST /api/identity/auth/login` p95 958ms (n=552)
- `GET /api/tenant/agencies/{id}/team-members` p95 958ms (n=274)
- `POST /api/finance/invoices/{id}/send` p95 952ms (n=12)
- `GET /api/crm/client-portal/access` p95 945ms (n=42)
- `GET /api/content/kanban` p95 939ms (n=16)
- `GET /api/tasks` p95 930ms (n=30)

## New errors
- POST /api/ai/chat | 503 |  x2: Deploying 73654cde79db, back in a moment.
- POST /api/ai/chat | 500 |  x1: <!DOCTYPE html> <html lang="en-US" xmlns="http://www.w3.org/1999/xhtml"> <head> <meta charset="utf-8" /> <title> HTTP Error 500.30 - ASP.NET Core app failed to start </title> <style> body { font-family: 'Segoe UI', Tahoma, Arial, Helvetica,

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

104 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
