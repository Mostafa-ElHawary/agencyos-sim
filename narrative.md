## What happened

```
13:12:16  system signed in
13:12:16  system loaded their workspace context
13:12:18  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:12:18  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:12:19  Karim Nasser (Owner) listed the people in the workspace
13:12:20  Karim Nasser (Owner) opened the client list
13:12:21  Karim Nasser (Owner) read GET /api/crm/clients
13:12:21  system signed in
13:12:22  Staff ProjectManager (Project Manager) wrote POST /api/projects SIM-project-4692
13:12:23  Staff ProjectManager (Project Manager) read GET /api/projects
13:12:24  Staff ProjectManager (Project Manager) wrote POST /api/projects/{id}/members
13:12:24  Staff ProjectManager (Project Manager) read GET /api/projects/{id}/members
13:12:25  Staff ProjectManager (Project Manager) wrote DELETE /api/projects/{id}/members/{id}
13:12:25  Staff ProjectManager (Project Manager) read GET /api/projects/{id}/members
13:12:26  Staff ProjectManager (Project Manager) wrote POST /api/projects/{id}/milestones SIM-milestone
13:12:27  Staff ProjectManager (Project Manager) wrote POST /api/projects/{id}/milestones/{id}/complete
13:12:27  system signed in
13:12:28  Staff AccountManager (Account Manager) wrote POST /api/projects SIM-not-allowed  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"projects.create"}
```
