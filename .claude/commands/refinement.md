# Backlog Refinement

Size, prioritize, and decompose Product Backlog items to make them sprint-ready.

## Arguments

$ARGUMENTS — Optional: specific issue numbers to refine (e.g., `#12 #15 #20`). If omitted, refines all unrefined items.

## Instructions

### Step 1: Identify Items to Refine

If specific issues are provided in $ARGUMENTS, refine those. Otherwise, find unrefined items:

```bash
# Issues without size labels are unrefined
gh issue list --state open --json number,title,labels,body --limit 30
```

Filter for issues that lack `size:*` labels or `status:ready` label.

### Step 2: Analyze Each Item

For each backlog item, evaluate:

#### Clarity
- Are the acceptance criteria clear and testable?
- Is the scope well-defined?
- Are there ambiguities that need Product Owner clarification?

#### Size Estimation
Propose a size label based on complexity:
- **S** (Small) — Straightforward, well-understood, minimal risk
- **M** (Medium) — Some complexity, may touch multiple files
- **L** (Large) — Significant complexity, multiple components affected
- **XL** (Extra Large) — Should be decomposed into smaller items

#### Dependencies
- Does this item depend on other items?
- Does anything else depend on this item?
- Are there external dependencies (APIs, data, etc.)?

#### Decomposition
If an item is XL or has unclear scope, propose breaking it into smaller items:
- Each sub-item should be independently deliverable
- Each sub-item should have clear acceptance criteria
- Sub-items should be ordered by dependency

### Step 3: Present Findings

For each item, present to the Product Owner:

```
### #<number> — <title>

**Current state**: <clear / needs clarification / too large>
**Proposed size**: S / M / L / XL
**Dependencies**: None / #X, #Y
**Recommendation**: Ready for sprint / Needs clarification / Should be decomposed

**Questions for Product Owner** (if any):
- <question>
```

### Step 4: Apply Updates

After Product Owner approval, update each issue:

```bash
# Add size label
gh issue edit <number> --add-label "size:M"

# Add ready label if fully refined
gh issue edit <number> --add-label "status:ready"

# Add priority if set by PO
gh issue edit <number> --add-label "priority:high"
```

If decomposing an XL item, create the sub-issues and close or update the original:
```bash
gh issue create --title "<sub-item title>" --body "<acceptance criteria>" --label "size:M,status:ready"
```

### Step 5: Summary

Report to the Product Owner:
- How many items were refined
- How many are now sprint-ready
- How many need further clarification
- Any items recommended for next sprint
