# Begin Sprint

Start executing the current sprint. This transitions from planning to execution.

## Instructions

### Step 1: Verify Sprint Exists

Find the active milestone:
```bash
gh api repos/{owner}/{repo}/milestones --jq '.[] | select(.state=="open")'
```

If no active milestone exists, tell the Product Owner to run `/sprintplanning` first.

### Step 2: Read Sprint Context

1. Get the Sprint Goal from the milestone description
2. Find the Sprint Coordination issue:
```bash
gh issue list --label "ceremony,sprint:active" --state open --json number,title,body --limit 5
```
3. Read the coordination issue to understand current state

### Step 3: List Available Work

List Sprint Backlog items that are not yet claimed:
```bash
gh issue list --milestone "<milestone-name>" --state open --json number,title,assignees,labels
```

Show the Product Owner which items are:
- **Unclaimed** — ready to be worked on
- **In progress** — already claimed by an agent
- **Done** — completed (closed issues)

### Step 4: Post Sprint Kickoff

Post a comment on the coordination issue:
```
## Sprint Started — [Date]

The sprint is now active.

**Sprint Goal**: <goal>
**Backlog Items**: <count> items
**Status**: Execution phase

Agents: claim issues using `/claim` and post status updates here.
```

### Step 5: Offer Next Steps

Ask the Product Owner:
> "The sprint is active. Would you like me to:"
> 1. "Claim and start working on an issue (`/claim #N`)"
> 2. "Show the Sprint Backlog in detail"
> 3. "Something else"
