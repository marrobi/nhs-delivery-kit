---
name: alpha-readiness-issues
description: 'Use after a slice is built and its stories are done or moved, to plan readiness issues. Foundation: CI/CD, alerting, SRE Agent, infra review, runbook. Slice: tests, quality, security, threat model, accessibility, performance, content, clinical safety, DPIA, GDS, close-out. Not for issue work: use its agent and skill.'
---

# Alpha Readiness Issues

Plan the GitHub issues that harden the alpha and collect the assessment evidence. Each issue is tailored to the **actual tech stack, architecture, and service** that the team built — never generic.

You produce issue template files — you do **not** write application code, tests, or infrastructure.

The readiness work is a **loop**. Run the foundation issues once. Then run the slice issues after each slice is merged, so that the hardening and the evidence grow with the service. A 2-day workshop may build only 1 slice. The loop still gives complete evidence for that slice.

## Modes

| Mode | When | Issues | Folder |
|---|---|---|---|
| **Foundation** | Once, after slice 0b (deployment) or after slice 1 | F01–F04 | `docs/alpha-readiness-issues/foundation/` |
| **Slice N** | After the pull request for slice N is merged | S01–S09, plus S10–S11 when triggered, then S12 close-out, scoped to slice N | `docs/alpha-readiness-issues/slice-N/` |

Ask the user which mode to run if the request does not say. In slice mode, ask for the slice number if it is not given.

## Delivery mode

Read `.github/instructions/delivery-mode.instructions.md`.

- **`workshop-2-day`**: on Day 2, run foundation mode, then slice mode for each slice built on Day 1. If the team builds another slice on Day 2, run slice mode again for it.
- **`multi-week`**: run foundation mode in the first build sprint. Run slice mode in the sprint after each slice is merged, or in the same sprint if there is time. Propose a sprint for each issue, show the proposal and wait for confirmation. Record the sprint in the Sprint section of each issue file.
- **Readiness pull requests**: `one-per-slice` or `one-per-issue`. See "Deliver the slice issues" below.

## Prerequisites

- `.github/instructions/tech-stack.instructions.md` — tech stack choices
- `.github/instructions/org-standards.instructions.md` — organisational policies (if defined)
- `docs/architecture/high-level-design.md` — high-level design, and the ADRs in `docs/adr/`
- `docs/adr/001-dependency-strategy.md` — what is real, sandbox or mock
- `user_stories/backlog.md` and `user_stories/story-*.md` — slices and user stories
- Application code in the repository. In slice mode, the slice's pull request is merged.

## The Issues

[references/issues.md](references/issues.md) has the foundation issues (F01–F04), the slice issues (S01–S12) with the role agent and the skill for each, the slice close-out (S12) criteria, and the questions and criteria for issue F02 (alerting and the Azure SRE Agent). Read it before Step 2.

## Slice Issues (after each slice)

Scope each issue to slice N: its stories, its pages and endpoints, its external dependencies, and its commit range (from the merged pull request). Do not review or rewrite the rest of the service, except where slice N changed it.

### Story gate

Do not write or create the slice issues until each story in slice N is resolved:

1. List each story in slice N (from `user_stories/backlog.md`) with its state: done, partly done or not started. At this point, a story is done when each acceptance criterion in its file is marked `[x]` and its code is in the slice's merged pull request. The other items in the slice's definition of done (see Step 6b of the `nhs-product-backlog` skill) can come after the readiness issues, for example the deployment after S10.
1. For each story that is not done, stop. Follow "Complete a Slice or Move Its Stories" (Step 6b) to move it or split it. The user chooses the later slice.
1. Continue only when each story that remains in slice N is done. Do not mark slice N `Complete` here: that happens when its whole definition of done is met.
1. When the gate passes, update `docs/delivery-state.md` to "Story gate passed" (see "Update the state record" in the `next` skill). Tell the user that the next slice gets its GitHub issue when this slice's build issue is closed (see "One slice at a time" in the `next` skill): the NHS Product Owner refines it and creates it with Step 7 of the `nhs-product-backlog` skill. Do not create it yourself.

### Order of the slice issues

Create and deliver the slice issues in this order:

1. S10 and S11, when triggered. S10 is part of the security gate in the `azure-nhs-deploy` skill: deliver triggered S10 and S11 first, so that the operator can apply the slice's Terraform when it changes. In `one-per-slice`, they share one pull request. It uses `Part of #N` for an issue that still has operator steps after merge, and you close that issue after the apply and the verification. In `one-per-issue`, each has its own pull request. The other issues start after all triggered S10/S11 pull requests merge and, if the slice changes Terraform, the apply is done.
1. S01–S06.
1. S07–S09, after S10 and S11, so that the compliance evidence reflects their results.
1. S12, last.

### Deliver the slice issues

Read **Readiness pull requests** in `.github/instructions/delivery-mode.instructions.md`:

- **`one-per-issue`**: the role agent of each issue delivers it in its own pull request, in the order above. Assigning the Copilot coding agent to each issue on GitHub gives this value.
- **`one-per-slice`**: one coordinating agent, the NHS Delivery Lead in VS Code or the Copilot CLI, delivers the slice issues on one branch, with one commit for each issue, in the order above. Triggered S10 and S11 still have their own pull request first. It opens one pull request for the other issues. The pull request closes each of them except S12, with one `Closes` line for each issue and a `Part of #N` line for S12, as "Name the issue in each pull request" in `.github/copilot-instructions.md` says. After merge, the coordinator checks the last S12 criteria and closes S12.

**Fresh eyes in `one-per-slice`.** The coordinator does no issue work itself. It keeps the order, starts the subagents and collects their results:

1. For each issue, start a new subagent with the role agent and the skill that the issue names.
1. Give the subagent only the issue file, the diff of the slice's merged build pull request and the current code. It does not see the conversations of the other subagents.
1. The subagent does the work, commits its own changes and returns a short result: the commit, or "nothing to add" with the reason.
1. After the last issue, follow "Review locally before you push" in `.github/copilot-instructions.md`. Its read-only review subagent on the whole branch is the final independent check.

If subagents are not available, use a new session for each issue, on the same branch and in the same order.

**Check the conditional issues for every slice.** Record whether S10 and S11 are needed and why in the proposed issue summary. Review only the changed infrastructure and its affected connections; update the existing runbook, including what is mocked. Do not rerun or recreate the whole foundation baseline. Include any required post-merge operator steps and verification in their acceptance criteria.

**Update, do not rewrite.** S07, S08 and S09 update the existing documents (`docs/clinical-safety/hazard-log.md`, `docs/dpia/dpia.md`, `docs/gds-assessment.md`). The first slice creates them. Later slices add to them. Each external mock service in the slice needs a hazard log entry and a DPIA note.

**Keep the loop light.** The slice's definition of done already covers unit tests, E2E tests with axe checks, CI and the engineering review. S01–S05 look for gaps, not for work that the slice already did. If a check has nothing to add for the slice, write that in the issue, and close it with a short reason.

## Workflow

### Step 1 — Read the Codebase

Read `tech-stack.instructions.md`, `org-standards.instructions.md`, the ADRs, the backlog, the user stories, and scan actual code (routers, pages, config). In slice mode, read the slice issue, its stories and the actual patch of its merged pull request with `gh pr diff <number>`. Also use `gh pr view <number> --json files,commits,mergeCommit` for file and commit metadata; metadata is not a substitute for the patch. Then run the "Story gate". Summarise findings and **wait for user confirmation** before proceeding.

### Step 2 — Generate Issues

For each issue, read the role agent and skill listed in [references/issues.md](references/issues.md), then write acceptance criteria using **actual** tools, commands, file paths, and frameworks from the tech stack. In slice mode, name the actual stories, pages, endpoints and files of the slice.

Save each issue to its mode folder, for example `docs/alpha-readiness-issues/foundation/F01-cicd-hardening.md` or `docs/alpha-readiness-issues/slice-1/S03-security-review.md`. Use the template in [templates/issue.md](templates/issue.md). Only the S12 file has the Approvals section.

### Step 3 — Present Summary and Create on GitHub

Present the issue titles and role agent/skill assignments. In `multi-week` mode, also present the proposed sprint for each issue. **Wait for user confirmation** before creating on GitHub.

Use `gh issue create --title "..." --body-file <file> --label "..."` for each issue. Create the foundation issues in the table order in [references/issues.md](references/issues.md), and the slice issues in "Order of the slice issues". Prefix slice issue titles with the slice, for example `Slice 1 — S03 Security Review`. Do **not** use `--assignee` — the user will assign Copilot with the listed role agent on GitHub.

Add a link to each new slice issue in the slice's build issue, so the slice issue shows its readiness work. Add the list of the other slice issues to S12, so that it shows what must close first. Then update `docs/delivery-state.md` to "Readiness issues created", with the S12 issue in "Slices in readiness" (see "Update the state record" in the `next` skill). If this was the last open item in the build issue's definition of done, show the list to the user and close the build issue after the user confirms.

**Assign before work starts.** The agent assigns the issue before it starts work (see "Assign the issue before work starts" in `.github/copilot-instructions.md`). To give an issue to the Copilot coding agent instead, the user assigns Copilot with the listed role agent on GitHub. In `one-per-issue`, work on one issue at a time for each assignee. In `one-per-slice`, the coordinator assigns all the slice issues before it starts, and works on one slice branch at a time.

## Rules

- **Do not assign issues** — create issues without `--assignee`. See "Assign before work starts"
- **Read the tech stack, don't guess** — every tool/command/framework reference must come from `tech-stack.instructions.md` or the actual codebase
- **Read organisational standards** — read `.github/instructions/org-standards.instructions.md` for organisational policies. Generate issues that reference org standards for acceptance criteria (e.g. coverage thresholds, secret scanning, deployment strategy). Standards defined in org-standards take precedence over values that may be defined anywhere else in the repository.
- **Read the role and skill files** — each issue's acceptance criteria should align with the assigned role and skill
- **Save first, then summarise** — never type out full issue content in chat
- **One file per issue** — independently copyable into a GitHub Issue
- **Scope slice issues to the slice** — never re-audit the whole service in slice mode; name the slice's stories, pages, endpoints and commits
- **No hardcoded technology references** — if you can't find the tech choice, ask the user
