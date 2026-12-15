#!/usr/bin/env python3
"""Collect one workflow run's simulation output into reports/<date>/<run-id>/.

Every file the run produced (run.json, probe.json, report.json, report.md) is
copied in, an alert snapshot is added when the stored history contains alerts,
and meta.json records which run wrote the directory. The workflow commits the
directory so the report history survives the Actions cache.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import runner  # noqa: E402  (build_report / report_markdown live there)


def copy_in(path: Path, out: Path, copied: list[str]) -> None:
    if not path.is_file():
        return
    dest = out / path.name
    if dest.exists() and dest.resolve() == path.resolve():
        copied.append(path.name)
        return
    shutil.copy2(path, dest)
    copied.append(path.name)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", required=True, help="reports/<date>/<run-id>")
    ap.add_argument("--state-dir", default="state")
    ap.add_argument("--mode", default="")
    ap.add_argument("--file", action="append", default=[], help="JSON/markdown file to copy in (repeatable)")
    args = ap.parse_args(argv)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    copied: list[str] = []
    for name in args.file:
        copy_in(Path(name), out, copied)

    # [H15] The closing numbers travel with the report files. Written by the runner next to
    # report.json, copied here so the artifact and the committed record carry them without
    # the workflow having to name the file.
    copy_in(Path("run-summary.json"), out, copied)

    alerts: list[str] = []
    try:
        rep = runner.build_report(Path(args.state_dir), 24)
        alerts = list(rep.get("alerts") or [])
        if alerts:
            (out / "alert.md").write_text(runner.report_markdown(rep), encoding="utf-8")
            (out / "alert.json").write_text(json.dumps(rep, indent=2), encoding="utf-8")
            copied += ["alert.md", "alert.json"]
    except Exception as exc:  # noqa: BLE001
        print(f"alert snapshot skipped: {type(exc).__name__}: {exc}")

    meta = {
        "run_id": os.environ.get("GITHUB_RUN_ID", ""),
        "run_number": os.environ.get("GITHUB_RUN_NUMBER", ""),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""),
        "workflow": os.environ.get("GITHUB_WORKFLOW", ""),
        "job": os.environ.get("GITHUB_JOB", ""),
        "event": os.environ.get("GITHUB_EVENT_NAME", ""),
        "mode": args.mode,
        "ref": os.environ.get("GITHUB_REF_NAME", ""),
        "sha": os.environ.get("GITHUB_SHA", ""),
        "written_at": datetime.now(timezone.utc).isoformat(),
        "files": sorted(copied),
        "alert_count": len(alerts),
        "alerts": alerts,
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    copied.append("meta.json")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as fh:
            fh.write(f"dir={out}\n")
            fh.write(f"alerts={len(alerts)}\n")
            fh.write(f"files={len(copied)}\n")

    print(json.dumps({"dir": str(out), "files": sorted(copied), "alerts": len(alerts)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
