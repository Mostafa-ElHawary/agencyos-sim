#!/usr/bin/env python3
"""Reproduce the "client not found" defect against a live server.

Two shapes, both on the client-resolution path:
  1. the client portal reports the client missing on its own request (200, 200, 404)
  2. a client the agency lists as Active is 404 by id and refused on a create
     with 400 "ClientAccountId does not exist in this agency."

Run it against main and against a branch build and compare the codes:

  SIM_PASSWORD=... python3 scripts/probe-client-resolution.py \
      --base-url https://agencyos-test.runasp.net \
      --owner owner@agency003.test --client p02e299e4@portal003.test \
      --known 0582a85f-d399-473c-87b6-70fe9aab77c8 fd9730a4-a26a-4837-8ce5-74c3105be1ed

Nothing is left behind except a few SIM-tagged portal requests and projects.
"""
import argparse
import json
import os
import urllib.error
import urllib.request


def call(base, method, path, token=None, agency=None, payload=None):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if agency:
        headers["X-Agency-Id"] = agency
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(base + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001 - network/timeout
        return 0, type(e).__name__ + ": " + str(e)[:120]


def login(base, email, password):
    status, body = call(base, "POST", "/api/identity/auth/login",
                        payload={"email": email, "password": password, "rememberMe": False})
    try:
        return status, json.loads(body).get("accessToken")
    except ValueError:
        return status, None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default=os.environ.get("SIM_BASE_URL", "https://agencyos-test.runasp.net"))
    ap.add_argument("--owner", required=True, help="owner login of the agency under test")
    ap.add_argument("--client", required=True, help="one of that agency's portal client logins")
    ap.add_argument("--known", nargs="*", default=[], help="client ids already known to fail")
    ap.add_argument("--sample", type=int, default=5, help="how many listed Active ids to check")
    ap.add_argument("--portal-tries", type=int, default=3, help="how many identical portal requests")
    args = ap.parse_args()
    password = os.environ.get("SIM_PASSWORD", "")
    if not password:
        raise SystemExit("SIM_PASSWORD is not set")

    status, owner = login(args.base_url, args.owner, password)
    print(f"owner login {args.owner}: {status}")
    if not owner:
        return
    status, body = call(args.base_url, "GET", "/api/identity/context", token=owner)
    agency = (json.loads(body).get("tenant") or {}).get("tenantId") if status == 200 else None
    print(f"agency: {agency}")

    status, body = call(args.base_url, "GET", "/api/crm/clients?page=1&pageSize=200",
                        token=owner, agency=agency)
    data = json.loads(body) if status == 200 else {}
    rows = data.get("items") or data.get("clients") or []
    active = [str(r.get("id")) for r in rows if str(r.get("status") or "").lower() == "active"]
    print(f"clients listed: {len(rows)} ({len(active)} Active)")

    status, client = login(args.base_url, args.client, password)
    print(f"client login {args.client}: {status}")
    if client:
        status, body = call(args.base_url, "GET", "/api/crm/client-portal/me",
                            token=client, agency=agency)
        print(f"  client /me: {status} {body[:120]}")
        for i in range(args.portal_tries):
            status, body = call(args.base_url, "POST", "/api/crm/client-portal/requests",
                                token=client, agency=agency,
                                payload={"type": "Support", "priority": "Normal",
                                         "title": f"SIM-probe portal request {i}",
                                         "description": "SIM probe of CLIENT_NOT_FOUND"})
            print(f"  POST /api/crm/client-portal/requests #{i}: {status} {body[:100]}")

    todo = list(args.known) + [i for i in active[:args.sample] if i not in args.known]
    for cid in todo:
        read_status, _ = call(args.base_url, "GET", f"/api/crm/clients/{cid}",
                              token=owner, agency=agency)
        write_status, write_body = call(
            args.base_url, "POST", "/api/projects", token=owner, agency=agency,
            payload={"name": "SIM-probe readback retainer", "clientAccountId": cid,
                     "type": "Campaign", "priority": "Low", "budget": 1000, "currency": "EGP",
                     "startDate": "2026-12-08T00:00:00+00:00",
                     "endDate": "2027-01-07T00:00:00+00:00",
                     "description": "SIM probe of client resolution"})
        print(f"  {cid[:8]} GET by id={read_status} POST /api/projects={write_status} "
              f"{'' if write_status == 200 else write_body[:90]}")


if __name__ == "__main__":
    main()
