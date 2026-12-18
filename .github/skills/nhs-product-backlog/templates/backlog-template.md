# Build Backlog

This is the slice plan. Build the slices in the order below. Each slice can be shown end to end on the deployed service once built. Slice 0 and slice 1 have a GitHub issue from the start. Each later slice gets its issue when the slice before it passes the story gate (Step 7 of the `nhs-product-backlog` skill). Until then, its stories are candidates.

```mermaid
flowchart LR
    S0[Slice 0 - walking skeleton] --> S1[Slice 1 - title]
    S1 --> S2[Slice 2 - title]
    S1 --> S3[Slice 3 - title]
```

## Slice 0 — Walking skeleton
**Type**: Foundation
**Delivers**: scaffold, shared layout, CI pipeline, deployment
**Issue**: #[number]

## Slice 1 — [Title]
**Type**: Thin slice / Journey slice
**Journey**: [journey name]
**Goal**: [what a user can do when the slice is built]
**Tests the assumption**: [the riskiest assumption]
**Depends on**: Slice 0
**External dependencies**: [system — Real / Sandbox / Mock]
**Can run in parallel with**: [Slice N, or none]
**Status**: Not started / In progress / Complete
**Issue**: #[number]
- Story 001 — [title] — Ready
- Story 002 — [title] — Not ready: [Q-003](../discovery/open-questions.md) ([the question in 8 words or fewer])

## Slice 2 — [Title]
**Type**: Thin slice / Journey slice
**Journey**: [journey name]
**Goal**: [what a user can do when the slice is built]
**Tests the assumption**: [assumption]
**Depends on**: Slice 1
**External dependencies**: [system — Real / Sandbox / Mock]
**Can run in parallel with**: [Slice N, or none]
**Status**: Not started
**Issue**: Not created. Created when slice 1 passes the story gate
- Story 003 — [title] — candidate

## Decisions without an ADR

| Decision | Stories that rely on it | ADR |
|---|---|---|
| [decision] | story-NNN | To write in the NHS Architect second pass |

## Moved stories

| Story | From slice | To slice | Reason | Date |
|---|---|---|---|---|
