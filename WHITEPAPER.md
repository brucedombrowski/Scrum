# Implementing Scrum with AI Agents: A Framework for Claude Code

**Version 1.0** | **February 2026**

---

## Abstract

Scrum is the most widely adopted agile framework in software development, yet its application has been limited to human teams. This paper presents a complete framework for implementing Scrum with AI coding agents — specifically Claude Code — demonstrating that the core principles of Scrum translate naturally to agent-based development when key adaptations are made. The most significant adaptation is replacing time-boxed sprints with **goal-boxed sprints**, where work sessions are defined by their Sprint Goal rather than a calendar duration. We show how GitHub Issues serve as persistent memory for stateless agents, how ceremonies map to slash commands, and how the human user fulfills the essential Product Owner role. The accompanying open-source framework provides everything needed to adopt this approach in any repository.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Why Scrum Works for AI Agents](#2-why-scrum-works-for-ai-agents)
3. [Theoretical Foundation](#3-theoretical-foundation)
4. [Framework Architecture](#4-framework-architecture)
5. [Goal-Boxed Sprints](#5-goal-boxed-sprints)
6. [Multi-Agent Coordination](#6-multi-agent-coordination)
7. [Ceremonies in Practice](#7-ceremonies-in-practice)
8. [Adoption Guide](#8-adoption-guide)
9. [Lessons Learned](#9-lessons-learned)
10. [Conclusion](#10-conclusion)

---

## 1. Introduction

Software development with AI coding agents is no longer theoretical. Tools like Claude Code can read codebases, write implementations, run tests, create pull requests, and manage GitHub issues autonomously. As these agents take on more complex work — spanning multiple files, multiple sessions, and even multiple agents working concurrently — the need for a structured development process becomes unavoidable.

Without structure, agent-based development degrades quickly:

- **Context is lost** between sessions because agents have no persistent memory
- **Work conflicts** arise when multiple agents modify the same code
- **Scope creeps** unchecked because there is no agreed-upon goal boundary
- **Quality suffers** because there is no consistent definition of "done"
- **The human loses visibility** into what was done, why, and what comes next

These are exactly the problems Scrum was designed to solve for human teams. The question is whether Scrum's principles — empiricism, self-organization, iterative delivery — can work when the "developers" are AI agents.

This paper argues that they can, with one critical adaptation: **replacing time-boxed sprints with goal-boxed sprints**. The result is a framework that gives AI agents the structure they need while keeping the human firmly in control as Product Owner.

### What This Paper Is Not

This is not a general treatise on AI and agile methodology. It is a practical framework, battle-tested across multiple repositories, for using Scrum to organize Claude Code agent work sessions. Every concept maps to a concrete implementation — a slash command, a GitHub template, a configuration file.

---

## 2. Why Scrum Works for AI Agents

### 2.1 The Empiricism Match

Scrum is built on empiricism: decisions are based on observation and experimentation rather than prediction. This aligns perfectly with AI agent development, where:

- **Agent behavior is probabilistic** — you cannot predict exactly what an agent will produce
- **Inspection is essential** — human review of agent output is non-negotiable
- **Adaptation is constant** — prompts, instructions, and constraints evolve with experience

The three pillars of empirical process control map directly:

| Pillar | Human Team | AI Agent Team |
|--------|-----------|---------------|
| **Transparency** | Stand-ups, boards, demos | Coordination issues, PR descriptions, status comments |
| **Inspection** | Sprint Review, code review | PR review, Sprint Review ceremony, test results |
| **Adaptation** | Retrospective, backlog refinement | Retrospective ceremony, CLAUDE.md updates |

### 2.2 The Persistent Memory Problem

The most fundamental challenge with AI coding agents is **statelessness**. When a Claude Code session ends, all context is lost. The next session starts from zero. This creates problems that Scrum's artifacts solve naturally:

| Problem | Scrum Solution |
|---------|---------------|
| "What was I working on?" | Sprint Backlog (GitHub Milestone) |
| "What's the current goal?" | Sprint Goal (Milestone description) |
| "What did other agents do?" | Sprint Coordination Issue (comment thread) |
| "What's left to do?" | Product Backlog (GitHub Issues) |
| "What's already done?" | Increment (merged PRs on `main`) |

GitHub becomes the agent's persistent memory. Every decision, every status update, every piece of context is captured in issues, comments, and pull requests.

### 2.3 The Product Owner Imperative

In traditional Scrum, the Product Owner is "one person, not a committee." For AI agent teams, this principle is even more critical. The human user **must** be the Product Owner because:

1. **Only humans understand business value** — agents can implement features but cannot determine which features matter
2. **Only humans can accept the increment** — an agent cannot decide whether the product meets user needs
3. **Only humans should authorize scope changes** — agents must not expand or contract sprint scope autonomously
4. **Trust requires human oversight** — the Product Owner provides the accountability that makes agent autonomy safe

This is not a limitation — it is a feature. The human-as-Product-Owner pattern ensures that AI agents amplify human intent rather than replacing human judgment.

---

## 3. Theoretical Foundation

### 3.1 Mapping the Scrum Guide

The 2020 Scrum Guide defines Scrum through three categories: **Roles** (now called "accountabilities"), **Events**, and **Artifacts**. Each maps to a Claude Agent equivalent.

#### Roles / Accountabilities

| Scrum Role | Claude Agent Equivalent | Rationale |
|-----------|------------------------|-----------|
| **Product Owner** | Human user (always) | Only humans understand value and can accept work |
| **Scrum Master** | Orchestrator agent | Facilitates ceremonies, removes impediments, ensures process adherence |
| **Developers** | Worker agents | Execute Sprint Backlog items, create the Increment |

The Scrum Master role is held by a Claude Code agent running with the `scrum-master` identity. This agent does not write product code — it facilitates planning, tracks sprint progress, and coordinates other agents. In single-agent setups, one agent assumes both Developer and Scrum Master responsibilities.

#### Events

| Scrum Event | Claude Agent Equivalent | Implementation |
|------------|------------------------|----------------|
| **Sprint** | Goal-boxed work session | GitHub Milestone with Sprint Goal |
| **Sprint Planning** | `/sprintplanning` command | Selects backlog items, sets Sprint Goal, creates Milestone |
| **Daily Scrum** | `/dailyscrum` command | Status comment on coordination issue |
| **Sprint Review** | `/sprintreview` command | Inspect increment, report metrics, collect PO feedback |
| **Sprint Retrospective** | `/retrospective` command | Inspect process, identify improvements |
| **Backlog Refinement** | `/refinement` command | Size, decompose, and prioritize backlog items |

#### Artifacts

| Scrum Artifact | Claude Agent Equivalent | Implementation |
|---------------|------------------------|----------------|
| **Product Backlog** | GitHub Issues | All open issues in the repository |
| **Sprint Backlog** | Milestone-assigned issues | Issues assigned to the current sprint Milestone |
| **Increment** | Merged PRs on `main` | Code merged to the main branch during the sprint |
| **Sprint Goal** | Milestone description | The "why" of the sprint, defined during planning |
| **Definition of Done** | PR template checklist | Standardized quality gates every PR must pass |

### 3.2 The Scrum Values

The five Scrum values — Commitment, Focus, Openness, Respect, and Courage — apply to agent teams with specific interpretations:

- **Commitment**: Agents commit to the Sprint Goal and do not deviate without Product Owner approval
- **Focus**: Each agent works on one issue at a time; context switching is minimized
- **Openness**: All work is visible in GitHub — no hidden state, no side channels
- **Respect**: Agents respect role boundaries — Developers don't override Product Owner priorities; the Scrum Master doesn't write product code
- **Courage**: Agents flag problems immediately rather than producing substandard work silently

---

## 4. Framework Architecture

### 4.1 System Overview

The framework consists of four layers:

```
┌─────────────────────────────────────────┐
│           Human (Product Owner)          │
│   Approves plans, reviews PRs, accepts  │
│   increments, manages the backlog       │
├─────────────────────────────────────────┤
│          Slash Commands (Events)         │
│   /sprintplanning  /dailyscrum          │
│   /sprintreview    /retrospective       │
│   /refinement      /claim  /hotfix      │
├─────────────────────────────────────────┤
│         GitHub (Persistent State)        │
│   Issues → Backlog    Milestones → Sprint│
│   Comments → Coordination               │
│   PRs → Increment     Labels → Status   │
├─────────────────────────────────────────┤
│         Claude Code (Agents)             │
│   Scrum Master  │  Developer  │  QA     │
│   Orchestrates  │  Implements │  Tests  │
└─────────────────────────────────────────┘
```

### 4.2 Roles in Detail

#### Product Owner (Human)

The human user is always the Product Owner. Responsibilities:
- Maintain and prioritize the Product Backlog
- Define acceptance criteria on user stories
- Accept or reject the Sprint Increment
- Approve or cancel sprint scope changes
- Participate in Sprint Review

The framework never makes decisions that belong to the Product Owner. When an agent encounters ambiguity about requirements or priorities, it asks the human rather than guessing.

#### Scrum Master (Agent)

The Scrum Master agent facilitates the process:
- Runs Sprint Planning, Review, and Retrospective ceremonies
- Maintains the Sprint Coordination issue
- Monitors sprint progress and flags risks
- Ensures agents follow the Definition of Done
- Does NOT write product code

#### Developer (Agent)

Developer agents execute Sprint Backlog items:
- Claim issues from the Sprint Backlog
- Create feature branches and implement changes
- Write tests and documentation
- Create pull requests
- Post status updates on the coordination issue

#### QA (Agent)

The QA agent focuses on quality:
- Reviews pull requests
- Runs and writes test suites
- Validates against acceptance criteria
- Reports defects as new issues

#### Docs (Agent)

The Documentation agent maintains project documentation:
- Updates documentation when code changes
- Ensures README and guides stay current
- Creates user-facing documentation

### 4.3 GitHub as the Single Source of Truth

Every piece of sprint state lives in GitHub:

| State | GitHub Primitive |
|-------|-----------------|
| Product Backlog | Open issues (not assigned to a milestone) |
| Sprint Backlog | Issues assigned to the active Milestone |
| Sprint Goal | Milestone description |
| Sprint Progress | Issue open/closed status within Milestone |
| Coordination | Comments on Sprint Coordination issue |
| Work in Progress | Open pull requests |
| Increment | Merged pull requests |
| Sprint History | Closed Milestones and their issues |
| Process Improvements | Retrospective issue comments |

This design means a new agent session can reconstruct full sprint context by reading:
1. The active Milestone (sprint scope and goal)
2. The Sprint Coordination issue (what's happened so far)
3. Open issues in the Milestone (remaining work)
4. Open pull requests (work in progress)

---

## 5. Goal-Boxed Sprints

### 5.1 Why Time-Boxes Don't Work for Agents

Traditional Scrum uses time-boxed sprints (1-4 weeks) for several reasons:
- Creates a predictable cadence for stakeholders
- Forces prioritization under time pressure
- Provides natural inspection points
- Limits risk by capping investment duration

For AI agents, time-boxing is counterproductive:

1. **Agent work is bursty** — an agent might complete a sprint's worth of work in an hour, or hit a blocker that requires human input and stall for days
2. **No natural clock** — agents don't experience time; a "two-week sprint" has no meaning to a stateless process
3. **Session boundaries are arbitrary** — a sprint might span multiple sessions or complete within one
4. **Velocity is not predictable** — unlike human teams, agent throughput varies dramatically based on task complexity

### 5.2 The Goal-Boxed Alternative

A goal-boxed sprint replaces the time boundary with a goal boundary:

| Aspect | Time-Boxed | Goal-Boxed |
|--------|-----------|------------|
| **Duration** | Fixed (e.g., 2 weeks) | Variable (until goal is met) |
| **Boundary** | Calendar date | Sprint Goal completion |
| **Scope** | Estimated capacity | Selected backlog items |
| **End condition** | Timer expires | Goal achieved or PO cancels |
| **Cadence** | Regular | Irregular |

The Sprint Goal becomes the primary organizing principle. During Sprint Planning, the Product Owner and agents agree on:
1. A clear, measurable Sprint Goal
2. The set of backlog items that will achieve the goal
3. The Definition of Done for each item

The sprint ends when:
- **All Sprint Backlog items are Done** (success — Sprint Goal met)
- **The Product Owner declares the goal met** (partial completion is acceptable)
- **The Product Owner cancels the sprint** (goal is no longer relevant)

### 5.3 Preserving Scrum's Benefits

Goal-boxing preserves the core benefits of sprints while adapting to agent realities:

- **Inspection points** — Sprint Review still happens at the end of each sprint
- **Scope control** — the Sprint Backlog is fixed once planning completes
- **Prioritization** — the Product Owner still selects the most valuable work
- **Risk limitation** — the Sprint Goal scopes the investment; cancellation is always available
- **Continuous improvement** — Retrospectives still happen after each sprint

### 5.4 Sprint Lifecycle

```
Product Owner identifies goal
          │
          ▼
   Sprint Planning (/sprintplanning)
   ├── Select backlog items
   ├── Define Sprint Goal
   ├── Create Milestone
   └── Create Sprint Coordination issue
          │
          ▼
   Sprint Execution (/beginsprint)
   ├── Agents claim issues (/claim)
   ├── Implement on feature branches
   ├── Post status updates (/dailyscrum)
   ├── Create pull requests
   └── PO reviews and merges
          │
          ▼
   Sprint Review (/sprintreview)
   ├── Inspect the Increment
   ├── Report metrics
   └── Collect PO feedback
          │
          ▼
   Sprint Retrospective (/retrospective)
   ├── What went well?
   ├── What to improve?
   └── Action items for next sprint
          │
          ▼
   Close Milestone → Next Sprint
```

---

## 6. Multi-Agent Coordination

### 6.1 The Coordination Problem

When multiple agents work concurrently, conflicts arise:
- Two agents modify the same file
- Agents work on overlapping functionality
- One agent's changes break another's assumptions
- Merge conflicts pile up

### 6.2 Coordination via GitHub

The framework solves coordination through GitHub's existing primitives:

#### Issue Assignment

Each issue is assigned to exactly one agent. The `/claim` command:
1. Assigns the issue to the claiming agent
2. Creates a feature branch (`feat/<issue-number>-<slug>`)
3. Posts a comment on the coordination issue announcing the claim

Other agents check the coordination issue before claiming work, preventing double-assignment.

#### The Coordination Issue

Every sprint has a coordination issue (created during Sprint Planning). This is the "war room" where agents post:
- **Claims**: "I am claiming #42 — implement user login"
- **Status**: "PR #45 ready for review — implements password hashing"
- **Blockers**: "Blocked on #43 — need API schema before proceeding"
- **Completions**: "Issue #42 is Done — PR #45 merged"

A new agent session starts by reading this issue to understand current sprint state.

#### Branch Strategy

Each issue gets its own branch, isolating work:
```
main
 ├── feat/42-user-login
 ├── feat/43-api-schema
 └── feat/44-dashboard
```

Agents must pull from `main` before starting work and rebase before creating PRs. This minimizes merge conflicts.

### 6.3 Conflict Prevention Rules

The framework enforces these rules through CLAUDE.md instructions:

1. **One issue per agent** — an agent works on one issue at a time
2. **Claim before work** — always claim via the coordination issue before starting
3. **Check before claim** — read the coordination issue to avoid double-claims
4. **Small PRs** — one PR per issue, focused on the smallest possible change
5. **Rebase before PR** — always rebase on `main` before opening a PR
6. **No direct main commits** — all changes go through pull requests (except hotfixes)

---

## 7. Ceremonies in Practice

### 7.1 Sprint Planning (`/sprintplanning`)

**Participants**: Product Owner (human), Scrum Master (agent)

**Inputs**:
- Prioritized Product Backlog (GitHub Issues)
- Previous Sprint Retrospective action items
- Product Owner's stated goal

**Process**:
1. The agent reads all open, unassigned issues
2. The Product Owner states the Sprint Goal
3. The agent proposes which issues to include
4. The Product Owner approves, adjusts, or overrides
5. The agent creates a GitHub Milestone with the Sprint Goal as description
6. Selected issues are assigned to the Milestone
7. A Sprint Coordination issue is created
8. A Sprint Planning ceremony issue is created to record decisions

**Outputs**:
- GitHub Milestone (Sprint Backlog)
- Sprint Coordination issue
- Sprint Planning issue (ceremony record)

### 7.2 Sprint Execution (`/beginsprint`, `/claim`)

**Participants**: Developer agents, Product Owner (reviewer)

**Process**:
1. The Scrum Master (or Developer) opens the sprint with `/beginsprint`
2. Agents claim issues from the Sprint Backlog using `/claim`
3. Each claimed issue gets a feature branch
4. Agents implement, test, and create pull requests
5. Agents post status updates using `/dailyscrum`
6. The Product Owner reviews and merges pull requests

### 7.3 Daily Scrum (`/dailyscrum`)

**Participants**: All active agents

**Process**:
1. The agent reads the coordination issue for current state
2. Posts a structured status comment:
   - **Working on**: Current issue and branch
   - **Progress**: What's been done since last update
   - **Blockers**: Anything preventing progress
   - **Next**: What will be done next
3. Checks for blockers reported by other agents

The Daily Scrum is not a meeting — it's a status post. Agents should run `/dailyscrum` at the start of each session and before creating a PR.

### 7.4 Sprint Review (`/sprintreview`)

**Participants**: Product Owner (human), Scrum Master (agent)

**Inputs**:
- Completed Sprint Backlog items
- Merged pull requests
- Sprint Goal

**Process**:
1. The agent inspects the Milestone for completion status
2. Lists all merged PRs with their changes
3. Reports metrics (issues completed, issues remaining, PRs merged)
4. Evaluates whether the Sprint Goal was met
5. The Product Owner provides feedback
6. Feedback is recorded on the Sprint Review issue

**Outputs**:
- Sprint Review issue with metrics and feedback
- Product Owner's acceptance or rejection of the increment

### 7.5 Sprint Retrospective (`/retrospective`)

**Participants**: All agents, Product Owner (optional)

**Process**:
1. The agent reviews the completed sprint:
   - What went well?
   - What could be improved?
   - What action items should carry into the next sprint?
2. Examines patterns: merged PRs that required many revisions, blockers that recurred, coordination issues
3. Proposes concrete improvements (CLAUDE.md changes, workflow adjustments)
4. Records everything on the Sprint Retrospective issue

**Outputs**:
- Sprint Retrospective issue with analysis and action items
- Proposed changes to CLAUDE.md or workflow

### 7.6 Backlog Refinement (`/refinement`)

**Participants**: Product Owner (human), Developer agents

**Process**:
1. The agent reads all unrefined backlog items
2. For each item:
   - Checks if acceptance criteria are clear
   - Proposes a complexity estimate (S/M/L/XL)
   - Suggests decomposition for large items
   - Identifies dependencies
3. The Product Owner approves or adjusts
4. Issues are updated with estimates and labels

### 7.7 Hotfix (`/hotfix`)

**Participants**: Developer agent, Product Owner

For urgent production fixes that cannot wait for normal sprint flow:
1. Create a branch directly from `main`
2. Implement the fix
3. Create a PR with expedited review
4. Merge directly to `main`
5. Record the hotfix on the coordination issue

---

## 8. Adoption Guide

### 8.1 Prerequisites

- A GitHub repository
- Claude Code installed and configured
- `gh` CLI authenticated with the repository

### 8.2 Quick Start

```bash
# Clone the Scrum framework
git clone https://github.com/brucedombrowski/Scrum.git

# Run the launch script against your project
cd Scrum
./launch.sh /path/to/your/project

# Start Claude Code in your project
cd /path/to/your/project
claude

# Begin with Sprint Planning
/sprintplanning
```

### 8.3 Step-by-Step Adoption

1. **Install the framework** — run `launch.sh` to copy commands, templates, and config
2. **Create your Product Backlog** — open GitHub Issues for planned work using the provided templates
3. **Run Sprint Planning** — use `/sprintplanning` to select work and set a Sprint Goal
4. **Execute the sprint** — claim issues with `/claim`, post updates with `/dailyscrum`
5. **Review and reflect** — run `/sprintreview` and `/retrospective` at sprint end
6. **Iterate** — apply retrospective improvements and start the next sprint

### 8.4 Customization

The framework is designed to be customized:

- **CLAUDE.md** — add project-specific instructions alongside the Scrum framework
- **Definition of Done** — modify the PR template checklist for your project's needs
- **Issue templates** — add fields relevant to your domain
- **Labels** — extend the label set for your workflow

---

## 9. Lessons Learned

### 9.1 Agents Need More Structure, Not Less

Early experiments with minimal structure — "just implement this feature" — produced inconsistent results. Agents benefit enormously from:
- Clear role definitions (what they should and should not do)
- Explicit procedures (step-by-step ceremony instructions)
- Defined quality gates (the Definition of Done)
- A single source of truth (GitHub Issues, not scattered instructions)

### 9.2 The Product Owner Role Is Non-Negotiable

Attempts to give agents autonomy over prioritization and scope invariably led to:
- Feature creep (agents adding "improvements" nobody asked for)
- Priority inversion (agents working on interesting problems rather than valuable ones)
- Quality shortcuts (agents skipping tests to move faster)

The human-as-Product-Owner pattern prevents all of these. The human decides *what* to build; the agent decides *how* to build it.

### 9.3 GitHub Comments Beat Fancy Coordination

Complex coordination mechanisms (shared state files, custom APIs, databases) added fragility without proportional benefit. GitHub comments on a single coordination issue turned out to be the most reliable coordination mechanism because:
- They are persistent and ordered
- They are readable by any agent in any session
- They support markdown formatting
- They have a natural audit trail
- They require no additional infrastructure

### 9.4 Small Sprints Are Better

Smaller Sprint Goals with fewer backlog items consistently outperformed ambitious sprints:
- Less context for agents to track
- Fewer coordination conflicts
- Faster feedback loops
- More frequent inspection points
- Lower cost of sprint cancellation

A sprint of 3-5 well-defined issues is ideal. Larger scopes should be decomposed into multiple sprints.

### 9.5 The Definition of Done Prevents Quality Drift

Without a consistent DoD, agent work quality varied wildly. A PR template checklist enforcing tests, documentation, and review prevented this drift. The key DoD items for agent work:

- [ ] Code compiles/passes linting
- [ ] Tests pass (existing and new)
- [ ] PR description explains the change
- [ ] Linked to the relevant issue
- [ ] Reviewed by another agent or the Product Owner
- [ ] Documentation updated if needed

### 9.6 Retrospectives Drive Real Improvement

Agent retrospectives produce actionable improvements that compound over time:
- CLAUDE.md instructions that prevent recurring mistakes
- Workflow changes that reduce coordination overhead
- Template improvements that capture better context
- Label conventions that improve visibility

The key is recording retrospective action items in a durable location (CLAUDE.md, issue templates) so they persist across agent sessions.

### 9.7 Goal-Boxing Feels Natural

After switching from time-boxed to goal-boxed sprints, the workflow immediately improved:
- No artificial pressure to deliver by a deadline
- No wasted sprint capacity when goals are met early
- Clear success criteria for every sprint
- Natural alignment with how humans think about work ("let's get auth working" vs "let's fill two weeks")

---

## 10. Conclusion

Scrum works for AI agents because its core principles — empiricism, transparency, inspection, adaptation — are universal. They apply whether the developers are humans, AI agents, or a combination of both.

The key adaptations required are:

1. **Goal-boxed sprints** replace time-boxed sprints, aligning with the bursty, variable nature of agent work
2. **GitHub as persistent memory** solves the statelessness problem, giving agents a reliable source of truth across sessions
3. **The human as Product Owner** ensures that agent capability is directed by human judgment and values
4. **Explicit ceremonies via slash commands** give agents the structure they need to be productive and predictable

This framework is not theoretical. It has been developed through practical experience across multiple repositories, refined through its own retrospective process, and is actively used to organize Claude Code agent work.

The framework is open source and designed for adoption. Run `launch.sh` against any repository and start your first sprint. The agents know what to do — they just need the structure to do it well.

---

## References

- Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org
- Anthropic. (2025). *Claude Code Documentation*. https://docs.anthropic.com/en/docs/claude-code
- GitHub. (2025). *GitHub Issues Documentation*. https://docs.github.com/en/issues

---

*This whitepaper is part of the [Scrum for Claude Agents](https://github.com/brucedombrowski/Scrum) framework. Contributions welcome.*
