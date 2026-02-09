# Scrum Framework for Claude Agents

A complete Scrum implementation for AI coding agents. Slash commands, GitHub Issue templates, coordination protocols, and a whitepaper — everything needed to run structured sprints with Claude Code.

---

## The Core Insight

Scrum works for AI agents when you make three adaptations:

1. **Goal-boxed sprints** — replace time-boxes with goal-boxes (the sprint ends when the goal is met, not when a timer expires)
2. **GitHub as persistent memory** — agents are stateless, so GitHub Issues become the single source of truth across sessions
3. **Human as Product Owner** — the human decides *what* to build; the agent decides *how*

---

## Quick Start

```bash
# Clone this framework
git clone https://github.com/brucedombrowski/Scrum.git

# Install into your project
cd Scrum
./launch.sh /path/to/your/project

# In Claude Code, start your first sprint
/sprintplanning
```

---

## Scrum-to-Claude Mapping

| Scrum Concept | Claude Agent Equivalent |
|--------------|------------------------|
| Product Owner | Human user (always) |
| Scrum Master | Orchestrator agent (`/assign-role scrum-master`) |
| Developers | Worker agents (`/assign-role developer`) |
| Sprint | Goal-boxed work session |
| Product Backlog | GitHub Issues |
| Sprint Backlog | Issues assigned to GitHub Milestone |
| Increment | Merged PRs on `main` |
| Sprint Goal | Milestone description |
| Definition of Done | PR template checklist |
| Daily Scrum | Status comment on coordination issue |
| Sprint Planning | `/sprintplanning` |
| Sprint Review | `/sprintreview` |
| Sprint Retrospective | `/retrospective` |

---

## Slash Commands

| Command | Purpose |
|---------|---------|
| `/sprintplanning` | Select backlog items, define Sprint Goal, create Milestone |
| `/beginsprint` | Create coordination issue, start sprint execution |
| `/dailyscrum` | Post status update on coordination issue |
| `/sprintreview` | Inspect increment, report metrics, collect feedback |
| `/retrospective` | Inspect process, identify improvements |
| `/refinement` | Size, prioritize, and decompose backlog items |
| `/claim #N` | Claim a GitHub issue and create feature branch |
| `/hotfix` | Emergency direct-to-main fix |
| `/assign-role` | Set agent identity (scrum-master, developer, qa, docs) |

---

## Sprint Lifecycle

```
 Product Owner identifies goal
              │
              ▼
    /sprintplanning
    ├── Select backlog items
    ├── Define Sprint Goal
    └── Create Milestone + Coordination issue
              │
              ▼
    /beginsprint
    ├── /claim issues
    ├── Implement on feature branches
    ├── /dailyscrum status updates
    └── Create pull requests
              │
              ▼
    /sprintreview
    ├── Inspect the Increment
    ├── Report metrics
    └── Collect PO feedback
              │
              ▼
    /retrospective
    ├── What went well?
    ├── What to improve?
    └── Action items
              │
              ▼
    Close Milestone → Next Sprint
```

---

## Repository Structure

```
.
├── README.md                          # This file
├── CLAUDE.md                          # Agent instructions (Scrum rules)
├── WHITEPAPER.md                      # Full whitepaper: theory + practice
├── LICENSE                            # MIT
├── launch.sh                          # Install framework into any project
│
├── .claude/
│   ├── settings.json                  # Default permissions
│   └── commands/                      # Slash commands
│       ├── assign-role.md
│       ├── sprintplanning.md
│       ├── beginsprint.md
│       ├── dailyscrum.md
│       ├── sprintreview.md
│       ├── retrospective.md
│       ├── refinement.md
│       ├── claim.md
│       └── hotfix.md
│
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── config.yml                 # Template chooser
│   │   ├── user-story.yml             # Product Backlog item
│   │   ├── bug-report.yml             # Bug report
│   │   ├── spike.yml                  # Research task
│   │   ├── sprint-planning.yml        # Planning ceremony
│   │   ├── sprint-coordination.yml    # Coordination thread
│   │   ├── sprint-review.yml          # Review ceremony
│   │   └── sprint-retrospective.yml   # Retrospective ceremony
│   ├── PULL_REQUEST_TEMPLATE.md       # Definition of Done checklist
│   ├── labeler.yml                    # Auto-label PRs
│   └── release.yml                    # Release notes categories
│
├── docs/
│   ├── SCRUM_GUIDE_MAPPING.md         # Scrum Guide → Claude mapping
│   ├── ROLES.md                       # Role definitions
│   ├── EVENTS.md                      # Ceremony procedures
│   ├── ARTIFACTS.md                   # Backlog, Sprint Backlog, Increment
│   ├── DEFINITION_OF_DONE.md          # DoD checklist (customizable)
│   ├── BRANCHING_STRATEGY.md          # Git branching rules
│   ├── MULTI_AGENT_COORDINATION.md    # Multi-agent conflict prevention
│   └── ADOPTION_GUIDE.md             # Step-by-step adoption
│
└── templates/
    ├── CLAUDE.md.template             # Template for adopting projects
    └── labels.json                    # GitHub label definitions
```

---

## For Humans (Product Owners)

This framework works best when **both agents and humans understand Scrum**. If you're new to Scrum:

1. **Read the Scrum Guide** — [scrumguides.org](https://scrumguides.org) (free, ~13 pages)
2. **Understand your role** — you are the Product Owner, not a project manager
3. **Write clear acceptance criteria** — the better your criteria, the better the agent's output
4. **Participate in ceremonies** — Sprint Planning, Review, and Retrospective need your input
5. **Review PRs promptly** — agents can't merge without your approval

See [docs/ROLES.md](docs/ROLES.md) and [docs/ADOPTION_GUIDE.md](docs/ADOPTION_GUIDE.md) for more.

---

## For Agents

Read [CLAUDE.md](CLAUDE.md) — it contains your complete operating instructions for the Scrum framework.

Key rules:
- The human is always the Product Owner
- GitHub is your persistent memory
- One issue at a time, claim before working
- All work on feature branches, all merges via PR
- Follow the Definition of Done

---

## The Whitepaper

[WHITEPAPER.md](WHITEPAPER.md) — "Implementing Scrum with AI Agents: A Framework for Claude Code"

Covers the theory, mappings, lessons learned, and the case for goal-boxed sprints. Read this for the *why*; read the docs for the *how*.

---

## License

MIT — see [LICENSE](LICENSE)
