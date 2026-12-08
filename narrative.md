## What happened

```
12:42:53  system signed in
12:42:54  system loaded their workspace context
12:42:55  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:42:56  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:42:56  Karim Nasser (Owner) listed the people in the workspace
12:42:57  Karim Nasser (Owner) opened the client list
12:42:58  Karim Nasser (Owner) read GET /api/projects
12:42:59  system signed in
12:42:59  Staff ProjectManager (Project Manager) read GET /api/campaigns  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"Campaigns.View"}
12:43:00  Karim Nasser (Owner) wrote POST /api/campaigns SIM-campaign-8316
12:43:01  Staff ProjectManager (Project Manager) wrote POST /api/campaigns SIM-pm-campaign  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"Campaigns.Manage"}
12:43:01  Karim Nasser (Owner) wrote POST /api/campaigns/{id}/status  -> FAILED 409 Conflict {"type":"https://httpstatuses.io/409","title":"Conflict","status":409,"detail":"A campaign in Planning cannot move to Running.","message":"A campaign in Planning cannot move to Running.","instance":{"Value":"/api/campaig
12:43:02  Karim Nasser (Owner) read GET /api/campaigns/{id}
12:43:02  Karim Nasser (Owner) wrote POST /api/campaigns/{id}/status
12:43:03  Karim Nasser (Owner) read GET /api/campaigns/{id}
12:43:04  Karim Nasser (Owner) wrote POST /api/campaigns/{id}/metrics
12:43:05  Karim Nasser (Owner) read GET /api/campaigns/{id}/metrics
12:43:05  Karim Nasser (Owner) wrote POST /api/campaigns/{id}/status
12:43:06  Karim Nasser (Owner) read GET /api/campaigns/{id}
```
