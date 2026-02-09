# Daily Scrum

Post a status update on the Sprint Coordination issue.

## Instructions

### Step 1: Find the Coordination Issue

```bash
gh issue list --label "ceremony,sprint:active" --state open --json number,title --limit 5
```

If no coordination issue is found, inform the Product Owner that no sprint is active.

### Step 2: Read Current State

Read the coordination issue to understand:
- What you were working on
- What other agents have posted
- Any blockers reported

Also check your current branch and any open PRs:
```bash
git branch --show-current
gh pr list --author @me --state open --json number,title,url
```

### Step 3: Post Status Update

Post a comment on the coordination issue:

```bash
gh issue comment <coordination-issue-number> --body "## Daily Scrum — $(date +%Y-%m-%d)

**Working on**: #<issue-number> — <issue title>
**Branch**: \`<branch-name>\`
**Progress**: <what has been accomplished since last update>
**Blockers**: <any impediments, or 'None'>
**Next**: <what will be done next>
**Open PRs**: <list any open PRs, or 'None'>"
```

### Step 4: Check for Blockers

Review the coordination issue for blockers reported by other agents. If any affect your work, flag them to the Product Owner.

### Step 5: Resume Work

After posting the status update, resume your current work or ask the Product Owner for direction.
