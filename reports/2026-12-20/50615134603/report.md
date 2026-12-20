# AgencyOS simulation report - 2026-12-20T10:46Z

Window: last 24h - 26 bursts, 10382 requests (3100 writes), error rate 1.2%, cold starts 16

Runs fired: 26 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 468 | 0 | 0 |
| content | 200 | 114 | 23 |
| crm | 1225 | 91 | 69 |
| finance | 221 | 137 | 0 |
| hr | 549 | 0 | 0 |
| identity | 2818 | 19 | 0 |
| notifications | 234 | 78 | 0 |
| other | 282 | 56 | 0 |
| portal | 1154 | 430 | 0 |
| projects | 879 | 710 | 23 |
| reports | 5 | 0 | 0 |
| settings | 454 | 156 | 0 |
| taskmanagement | 442 | 384 | 0 |
| tenant | 1355 | 834 | 0 |
| timetracking | 112 | 91 | 5 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 46 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/projects` | 403 | 23 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"} |
| `POST /api/content/{id}/submit-review` | 403 | 23 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 23 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/timetracking/entries` | 400 | 5 | {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"The total hours for one day cannot exceed 24.","message":"The total hours for |

## What the runs did, in order

```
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
2026-12-20 05:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 05:54Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-20 06:47Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=5d24a570-0ff3-45d3-be80-678d5865ceac
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=136ac770-1b73-40de-95b3-993c21c294f5
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=4b3b9360-0b92-4920-a1c4-5e1e124b1fbe
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=67979f90-2078-48a2-b919-b3d8843be8d0
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=f3d53b63-326e-4086-a9c4-4ea666e08725
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=4eb0ce17-5c32-424c-9394-3e6812473318
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=b9cd9db3-a71f-442d-bee2-4f974a5af21b
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=29282586-3ee0-43ab-a046-a3c02c93730e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=64d56903-38fd-45b9-8aef-22b7672a4cc8
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=55b2b53d-a4dc-4a93-a573-166c7ad3c38e
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=1439fd62-4598-40ca-bfca-9a1a4997cd04
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=f9f1a5c6-6804-46de-a0d2-2db790971374
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=755e7840-03ac-4f76-8850-6621577a527c
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=f01d480e-4707-4f0b-b212-3f02d2d4181d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=df880620-c799-439c-adaf-0f0ce0fc9239
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=6f8efb1a-b4d9-41ff-b068-18b3d9f11d29
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=716f20ee-1df6-42ea-acfe-1446a29441d8
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=d414f54c-0007-40a3-84e2-efbafb50b82d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 06:47Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=2a307423-8795-46e6-b783-57f29dcf4384
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=c8ae59e2-42de-4f3a-a982-1bae779ea2af
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-20 07:47Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=0f306ca5-f2bf-4e7c-bc72-7fd98ed6f1a0
    create agency: agencyId=838517b7-c9fe-4d59-b7d4-26d3baff555a
    context: agencyId=838517b7-c9fe-4d59-b7d4-26d3baff555a, role=['OWNER']
    invite: invitationId=5f04cdd8-6b37-4e12-bfda-4e222157e633
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 07:47Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b1869193-ef7f-4cfd-8334-a9dd812a652f
    create agency: agencyId=0b7d6525-73a7-4c20-9da4-0a2ba60379db
    context: agencyId=0b7d6525-73a7-4c20-9da4-0a2ba60379db, role=['OWNER']
    invite: invitationId=f4d32f7e-d2a0-4acc-aacd-73484c090ef7
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 07:47Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=f1a45030-8ef5-466b-827b-0a6a99a3f0bd
    create agency: agencyId=fe840145-448a-4fdb-814a-8c893d0a10f4
    context: agencyId=fe840145-448a-4fdb-814a-8c893d0a10f4, role=['OWNER']
    invite: invitationId=1dbd17eb-0a47-4808-aab5-0e7c7be6d6cc
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 07:47Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=cbd999ea-8cb6-4210-9a38-96cc1d600439
    create agency: agencyId=438cd961-40de-43e7-95ec-c5e644520cb3
    context: agencyId=438cd961-40de-43e7-95ec-c5e644520cb3, role=['OWNER']
    invite: invitationId=aea04e0c-d77c-4ca2-b98e-aa53e2ce1a58
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 07:47Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=89722b58-80cb-4479-8dd4-d376dc429be9
    create agency: agencyId=56cbcb8d-466e-4274-9f84-50169b72c646
    context: agencyId=56cbcb8d-466e-4274-9f84-50169b72c646, role=['OWNER']
    invite: invitationId=aedb059e-68a7-4b8c-b3dc-1a4479c8cf74
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-20 07:47Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 07:47Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 07:47Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 07:47Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 07:47Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-20 08:48Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=3b77a458-86bc-4022-bbec-23230ac25580, name=SIM-campaign-1797756798
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756798
    campaign metrics (created): points=0
2026-12-20 08:48Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=a69c4507-846b-4f7a-a807-652b90beb889, name=SIM-campaign-1797756801
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756801
    campaign metrics (created): points=0
2026-12-20 08:48Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=88b515e9-f69e-4556-bb88-bbe10228c8f8, name=SIM-campaign-1797756804
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756804
    campaign metrics (created): points=0
2026-12-20 08:48Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=b6f1a08a-1469-432b-9f9f-b637eac4a8bd, name=SIM-campaign-1797756807
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756807
    campaign metrics (created): points=0
2026-12-20 08:48Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=5a8754b2-3b0f-4d34-b4a0-8d58e4540e81, name=SIM-campaign-1797756809
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756809
    campaign metrics (created): points=0
2026-12-20 08:48Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=62d8d4a8-e77f-4b2c-84a7-b7f8db88ff00, name=SIM-campaign-1797756812
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756812
    campaign metrics (created): points=0
2026-12-20 08:48Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=3d7f02d9-e0d4-4ca4-b72b-4390d6d05c1a, name=SIM-campaign-1797756815
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756815
    campaign metrics (created): points=0
2026-12-20 08:48Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=77c82cbc-19c5-4749-8f9a-0aad6f8253a8, name=SIM-campaign-1797756818
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756818
    campaign metrics (created): points=0
2026-12-20 08:48Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=441edb10-2302-4d01-ad05-ab225d7d5d3d, name=SIM-campaign-1797756821
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756821
    campaign metrics (created): points=0
2026-12-20 08:48Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=bf76c0be-7db5-4134-b822-8ea79617b63c, name=SIM-campaign-1797756823
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1797756823
    campaign metrics (created): points=0
2026-12-20 09:47Z - Delta Sparks - ai_chat
    capability turn: seconds=60.69, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=60.47, replyType=answer, expected=action_result
    act decision turn: seconds=61.75, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=60.44, replyType=answer, expected=answer/unverified_answer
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
| `POST /api/ai/chat` | 16 | 0.0% | 60698 | 61751 | 61938 | x1.00 |
| `POST /api/tenant/agencies` | 19 | 0.0% | 2179 | 2705 | 3130 | x1.05 |
| `GET /api/projects` | 169 | 0.0% | 912 | 1163 | 1261 | x1.13 |
| `GET /api/content/kanban` | 31 | 0.0% | 604 | 1064 | 1230 | x0.94 |
| `POST /api/finance/invoices/{id}/send` | 23 | 0.0% | 856 | 987 | 1004 | x1.00 |
| `GET /api/finance/invoices` | 6 | 0.0% | 848 | 980 | 980 | x1.11 |
| `GET /api/crm/client-portal/access` | 78 | 0.0% | 760 | 977 | 1049 | x1.02 |
| `GET /api/tenant/agencies/{id}/team-members` | 502 | 0.0% | 606 | 976 | 1119 | x1.08 |
| `POST /api/identity/auth/login` | 1064 | 0.0% | 810 | 974 | 1108 | x0.99 |
| `GET /api/identity/profile` | 142 | 0.0% | 572 | 923 | 1044 | x1.06 |
| `GET /api/timetracking/entries` | 21 | 0.0% | 586 | 913 | 918 | x1.06 |
| `POST /api/timetracking/entries` | 91 | 5.5% | 610 | 893 | 945 | x1.06 |
| `GET /api/crm/clients` | 488 | 0.0% | 655 | 881 | 982 | x1.05 |
| `GET /api/reports/monthly` | 5 | 0.0% | 696 | 875 | 875 | x1.11 |
| `POST /api/identity/auth/register/owner` | 19 | 0.0% | 657 | 863 | 930 | x0.98 |
| `GET /api/crm/client-portal/requests` | 110 | 0.0% | 581 | 854 | 942 | x1.12 |
| `GET /api/notifications` | 78 | 0.0% | 647 | 844 | 962 | x1.10 |
| `POST /api/tasks/{id}/submit-review` | 45 | 0.0% | 675 | 817 | 854 | x1.03 |
| `POST /api/tasks` | 136 | 0.0% | 574 | 811 | 928 | x1.10 |
| `GET /api/crm/client-portal/approvals` | 142 | 0.0% | 551 | 800 | 940 | x1.11 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 61751ms (n=16)
- `POST /api/tenant/agencies` p95 2705ms (n=19)
- `GET /api/projects` p95 1163ms (n=169)
- `GET /api/content/kanban` p95 1064ms (n=31)
- `POST /api/finance/invoices/{id}/send` p95 987ms (n=23)
- `GET /api/finance/invoices` p95 980ms (n=6)
- `GET /api/crm/client-portal/access` p95 977ms (n=78)
- `GET /api/tenant/agencies/{id}/team-members` p95 976ms (n=502)
- `POST /api/identity/auth/login` p95 974ms (n=1064)
- `GET /api/identity/profile` p95 923ms (n=142)

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

224 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
