# Alpha Readiness Issues — the Issues

Use this list with the [alpha-readiness-issues skill](../SKILL.md). The skill gives the order, the delivery and the workflow.

## Foundation Issues (once)

| # | Issue | Role agent | Skill |
|---|---|---|---|
| F01 | CI/CD Hardening (environments, approvals, deployment slots or staged rollout, branch protection) | NHS Service Builder | `github-actions-pipeline` (hardening mode) |
| F02 | Alerting & Azure SRE Agent _(optional)_ | NHS Service Builder | `azure-sre-agent` |
| F03 | Azure Infra Security Review of the F01 and F02 changes. The baseline review ran in slice 0a, before the first deploy. F03 is part of the security gate in the `azure-nhs-deploy` skill for the F01 and F02 Terraform | NHS Quality Engineer | `azure-infrastructure-review` |
| F04 | Runbook & Deployment Docs, including "What is mocked in this alpha" from ADR-001 | NHS Service Builder | `azure-nhs-deploy` |

The CI pipeline and the deploy pipeline already exist from slice 0. F01 hardens them. Do not create them again.

**F01 has two parts**, as F02 does. Split the acceptance criteria:

- **Pull request (Copilot coding agent)**: the `environment:` and approval settings in the workflows, the Terraform for deployment slots or a staged rollout, and the branch protection recommendation.
- **Operator steps after merge (VS Code, with the operator's own `az login` and repository admin rights)**: apply the Terraform plan after the security gate in the `azure-nhs-deploy` skill passes, set the GitHub environment protection rules and required reviewers, and set branch protection on `main`. The Copilot coding agent cannot apply Terraform, reach Azure or change repository settings.

The pull request for F01 or F02 links the issue with `Part of #N`, not `Closes`, as "Name the issue in each pull request" in `.github/copilot-instructions.md` says. Close the issue after the operator steps are done.

## Slice Issues (after each slice)

| # | Issue | Role agent | Skill |
|---|---|---|---|
| S01 | Test Gaps — unit, integration and Playwright E2E for the slice's path | NHS Quality Engineer | `automated-testing`, `playwright-nhs-e2e` |
| S02 | Code Quality Review of the slice's changes: DRY, single responsibility, no dead code, consistent patterns, and the security basics | NHS Quality Engineer | `code-quality-review` |
| S03 | Security Review of the slice's changes, and an update to the threat model (`docs/architecture/threat-model.md`) for the slice's new data flows, endpoints and dependencies | NHS Quality Engineer | `security-review`, `threat-model` (update mode) |
| S04 | Accessibility Audit of the slice's pages | NHS Quality Engineer | `accessibility-audit` |
| S05 | Performance Check of the slice's endpoints and pages | NHS Quality Engineer | `performance-testing` |
| S06 | Content Review of the slice's pages | NHS Content Designer | — |
| S07 | DCB0129 Clinical Safety — update the hazard log for the slice | NHS Clinical Safety | `dcb0129-hazard-log` |
| S08 | DPIA — update for the slice's data and processors | NHS DPIA Advisor | `nhs-dpia` |
| S09 | GDS Assessment Evidence — add the slice's evidence | NHS Quality Engineer | `gds-service-standard` |
| S10 | Infrastructure Security Review — only when the slice changes infrastructure, identity, networking or deployed dependencies, including external mocks. S10 is part of the security gate in the `azure-nhs-deploy` skill for the slice's Terraform | NHS Quality Engineer | `azure-infrastructure-review` |
| S11 | Runbook & Deployment Docs Update — only when the slice changes deployment, configuration, dependencies, monitoring, recovery or support procedures | NHS Service Builder | `azure-nhs-deploy` |
| S12 | Slice Close-out — always the last issue for the slice. See "Slice close-out issue" below | NHS Delivery Lead | `alpha-readiness-issues`, `deferred-work-scan`, `stakeholder-pack` (show and tell) |

## Slice close-out issue

S12 closes the slice. It depends on all other issues for the slice. Its acceptance criteria are:

- [ ] Each S-issue for the slice is closed, with a link to its pull request or a short reason for "nothing to add". In `one-per-slice`, before merge, each issue has its commit on the branch or its "nothing to add" reason in the pull request, and is in the pull request's closing list.
- [ ] Each Critical and High finding from the slice is fixed. Each other finding is recorded as "Record each follow-up where it is owned" in `.github/copilot-instructions.md` says.
- [ ] Each follow-up from the slice's pull requests is recorded as "Record each follow-up where it is owned" in `.github/copilot-instructions.md` says, and listed in the "Follow-ups" section of its pull request.
- [ ] Each owner approval that the slice needs (the hazard log, the DPIA, the threat model or an ADR) is recorded as "Record an approval" in `.github/instructions/governance-records.instructions.md` says, or is listed in S12 as pending with its owner. Owners can approve offline after merge, so a pending approval does not stop S12 from closing. Never record an approval that the owner did not give.
- [ ] The `deferred-work-scan` skill has run on the slice's changes. Each shortcut that the team confirms is in the RAID log with an owner and a trigger to revisit it. Each gap in clinical safety, security, data protection or accessibility is an open finding in its owner record, not deferred work.
- [ ] The audit log review in step 7 of the `azure-nhs-deploy` skill is done for the slice's deployment.
- [ ] The high-level design, the threat model and the traceability table match the code. Each new decision has a `Draft` ADR or a named person has accepted it.
- [ ] The backlog (`user_stories/backlog.md`) shows the slice as `Complete` (Step 6b of the `nhs-product-backlog` skill). Each story that the "Story gate" in the skill moved or split is in its new slice.
- [ ] The show and tell for the slice is done, or planned with a date.
- [ ] The slice's build issue is closed.

When you close S12, update `docs/delivery-state.md`: remove the slice from "Slices in readiness" and add a row to "Moves" with who confirmed the close-out (checkpoint 7 in the `next` skill).

## Issue F02 — Alerting & Azure SRE Agent (optional)

Ask the user two questions: does the team want to adopt the Azure SRE Agent, and is the subscription registered for it? To check registration, follow "Check availability" in `.github/skills/azure-sre-agent/SKILL.md`. Record the answer at the top of issue F02 as **Variant: Alerting and SRE Agent** or **Variant: Alerting only**, with the reason. Use that variant for issue F02 and for the later issues.

Read `.github/skills/azure-sre-agent/SKILL.md` and its [build workflow](../../azure-sre-agent/references/build-workflow.md). Map every alert to the hosting platform, database and monitoring resources that `infra/` **actually** deploys.

**Alerting only.** Acceptance criteria must:
- Add the alert rules and action group, with plan-time `terraform test` coverage, as in Step 3 of the build workflow
- Record the decision in an ADR, with "Azure SRE Agent: not adopted" and the reason (team decision, or subscription not registered) as a rejected or deferred option
- Create the operations section the alerts link to (for example `docs/runbook.md`)
- Not add the `sre-agent` module, the `sre_agent_enabled` variable, agent configuration, scripts or operator rehearsal

**Alerting and SRE Agent.** Name the alpha environment that will have the agent enabled. Acceptance criteria must:
- Split what the Copilot Coding Agent delivers in the PR (ADR, Terraform, config files, scripts, offline tests, runbook section) from **operator steps** done after merge (apply the plan, prove private telemetry access, apply and verify agent configuration, rehearse one fault)
- Include the guardrails from the skill as testable criteria (UK region, approved model provider, `Low` access, `Review` mode, read-only roles, no public telemetry, required Agent Unit cap, feature flag)
- Require plan-time `terraform test` coverage and an offline CI test for the agent configuration
- Create the operations section the alerts and agent skills link to (for example `docs/runbook.md`); it is written before the Runbook issue
- Hand off to the NHS DPIA Advisor, NHS Clinical Safety and NHS Architect agents

Because issue F02 comes first, make the later issues build on it:

| Issue | Both variants | Alerting and SRE Agent only |
|---|---|---|
| F03 Infra security review | Audit the alert rules and action group | Audit the agent's roles, subnet, NSG, region and access level |
| F04 Runbook | Extend the operations section from F02; do not replace it | Keep the agent section: open, guardrails, disable, delete threads, rehearsal record |
| S07 Clinical safety (first slice loop) | Cite alerts and the runbook as detection controls for "service unavailable" hazards | Add the hazard "agent proposes an incorrect cause or remediation" |
| S08 DPIA (first slice loop) | — | Record Microsoft as processor for agent conversations, storage region and inference location |
| S09 GDS evidence | Use alerts and the runbook for point 14 | Use the rehearsal record and guardrails for point 14 |

If issue F02 is skipped completely, issue F04 creates the operations section, and none of the later issues refer to alerts from F02 or to the SRE Agent.
