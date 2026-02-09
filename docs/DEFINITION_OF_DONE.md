# Definition of Done

The Definition of Done (DoD) is the quality standard every Sprint Backlog item must meet before it can be considered part of the Increment.

---

## Default Definition of Done

Every pull request must satisfy **all** of the following before merging:

### Code Quality
- [ ] Code compiles without errors
- [ ] Linting passes with no new warnings
- [ ] No secrets, credentials, or sensitive data included

### Testing
- [ ] All existing tests pass
- [ ] New tests written for new functionality
- [ ] Edge cases considered and tested

### Documentation
- [ ] PR description explains the change and its purpose
- [ ] PR links to the relevant issue (`Closes #N`)
- [ ] Documentation updated if user-facing behavior changed

### Review
- [ ] Acceptance criteria from the issue are met
- [ ] Reviewed and approved by the Product Owner
- [ ] No unresolved review comments

---

## Customizing the DoD

The DoD should be customized for each project that adopts this framework. Common additions:

### For Web Applications
- [ ] Accessibility requirements met (WCAG)
- [ ] Responsive design verified
- [ ] Browser compatibility checked

### For APIs
- [ ] API documentation updated (OpenAPI/Swagger)
- [ ] Backward compatibility maintained (or breaking change documented)
- [ ] Rate limiting and error handling verified

### For Libraries
- [ ] Public API documented
- [ ] Changelog updated
- [ ] Version bump applied (semver)

### For Security-Sensitive Projects
- [ ] Security review completed
- [ ] Input validation verified
- [ ] OWASP Top 10 checked

---

## How the DoD Is Enforced

1. **PR Template** — the `.github/PULL_REQUEST_TEMPLATE.md` includes the DoD as a checklist
2. **Agent Instructions** — CLAUDE.md instructs agents to satisfy the DoD before submitting PRs
3. **Product Owner Review** — the PO verifies DoD compliance before merging
4. **Sprint Review** — incomplete DoD items are flagged during review

---

## DoD vs Acceptance Criteria

These are related but distinct:

| | Definition of Done | Acceptance Criteria |
|---|---|---|
| **Scope** | Applies to ALL backlog items | Specific to ONE backlog item |
| **Who defines it** | The team (via this document) | The Product Owner (per issue) |
| **What it checks** | Technical quality | Business requirements |
| **Example** | "All tests pass" | "User can log in with email and password" |

Both must be satisfied for a backlog item to be "Done."

---

## Modifying the DoD

Changes to the Definition of Done should be:
1. Proposed during a Sprint Retrospective
2. Approved by the Product Owner
3. Applied by updating the PR template and this document
4. Communicated by updating CLAUDE.md

The DoD should only become stricter over time, not weaker. If an item is removed, document the rationale.
