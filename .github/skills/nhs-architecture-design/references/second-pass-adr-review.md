# Second Pass — ADR Review (After User Stories)

Use this workflow with the [nhs-architecture-design skill](../SKILL.md).

This workflow runs **after the NHS Product Owner** has created user stories in `user_stories/`. The stories reveal detailed technical decisions that were not visible during the initial architecture phase — data models, integration patterns, auth flows, error handling strategies, and more. This pass identifies and creates the ADRs needed. Expect to write several ADRs in this pass, one for each new decision.

## Step 1 — Read User Stories and Architecture

Read all input artefacts:
1. `user_stories/story-*.md` — all user stories with acceptance criteria
2. `user_stories/backlog.md` — the slices, their order and their dependencies, and the decisions without an ADR that the NHS Product Owner found
3. `docs/architecture/high-level-design.md` — the high-level design and its Decisions table
4. `docs/adr/` — the ADRs, including `docs/adr/001-dependency-strategy.md` (what is real, sandbox or mock)
5. `discovery/scenarios/scenario.md` — problem statement and scope
6. `discovery/user_journeys/data/journey-*.md` — original user journeys
7. `discovery/open-questions.md` — open questions and the directions given
8. `docs/architecture/threat-model.md` — the threats and their mitigations

## Step 2 — Identify Required ADRs

Analyse the stories for architectural decisions that should be recorded. Look for:

- **Technology choices** implied by stories (database type, auth provider, API gateway, caching strategy)
- **Design patterns** required (event-driven, CQRS, repository pattern, service layer)
- **Integration decisions** (NHS API choices, FHIR resource types, external service contracts)
- **Data model decisions** (entity relationships, storage format, retention, backup strategy)
- **Security decisions** (auth strategy for user roles, session management, PII handling)
- **Infrastructure decisions** (scaling approach, queue/cache needs, monitoring strategy)

Present the list of ADR topics to the user with a brief rationale for each:

> Based on the user stories, I recommend creating these ADRs:
>
> 1. **ADR-NNN: [Topic]** — [why this decision matters, which stories drive it]
> 2. **ADR-NNN: [Topic]** — [why this decision matters, which stories drive it]
> 3. ...
>
> Do you want to add, remove, or change any of these?

Include each decision without an ADR that the NHS Product Owner found in `user_stories/backlog.md`, and each row in the Decisions table of the high-level design that has no ADR.

**Wait for the user's response before proceeding.**

## Step 3 — Create the ADRs

Read the `nhs-adr-writer` skill (`.github/skills/nhs-adr-writer/SKILL.md`) for the ADR template and rules. For each agreed ADR topic:

1. Create the ADR file in `docs/adr/` with the next free number. Write one decision in each ADR
2. Follow the MADR format from the skill
3. Include alternatives considered with trade-offs
4. Reference the user stories that drive the decision
5. Document NHS-specific constraints that influenced the choice
6. Write the "Summary" section in Simplified Technical English for stakeholders

## Step 4 — Update the ADR Index, the High-Level Design and the Diagrams

1. Update `docs/adr/README.md` to include all new ADRs.
2. Add a row for each new ADR to the Decisions table in `docs/architecture/high-level-design.md`. Update the other sections of the high-level design that the new ADRs change. Set the high-level design status to `Draft` until a named person reviews the changed sections.
3. Check that each decision in the high-level design now has an ADR. Tell the user about each gap that remains.
4. Update `docs/architecture/architecture.drawio` to match the new ADRs. Add other diagrams if they help, for example a data model or the sequence of an auth or integration flow (as `.mmd` files).
5. Export all diagrams to PNG with `scripts/export-diagrams.sh docs/architecture`, and check each PNG (see "Check the PNG" in [references/architecture-diagram.md](architecture-diagram.md)).
6. Update the threat model with the `threat-model` skill in update mode, for each component, data flow or trust boundary that the new ADRs change.

## Step 5 — Check the Slice Order

Read the slices in `user_stories/backlog.md`. Check that each slice comes after the slices and ADR decisions that it depends on. Check that each external dependency of a slice is available in its alpha approach (real, sandbox or mock service). Tell the user about each problem, and suggest a new order. Do not change the order without agreement.

## Step 6 — Complete the Build Context in Each Story

Each story has a **Build context** section (see the `nhs-product-backlog` skill). The NHS Product Owner fills the slice fields. You complete the technical fields, so that an agent on a lower-cost model can build the story without design decisions:

- **ADRs**: each ADR that applies, with its decision in one sentence.
- **API contract**: method, path, and the request and response fields with their exact names and types.
- **Data model**: the entities and fields that the story reads or writes.
- **Pages and components**: routes, and the NHS Design System components for each page.
- **Files to create or change**: the paths, from the project structure in the implementation skill.
- **External dependencies**: each system, its alpha approach from ADR-001 (dependency strategy), and the configuration setting for its base URL.
- **Synthetic data**: the records that the story needs, made with the `nhs-synthetic-data` skill.
- **Validation commands**: the exact test and lint commands that prove the story is done.
- **Out of scope**: what the story does not do.

Collect each new question in `discovery/open-questions.md` with the `decision` skill. Then set the **Status** field in each story file:

- `Ready` — the build context is complete and no open question blocks the story.
- `Not ready (Q-NNN)` — an open question blocks the story. Tell the user which question.

Update the status of each story in `user_stories/backlog.md`, and in the slice's GitHub issue if it has one, to match.

## Handoff (Second Pass)

Once the ADRs and the build context are complete, tell the user:
> ADRs are ready in `docs/adr/`, and each ready story has its build context. Switch to the **NHS Service Builder** agent to build slice 0: the scaffold and the CI pipeline, in one pull request. Then build the slices in `user_stories/backlog.md` in order. Each slice after slice 1 gets its GitHub issue when the slice before it passes the story gate (Step 7 of the `nhs-product-backlog` skill).
