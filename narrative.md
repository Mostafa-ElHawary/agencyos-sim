## What happened

```
13:10:38  system signed in
13:10:38  system loaded their workspace context
13:10:39  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:10:40  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:10:41  Karim Nasser (Owner) listed the people in the workspace
13:10:41  Karim Nasser (Owner) opened the client list
13:10:42  Karim Nasser (Owner) read GET /api/finance/invoices
13:10:43  Karim Nasser (Owner) read GET /api/crm/clients
13:10:44  Karim Nasser (Owner) wrote POST /api/finance/invoices SIM-service
13:10:44  Karim Nasser (Owner) wrote POST /api/finance/invoices/{id}/send
13:10:45  Karim Nasser (Owner) wrote POST /api/finance/payments
13:10:46  Karim Nasser (Owner) wrote POST /api/finance/invoices/{id}/cancel  -> FAILED 409 This invoice has payments. Refund them first, then cancel the invoice. {"error":"This invoice has payments. Refund them first, then cancel the invoice."}
13:10:50  Karim Nasser (Owner) wrote POST /api/finance/payments/{id}/refund
13:10:51  Karim Nasser (Owner) wrote POST /api/finance/invoices/{id}/cancel
13:10:52  system signed in
13:10:52  Staff Designer (Designer) read GET /api/finance/invoices  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"finance.view"}
```
