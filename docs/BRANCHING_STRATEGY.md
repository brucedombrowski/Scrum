# Branching Strategy

Git branching rules for Scrum sprints with Claude Agents.

---

## Branch Types

| Branch | Pattern | Purpose | Created By |
|--------|---------|---------|------------|
| Main | `main` | Production-ready code (the Increment) | — |
| Feature | `feat/<issue>-<slug>` | Sprint Backlog item implementation | `/claim` |
| Hotfix | `hotfix/<description>` | Emergency production fix | `/hotfix` |

---

## Main Branch

The `main` branch is the Increment. It always contains production-ready code.

### Rules
- No direct commits to `main` (except hotfixes, which still go through PRs)
- All changes enter `main` via pull request
- PRs require Product Owner approval before merging
- `main` should always be in a deployable state

---

## Feature Branches

Feature branches isolate work on individual Sprint Backlog items.

### Naming Convention

```
feat/<issue-number>-<short-description>
```

Examples:
- `feat/42-user-login`
- `feat/15-api-rate-limiting`
- `feat/7-dark-mode`

The slug is a lowercase, hyphenated summary (max 50 characters).

### Lifecycle

```
1. Claim issue        → git checkout -b feat/42-user-login
2. Implement          → commit changes on feature branch
3. Rebase             → git rebase main (resolve conflicts)
4. Push               → git push -u origin feat/42-user-login
5. Create PR          → gh pr create --base main
6. Review & merge     → Product Owner merges
7. Clean up           → branch deleted after merge
```

### Rules
- One feature branch per issue
- Branch from the latest `main`
- Rebase on `main` before creating a PR
- Keep branches short-lived — merge early and often
- Delete branches after merge

---

## Hotfix Branches

Hotfix branches are for emergency fixes that bypass normal sprint flow.

### Naming Convention

```
hotfix/<short-description>
```

Examples:
- `hotfix/fix-login-crash`
- `hotfix/security-patch`

### Lifecycle

```
1. Create branch      → git checkout -b hotfix/fix-login-crash
2. Implement fix      → minimal change only
3. Push               → git push -u origin hotfix/fix-login-crash
4. Create PR          → gh pr create --base main
5. Review & merge     → Product Owner merges (expedited)
6. Post on coord      → document on coordination issue
7. Clean up           → branch deleted after merge
```

### Rules
- Requires Product Owner approval before creating
- Minimal changes only — fix the issue, nothing else
- Must include tests covering the fix
- Document on the Sprint Coordination issue

---

## Conflict Prevention

### Before Starting Work
```bash
git checkout main
git pull origin main
git checkout -b feat/<issue>-<slug>
```

### Before Creating a PR
```bash
git fetch origin main
git rebase origin/main
# Resolve any conflicts
git push -u origin feat/<issue>-<slug>
```

### If Conflicts Occur
1. Rebase on the latest `main`
2. Resolve conflicts carefully — understand what the other change does
3. Run tests after resolving
4. Never force-push to shared branches without coordination

---

## Multi-Agent Branching

When multiple agents work concurrently:

1. **Each agent works on a separate issue** — separate branches, no overlap
2. **Claim before branching** — the coordination issue prevents double-work
3. **Rebase frequently** — pull in changes from `main` as other PRs merge
4. **Small PRs** — smaller changes mean fewer conflicts
5. **Merge order** — PRs are merged one at a time; later PRs rebase on the updated `main`

---

## Commit Messages

Use clear, descriptive commit messages:

```
<type>: <description>

<optional body explaining why>

Closes #<issue-number>
```

Types:
- `feat` — new feature
- `fix` — bug fix
- `docs` — documentation only
- `test` — adding or fixing tests
- `refactor` — code change that neither fixes a bug nor adds a feature
- `chore` — maintenance tasks

Examples:
```
feat: add password hashing to login endpoint

Implements bcrypt hashing for user passwords. Passwords are
hashed before storage and verified during login.

Closes #42
```
