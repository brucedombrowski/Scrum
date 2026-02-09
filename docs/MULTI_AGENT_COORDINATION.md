# Multi-Agent Coordination

How to prevent conflicts and coordinate work when multiple Claude Code agents work concurrently.

---

## The Problem

When multiple agents work on the same codebase simultaneously:
- Two agents may modify the same file
- Agents may implement overlapping functionality
- One agent's changes may break another's assumptions
- Merge conflicts accumulate
- Without coordination, agents duplicate or contradict each other's work

---

## The Solution: Coordination via GitHub

All coordination happens through GitHub. There is no shared memory, no direct agent-to-agent communication, and no external coordination service. GitHub Issues and comments are the only coordination mechanism.

---

## The Sprint Coordination Issue

Every active sprint has a **Sprint Coordination issue**. This is the "war room" for the sprint.

### What Gets Posted

| Event | Comment Format |
|-------|---------------|
| **Issue claimed** | "Claiming #42 — implementing user login on `feat/42-user-login`" |
| **Status update** | Daily Scrum format (working on, progress, blockers, next) |
| **Blocker** | "BLOCKED: Need API schema from #43 before I can proceed with #42" |
| **PR submitted** | "PR #50 submitted for #42 — ready for review" |
| **Issue completed** | "Issue #42 Done — PR #50 merged" |
| **Conflict warning** | "WARNING: I'm modifying `src/auth.ts` — if anyone else is touching this file, coordinate first" |

### How Agents Use It

**At session start**:
1. Find the coordination issue: `gh issue list --label "ceremony,sprint:active" --state open`
2. Read all comments to understand current sprint state
3. Identify unclaimed issues and potential conflicts
4. Post a Daily Scrum update

**Before claiming an issue**:
1. Read the coordination issue to check for existing claims
2. Check if any file overlaps exist with claimed issues
3. Claim the issue by posting on the coordination thread
4. Create the feature branch

**During work**:
1. Post status updates regularly
2. Flag blockers immediately
3. Warn about file modifications that might conflict

**After completing work**:
1. Post that the PR is submitted
2. Post when the issue is closed

---

## Conflict Prevention Rules

### Rule 1: One Issue Per Agent
Each agent works on exactly one issue at a time. No multitasking, no parallel issue work.

**Why**: Agents are stateless. Context switching between issues within a session leads to mistakes. Focus on one issue, complete it, then move to the next.

### Rule 2: Claim Before Work
Always claim an issue through the coordination issue before starting work. The claim includes:
- Issue number and title
- Branch name
- Your role

**Why**: This prevents two agents from starting work on the same issue.

### Rule 3: Check Before Claim
Before claiming, read the coordination issue to verify:
- The issue is not already claimed
- No one else is working on overlapping files
- There are no blocking dependencies

**Why**: Agents cannot communicate in real-time. The coordination issue is the only way to know what others are doing.

### Rule 4: Small, Focused PRs
One PR per issue. The PR should change only what's necessary for that issue.

**Why**: Small PRs reduce the surface area for conflicts. A PR that changes 3 files is less likely to conflict than one that changes 30.

### Rule 5: Rebase Before PR
Always rebase on `main` before creating a pull request.

**Why**: This catches conflicts early. If your changes conflict with a recently merged PR, you resolve them before submission rather than during review.

### Rule 6: No Direct Main Commits
All changes go through pull requests. The only exception is the `/hotfix` command, which still uses a PR.

**Why**: PRs provide an inspection point. Direct commits bypass the Definition of Done.

---

## File Overlap Strategy

When two issues might touch the same files:

### Prevention
- During Sprint Planning, identify potential overlaps
- Assign overlapping issues to the same agent when possible
- If different agents must touch the same files, order the issues (one blocks the other)

### Detection
- Agents post which files they're modifying on the coordination issue
- Before claiming, check if another agent is working on related files
- Use the coordination issue to coordinate merge order

### Resolution
- The first PR to merge "wins" — subsequent agents rebase on the updated `main`
- If conflicts are substantial, the blocked agent posts on the coordination issue and waits
- The Product Owner can re-assign or re-order issues to resolve persistent conflicts

---

## Session Recovery

When an agent starts a new session during an active sprint:

```bash
# 1. Find the active sprint
gh api repos/{owner}/{repo}/milestones --jq '.[] | select(.state=="open")'

# 2. Find the coordination issue
gh issue list --label "ceremony,sprint:active" --state open

# 3. Read coordination history
gh issue view <number> --comments

# 4. Check for your assigned work
gh issue list --milestone "<milestone>" --assignee @me --state open

# 5. Check for open PRs
gh pr list --author @me --state open

# 6. Resume work or claim a new issue
```

This sequence reconstructs full sprint context from GitHub state alone. No persistent agent memory is needed.

---

## Scaling Considerations

### 2-3 Agents
The coordination issue is sufficient. File overlaps are rare with 3-5 sprint backlog items.

### 4-6 Agents
Consider:
- More granular issue decomposition (more issues, each touching fewer files)
- Explicit file ownership posted on the coordination issue
- A dedicated Scrum Master agent to monitor for conflicts

### 7+ Agents
At this scale, consider:
- Multiple coordination threads (one per feature area)
- Smaller sprints with tighter scope
- The Scrum Master agent becomes essential
- May need to split into multiple Scrum teams working on separate areas
