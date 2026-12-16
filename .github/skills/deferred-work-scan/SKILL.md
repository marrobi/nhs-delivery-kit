---
name: deferred-work-scan
description: 'Use when you need to list the shortcuts that the team took on purpose in the code, the tests and the infrastructure (TODO and FIXME markers, alpha-only code, stubbed integrations, external mocks, hardcoded configuration, skipped tests), with the trigger to revisit each, and record them in the RAID log. Use at the slice close-out (S12) or before a milestone. Do not use to fix the shortcuts, to review code quality (use code-quality-review) or security (use security-review), or to accept a risk. Triggers: deferred work, shortcuts, tech debt, debt scan, TODO scan, /deferred-work-scan. Updates discovery/raid-log.md.'
---

# Deferred-work Scan

This skill finds the shortcuts in the service that the team took on purpose, so that each one has an owner and a trigger to revisit it. It does not keep a separate debt list. Each shortcut goes in the RAID log with the [`raid-and-traceability`](../raid-and-traceability/SKILL.md) skill.

The scan is read-only for code. It does not change code, tests or infrastructure. It changes only `discovery/raid-log.md`. It lists each gap for the skill that owns the record of that gap.

## Scope

Scan `app/`, `frontend/src/`, `mocks/`, `tests/`, `infra/` and `.github/workflows/`. For one slice, scan only the files that the merged slice pull request changed (`gh pr view <number> --json files`).

## What to look for

| Shortcut | How to find it |
|---|---|
| Marker comments | `TODO`, `FIXME`, `HACK`, `XXX`, "temporary", "for now", "workaround", "alpha only", "not for production" |
| Skipped or weakened checks | `pytest.mark.skip`, `xfail`, `.skip(` or `.only(` in frontend tests, `eslint-disable`, `noqa`, `type: ignore`, `nosec`, a lowered coverage threshold, a CI job with `continue-on-error` |
| Stubbed or mocked integrations | Each external mock service in `mocks/`, and each dependency that `docs/adr/001-dependency-strategy.md` lists as an external mock. Link the `IF-` item in the interface register |
| Hardcoded configuration | A URL, a host name, a timeout, a limit or a feature flag in code that must change between environments |
| Reduced infrastructure | A Terraform setting chosen for the alpha, for example a lower SKU, one instance or a shorter retention. Compare it with `.github/instructions/org-standards.instructions.md` |

## Steps

1. Run the searches for the scope. Read each match in its context. Ignore matches in dependencies and generated files.
1. For each shortcut, write what it is, where it is (file and line), why the team took it (from the code, the ADR, the issue or the commit), and the **trigger** to revisit it. A trigger is an event or a date, for example "before the first real patient data", "when access to the integration environment is granted", "before beta" or a date.
1. Put each shortcut in one of these groups:
   - **Deferred work.** The shortcut does not affect clinical safety, security, data protection or accessibility. Record it as a risk in the RAID log.
   - **Gap.** The shortcut affects clinical safety, security, data protection or accessibility. It is not deferred work. List it as an open finding for its owner record: the hazard log (`dcb0129-hazard-log`), the threat model (`threat-model`), the DPIA (`nhs-dpia`), the accessibility audit (`accessibility-audit`), or a GitHub issue for the fix. Do not write that the gap is accepted, low risk or safe to defer.
1. For each `TODO` or `FIXME` comment, also propose a GitHub issue for the work and the removal of the comment. These comments in merged code break the organisational standards. The comment still goes in one of the groups above.
1. Give the list to the user in the chat, in these groups. Ask the user to confirm the deferred work, and the owner and the trigger for each item.
1. Add each confirmed item to `discovery/raid-log.md` with the `raid-and-traceability` skill:
   - Type: a risk (`R-NNN`). Use an issue (`I-NNN`) only when the shortcut already causes a problem.
   - Description: the shortcut, in one sentence.
   - Mitigation or next step: "Revisit when: [trigger]", and what the team will do.
   - Date: the date of the trigger, or "Date needed" if the trigger is an event.
   - Links: the `IF-`, `AR-`, `DEC-` or `HAZ-` identifiers. Add the GitHub issue number if there is one.
   - Source: "Deferred-work scan, slice N" or the milestone.
1. Update the existing items. If a shortcut in the RAID log is no longer in the code, close the item and give the reason. Do not add an item twice.

## Validation

- Make sure that each RAID item from the scan has an owner (or "Owner needed") and a trigger.
- Make sure that no gap in clinical safety, security, data protection or accessibility is recorded only as deferred work. Each gap has an open finding in its owner record.
- Make sure that the scan changed no code, tests or infrastructure.
