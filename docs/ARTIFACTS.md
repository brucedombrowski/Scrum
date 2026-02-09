# Artifacts

Scrum artifacts implemented via GitHub primitives.

---

## Overview

| Scrum Artifact | GitHub Implementation | Commitment |
|---------------|----------------------|------------|
| Product Backlog | GitHub Issues | Product Goal |
| Sprint Backlog | Milestone-assigned Issues | Sprint Goal |
| Increment | Merged PRs on `main` | Definition of Done |

Each artifact has an associated **commitment** that provides focus and measures progress.

---

## Product Backlog

### What It Is
The Product Backlog is the ordered list of everything needed to improve the product. It is the single source of requirements.

### GitHub Implementation
- **All open GitHub Issues** in the repository form the Product Backlog
- Issues are created using the provided templates (user story, bug report, spike)
- Issues are prioritized using `priority:*` labels
- Issues are sized using `size:*` labels
- Refined issues are labeled `status:ready`

### Product Goal
The Product Goal is the long-term objective for the product. It is documented in:
- The repository README (high-level vision)
- A pinned issue (detailed product roadmap), if applicable

### Ordering
The Product Owner orders the backlog by priority:
1. `priority:critical` — must be done immediately
2. `priority:high` — should be done this sprint
3. `priority:medium` — should be done soon
4. `priority:low` — nice to have

### Refinement
Backlog items move through these states:
```
New → Refined (sized + acceptance criteria) → Ready (status:ready) → Sprint Backlog
```

Use `/refinement` to move items from New to Ready.

---

## Sprint Backlog

### What It Is
The Sprint Backlog is the set of Product Backlog items selected for the sprint, plus the Sprint Goal and the plan for delivering them.

### GitHub Implementation
- **GitHub Milestone** represents the sprint
- **Milestone description** contains the Sprint Goal
- **Issues assigned to the Milestone** are the Sprint Backlog items
- **Sprint Coordination issue** tracks the execution plan

### Sprint Goal
The Sprint Goal is the single objective for the sprint. It is:
- Defined during Sprint Planning by the Product Owner
- Stored in the Milestone description
- Used to evaluate sprint success during Sprint Review

### Composition
The Sprint Backlog consists of:
1. **Sprint Goal** — Milestone description (the "why")
2. **Selected issues** — Milestone-assigned issues (the "what")
3. **Coordination issue** — execution plan and status (the "how")

### Visibility
Sprint progress is visible through:
- Milestone completion percentage (GitHub shows this natively)
- Issue status within the Milestone (open vs closed)
- Coordination issue comments (detailed status)

### Rules
- The Sprint Backlog is set during Sprint Planning
- Only the Product Owner can add or remove items during the sprint
- Agents do not change the Sprint Backlog without PO approval

---

## Increment

### What It Is
The Increment is the sum of all completed Product Backlog items during a sprint, plus the value of all prior increments.

### GitHub Implementation
- **Merged pull requests on `main`** form the Increment
- Each PR represents a completed backlog item
- The `main` branch always contains the latest Increment

### Definition of Done
Every Increment must meet the Definition of Done. In this framework, the DoD is implemented as the PR template checklist:

- [ ] Code compiles and passes linting
- [ ] All existing tests pass
- [ ] New tests written for new functionality
- [ ] PR description explains the change
- [ ] Linked to the relevant issue
- [ ] Acceptance criteria from the issue are met
- [ ] Documentation updated if needed
- [ ] Reviewed and approved by the Product Owner

See [Definition of Done](DEFINITION_OF_DONE.md) for details.

### Rules
- A PR is not part of the Increment until it is merged to `main`
- The Definition of Done is non-negotiable — no exceptions
- Only the Product Owner can merge PRs (accepting the increment)

---

## Artifact Transparency

All artifacts are transparent by design:

| Artifact | Where to Find It | How to Inspect It |
|----------|------------------|-------------------|
| Product Backlog | `gh issue list --state open` | Read issue titles, labels, and bodies |
| Sprint Backlog | `gh issue list --milestone "<name>"` | Check Milestone in GitHub |
| Sprint Goal | Milestone description | `gh api repos/{owner}/{repo}/milestones` |
| Increment | `main` branch | `gh pr list --state merged` |
| Sprint Progress | Coordination issue | Read comments on the coordination issue |
| Definition of Done | PR template | `.github/PULL_REQUEST_TEMPLATE.md` |

---

## Ceremony Records

Each ceremony creates a GitHub Issue as its record:

| Ceremony | Issue Title Pattern | Label |
|----------|-------------------|-------|
| Sprint Planning | "Sprint N — Planning Record" | `ceremony` |
| Sprint Coordination | "Sprint N — Coordination" | `ceremony`, `sprint:active` |
| Sprint Review | "Sprint N — Review" | `ceremony` |
| Sprint Retrospective | "Sprint N — Retrospective" | `ceremony` |

These issues provide a complete history of the project's sprint lifecycle.
