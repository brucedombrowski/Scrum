# Team metrics

`tools/team_metrics.py` measures an AI dev team for free: the cost going in against the output coming out. Use it to see whether a process change (more helper agents, a local junior model, a cheaper model) helped or hurt.

- **Cost:** Claude Code already logs each message's model and token use, both for the main session and for every helper agent (`~/.claude/projects/...`). The script sums them by day, model and agent.
- **Local model:** tools that call a local model append one JSON line per call to `~/Documents/Metrics/local-model.jsonl` with `ts`, `model`, `output_tokens`, `seconds` and `passed`.
- **Output:** PRs merged, reverts and issues closed per repo per day, from GitHub through `gh`.

```bash
python3 tools/team_metrics.py --since 2026-12-01 --repos owner/repo-a owner/repo-b
```

Writes `usage.csv`, `output.csv` and `daily.csv` to `~/Documents/Metrics`. The files hold counts, model names and agent descriptions only, never content. Keep that folder out of git.
