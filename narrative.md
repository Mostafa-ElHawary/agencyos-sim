## What happened

```
13:14:57  system signed in
13:14:58  system loaded their workspace context
13:14:59  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:14:59  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:15:00  Karim Nasser (Owner) listed the people in the workspace
13:15:01  Karim Nasser (Owner) opened the client list
13:15:01  Karim Nasser (Owner) read GET /api/crm/clients
13:15:02  system signed in
13:15:03  Staff Designer (Designer) read GET /api/projects
13:15:03  Staff Designer (Designer) wrote POST /api/content SIM-content-5081
13:15:04  Staff Designer (Designer) wrote POST /api/content/{id}/submit-review  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"}
13:15:05  Karim Nasser (Owner) wrote POST /api/content/{id}/submit-review
13:15:06  system signed in
13:15:06  Staff ProjectManager (Project Manager) read GET /api/content/approvals/queue
13:15:07  Staff ProjectManager (Project Manager) wrote POST /api/content/{id}/approvals/{id}/decision
13:15:08  Staff ProjectManager (Project Manager) read GET /api/content/approvals/all
13:15:08  system signed in
13:15:09  Staff AccountManager (Account Manager) wrote POST /api/content SIM-not-allowed  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.create"}
```
