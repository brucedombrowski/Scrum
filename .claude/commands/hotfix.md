# Hotfix

Emergency fix that goes directly to `main`. Use only for urgent production issues.

## Arguments

$ARGUMENTS — Description of the issue to fix

## Instructions

### Step 1: Confirm with Product Owner

This is an emergency procedure that bypasses normal sprint flow. Confirm with the Product Owner:

> "This will create a hotfix branch directly from `main` and bypass the normal sprint process. The issue described is:"
>
> **$ARGUMENTS**
>
> "Should I proceed?"

Wait for Product Owner approval before continuing.

### Step 2: Create Hotfix Branch

```bash
git checkout main
git pull origin main
git checkout -b hotfix/<short-description>
```

### Step 3: Implement the Fix

- Keep the fix as minimal as possible — only change what's necessary
- Write or update tests to cover the fix
- Do not refactor surrounding code

### Step 4: Create Pull Request

```bash
gh pr create \
  --title "HOTFIX: <description>" \
  --body "## Hotfix

**Issue**: $ARGUMENTS
**Severity**: Critical
**Type**: Emergency fix — bypasses normal sprint flow

### Changes
<describe what was changed and why>

### Testing
<describe how the fix was tested>

### Definition of Done
- [ ] Fix resolves the issue
- [ ] Tests pass
- [ ] No unrelated changes included
- [ ] Product Owner approved the hotfix" \
  --base main
```

### Step 5: Post on Coordination Issue

If a sprint is active, post on the coordination issue:

```bash
gh issue comment <coordination-issue-number> --body "## Hotfix Applied

**Description**: $ARGUMENTS
**Branch**: \`hotfix/<short-description>\`
**PR**: #<pr-number>
**Status**: Awaiting review

This is an emergency fix outside normal sprint flow."
```

### Step 6: Follow Up

After the PR is merged:
- If a related issue exists, close it
- If no issue exists, create one for tracking and close it immediately
- Inform the Product Owner the hotfix is complete
