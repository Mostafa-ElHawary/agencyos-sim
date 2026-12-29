# AgencyOS simulation report - 2026-12-29T05:12Z

Window: last 24h - 15 bursts, 5462 requests (1623 writes), error rate 1.3%, cold starts 0

Runs fired: 15 in the last 24h.

## Modules exercised (requests / writes / errors)

| module | requests | writes | errors |
|---|---|---|---|
| billing | 264 | 0 | 6 |
| content | 109 | 60 | 12 |
| crm | 630 | 48 | 24 |
| finance | 120 | 72 | 1 |
| hr | 248 | 0 | 8 |
| identity | 1483 | 10 | 1 |
| notifications | 126 | 42 | 0 |
| other | 117 | 29 | 6 |
| portal | 683 | 262 | 5 |
| projects | 448 | 362 | 0 |
| reports | 2 | 0 | 0 |
| settings | 254 | 84 | 4 |
| taskmanagement | 230 | 204 | 0 |
| tenant | 706 | 402 | 2 |
| timetracking | 58 | 48 | 0 |

Story mix per run: pm: create_project, pm: create_task, am: create_content, am: create_invoice, designer: log_time, sales: create_lead, am: read.

## Failures by endpoint and status

| endpoint | status | count | sample body |
|---|---|---|---|
| `GET /api/crm/clients/{id}` | 403 | 12 | {"error":"FORBIDDEN","permissions":["clients.view"]} |
| `POST /api/content/{id}/submit-review` | 403 | 12 | {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"} |
| `POST /api/crm/leads` | 403 | 12 | {"error":"FORBIDDEN","permissions":["leads.create"]} |
| `POST /api/ai/chat` | 0 | 6 |  |
| `GET /api/crm/client-portal/requests` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/subscriptions/plans` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/identity/profile` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/identity/profile/settings` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/hr/employees` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/hr/settings` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"The annotation \u0027Relational:DefaultMappings\u0027 cannot be add |
| `GET /api/hr/leaves` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"The annotation \u0027Relational:DefaultMappings\u0027 cannot be add |
| `GET /api/hr/attendance` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides` | 500 | 2 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/crm/client-portal/access` | 500 | 1 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/subscriptions/me` | 500 | 1 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/subscriptions/my-modules` | 401 | 1 |  |
| `GET /api/crm/client-portal/me` | 403 | 1 | {"error":"WORKSPACE_ACCESS_UNVERIFIED"} |
| `GET /api/crm/client-portal/tasks` | 500 | 1 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/finance/portal/invoices` | 500 | 1 | {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was throw |
| `GET /api/subscriptions/my-overview` | 503 | 1 | {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.4","title":"Security policy temporarily unavailable","status":503} |

## Alerts
- new error: POST /api/ai/chat | 0 |  (x6)
- new error: GET /api/crm/client-portal/requests | 500 | Internal Server Error (x2)
- new error: GET /api/crm/client-portal/access | 500 | Internal Server Error (x1)
- new error: GET /api/subscriptions/me | 500 | Internal Server Error (x1)
- new error: GET /api/subscriptions/plans | 500 | Internal Server Error (x1)
- new error: GET /api/subscriptions/my-modules | 401 |  (x1)
- new error: GET /api/identity/profile/settings | 500 | Internal Server Error (x2)
- new error: GET /api/hr/employees | 500 | Internal Server Error (x2)
- new error: GET /api/hr/settings | 500 | Internal Server Error (x2)
- new error: GET /api/hr/leaves | 500 | Internal Server Error (x2)
- new error: GET /api/hr/attendance | 500 | Internal Server Error (x2)
- new error: PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides | 500 | Internal Server Error (x2)
- new error: GET /api/crm/client-portal/me | 403 | WORKSPACE_ACCESS_UNVERIFIED (x1)
- new error: GET /api/crm/client-portal/tasks | 500 | Internal Server Error (x1)
- new error: GET /api/finance/portal/invoices | 500 | Internal Server Error (x1)
- new error: GET /api/subscriptions/my-overview | 503 | Security policy temporarily unavailable (x1)
- new error: GET /api/subscriptions/plans | 500 |  (x1)
- new error: GET /api/subscriptions/my-modules | 500 | Internal Server Error (x1)
- new error: GET /api/identity/context | 503 | Security policy temporarily unavailable (x1)

## What the runs did, in order

```
2026-12-28 09:09Z - Delta Sparks - ai_chat
    capability turn: seconds=1.06, replyType=answer, expected=unverified_answer
    grounded count turn: seconds=0.39, replyType=answer, expected=action_result
    act decision turn: seconds=1.84, replyType=answer, expected=action_proposal/action_result
    refusal turn: seconds=0.41, replyType=answer, expected=answer/unverified_answer
2026-12-28 15:52Z - Palm Line Agency - ai_chat
    capability turn: seconds=85.82, replyType=unverified_answer, expected=unverified_answer
    blocked: grounded count: POST /api/ai/chat -> 0
    blocked: act decision: POST /api/ai/chat -> 0
    blocked: refusal: POST /api/ai/chat -> 0
2026-12-28 16:46Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 16:46Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 18:26Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=19d6b042-a97e-4f51-85d6-c4b3b02ea9e0
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=ff34da08-be1d-45e9-b98a-4309e3b9381d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=f22ad549-c986-466c-a76c-64ccbd47b8b0
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=f5709b7f-52f8-44ac-a0a8-54e2fd96c075
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=b4d1eed1-50e2-48ee-a829-db90aed0cb4e
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=9ed2f1cb-cdff-4269-a1f2-493a74490010
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=b8f5d4f2-9ba0-4265-aebe-7ddb80fe4cc2
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=5fa1f892-42f8-4aa3-bfd2-d94609ba9958
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=aed67f07-1d00-4894-b529-4c5e734ae988
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=68e3b92a-c25f-44a8-8827-28e1176abdb6
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=ddc1aac6-52fb-4a42-83ac-1ae0d5ce6417
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=00ac3956-cb96-4feb-bfe6-8cd515c30f2a
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=54ed4e47-46fe-4751-9b32-926e70ec56a9
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=034a1241-9a32-48ea-8cde-2c4a78867e6c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=20a7fe86-4da2-4a1b-87d7-031d98eee137
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=157e05d9-c70b-4939-bb9c-dc5131147b17
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=1b94aec9-c9ac-420f-b1a1-d74e031b9711
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=4a584ba9-2f67-4da8-b1ae-fdc3988d3123
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 18:26Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=388f4c22-9749-48ba-9dc4-bada2dc4f8d1
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=1c31abe5-af10-4157-bf7a-875686db283d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-28 19:09Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=9ce3620c-37f0-4e8a-bd0e-df2f7eb77ca2
    create agency: agencyId=f5998842-9ba9-4547-9580-bc2c09769164
    context: agencyId=f5998842-9ba9-4547-9580-bc2c09769164, role=['OWNER']
    invite: invitationId=4490cee6-ef97-4918-a1be-772ae343b9a5
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 19:09Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6d16768f-0884-4201-b33d-e9fd65f6bd45
    create agency: agencyId=493356d1-9a7c-4e6c-adc4-a31aa4398af6
    context: agencyId=493356d1-9a7c-4e6c-adc4-a31aa4398af6, role=['OWNER']
    invite: invitationId=cac5db0b-5745-44e2-8ada-20f2c8ea127e
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 19:09Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=6764fa10-b44f-49fb-8008-82a9418600c3
    create agency: agencyId=9d1c6c0c-97bb-4eeb-be70-30699cece62a
    context: agencyId=9d1c6c0c-97bb-4eeb-be70-30699cece62a, role=['OWNER']
    invite: invitationId=7f4ab02d-a49c-4f42-a20c-84f7b937213b
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 19:09Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=28a7e73b-3941-4da7-a751-fcc506fc072a
    create agency: agencyId=80e0eeb8-9ccd-42ad-8aa2-35974a7a0ecb
    context: agencyId=80e0eeb8-9ccd-42ad-8aa2-35974a7a0ecb, role=['OWNER']
    invite: invitationId=e2f15e38-92da-49ad-ac19-550547cd4a1d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 19:09Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=191499e5-70f3-4d4d-a9bd-f97d85bd6b12
    create agency: agencyId=42a0e663-3265-48f3-8486-04dc01677e0f
    context: agencyId=42a0e663-3265-48f3-8486-04dc01677e0f, role=['OWNER']
    invite: invitationId=c25c9045-bd5c-4207-88a6-47f8c9d200b3
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-28 19:09Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-28 19:09Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-28 19:09Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-28 19:09Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-28 19:09Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-28 20:31Z - Cairo Canvas - campaigns
2026-12-28 20:31Z - Delta Sparks - campaigns
2026-12-28 20:31Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=ad4b9f0d-6a0c-49e8-b63c-b3de94153fde, name=SIM-campaign-1798490022
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798490022
    campaign metrics (created): points=0
2026-12-28 20:31Z - Falcon Frame - campaigns
2026-12-28 20:31Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=913aab9d-51a6-44b4-9823-ca8844ba5f14, name=SIM-campaign-1798490028
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798490028
    campaign metrics (created): points=0
2026-12-28 20:31Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=a334d6f4-5fb7-43b1-b4ec-7fd92f7c5b94, name=SIM-campaign-1798490032
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798490032
    campaign metrics (created): points=0
2026-12-28 20:31Z - Oasis Nine - campaigns
2026-12-28 20:31Z - Palm Line Agency - campaigns
2026-12-28 20:31Z - Sahara Studio - campaigns
2026-12-28 20:31Z - Mosaic House - campaigns
2026-12-28 21:47Z - Falcon Frame - ai_chat
    capability turn: seconds=17.16, replyType=unverified_answer, expected=unverified_answer
    grounded count turn: seconds=16.24, replyType=unverified_answer, expected=action_result
    refusal turn: seconds=58.82, replyType=unverified_answer, expected=answer/unverified_answer
    blocked: act decision: POST /api/ai/chat -> 0
2026-12-28 22:48Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 22:48Z - Mosaic House - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/eb815757-ad19-4001-8116-4e6a830cd93c/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Mosaic Owner, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Cairo Canvas - HR visibility for a period, then removed
    before grant: who=Staff ProjectManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency2, permission=hr.view, to=Staff ProjectManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Delta Sparks - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency6, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Dune & Dot - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency3, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Falcon Frame - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency8, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Gulf Reach Media - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency4, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Nile & Co. Creative - HR visibility for a period, then removed
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Karim Nasser, permission=hr.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Oasis Nine - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency9, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Palm Line Agency - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency5, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Sahara Studio - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Owner Agency7, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-28 23:48Z - Mosaic House - HR visibility for a period, then removed
    before grant: who=Staff OperationsManager, allowed=False, detail=GET /api/hr/employees -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"hr.view","permissions":["hr.view","hr.manage"]}
    grant: who=Mosaic Owner, permission=hr.view, to=Staff OperationsManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Mosaic Owner
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 00:44Z - Cairo Canvas - the hour's story
    client reads its own access: who=p3a47b4d1@portal002.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency2
    grant view and approve: who=Owner Agency2
    agency sends a deliverable for approval: who=Owner Agency2, approvalId=d4f2ef0a-3b44-4f14-9832-dc914f1d999b
    client sees it in the portal: visible=True
    client approves it: who=p3a47b4d1@portal002.test
    client raises a request: who=p3a47b4d1@portal002.test, requestId=c755d99e-829d-4e34-8f42-7977223a76ff
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency2
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Delta Sparks - the hour's story
    client reads its own access: who=p060e645c@portal006.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency6
    grant view and approve: who=Owner Agency6
    agency sends a deliverable for approval: who=Owner Agency6, approvalId=0aaf7812-c001-44a3-b736-b749fc8e8506
    client sees it in the portal: visible=True
    client approves it: who=p060e645c@portal006.test
    client raises a request: who=p060e645c@portal006.test, requestId=dfc9832a-a2cd-4d68-82fe-a9da03ead7a3
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency6
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Dune & Dot - the hour's story
    client reads its own access: who=p02e299e4@portal003.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency3
    grant view and approve: who=Owner Agency3
    agency sends a deliverable for approval: who=Owner Agency3, approvalId=0de384a1-62e1-404a-8f7f-01ad191b81ed
    client sees it in the portal: visible=True
    client approves it: who=p02e299e4@portal003.test
    client raises a request: who=p02e299e4@portal003.test, requestId=9301cf41-9545-4433-b62a-c652c13119a0
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency3
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Falcon Frame - the hour's story
    client reads its own access: who=p01970eef@portal008.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency8
    grant view and approve: who=Owner Agency8
    agency sends a deliverable for approval: who=Owner Agency8, approvalId=867156c1-2477-4e8a-b55b-57c2c50546c1
    client sees it in the portal: visible=True
    client approves it: who=p01970eef@portal008.test
    client raises a request: who=p01970eef@portal008.test, requestId=8d8197a7-ac0d-4e47-8edc-da57003e8f7c
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency8
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Gulf Reach Media - the hour's story
    client reads its own access: who=p00a0e182@portal004.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency4
    grant view and approve: who=Owner Agency4
    agency sends a deliverable for approval: who=Owner Agency4, approvalId=19aa4bcb-14e8-4907-816e-fe31b895c0b6
    client sees it in the portal: visible=True
    client approves it: who=p00a0e182@portal004.test
    client raises a request: who=p00a0e182@portal004.test, requestId=326720c7-f042-464d-aa66-2632cd3b8e2d
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency4
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Nile & Co. Creative - the hour's story
    client reads its own access: who=paebcab6a@portal001.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Karim Nasser
    grant view and approve: who=Karim Nasser
    agency sends a deliverable for approval: who=Karim Nasser, approvalId=b855a214-dea8-4f14-8f7d-dcbe46a37a15
    client sees it in the portal: visible=True
    client approves it: who=paebcab6a@portal001.test
    client raises a request: who=paebcab6a@portal001.test, requestId=466485e9-35da-4a31-90f7-c5f8859d0e2b
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Karim Nasser
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Oasis Nine - the hour's story
    client reads its own access: who=p00851cc4@portal009.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency9
    grant view and approve: who=Owner Agency9
    agency sends a deliverable for approval: who=Owner Agency9, approvalId=9202045c-e71c-4d3f-b05a-915f2ddf4dfa
    client sees it in the portal: visible=True
    client approves it: who=p00851cc4@portal009.test
    client raises a request: who=p00851cc4@portal009.test, requestId=7ad434cb-afbd-4f29-b5f7-ab7c4be9c699
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency9
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Palm Line Agency - the hour's story
    client reads its own access: who=p003118f0@portal005.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency5
    grant view and approve: who=Owner Agency5
    agency sends a deliverable for approval: who=Owner Agency5, approvalId=fe434f2d-0f45-4643-8b5d-9482a955b813
    client sees it in the portal: visible=True
    client approves it: who=p003118f0@portal005.test
    client raises a request: who=p003118f0@portal005.test, requestId=0e003f89-b32a-412f-8829-08eb64585963
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency5
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Sahara Studio - the hour's story
    client reads its own access: who=p0106de2d@portal007.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Owner Agency7
    grant view and approve: who=Owner Agency7
    agency sends a deliverable for approval: who=Owner Agency7, approvalId=0e7c6c88-145f-45d3-94ff-0120879560f5
    client sees it in the portal: visible=True
    client approves it: who=p0106de2d@portal007.test
    client raises a request: who=p0106de2d@portal007.test, requestId=cc43b16d-3c5b-40d5-b592-73222a7ef240
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Owner Agency7
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 00:44Z - Mosaic House - the hour's story
    client reads its own access: who=p0c9ace6e@portal010.test, status=Active, flags={'canViewProjects': True, 'canApproveContent': True, 'canViewInvoices': True, 'canDownloadFiles': True}
    client profile: name=(empty)
    enable access: who=Mosaic Owner
    grant view and approve: who=Mosaic Owner
    agency sends a deliverable for approval: who=Mosaic Owner, approvalId=c704a0e1-3caf-404b-b420-a3014d26cf99
    client sees it in the portal: visible=True
    client approves it: who=p0c9ace6e@portal010.test
    client raises a request: who=p0c9ace6e@portal010.test, requestId=2ff2ed60-8aed-41d5-917f-6e36f200abe8
    client reads the thread: comments=2
    agency narrows access: clientStillSeesInvoices=False
    agency disables portal access: who=Mosaic Owner
    client sees its access is off: status=Disabled
    restore the seeded client: detail=access enabled; permissions restored; status now Active
    after revocation: listing its approvals -> refused
    after revocation: listing its requests -> refused
2026-12-29 01:46Z - Cairo Canvas - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=554584a1-52ed-469a-a4a4-0f42de6584b8
    create agency: agencyId=1115e4c3-3105-43a5-9ac3-ffe3455e3efd
    context: agencyId=1115e4c3-3105-43a5-9ac3-ffe3455e3efd, role=['OWNER']
    invite: invitationId=02690a9e-f3c4-4cc3-bc69-8a993cd3c756
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 01:46Z - Delta Sparks - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=b929a171-25d6-4cbd-a6bc-27e960d1f28d
    create agency: agencyId=562feff9-2819-4346-b40a-23d382ce44c9
    context: agencyId=562feff9-2819-4346-b40a-23d382ce44c9, role=['OWNER']
    invite: invitationId=bd38ea02-9eb2-4c67-9ecd-c25d9d2e4df2
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 01:46Z - Dune & Dot - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=e58be57c-f085-496e-9ddf-5ffe60a1027c
    create agency: agencyId=6bdfd899-92ca-4317-9f38-bf789d2ff33e
    context: agencyId=6bdfd899-92ca-4317-9f38-bf789d2ff33e, role=['OWNER']
    invite: invitationId=c71dbd26-1885-4a01-a968-fd349de354fa
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 01:46Z - Falcon Frame - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=2a00a8ef-6177-4f83-accf-5d5e743c6067
    create agency: agencyId=f95bda73-7302-4b56-8a4f-90d7b821ddbe
    context: agencyId=f95bda73-7302-4b56-8a4f-90d7b821ddbe, role=['OWNER']
    invite: invitationId=1a2becf4-1769-40ec-b93f-22b6b93c1a2d
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 01:46Z - Gulf Reach Media - the hour's story
    register: agencyId=00000000-0000-0000-0000-000000000000, userId=c85e978c-bb9b-4648-a53b-7bb4ff7b3ae8
    create agency: agencyId=357cdadb-6874-4b3b-9e4a-0c50267b279c
    context: agencyId=357cdadb-6874-4b3b-9e4a-0c50267b279c, role=['OWNER']
    invite: invitationId=2309a699-76f9-4d19-90b3-8700a8705a95
    isolation: skipped=load-only run: the cross-tenant probe runs in the isolation workflow
    blocked: invitation email not attempted: the host has no mail sender configured, so the invitation token was read from the agency's invitation list
    blocked: accept invitation not attemptable: no invitation email is sent (no mail sender on host) and the app returns no invitation token by design, so the accept leg cannot run on this host
2026-12-29 01:46Z - Nile & Co. Creative - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 01:46Z - Oasis Nine - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 01:46Z - Palm Line Agency - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 01:46Z - Sahara Studio - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 01:46Z - Mosaic House - the hour's story
    blocked: signup leg not attempted: the app allows 5 owner signups per hour per IP and this run already used 5
2026-12-29 02:47Z - Cairo Canvas - campaigns
    list campaigns: rows=0
    create campaign: id=a1f29e90-7be1-4570-bb8a-1c5d7bbdc8cf, name=SIM-campaign-1798512793
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512793
    campaign metrics (created): points=0
2026-12-29 02:47Z - Delta Sparks - campaigns
    list campaigns: rows=0
    create campaign: id=18f352d9-cd97-43e1-9550-9f32e5797ae9, name=SIM-campaign-1798512798
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512798
    campaign metrics (created): points=0
2026-12-29 02:47Z - Dune & Dot - campaigns
    list campaigns: rows=0
    create campaign: id=0f18f1e9-96f0-4d7f-b304-da8d0eef5952, name=SIM-campaign-1798512803
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512803
    campaign metrics (created): points=0
2026-12-29 02:47Z - Falcon Frame - campaigns
    list campaigns: rows=0
    create campaign: id=d2545caf-5c99-494b-a479-450b35f9b4da, name=SIM-campaign-1798512808
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512808
    campaign metrics (created): points=0
2026-12-29 02:47Z - Gulf Reach Media - campaigns
    list campaigns: rows=0
    create campaign: id=fd7d79e9-0128-4b0b-b932-9fa9563426fb, name=SIM-campaign-1798512813
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512813
    campaign metrics (created): points=0
2026-12-29 02:47Z - Nile & Co. Creative - campaigns
    list campaigns: rows=0
    create campaign: id=6e7698c0-a587-4b17-8d39-d015e98a21d9, name=SIM-campaign-1798512818
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512818
    campaign metrics (created): points=0
2026-12-29 02:47Z - Oasis Nine - campaigns
    list campaigns: rows=0
    create campaign: id=68383454-8d00-4174-9769-f4671b34c6e3, name=SIM-campaign-1798512824
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512824
    campaign metrics (created): points=0
2026-12-29 02:47Z - Palm Line Agency - campaigns
    list campaigns: rows=0
    create campaign: id=06faac2b-d788-4e20-bcd2-6ef247f38a4d, name=SIM-campaign-1798512829
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512829
    campaign metrics (created): points=0
2026-12-29 02:47Z - Sahara Studio - campaigns
    list campaigns: rows=0
    create campaign: id=0e1e8054-1ed8-42c4-8bc4-ce37991021c2, name=SIM-campaign-1798512834
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512834
    campaign metrics (created): points=0
2026-12-29 02:47Z - Mosaic House - campaigns
    list campaigns: rows=0
    create campaign: id=255e1ace-b20e-4fab-a0ab-8d1124da3dfc, name=SIM-campaign-1798512839
    read the campaign back: result=ok
    campaign detail (created): name=SIM-campaign-1798512839
    campaign metrics (created): points=0
2026-12-29 03:22Z - Nile & Co. Creative - ai_chat
    grounded count turn: seconds=91.74, replyType=unverified_answer, expected=action_result
    act decision turn: seconds=66.63, replyType=unverified_answer, expected=action_proposal/action_result
    blocked: capability: POST /api/ai/chat -> 0
    blocked: refusal: POST /api/ai/chat -> 0
2026-12-29 04:47Z - Cairo Canvas - permission grant and revocation
    before grant: who=Staff Designer, allowed=False, detail=GET /api/tenant/agencies/3552b750-85bd-4470-bb51-12303270cf59/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency2, permission=members.view, to=Staff Designer
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency2
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Delta Sparks - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/6ea8bc36-1868-423e-9b03-5391db647ff6/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency6, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency6
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Dune & Dot - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/2da80af3-43b6-4ab3-86ed-e96e8394302a/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency3, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency3
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Falcon Frame - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/57e58567-d4f6-471a-b5f2-f5e120b9dda9/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency8, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency8
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Gulf Reach Media - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/5f8b3f83-be9c-4990-a405-779312d10723/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency4, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency4
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Nile & Co. Creative - permission grant and revocation
    before grant: who=Staff GeneralManager, allowed=False, detail=GET /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Karim Nasser, permission=members.view, to=Staff GeneralManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Karim Nasser
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Oasis Nine - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/55465896-4446-4604-8bde-fcbae5ae84a8/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency9, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency9
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Palm Line Agency - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/f339dd20-606c-44a4-a663-bbd6785d8b18/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency5, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency5
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Sahara Studio - permission grant and revocation
    before grant: who=Staff AccountManager, allowed=False, detail=GET /api/tenant/agencies/682da470-68f7-4c7f-a4e1-b6e03cb16cc7/team-members -> 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"members.view"}
    grant: who=Owner Agency7, permission=members.view, to=Staff AccountManager
    use the grant: allowed=True, detail=call succeeded
    revoke: who=Owner Agency7
    context after revoke: permissionStillListed=False
    after revocation: the endpoint the grant opened -> refused
2026-12-29 04:47Z - Mosaic House - permission grant and revocation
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
- Falcon Frame: POST /api/ai/chat got no response within the client timeout on the act decision turn, so the turn never started (POST /api/ai/chat -> 0)
- Falcon Frame: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Nile & Co. Creative: POST /api/ai/chat got no response within the client timeout on the capability turn, so the turn never started (POST /api/ai/chat -> 0)
- Nile & Co. Creative: POST /api/ai/chat got no response within the client timeout on the refusal turn, so the turn never started (POST /api/ai/chat -> 0)
- Nile & Co. Creative: the act decision turn came back as 'unverified_answer', expected action_proposal/action_result - a write comes back as a protected preview, not prose
- Nile & Co. Creative: the grounded count turn came back as 'unverified_answer', expected action_result - a grounded read finishes as action_result with verified module sources, not as a prose answer: that is the label the app puts on tool-backed evidence
- Palm Line Agency: POST /api/ai/chat got no response within the client timeout on the act decision turn, so the turn never started (POST /api/ai/chat -> 0)
- Palm Line Agency: POST /api/ai/chat got no response within the client timeout on the grounded count turn, so the turn never started (POST /api/ai/chat -> 0)
- Palm Line Agency: POST /api/ai/chat got no response within the client timeout on the refusal turn, so the turn never started (POST /api/ai/chat -> 0)
- campaigns story skipped for 4 of 10 companies: the soak used the whole request budget first, so this run says nothing about the story (not a pass)
- client holds no read permission here, so no screen was opened as them
- the portal refused paebcab6a@portal001.test on /api/crm/client-portal/me with 403 while its access was active (Nile & Co. Creative)

## Endpoints (cold starts excluded)

| endpoint | n | err% | p50 | p95 | p99 | vs prev day |
|---|---|---|---|---|---|---|
| `POST /api/ai/chat` | 16 | 37.5% | 16240 | 91742 | 91742 | - |
| `POST /api/tenant/agencies` | 10 | 0.0% | 3077 | 3523 | 3523 | x0.97 |
| `GET /api/projects` | 86 | 0.0% | 1095 | 1480 | 1538 | x1.21 |
| `GET /api/timetracking/entries` | 10 | 0.0% | 679 | 1336 | 1336 | x1.25 |
| `GET /api/content/kanban` | 17 | 0.0% | 589 | 1319 | 1403 | - |
| `GET /api/crm/client-portal/access` | 43 | 2.3% | 794 | 1042 | 1101 | x1.24 |
| `GET /api/finance/invoices` | 4 | 0.0% | 1004 | 1020 | 1020 | - |
| `GET /api/tenant/agencies/{id}/team-members` | 294 | 0.0% | 563 | 1007 | 1151 | x1.19 |
| `POST /api/timetracking/entries` | 48 | 0.0% | 587 | 956 | 1070 | x1.39 |
| `GET /api/reports/monthly` | 2 | 0.0% | 724 | 943 | 943 | x1.05 |
| `GET /api/crm/clients` | 258 | 0.0% | 669 | 937 | 1028 | x1.07 |
| `GET /api/identity/profile` | 84 | 2.4% | 582 | 915 | 955 | x1.13 |
| `POST /api/projects` | 121 | 0.0% | 592 | 900 | 1090 | x1.31 |
| `POST /api/campaigns` | 13 | 0.0% | 626 | 886 | 995 | - |
| `GET /api/crm/client-portal/approvals` | 84 | 0.0% | 611 | 873 | 997 | x1.16 |
| `GET /api/notifications` | 42 | 0.0% | 681 | 868 | 960 | x1.25 |
| `GET /api/campaigns` | 13 | 0.0% | 808 | 859 | 942 | - |
| `GET /api/crm/client-portal/requests` | 64 | 3.1% | 628 | 858 | 890 | x1.12 |
| `POST /api/identity/auth/login` | 573 | 0.0% | 630 | 839 | 1039 | x1.04 |
| `POST /api/identity/auth/register/owner` | 10 | 0.0% | 668 | 823 | 823 | x1.53 |

## Top 10 slowest (p95)
- `POST /api/ai/chat` p95 91742ms (n=16)
- `POST /api/tenant/agencies` p95 3523ms (n=10)
- `GET /api/projects` p95 1480ms (n=86)
- `GET /api/timetracking/entries` p95 1336ms (n=10)
- `GET /api/content/kanban` p95 1319ms (n=17)
- `GET /api/crm/client-portal/access` p95 1042ms (n=43)
- `GET /api/tenant/agencies/{id}/team-members` p95 1007ms (n=294)
- `POST /api/timetracking/entries` p95 956ms (n=48)
- `GET /api/crm/clients` p95 937ms (n=258)
- `GET /api/identity/profile` p95 915ms (n=84)

## New errors
- POST /api/ai/chat | 0 |  x6: 
- GET /api/crm/client-portal/requests | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/crm/client-portal/access | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/subscriptions/me | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/subscriptions/plans | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/subscriptions/my-modules | 401 |  x1: 
- GET /api/identity/profile/settings | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/hr/employees | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/hr/settings | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"The annotation \u0027Relational:DefaultMappings\u0027 cannot be added because an annotation with the same name already exists on the object EntityT
- GET /api/hr/leaves | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"The annotation \u0027Relational:DefaultMappings\u0027 cannot be added because an annotation with the same name already exists on the object EntityT
- GET /api/hr/attendance | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- PUT /api/tenant/agencies/{id}/team-members/{id}/permission-overrides | 500 | Internal Server Error x2: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/crm/client-portal/me | 403 | WORKSPACE_ACCESS_UNVERIFIED x1: {"error":"WORKSPACE_ACCESS_UNVERIFIED"}
- GET /api/crm/client-portal/tasks | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/finance/portal/invoices | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/subscriptions/my-overview | 503 | Security policy temporarily unavailable x1: {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.4","title":"Security policy temporarily unavailable","status":503}
- GET /api/subscriptions/plans | 500 |  x1: 
- GET /api/subscriptions/my-modules | 500 | Internal Server Error x1: {"type":"https://httpstatuses.io/500","title":"Internal Server Error","status":500,"detail":"Exception of type \u0027System.OutOfMemoryException\u0027 was thrown.","message":"Exception of type \u0027System.OutOfMemoryException\u0027 was thr
- GET /api/identity/context | 503 | Security policy temporarily unavailable x1: {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.4","title":"Security policy temporarily unavailable","status":503}

Provider-dependent (queue drainer), reported but not alerted on: POST /api/ai/chat

## What this window did not cover

104 stories ran against 72 endpoints; 0 steps ended blocked and are listed above as blocked, not as passing. Modules with no story yet are not exercised by this window.
