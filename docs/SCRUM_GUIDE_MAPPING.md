# Scrum Guide to Claude Agents — Section-by-Section Mapping

This document maps each section of the [2020 Scrum Guide](https://scrumguides.org) to its Claude Agent equivalent in this framework.

---

## Purpose of the Scrum Guide

> "Scrum is a lightweight framework that helps people, teams and organizations generate value through adaptive solutions for complex problems."

**Agent mapping**: This framework helps human Product Owners and Claude Code agents generate value through structured, inspectable development sessions. The "complex problem" is maintaining coherent, high-quality software development across stateless agent sessions.

---

## Scrum Definition

> "Scrum is founded on empiricism and lean thinking. Empiricism asserts that knowledge comes from experience and making decisions based on what is observed."

**Agent mapping**: Agent development is inherently empirical — you cannot predict exactly what an agent will produce. Every Sprint Review is an inspection point. Every Retrospective is an adaptation point. The framework makes agent work observable through GitHub Issues, PRs, and coordination comments.

---

## Scrum Theory

### Transparency

> "The emergent process and work must be visible to those performing the work as well as those receiving the work."

**Agent mapping**: All work lives in GitHub. Issues, PRs, coordination comments, and ceremony records are visible to both agents and the Product Owner. There is no hidden state.

### Inspection

> "The Scrum artifacts and the progress toward agreed goals must be inspected frequently and diligently."

**Agent mapping**: Sprint Review inspects the Increment. The Daily Scrum inspects sprint progress. PR review inspects code quality. The Product Owner inspects throughout.

### Adaptation

> "If any aspects of a process deviate outside acceptable limits... the process being applied or the materials being produced must be adjusted."

**Agent mapping**: Retrospectives identify process deviations. Action items update CLAUDE.md, templates, and workflows. The framework improves itself sprint over sprint.

---

## Scrum Values

| Scrum Value | Agent Implementation |
|-------------|---------------------|
| **Commitment** | Agents commit to the Sprint Goal and do not deviate without PO approval |
| **Focus** | One issue at a time; no context switching between issues |
| **Openness** | All work visible in GitHub; blockers flagged immediately |
| **Respect** | Role boundaries honored; PO authority respected |
| **Courage** | Problems flagged rather than hidden; agents ask when uncertain |

---

## Scrum Team

### Product Owner

> "The Product Owner is accountable for maximizing the value of the product... The Product Owner is one person, not a committee."

**Agent mapping**: The human user is always the Product Owner. This is non-negotiable. Only the human can:
- Set priorities
- Define acceptance criteria
- Accept the increment
- Cancel a sprint
- Change sprint scope

### Scrum Master

> "The Scrum Master is accountable for establishing Scrum... helps everyone understand Scrum theory and practice."

**Agent mapping**: An agent assigned the `scrum-master` role facilitates ceremonies, maintains the coordination issue, and ensures process adherence. In single-agent mode, the developer agent also fulfills this role.

### Developers

> "Developers are the people in the Scrum Team that are committed to creating any aspect of a usable Increment each Sprint."

**Agent mapping**: Agents assigned the `developer` role implement Sprint Backlog items. They create feature branches, write code and tests, and submit pull requests.

---

## Scrum Events

### The Sprint

> "Sprints are the heartbeat of Scrum, where ideas are turned into value."

**Agent mapping**: Goal-boxed work sessions. A sprint is defined by its Sprint Goal, not a time box. See [Goal-Boxed Sprints](../WHITEPAPER.md#5-goal-boxed-sprints).

> "A new Sprint starts immediately after the conclusion of the previous Sprint."

**Agent mapping**: After Sprint Review and Retrospective, the next `/sprintplanning` begins immediately.

### Sprint Planning

> "Sprint Planning initiates the Sprint by laying out the work to be performed."

**Agent mapping**: The `/sprintplanning` command. Creates a GitHub Milestone, selects backlog items, and establishes the Sprint Goal.

**Topic One — Why is this Sprint valuable?**
→ The Product Owner states the Sprint Goal

**Topic Two — What can be Done this Sprint?**
→ Issues are selected from the Product Backlog and assigned to the Milestone

**Topic Three — How will the chosen work get done?**
→ The agent proposes implementation approach; branching strategy is pre-defined

### Daily Scrum

> "The purpose of the Daily Scrum is to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary."

**Agent mapping**: The `/dailyscrum` command posts a structured status update on the Sprint Coordination issue. Run at the start of each session and before PRs.

> "The Daily Scrum is not the only time Developers are allowed to adjust their plan."

**Agent mapping**: Agents can post on the coordination issue at any time, not just during `/dailyscrum`.

### Sprint Review

> "The purpose of the Sprint Review is to inspect the outcome of the Sprint and determine future adaptations."

**Agent mapping**: The `/sprintreview` command. Inspects the Milestone, reports metrics, collects Product Owner feedback.

### Sprint Retrospective

> "The purpose of the Sprint Retrospective is to plan ways to increase quality and effectiveness."

**Agent mapping**: The `/retrospective` command. Identifies what went well, what to improve, and concrete action items.

---

## Scrum Artifacts

### Product Backlog

> "The Product Backlog is an emergent, ordered list of what is needed to improve the product."

**Agent mapping**: GitHub Issues. All open issues in the repository form the Product Backlog.

**Product Goal**: The overall vision, documented in the repo's README or a pinned issue.

### Sprint Backlog

> "The Sprint Backlog is composed of the Sprint Goal, the set of Product Backlog items selected for the Sprint, plus an actionable plan for delivering the Increment."

**Agent mapping**: Issues assigned to the active GitHub Milestone. The Sprint Goal is the Milestone description.

### Increment

> "An Increment is a concrete stepping stone toward the Product Goal. Each Increment is additive to all prior Increments."

**Agent mapping**: Merged pull requests on `main`. Each merged PR is an increment. The `main` branch always contains the latest increment.

### Definition of Done

> "The Definition of Done is a formal description of the state of the Increment when it meets the quality measures required for the product."

**Agent mapping**: The PR template checklist. Every pull request must satisfy all DoD items before merging. See [Definition of Done](DEFINITION_OF_DONE.md).

---

## End Note

> "The Scrum framework, as outlined herein, is immutable. While implementing only parts of Scrum is possible, the result is not Scrum."

**Agent mapping**: This framework implements all of Scrum — roles, events, and artifacts — with adaptations for the agent context. The most significant adaptation (goal-boxed sprints) preserves the intent of time-boxing (scope control, inspection points) while adapting to agent realities.
