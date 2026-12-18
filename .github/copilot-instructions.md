# NHS Service — Copilot Instructions

You are working on an NHS digital service. Follow these project-wide standards in every interaction.

## Quality Expectations

**"Alpha" refers to the [GDS delivery phase](https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works) — it does NOT mean lower-quality code, incomplete implementations, or relaxed standards.** All code must be production-quality: fully tested, secure, accessible, and maintainable. Do not skip validation, error handling, security controls, tests, or accessibility requirements. Every standard in this file applies in full — no exceptions based on project phase.

## Product Context

This is a UK National Health Service (NHS) digital service following the [GDS Service Standard](https://www.gov.uk/service-manual/service-standard) (14 points) and [NHS Design System](https://service-manual.nhs.uk/design-system). See `.github/instructions/tech-stack.instructions.md` for the current technology stack.

## General Standards

- Follow existing patterns in the codebase before introducing new ones
- **Make the smallest complete change** — before you add an abstraction, a dependency, a workflow or a document, check whether an existing one meets the need. In your summary, say what you chose not to add and why. Never remove or reduce safety, accessibility, validation, error handling or tests to make a change smaller
- **No unauthorised mocking of services** — do not mock, stub, or fake cloud services, NHS APIs, databases, or other external dependencies unless `docs/adr/001-dependency-strategy.md` lists that dependency as an **external mock service**. An external mock is a separate service in `mocks/<system>/`, built from the published specification — never mock or stub code inside the application. The application always uses the real client and reads the base URL from required configuration, so it can point at the real system, an NHS sandbox or the external mock. Unit tests may mock external calls for isolation, but integration tests, E2E tests, and application code must use real services, real sandbox environments, or the external mock services listed in the ADR. If a dependency is unavailable, the code must fail — not silently degrade to a local substitute. Azure platform services, authorisation checks, NHS number validation, clinical logic under test and audit logging are never mocked outside unit tests. For cloud services with no local emulator (e.g. hosted AI/LLM APIs), see the Mocking Boundary in `testing.instructions.md` — an ADR authorising the integration is sufficient justification.

## Working with People

These rules apply to every agent and skill. Agents and skills do not repeat them.

- **Say what you will create** — before a step, tell the user the files and folders that you will create or change. When you finish, list what you created and changed.
- **Ask questions in one place** — ask the questions that block the current step all together, in one set. Add each other open question to `discovery/open-questions.md` with the `decision` skill. Do not keep questions in other documents.
- **People decide; agents record** — record a decision, a review or an agreement (`Reviewed`, `Agreed`, `Accepted`) only when a named person gives it. An agent can record it when that person tells it to in the chat: write the name, the role and the date next to the decision, and add "Recorded by agent on the instruction of [name]". Ask for the name. Do not assume that the person is the user.
- **Governance records change with the code** — draft the change to a governance record (for example the hazard log, the DPIA, the threat model or an ADR) in the same pull request as the code that it describes, and keep the changed entry unapproved. Owners who do not use GitHub approve offline, after a governance review, and a follow-up pull request records the approval. See `.github/instructions/governance-records.instructions.md`.
- **Never claim a check that no person made** — do not write that a person, the team, users or clinicians checked, tested, validated, reviewed or agreed something unless a record names that person and the date. Label generated content "Draft, AI-generated, not yet checked" until a named person reviews it. Write "Not yet checked with [users, the team or the named role]" when no check is recorded.
- **Write for stakeholders in Simplified Technical English** — use the `simplified-technical-english` skill for text that stakeholders read. It says where this applies.
- **State the current position, not the story** — documents say what is true now. Do not write a narrative of how the work happened, and do not add a date, a time or a "last updated" line for each change. Write a date only for a decision, an approval or a sign-off. Git history has the detail of each change.
- **Name each item with a label** — outside its owner file, give each identifier (`Q-`, `DEC-`, `HAZ-`, `R-`, `A-`, `I-`, `D-`, `TH-`, `ADR-`, a story, or a GitHub issue or pull request number) a label of 8 words or fewer from its owner file, in brackets on the same line, and link it to that file. Examples: `[Q-004](../discovery/open-questions.md) (which GP practices are in scope)` and "#42 (NHS login sandbox access)". GitHub links `#N` itself. Table rows have no anchors, so link to the file, or to the item's heading if it has one. A label is not a copy of the item. A bare identifier is allowed only in a table row that also has a title column, for example in the RAID log, the hazard log or the backlog: that column is its label. Status reports, READMEs, playbooks, and pull request and issue bodies have no bare identifiers. Stakeholder packs have no identifiers, except a `governance-review` pack (see the `stakeholder-pack` skill), which gives each identifier its label but no link, because packs have no file paths. A relative link does not work in a pull request or issue body, so write the path in code there.
- **Work on the current slice only** — before you start work, read `docs/delivery-state.md`, if it exists. Work only on what is in scope: the current slice, the readiness and foundation issues, and the next playbook step (see "One slice at a time" in the `next` skill). Only one slice build issue is open at a time. Record a request outside the scope as "Record each follow-up where it is owned" says, and ask the user before you do that work. Run `/next` to get the next step.
- **Assign the issue before work starts** — before you start work on a GitHub issue, assign it to the current user with `gh issue edit <number> --add-assignee @me`, unless it is already assigned to that user or to Copilot. Do not ask the user to assign it. If the command fails, tell the user and do not start work on an unassigned issue.
- **Name the issue in each pull request** — the description of each pull request names its issue on its own line: `Closes #N` when the pull request finishes the issue, or `Part of #N` when work on the issue remains after the merge. Write one keyword for each issue, because GitHub closes only the issue that comes right after a keyword. If there is no issue, create one and assign it first. This applies to each pull request that an agent opens, also with `gh pr create`, which does not use `.github/pull_request_template.md`.
- **Record each follow-up where it is owned** — do not leave a follow-up only in a pull request comment or in a catch-all issue. Record each one in the place that owns it:
  - a risk or a dependency in `discovery/raid-log.md` (the `raid-and-traceability` skill)
  - a clinical safety concern in `docs/clinical-safety/hazard-log.md` (the `dcb0129-hazard-log` skill), and a security or data protection gap in the threat model or the DPIA (see `.github/instructions/governance-records.instructions.md`)
  - a decision that is not made in `discovery/open-questions.md`, with a named person in "Direction from" (the `decision` skill)
  - a story for a named later slice in `user_stories/backlog.md`, and in that slice's GitHub issue if it has one (the `nhs-product-backlog` skill)
  - one fix with a named owner in its own GitHub issue

  Link each entry to the pull request that found it: in its Source column (the Links column in the threat model, the Measure cell in the DPIA), in the **Source** field of the story file for a story, or in the issue for a fix. Before you mark the pull request ready, list the entries and their links in the "Follow-ups" section of its description, or write "None".
- **Review locally before you push** — before you open a PR, push review fixes or request a Copilot review:
  1. Run the CI checks locally.
  1. Run one read-only code-review subagent on `git diff origin/main...HEAD`. It looks for correctness, security and personal data, tests that would fail without the change, docs that match the code, and identifiers with no label (see "Name each item with a label").
  1. Fix the Critical and High findings, and re-run the review until it is clean.
  1. After each edit, run again the checks that the edit affects. Report the commands that you ran, their results, the commit SHA that they ran on, and the checks that you did not run and why. Do not say that a change works, passes or is fixed without fresh results for that commit.

  Then use the Copilot online review only as a final check.

## NHS-Specific Rules

- **Never include real patient data** — use synthetic NHS numbers in the 999 range (e.g. `999 000 0018`), synthetic names, and placeholder dates
- **Health data is UK GDPR special category (Art. 9)** — always consider data protection implications
- User-facing pages use `nhsuk-frontend` components, follow the [NHS content style guide](https://service-manual.nhs.uk/content) and meet WCAG 2.2 Level AA. See `nhsuk-frontend.instructions.md` and the accessibility principle in `org-principles.instructions.md`

## Retrieving Current Versions and Resources

Do **not** rely on memory or the indicative versions recorded in this repository for anything that changes over time — they may be out of date. Be explicit: when you need the latest version of a dependency, framework, or component library, or the current contents of a design system, API, or standard, **retrieve it from the web or an MCP server** before acting. Pin or use the exact value you resolve — never guess from memory.

This applies whenever you would otherwise assume a version number, component, prop, or API shape, regardless of the specific technology in use (the current stack is defined in `.github/instructions/tech-stack.instructions.md`). For example: look up the latest stable release from the authoritative package registry or release notes before pinning a dependency; check the live [NHS Design System](https://service-manual.nhs.uk/design-system) and the component library's own documentation for available components and their props; and consult the current published documentation for NHS APIs, FHIR profiles, and external standards.

If web access or the relevant MCP server is unavailable, say so explicitly rather than guessing a version, component, or API.

## Rules in Other Files

These instruction files apply automatically to the paths shown. Read the file before you create or change a file of that type, also a new file. `org-standards` takes precedence over values in other files.

- All files: `org-principles`, `delivery-mode`, `tool-availability`
- Code, tests, infrastructure and build configuration: `coding`, `tech-stack`, `nhs-security` (also the threat model, the DPIA and the runbook), `org-standards` (also ADRs, the architecture and the runbook), `nhs-number` (also user stories)
- Their own file types: `terraform-azure-nhs`, `nhsuk-frontend`, `nhs-api`, `testing`, `performance`
- `discovery/` and the records in `docs/`: `discovery-docs`, `governance-records`, `plain-english`

Each file is `.github/instructions/<name>.instructions.md`.
