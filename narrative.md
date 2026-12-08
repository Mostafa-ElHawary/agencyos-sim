## What happened

```
13:14:30  system signed in
13:14:30  system loaded their workspace context
13:14:31  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:14:32  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:14:32  Karim Nasser (Owner) listed the people in the workspace
13:14:33  Karim Nasser (Owner) opened the client list
13:14:34  Karim Nasser (Owner) read GET /api/crm/clients
13:14:35  system signed in
13:14:35  Staff Designer (Designer) read GET /api/projects
13:14:36  Staff Designer (Designer) wrote POST /api/content SIM-content-4021
13:14:37  Staff Designer (Designer) wrote POST /api/content/{id}/submit-review  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.publish"}
13:14:38  system signed in
13:14:38  Staff ProjectManager (Project Manager) read GET /api/content/approvals/queue
13:14:39  system signed in
13:14:40  Staff AccountManager (Account Manager) wrote POST /api/content SIM-not-allowed  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"content.create"}
```
