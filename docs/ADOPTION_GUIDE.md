# Adoption Guide

Step-by-step guide to adopt the Scrum framework in any repository.

---

## Prerequisites

Before you begin:

1. **GitHub repository** — your project must be hosted on GitHub
2. **Claude Code** — installed and configured ([installation guide](https://docs.anthropic.com/en/docs/claude-code))
3. **GitHub CLI (`gh`)** — installed and authenticated with your repository
4. **Scrum knowledge** — both you (the Product Owner) and the agents need to understand Scrum. Read the [Scrum Guide](https://scrumguides.org) (free, ~13 pages) if you haven't already. This framework adapts Scrum for AI agents, but the fundamentals still apply to the human Product Owner.

---

## Quick Start (5 Minutes)

```bash
# 1. Clone the Scrum framework
git clone https://github.com/brucedombrowski/Scrum.git

# 2. Run the launch script against your project
cd Scrum
./launch.sh /path/to/your/project

# 3. Start Claude Code in your project
cd /path/to/your/project
claude

# 4. Start with Sprint Planning
# (in Claude Code)
/sprintplanning
```

That's it. The launch script copies everything you need.

---

## Manual Installation

If you prefer to install manually or want to customize before installing:

### Step 1: Copy Slash Commands

```bash
# From the Scrum repo
cp -r .claude/commands/ /path/to/your/project/.claude/commands/
```

### Step 2: Copy GitHub Templates

```bash
cp -r .github/ /path/to/your/project/.github/
```

### Step 3: Set Up CLAUDE.md

Copy the template and customize:
```bash
cp templates/CLAUDE.md.template /path/to/your/project/CLAUDE.md
```

Edit the CLAUDE.md to add your project-specific instructions alongside the Scrum framework rules.

### Step 4: Create Labels

```bash
cd /path/to/your/project

# Using the labels.json from templates/
cat ../Scrum/templates/labels.json | jq -r '.[] | "\(.name)\t\(.color)\t\(.description)"' | while IFS=$'\t' read -r name color desc; do
  gh label create "$name" --color "$color" --description "$desc" --force
done
```

### Step 5: Configure Permissions

Merge the Scrum settings into your `.claude/settings.json`:
```bash
# Review and merge as appropriate
cat ../Scrum/.claude/settings.json
```

---

## Post-Installation

### Create Your Product Backlog

Before your first sprint, create GitHub Issues for the work you want done:

1. Use the **User Story** template for features
2. Use the **Bug Report** template for defects
3. Use the **Spike** template for research tasks
4. Add `priority:*` labels to set order
5. Run `/refinement` to size and prepare items

### Customize the Definition of Done

Edit `.github/PULL_REQUEST_TEMPLATE.md` to match your project's quality standards. See [Definition of Done](DEFINITION_OF_DONE.md) for guidance.

### Set Up Your First Sprint

```
/sprintplanning
```

The agent will:
1. Read your backlog
2. Ask for your Sprint Goal
3. Propose items for the sprint
4. Create a Milestone and Coordination issue
5. You're ready to go

---

## For Product Owners (Humans)

### Your Role

You are the Product Owner. Your responsibilities:

1. **Create and prioritize the backlog** — write issues with clear acceptance criteria
2. **Define Sprint Goals** — tell the agent what "done" looks like
3. **Review pull requests** — inspect the work and approve or request changes
4. **Participate in ceremonies** — Sprint Planning, Review, and Retrospective need your input
5. **Make decisions** — when the agent is blocked on ambiguity, you decide

### Tips for Success

- **Write clear acceptance criteria** — "Given X, when Y, then Z" format works well
- **Review PRs promptly** — blocked agents waste capacity
- **Keep sprints small** — 3-5 issues per sprint is ideal
- **Participate in retrospectives** — your feedback drives improvement
- **Trust the process** — Scrum ceremonies exist for a reason; don't skip them
- **Learn Scrum basics** — understanding the framework helps you play your role effectively

### Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Skipping Sprint Planning | Every sprint needs a clear goal and scope |
| Adding items mid-sprint without discussion | Use the coordination issue to discuss scope changes |
| Not reviewing PRs | Agents can't merge without your approval |
| Vague acceptance criteria | Use Given/When/Then format; be specific |
| Skipping Retrospectives | Process improvements compound over time |
| Not reading the Scrum Guide | The framework works best when you understand the "why" |

---

## For Teams with Multiple Agents

If you run multiple Claude Code instances concurrently:

1. **Assign roles** — use `/assign-role` at the start of each session
2. **Designate a Scrum Master** — one agent should coordinate
3. **Read coordination first** — every session starts by reading the coordination issue
4. **Claim before work** — always claim via the coordination issue
5. **Keep PRs small** — reduces merge conflicts

See [Multi-Agent Coordination](MULTI_AGENT_COORDINATION.md) for details.

---

## Integrating with Existing Projects

### Projects with Existing CLAUDE.md

Add the Scrum framework instructions to your existing CLAUDE.md. The template (`templates/CLAUDE.md.template`) is designed to be merged:

```markdown
# Your Project Name

## Project-Specific Instructions
<your existing instructions>

## Scrum Framework
<paste from the template>
```

### Projects with Existing Issue Templates

The Scrum templates can coexist with your existing templates. The `config.yml` file allows both to appear in the issue creation UI.

### Projects with Existing PR Templates

Merge the Definition of Done checklist into your existing PR template. The DoD items are the minimum quality gates.

### Projects with Existing Labels

The launch script uses `--force` when creating labels, which updates existing labels with the same name. Labels with different names are not affected.

---

## Verification

After installation, verify everything is working:

### Slash Commands
```
# In Claude Code, these should all be available:
/sprintplanning
/beginsprint
/dailyscrum
/sprintreview
/retrospective
/refinement
/claim
/hotfix
/assign-role
```

### Issue Templates
Navigate to your repo on GitHub → Issues → New Issue. You should see:
- User Story
- Bug Report
- Spike
- Sprint Planning
- Sprint Coordination
- Sprint Review
- Sprint Retrospective

### PR Template
Create a test PR — the Definition of Done checklist should auto-populate.

### Labels
```bash
gh label list
```

You should see `type:*`, `priority:*`, `size:*`, `status:*`, `sprint:*`, and `ceremony` labels.

---

## Uninstalling

To remove the framework:

```bash
# Remove slash commands
rm -rf .claude/commands/

# Remove GitHub templates
rm -rf .github/ISSUE_TEMPLATE/
rm .github/PULL_REQUEST_TEMPLATE.md
rm .github/labeler.yml
rm .github/release.yml

# Remove labels (optional)
cat templates/labels.json | jq -r '.[].name' | while read name; do
  gh label delete "$name" --yes
done
```

Note: This does not affect existing issues, milestones, or PRs created by the framework.
