# Claim Issue

Claim a GitHub issue and create a feature branch to begin work.

## Arguments

$ARGUMENTS — The issue number to claim (e.g., `42` or `#42`)

## Instructions

### Step 1: Validate the Issue

Parse the issue number from $ARGUMENTS (strip any `#` prefix).

```bash
gh issue view <number> --json number,title,state,milestone,assignees,labels,body
```

Verify:
- The issue is **open**
- The issue is assigned to the **active milestone** (sprint backlog)
- The issue is **not already assigned** to another agent

If any check fails, inform the user and suggest alternatives.

### Step 2: Check Coordination Issue

Find and read the Sprint Coordination issue to ensure no other agent has claimed this issue:

```bash
gh issue list --label "ceremony,sprint:active" --state open --json number,title --limit 5
```

Read the coordination issue comments to check for existing claims on this issue.

### Step 3: Assign the Issue

```bash
gh issue edit <number> --add-label "status:in-progress"
```

### Step 4: Create Feature Branch

Generate a branch name from the issue number and title:

```bash
# Ensure we're on latest main
git checkout main
git pull origin main

# Create feature branch
git checkout -b feat/<number>-<slug>
```

The slug should be a lowercase, hyphenated version of the issue title (max 50 chars).

### Step 5: Post on Coordination Issue

Announce the claim on the Sprint Coordination issue:

```bash
gh issue comment <coordination-issue-number> --body "## Issue Claimed

**Agent**: Developer
**Issue**: #<number> — <title>
**Branch**: \`feat/<number>-<slug>\`
**Started**: $(date +%Y-%m-%d)

Beginning implementation."
```

### Step 6: Begin Work

Confirm to the user:
1. Issue claimed: #<number> — <title>
2. Branch created: `feat/<number>-<slug>`
3. Ready to implement

Then read the issue's acceptance criteria and begin implementation.
