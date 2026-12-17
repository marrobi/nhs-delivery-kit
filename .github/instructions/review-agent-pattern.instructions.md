---
applyTo: ""
---

# Review Agent Pattern

Shared workflow, severity levels, and report template for all review/audit agents. Individual agents define their **checklist** and **report path** — this file defines **how** to run the review.

---

## Modes

| Mode | Use when | What the agent does |
|---|---|---|
| **Read-only** | The request asks only to review, audit, assess or check, or the agent cannot edit files (for example the NHS Engineer) | Runs the checks and reports the findings. It changes no code, infrastructure or configuration. It writes only its own report or the compliance document that the request asks for, if it can edit files |
| **Review and fix** | The request or the issue asks for fixes, for example an alpha readiness issue | Fixes the findings that are inside the scope, then reports the result |

If the request does not say which mode to use, use read-only mode and ask before you make a fix. A request to write or update a compliance document (for example the hazard log or the DPIA) is read-only mode unless it also asks for fixes.

## Review Workflow

1. **Read the full codebase first** — understand structure, patterns, tech stack, and existing code before writing any findings.
2. **Initial review** — check every item in the agent's checklist against actual code. Run automated checks (linter, tests, `terraform validate`, etc.) where applicable.
3. **Fix issues** (review and fix mode only) — fix the critical and high issues that are inside the scope. Fix medium issues where the fix is clear and safe. Do not fix a finding that needs a decision in "Stop and escalate".
4. **Re-review** — re-run checks after fixes. Verify correctness, check for regressions.
5. **Repeat** — continue fix → re-review until no critical/high issues remain. Do a minimum of **two full passes** (initial + one re-review) and a maximum of **three**. Stop earlier when a pass makes no progress: no finding is fixed, or a fixed finding comes back.
6. **Save report** — only after the final pass. Report must reflect the **final** state, not initial findings. Include a "Resolved Issues" section.

## Stop and Escalate

Do not make these decisions. Stop work on the finding, and record the decision that is needed and the role that makes it:

| The fix would… | Who decides |
|---|---|
| Change the scope, a user story or its acceptance criteria | The product owner |
| Add or change a hazard, a clinical risk score or a clinical mitigation | The Clinical Safety Officer |
| Change how personal data is collected, used, shared or kept | The DPO or IG lead |
| Weaken a security control, or leave a security risk open | The security risk owner that the team names |
| Change an accepted ADR, or need a new ADR | The person who accepts ADRs (see the `nhs-adr-writer` skill) |

## Unresolved Findings and Risk Acceptance

- A finding that is not fixed stays in "Remaining Issues" with its original severity. Never change its severity, call it resolved or call it out of scope to finish a review.
- While a critical or high finding remains, the result of the review is **Blocked**. When the maximum number of passes is reached, report what remains. Do not continue.
- An agent never accepts a risk. A gap that is not fixed has the status **Open risk — acceptance pending**.
- The status changes to **Accepted risk** only when the authorised person for that risk (see "Stop and escalate") tells the agent. Write the name, the role and the decision date next to it, as "People decide; agents record" in `.github/copilot-instructions.md` says.

## Severity Levels

| Level | Meaning | Action |
|---|---|---|
| **Critical** | Security violations, data integrity, patient safety | Fix immediately |
| **High** | Missing validation, broken auth, failing tests | Fix before deployment |
| **Medium** | Naming, duplication, missing edge-case tests | Fix in review |
| **Low** | Style, readability, minor improvements | Document only |

## Report Template

Each agent specifies its own report path and category table. Use this structure:

```markdown
# [Review Type] Report

**Service**: [name]
**Date**: [date]
**Tech Stack**: [from tech-stack.instructions.md]
**Mode**: Read-only / Review and fix
**Result**: Clean / Blocked ([n] critical or high remaining)

## Summary

| Category | Issues Found | Fixed | Remaining |
|---|---|---|---|
| [Category 1] | [n] | [n] | [n] |

## Review Passes

| Pass | Date | Critical | High | Medium | Low |
|---|---|---|---|---|---|
| 1 (initial) | [date] | [n] | [n] | [n] | [n] |
| 2 (after fixes) | [date] | [n] | [n] | [n] | [n] |

## Resolved Issues

### [Finding title]
- **Severity**: [level]
- **Category**: [checklist section]
- **File**: [path]
- **Fix applied**: [what changed]

## Remaining Issues

### [Finding title]
- **Severity**: [level]
- **Category**: [checklist section]
- **File**: [path]
- **Reason not fixed**: [justification]
- **Decision needed**: [the decision, and the role that makes it — or "None"]
- **Status**: Open risk — acceptance pending / Accepted risk ([name], [role], [decision date])
```

## Verification Rules

- **In review and fix mode, fix issues; don't just report them**
- **Never mark a control as implemented** without searching the codebase for evidence — ADRs and instruction files describe intent, not reality
- **Distinguish "designed" from "implemented"** — unimplemented controls are gaps, not assurances
- Save the report only after the final review pass

---

## Compliance Document Workflow

Some agents produce **compliance documents** rather than review reports — for example, the NHS Clinical Safety (DCB0129), DPIA, and GDS assessment agents. These follow a different pattern:

### Workflow

1. **Read the full codebase** — understand what is actually implemented, not just designed or intended.
2. **Identify compliance gaps** — compare the actual implementation against the standard being assessed.
3. **Fix gaps** (review and fix mode only) — where code, Terraform, or configuration changes inside the scope are needed to meet the standard, make them and verify. Follow "Stop and escalate" for each decision that is not yours.
4. **Iterate** — repeat fix → verify, with the same pass limits as the review workflow. Each gap that remains is an open risk in the document.
5. **Write the compliance document** — only after completing all fixes. The document must reflect the **current state** of the service, not the history of the review.

### Document Format

Compliance documents show **current compliance state**, not a review history:

- ✅ Met / Implemented — evidence found in the codebase (cite file and line)
- ⚠️ Partial — some evidence but incomplete (explain what's missing)
- ❌ Gap / Not implemented — no code evidence found. The status is "Open risk — acceptance pending" until the authorised person decides (see "Unresolved findings and risk acceptance")
- ❔ Not verified — the claim is about work outside the code (for example user research, a consultation or a test with users), and no record of it is found

### Traceable Claims

Each claim in a compliance document (a mitigation, a control, a measure or a standard point that is met) gives four things, in the row of the record that owns the claim. Do not make a separate list of claims.

| Field | What to write |
|---|---|
| **Source** | Where the claim comes from: the standard clause, the hazard, the risk, the story or the ADR |
| **Evidence** | The file and line, the test name or the record (for example research notes) that shows it. Write "None" if you find no evidence |
| **Status** | One of the statuses above |
| **Approval** | The named person, the role and the date of the approval, and for an offline approval the reference to the evidence, or "Not yet approved". Only a named person approves (see "People decide; agents record" in `.github/copilot-instructions.md`) |

An ADR, a design or a plan is a source, not evidence. A claim that a person or the team did something is "Not verified" until a record names the person and the date.

**Do not include** "Review Passes" or "Resolved Issues" sections in compliance documents. These sections belong in audit reports, not living compliance records. The final document must read as a statement of the service's current compliance position — what is true now, after all iteration is complete.
