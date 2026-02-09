# Events (Ceremonies)

Detailed procedures, inputs, and outputs for each Scrum event.

---

## Overview

| Event | Slash Command | When | Participants |
|-------|--------------|------|-------------|
| Sprint Planning | `/sprintplanning` | Start of sprint | PO + Scrum Master |
| Sprint Execution | `/beginsprint` | After planning | Developers |
| Daily Scrum | `/dailyscrum` | Start of session / before PR | All agents |
| Sprint Review | `/sprintreview` | End of sprint | PO + Scrum Master |
| Sprint Retrospective | `/retrospective` | After review | All agents + PO (optional) |
| Backlog Refinement | `/refinement` | Anytime | PO + Developers |

---

## Sprint Planning

### Purpose
Select Product Backlog items for the sprint and define the Sprint Goal.

### Inputs
- Prioritized Product Backlog (GitHub Issues)
- Previous Retrospective action items
- Product Owner's stated goal

### Procedure
1. Check for active sprint (warn if one exists)
2. Read and present the Product Backlog
3. Product Owner states the Sprint Goal
4. Agent proposes Sprint Backlog items (recommend 3-5)
5. Product Owner approves or adjusts
6. Create GitHub Milestone with Sprint Goal
7. Assign issues to Milestone
8. Create Sprint Coordination issue
9. Create Sprint Planning record issue

### Outputs
- GitHub Milestone (Sprint Backlog with Sprint Goal)
- Sprint Coordination issue (coordination thread)
- Sprint Planning issue (ceremony record)

### Key Rules
- The Product Owner has final say on Sprint Goal and backlog selection
- Recommend 3-5 well-defined issues per sprint
- All selected issues should have acceptance criteria
- Unrefined issues should go through `/refinement` first

---

## Sprint Execution

### Purpose
Begin working on Sprint Backlog items.

### Inputs
- Active Milestone with assigned issues
- Sprint Coordination issue

### Procedure
1. Verify active sprint exists
2. Read coordination issue for context
3. List available (unclaimed) backlog items
4. Post sprint kickoff on coordination issue
5. Begin claiming and implementing issues

### Outputs
- Sprint kickoff comment on coordination issue
- Active work on Sprint Backlog items

---

## Daily Scrum

### Purpose
Inspect progress toward the Sprint Goal and identify blockers.

### Inputs
- Current work state (branch, open PRs)
- Sprint Coordination issue history

### Procedure
1. Find the active Sprint Coordination issue
2. Read current state from coordination issue
3. Post structured status update:
   - **Working on**: Current issue and branch
   - **Progress**: What's done since last update
   - **Blockers**: Any impediments
   - **Next**: What comes next
   - **Open PRs**: Any pending pull requests
4. Check for blockers from other agents
5. Resume work

### Outputs
- Status comment on coordination issue

### Key Rules
- Run at the start of each session
- Run before creating a pull request
- Post blockers immediately — don't wait for Daily Scrum
- Keep updates concise and structured

---

## Sprint Review

### Purpose
Inspect the Increment and collect Product Owner feedback.

### Inputs
- Active Milestone with completed/remaining issues
- Merged pull requests
- Sprint Goal

### Procedure
1. Gather sprint data (completed issues, remaining issues, merged PRs)
2. Compile metrics (completion rate, PRs merged, lines changed)
3. Assess Sprint Goal completion
4. Create Sprint Review issue with full report
5. Present to Product Owner for feedback
6. Record feedback on the Review issue
7. Close the Milestone
8. Handle incomplete items (carry over or return to backlog)

### Outputs
- Sprint Review issue (metrics, assessment, feedback)
- Closed Milestone
- Incomplete items returned to backlog or carried to next sprint

### Key Rules
- Only the Product Owner can accept the increment
- All metrics should be factual (pulled from GitHub data)
- Incomplete items need explicit disposition from the PO

---

## Sprint Retrospective

### Purpose
Inspect the process and identify improvements for the next sprint.

### Inputs
- Completed sprint data
- Sprint Review feedback
- Process observations

### Procedure
1. Analyze the sprint across three dimensions:
   - **What went well** — successful patterns to continue
   - **What could be improved** — friction, waste, or failures
   - **Action items** — concrete changes for next sprint
2. Examine quantitative patterns:
   - PR revision counts (high revisions = unclear requirements or quality issues)
   - Blocker frequency (recurring blockers = systemic problems)
   - Estimate accuracy (consistently wrong = refinement process needs work)
3. Create Retrospective issue with findings
4. Propose immediate improvements (CLAUDE.md changes, template updates)
5. Get PO approval for process changes

### Outputs
- Sprint Retrospective issue (analysis, action items)
- Proposed CLAUDE.md or workflow changes

### Key Rules
- Focus on process, not people
- Action items must be concrete and actionable
- Apply improvements before starting the next sprint
- Track whether previous action items were effective

---

## Backlog Refinement

### Purpose
Prepare Product Backlog items for future sprints by sizing, clarifying, and decomposing them.

### Inputs
- Unrefined Product Backlog items
- Product Owner availability for clarification

### Procedure
1. Identify unrefined items (missing size labels or `status:ready`)
2. For each item, evaluate:
   - **Clarity**: Are acceptance criteria clear and testable?
   - **Size**: S / M / L / XL estimate
   - **Dependencies**: What must come first?
   - **Decomposition**: Should large items be split?
3. Present findings to Product Owner
4. Apply size labels and `status:ready` after approval
5. Create sub-issues for decomposed items

### Outputs
- Updated issues with size labels and `status:ready`
- New sub-issues for decomposed items
- Questions surfaced for Product Owner

### Key Rules
- Refinement is ongoing — not a one-time event
- Only the Product Owner can set priorities
- XL items should always be decomposed
- Items need acceptance criteria before they can be `status:ready`
