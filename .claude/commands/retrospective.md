# Sprint Retrospective

Inspect the process and identify improvements. This ceremony happens after Sprint Review.

## Instructions

### Step 1: Find the Most Recent Sprint

Look for the most recently closed milestone:
```bash
gh api repos/{owner}/{repo}/milestones?state=closed&sort=due_on&direction=desc --jq '.[0]'
```

If no closed milestone, check for an open one (the sprint may still be wrapping up):
```bash
gh api repos/{owner}/{repo}/milestones --jq '.[] | select(.state=="open")'
```

### Step 2: Gather Process Data

Analyze the sprint for process insights:

```bash
# Issues in the sprint
gh issue list --milestone "<milestone>" --state all --json number,title,state,labels,createdAt,closedAt

# PRs and their review cycles
gh pr list --state merged --search "milestone:<milestone>" --json number,title,reviews,comments,additions,deletions

# Check for any issues that were blocked
gh issue list --milestone "<milestone>" --label "status:blocked" --state all --json number,title
```

### Step 3: Analyze the Sprint

Evaluate these dimensions:

#### What Went Well
- Which issues were completed smoothly?
- Were PRs merged with minimal revision?
- Was coordination effective?
- Did the Definition of Done prevent quality issues?

#### What Could Be Improved
- Were there recurring blockers?
- Did any PRs require multiple revision rounds?
- Were estimates accurate (size labels vs actual effort)?
- Was the Sprint Goal too ambitious or too conservative?
- Were there coordination conflicts between agents?

#### Action Items
For each improvement, propose a concrete action:
- **CLAUDE.md changes** — new instructions to prevent recurring issues
- **Template updates** — better issue or PR templates
- **Process changes** — workflow adjustments
- **Tooling** — scripts or automation to reduce friction

### Step 4: Create Retrospective Issue

```bash
gh issue create \
  --title "Sprint N — Retrospective" \
  --label "ceremony" \
  --body "## Sprint Retrospective — Sprint N

**Sprint Goal**: <goal>
**Date**: $(date +%Y-%m-%d)

---

### What Went Well
- <item>
- <item>

### What Could Be Improved
- <item>
- <item>

### Action Items
| Action | Type | Priority |
|--------|------|----------|
| <action> | CLAUDE.md / Template / Process | High/Med/Low |

---

### Metrics
- **Completion rate**: X%
- **PRs merged**: N
- **Avg PR revisions**: N
- **Blockers encountered**: N
- **Sprint Goal met**: Yes/Partial/No

---

### Notes
<Any additional observations>"
```

### Step 5: Apply Immediate Improvements

If any action items can be applied immediately (e.g., CLAUDE.md updates), propose them to the Product Owner for approval.

### Step 6: Transition

Inform the Product Owner:
> "Retrospective is complete. Action items are recorded in the Retrospective issue. Ready to start the next sprint with `/sprintplanning`?"
