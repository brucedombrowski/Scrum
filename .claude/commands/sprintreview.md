# Sprint Review

Inspect the increment and collect Product Owner feedback. This ceremony happens at the end of a sprint.

## Instructions

### Step 1: Find the Active Sprint

```bash
gh api repos/{owner}/{repo}/milestones --jq '.[] | select(.state=="open")'
```

If no active milestone, inform the Product Owner there is no sprint to review.

### Step 2: Gather Sprint Data

Collect metrics from the milestone:

```bash
# Get milestone details
gh api repos/{owner}/{repo}/milestones/<number>

# List completed issues
gh issue list --milestone "<milestone>" --state closed --json number,title,closedAt

# List remaining issues
gh issue list --milestone "<milestone>" --state open --json number,title,labels

# List merged PRs for this sprint
gh pr list --state merged --search "milestone:<milestone>" --json number,title,mergedAt,additions,deletions
```

### Step 3: Compile the Review Report

Create a Sprint Review issue:

```bash
gh issue create \
  --title "Sprint N — Review" \
  --label "ceremony" \
  --milestone "<milestone>" \
  --body "## Sprint Review — Sprint N

**Sprint Goal**: <goal from milestone description>
**Date**: $(date +%Y-%m-%d)

---

### Sprint Goal Assessment

**Goal Met**: Yes / Partially / No
**Explanation**: <why>

---

### Increment Summary

#### Completed Items
| Issue | Title | PR |
|-------|-------|----|
| #X | ... | #XX |

#### Incomplete Items
| Issue | Title | Reason |
|-------|-------|--------|
| #Y | ... | <why not completed> |

---

### Metrics

- **Issues completed**: X of Y
- **Completion rate**: X%
- **PRs merged**: N
- **Lines added**: +N
- **Lines removed**: -N

---

### Product Owner Feedback

_Awaiting feedback from Product Owner_

---

### Decisions

_Record any decisions about incomplete items, backlog changes, or next steps_"
```

### Step 4: Present to Product Owner

Summarize the sprint results and ask:
1. Does the increment meet your expectations?
2. Are there items that should be carried over to the next sprint?
3. Are there new items to add to the backlog based on what was delivered?
4. Any feedback on quality, scope, or direction?

Record the Product Owner's feedback on the Review issue.

### Step 5: Close the Milestone

After the Product Owner accepts (or partially accepts) the increment:

```bash
gh api repos/{owner}/{repo}/milestones/<number> --method PATCH --field state="closed"
```

Move any incomplete issues back to the Product Backlog by removing their milestone assignment, unless the Product Owner wants them carried to the next sprint.

### Step 6: Transition

Inform the Product Owner:
> "Sprint Review is complete. Run `/retrospective` to reflect on the process, then `/sprintplanning` to start the next sprint."
