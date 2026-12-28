#!/usr/bin/env python3
"""Rebuild state/history.jsonl from every run's published history entry.

The Actions cache is not a record. Its scope is the branch: a run on a feature
branch saves a cache that runs on main cannot see, and the restore then falls
back to an older entry without saying so. That is how 2026-12-28 came out 420
requests short - run 51759107303 ran on fix/relogin-on-401, its state was saved,
and the next run on main restored an older snapshot. A run that dies before its
post step saves nothing at all: run 51920459541 on 26 Dec lost its 139 requests
the same way. The day has to read complete without a hand-written note, so each
burst now publishes the one history entry it wrote as an artifact, and this
script merges them before the daily builds its report.

Artifacts are repo-scoped rather than branch-scoped, they are uploaded with
if: always() so a burst that dies still publishes, and they do not expire with
the cache, which is what makes them the record and the cache only a fast path.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://api.github.com"
PREFIX = "sim-history-"


class _NoAuthOnRedirect(urllib.request.HTTPRedirectHandler):
    """An artifact download redirects to a signed URL. Our Authorization header
    must not follow it: the storage host rejects a request that carries both the
    signed query and a bearer header."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            for k in list(new.headers):
                if k.lower() == "authorization":
                    del new.headers[k]
        return new


def _request(url: str, token: str, accept: str = "application/vnd.github+json") -> bytes:
    req = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + token,
        "Accept": accept,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "agencyos-sim-history-merge",
    })
    opener = urllib.request.build_opener(_NoAuthOnRedirect)
    with opener.open(req, timeout=90) as r:
        return r.read()


def list_artifacts(repo: str, token: str, since: datetime, limit_pages: int = 10) -> list[dict]:
    out: list[dict] = []
    for page in range(1, limit_pages + 1):
        url = f"{API}/repos/{repo}/actions/artifacts?per_page=100&page={page}"
        try:
            payload = json.loads(_request(url, token).decode())
        except urllib.error.HTTPError as e:
            print(f"merge-history: cannot list artifacts ({e.code} {e.reason}); "
                  f"leaving the cache as it is", file=sys.stderr)
            return []
        batch = payload.get("artifacts") or []
        if not batch:
            break
        stop = False
        for a in batch:
            name = str(a.get("name") or "")
            if not name.startswith(PREFIX):
                continue
            created = a.get("created_at") or ""
            try:
                when = datetime.fromisoformat(created.replace("Z", "+00:00"))
            except ValueError:
                continue
            if when < since:
                stop = True          # newest first: everything after this is older
                continue
            if a.get("expired"):
                continue
            out.append(a)
        if stop:
            break
    return out


def entries_in_zip(blob: bytes) -> list[dict]:
    out: list[dict] = []
    try:
        zf = zipfile.ZipFile(io.BytesIO(blob))
    except zipfile.BadZipFile:
        return out
    for info in zf.infolist():
        if not info.filename.endswith(".jsonl"):
            continue
        try:
            text = zf.read(info).decode("utf-8", "replace")
        except (KeyError, OSError):
            continue
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if isinstance(ev, dict) and ev.get("started_at"):
                out.append(ev)
    return out


def key_of(entry: dict) -> tuple[str, str]:
    """One entry per run: its start timestamp and mode. Two runs cannot share a
    start second, and a re-run of the same run id publishes the same entry."""
    return (str(entry.get("started_at") or ""), str(entry.get("mode") or ""))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--state-dir", default="state")
    ap.add_argument("--hours", type=int, default=48,
                    help="how far back to look for published entries (default 48)")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    state = Path(args.state_dir)
    state.mkdir(parents=True, exist_ok=True)
    hist_path = state / "history.jsonl"

    existing: list[dict] = []
    if hist_path.exists():
        for line in hist_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if isinstance(ev, dict) and ev.get("started_at"):
                existing.append(ev)

    if not args.repo or not args.token:
        print("merge-history: no repo or token, leaving the cache as the only source",
              file=sys.stderr)
        return 0

    since = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    artifacts = list_artifacts(args.repo, args.token, since)
    print(f"merge-history: {len(artifacts)} published entries in the last {args.hours}h")

    have = {key_of(e) for e in existing}
    recovered: list[dict] = []
    scanned = 0
    for a in artifacts:
        try:
            blob = _request(a["archive_download_url"], args.token,
                            accept="application/vnd.github+json")
        except urllib.error.HTTPError as e:
            print(f"merge-history: {a.get('name')} not downloaded ({e.code})", file=sys.stderr)
            continue
        scanned += 1
        for ev in entries_in_zip(blob):
            k = key_of(ev)
            if k in have:
                continue
            have.add(k)
            ev["published_as"] = str(a.get("name") or "")
            recovered.append(ev)

    if not recovered:
        print(f"merge-history: {scanned} artifact(s) read, nothing the cache had lost")
        return 0

    merged = sorted(existing + recovered, key=lambda e: str(e.get("started_at") or ""))
    merged = merged[-5000:]
    if args.dry_run:
        print(f"merge-history: would add {len(recovered)} entr(ies) (dry run)")
        return 0
    tmp = hist_path.with_suffix(".jsonl.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        for ev in merged:
            fh.write(json.dumps(ev) + "\n")
    tmp.replace(hist_path)

    print(f"merge-history: recovered {len(recovered)} run(s) the cache had lost "
          f"({scanned} artifact(s) read); history now {len(merged)} entries")
    for ev in recovered:
        print(f"  recovered {ev.get('started_at')} mode={ev.get('mode')} "
              f"requests={(ev.get('summary') or {}).get('requests', '?')} "
              f"from {ev.get('published_as')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
