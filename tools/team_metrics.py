#!/usr/bin/env python3
"""team_metrics: free, local metrics for an AI dev team (cost in, output out).

Cost side: Claude Code already writes every message's model and token usage to
~/.claude/projects/<project>/<session>.jsonl, and each helper agent's run to
<session>/subagents/agent-*.jsonl (+ .meta.json with its description and parent).
Local-model calls are appended by our own tools to LOCAL_LOG (JSON lines).
Output side: merged PRs, closed issues and reverts come from GitHub via `gh`.

Writes three CSVs into OUT_DIR (default ~/Documents/Metrics), rebuilt each run:
  usage.csv   one row per agent run (session or helper): tokens by model
  output.csv  one row per repo per day: PRs merged, issues closed, reverts
  daily.csv   per day: Claude tokens by model, local-model calls, team output

No content is read or stored, only counts, model names and agent descriptions.
Usage:  python3 team_metrics.py [--since 2026-12-01] [--repos owner/a owner/b]
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
OUT_DIR = Path.home() / "Documents" / "Metrics"
LOCAL_LOG = OUT_DIR / "local-model.jsonl"
TOKEN_KEYS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")


def scan_transcript(path: Path, since: str):
    """Sum token usage per (day, model) in one transcript, skipping synthetic rows."""
    sums = defaultdict(lambda: defaultdict(int))
    try:
        fh = path.open(encoding="utf-8", errors="ignore")
    except OSError:
        return sums
    with fh:
        for line in fh:
            if '"usage"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message")
            if not isinstance(m, dict) or not m.get("usage"):
                continue
            model = m.get("model") or "?"
            day = (d.get("timestamp") or "")[:10]
            if model == "<synthetic>" or day < since:
                continue
            row = sums[(day, model)]
            for k in TOKEN_KEYS:
                row[k] += int(m["usage"].get(k) or 0)
            row["messages"] += 1
    return sums


def collect_usage(since: str):
    rows = []
    for proj in sorted(p for p in PROJECTS.iterdir() if p.is_dir()):
        for t in proj.glob("*.jsonl"):
            if t.stat().st_mtime < datetime.fromisoformat(since).timestamp():
                continue
            for (day, model), s in scan_transcript(t, since).items():
                rows.append(dict(day=day, project=proj.name, session=t.stem, agent="main",
                                 parent="", description="", model=model, **s))
        for t in proj.glob("*/subagents/agent-*.jsonl"):
            if t.stat().st_mtime < datetime.fromisoformat(since).timestamp():
                continue
            meta = {}
            mp = t.with_suffix(".meta.json")
            if mp.exists():
                try:
                    meta = json.loads(mp.read_text())
                except ValueError:
                    pass
            for (day, model), s in scan_transcript(t, since).items():
                rows.append(dict(day=day, project=proj.name, session=t.parent.parent.name,
                                 agent=t.stem.removeprefix("agent-"), parent=meta.get("parentAgentId") or "main",
                                 description=meta.get("description", ""), model=model, **s))
    return rows


def gh_json(args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else []


def collect_output(repos, since: str):
    out = defaultdict(lambda: dict(prs_merged=0, reverts=0, issues_closed=0, lines_changed=0))
    for repo in repos:
        for pr in gh_json(["pr", "list", "-R", repo, "--state", "merged", "--limit", "1000",
                           "--search", f"merged:>={since}", "--json", "mergedAt,title,additions,deletions"]):
            k = (pr["mergedAt"][:10], repo)
            out[k]["prs_merged"] += 1
            out[k]["lines_changed"] += pr["additions"] + pr["deletions"]
            if pr["title"].lower().startswith("revert"):
                out[k]["reverts"] += 1
        for iss in gh_json(["issue", "list", "-R", repo, "--state", "closed", "--limit", "1000",
                            "--search", f"closed:>={since}", "--json", "closedAt"]):
            out[(iss["closedAt"][:10], repo)]["issues_closed"] += 1
    return [dict(day=d, repo=r, **v) for (d, r), v in sorted(out.items())]


def collect_local(since: str):
    per_day = defaultdict(lambda: dict(local_calls=0, local_output_tokens=0, local_seconds=0, local_passed=0))
    if LOCAL_LOG.exists():
        for line in LOCAL_LOG.read_text().splitlines():
            try:
                d = json.loads(line)
            except ValueError:
                continue
            day = d.get("ts", "")[:10]
            if day < since:
                continue
            p = per_day[day]
            p["local_calls"] += 1
            p["local_output_tokens"] += int(d.get("output_tokens", 0))
            p["local_seconds"] += int(d.get("seconds", 0))
            p["local_passed"] += 1 if d.get("passed") else 0
    return per_day


def write_csv(path: Path, rows):
    if not rows:
        return
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default=(date.today() - timedelta(days=30)).isoformat())
    ap.add_argument("--repos", nargs="*", default=[])
    ap.add_argument("--out", default=str(OUT_DIR))
    a = ap.parse_args(argv)
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    usage = collect_usage(a.since)
    output = collect_output(a.repos, a.since)
    local = collect_local(a.since)
    write_csv(out_dir / "usage.csv", usage)
    write_csv(out_dir / "output.csv", output)

    daily = defaultdict(lambda: defaultdict(int))
    for r in usage:
        d = daily[r["day"]]
        fam = r["model"].replace("claude-", "").split("-")[0]
        d[f"{fam}_output_tokens"] += r["output_tokens"]
        d[f"{fam}_billed_input_tokens"] += r["input_tokens"] + r["cache_creation_input_tokens"]
        d[f"{fam}_cache_read_tokens"] += r["cache_read_input_tokens"]
        d["agent_runs"] += 1 if r["agent"] != "main" else 0
    for r in output:
        for k in ("prs_merged", "issues_closed", "reverts"):
            daily[r["day"]][k] += r[k]
    for day, v in local.items():
        daily[day].update(v)
    write_csv(out_dir / "daily.csv", [dict(day=d, **v) for d, v in sorted(daily.items())])
    print(f"usage rows {len(usage)}, output rows {len(output)}, days {len(daily)} -> {out_dir}")


if __name__ == "__main__":
    main()
