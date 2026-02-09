# Sprint Planning

Facilitate the Sprint Planning ceremony. This is the start of a new sprint.

## Instructions

### Step 1: Check for Active Sprint

```bash
gh api repos/{owner}/{repo}/milestones --jq '.[] | select(.state=="open")'
```

If there is an active (open) milestone, warn the Product Owner that a sprint is already in progress. Ask if they want to:
- Continue the current sprint
- Cancel the current sprint and start a new one
- Close the current sprint (run `/sprintreview` first)

### Step 2: Read the Product Backlog

```bash
gh issue list --state open --label "status:ready" --json number,title,labels,body --limit 50
```

Also check for any unrefined issues:
```bash
gh issue list --state open --json number,title,labels,body --limit 50
```

### Step 3: Present the Backlog

Present the backlog items to the Product Owner, organized by priority:
1. **Critical** items first
2. **High** priority next
3. **Medium** and **Low** after

For each item, show: number, title, size estimate (if labeled), and a one-line summary.

### Step 4: Define the Sprint Goal

Ask the Product Owner:
> "What is the goal for this sprint? What should be true when this sprint is complete?"

The Sprint Goal should be:
- **Specific** — clear and unambiguous
- **Measurable** — you can tell when it's achieved
- **Achievable** — the selected items can accomplish it

### Step 5: Select Sprint Backlog Items

Based on the Sprint Goal, propose which issues to include. Recommend 3-5 well-defined issues. The Product Owner approves, adjusts, or overrides your selection.

### Step 6: Create the Milestone

```bash
gh api repos/{owner}/{repo}/milestones --method POST \
  --field title="Sprint N — <Sprint Goal Summary>" \
  --field description="**Sprint Goal**: <Full Sprint Goal>" \
  --field state="open"
```

### Step 7: Assign Issues to Milestone

For each selected issue:
```bash
gh issue edit <number> --milestone "Sprint N — <Sprint Goal Summary>"
```

### Step 8: Create Sprint Coordination Issue

Create a coordination issue using the sprint-coordination template:
```bash
gh issue create \
  --title "Sprint N — Coordination" \
  --label "ceremony,sprint:active" \
  --milestone "Sprint N — <Sprint Goal Summary>" \
  --body "## Sprint Coordination Thread

**Sprint Goal**: <Sprint Goal>
**Milestone**: Sprint N
**Backlog Items**: #X, #Y, #Z

---

### How to Use This Issue
- Agents post claims, status updates, and blockers as comments
- Read this issue at the start of every session to recover context
- This is the single source of truth for sprint coordination

---

### Sprint Backlog
| Issue | Title | Size | Status |
|-------|-------|------|--------|
| #X | ... | S/M/L | Ready |
| #Y | ... | S/M/L | Ready |
| #Z | ... | S/M/L | Ready |"
```

### Step 9: Create Sprint Planning Record

Create a planning ceremony issue:
```bash
gh issue create \
  --title "Sprint N — Planning Record" \
  --label "ceremony" \
  --milestone "Sprint N — <Sprint Goal Summary>" \
  --body "## Sprint Planning Record

**Date**: $(date +%Y-%m-%d)
**Sprint Goal**: <Sprint Goal>
**Selected Items**: #X, #Y, #Z
**Participants**: Product Owner (human), <agent role>

### Decisions
<Record any decisions made during planning>

### Notes
<Any relevant context>"
```

### Step 10: Confirm

Summarize for the Product Owner:
1. Sprint Goal
2. Sprint Backlog items (with links)
3. Milestone name
4. Coordination issue link

Ask: "Sprint Planning is complete. Ready to begin the sprint with `/beginsprint`?"
