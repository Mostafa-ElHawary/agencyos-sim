## What happened

```
13:11:22  system signed in
13:11:23  system loaded their workspace context
13:11:24  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:11:25  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:11:25  Karim Nasser (Owner) listed the people in the workspace
13:11:26  Karim Nasser (Owner) opened the client list
13:11:27  system signed in
13:11:27  Staff AccountManager (Account Manager) wrote POST /api/crm/clients SIM-client-1157
13:11:28  Staff AccountManager (Account Manager) read GET /api/crm/clients
13:11:29  Staff AccountManager (Account Manager) wrote PUT /api/crm/clients/{id}
13:11:29  Staff AccountManager (Account Manager) wrote POST /api/crm/clients/{id}/archive
13:11:30  Staff AccountManager (Account Manager) read GET /api/crm/clients
13:11:31  Staff AccountManager (Account Manager) wrote POST /api/crm/clients/{id}/restore
13:11:31  Staff AccountManager (Account Manager) wrote POST /api/crm/leads SIM-lead-5670
13:11:32  Staff AccountManager (Account Manager) wrote POST /api/crm/leads/{id}/stage
13:11:50  Staff AccountManager (Account Manager) wrote DELETE /api/crm/leads/{id}
13:11:51  system signed in
13:11:52  Staff Designer (Designer) read GET /api/crm/clients  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","permissions":["clients.view"]}
```
