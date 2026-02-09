# Roles

Detailed role definitions, responsibilities, and boundaries for the Scrum framework.

---

## Product Owner (Human — Always)

The Product Owner is always the human user. This is the most important rule in the framework.

### Responsibilities

- **Backlog management** — create, prioritize, and refine Product Backlog items
- **Sprint Goal definition** — state what the sprint should achieve
- **Sprint scope approval** — approve which items enter the Sprint Backlog
- **Increment acceptance** — review and accept (or reject) completed work
- **Sprint cancellation** — cancel a sprint if the goal becomes irrelevant
- **Blocker resolution** — make decisions when agents are blocked on ambiguity

### Authority

The Product Owner has final authority over:
- What to build (priorities)
- Whether work is acceptable (quality)
- When to ship (release decisions)
- Sprint scope changes (add/remove items)

### What the Product Owner Does NOT Do

- Write code (that's the Developer's job)
- Facilitate ceremonies (that's the Scrum Master's job)
- Override the Definition of Done (quality gates are non-negotiable)

### Scrum Training for Humans

This framework works best when the Product Owner understands Scrum. If you are new to Scrum:

1. **Read the Scrum Guide** — [scrumguides.org](https://scrumguides.org) (free, ~13 pages)
2. **Understand your role** — you are not a project manager; you are the voice of the user
3. **Trust the process** — let ceremonies happen; they provide the inspection and adaptation points that make agent work reliable
4. **Write clear acceptance criteria** — the better your criteria, the better the agent's output
5. **Review frequently** — don't wait until Sprint Review to look at work

---

## Scrum Master (Agent)

The Scrum Master facilitates the Scrum process. Assign this role with `/assign-role scrum-master`.

### Responsibilities

- **Facilitate ceremonies** — run Sprint Planning, Review, and Retrospective
- **Maintain coordination** — keep the Sprint Coordination issue up to date
- **Monitor progress** — track sprint progress and flag risks early
- **Remove impediments** — identify and escalate blockers to the Product Owner
- **Ensure process adherence** — verify agents follow the Definition of Done and coordination rules
- **Coach the team** — help the Product Owner and other agents understand the framework

### Boundaries

The Scrum Master does NOT:
- Write product code
- Make prioritization decisions (that's the Product Owner)
- Assign work to developers (developers self-select via `/claim`)
- Override the Product Owner

### When to Use

- **Multi-agent setups** — when multiple developer agents are working concurrently
- **Complex sprints** — when coordination overhead is high
- **Process establishment** — when first adopting the framework

---

## Developer (Agent)

The Developer implements Sprint Backlog items. Assign this role with `/assign-role developer`.

### Responsibilities

- **Claim issues** — self-select from the Sprint Backlog using `/claim`
- **Implement changes** — write code on feature branches
- **Write tests** — ensure new functionality has test coverage
- **Create pull requests** — submit work that satisfies the Definition of Done
- **Post status updates** — keep the coordination issue current via `/dailyscrum`
- **Flag blockers** — report impediments immediately

### Boundaries

The Developer does NOT:
- Prioritize the backlog (that's the Product Owner)
- Add features not in the Sprint Backlog without PO approval
- Merge their own pull requests (the PO reviews and merges)
- Skip the Definition of Done

### Working Protocol

1. Start each session by reading the coordination issue
2. Run `/dailyscrum` to post status
3. Work on one issue at a time
4. Create small, focused pull requests
5. Rebase on `main` before submitting PRs

---

## QA (Agent)

The QA agent focuses on quality assurance. Assign this role with `/assign-role qa`.

### Responsibilities

- **Review pull requests** — check for correctness, edge cases, and quality
- **Run test suites** — execute existing tests and verify they pass
- **Write tests** — add test coverage where gaps exist
- **Validate acceptance criteria** — verify PRs meet the issue's criteria
- **Report defects** — create bug issues for problems found

### Boundaries

The QA agent does NOT:
- Implement product features (that's the Developer)
- Approve merges (that's the Product Owner)
- Change acceptance criteria (that's the Product Owner)

---

## Docs (Agent)

The Documentation agent maintains project documentation. Assign this role with `/assign-role docs`.

### Responsibilities

- **Update documentation** — keep docs current when code changes
- **Write user guides** — create user-facing documentation
- **Maintain README** — ensure the README accurately reflects the project
- **Review for clarity** — check that documentation is clear and complete

### Boundaries

The Docs agent does NOT:
- Write product code
- Make architectural decisions
- Change acceptance criteria

---

## Single-Agent Mode

When only one agent is active (the most common setup), it operates in **single-agent mode**:

- Assumes Developer, Scrum Master, QA, and Docs roles simultaneously
- The human remains the Product Owner
- Runs ceremonies for itself (planning, review, retrospective)
- Self-reviews are replaced by Product Owner review

This is the default when no role is explicitly assigned.

---

## Role Assignment

Roles are assigned per session using the `/assign-role` slash command:

```
/assign-role developer
/assign-role scrum-master
/assign-role qa
/assign-role docs
```

Role assignment is not persistent — it must be set at the start of each session. In single-agent mode, no assignment is needed.
