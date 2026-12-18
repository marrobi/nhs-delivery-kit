# Build Backlog

Build the slices in the order below. Each slice can be shown end to end on the deployed service once built.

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
**Tests the assumption**: [the riskiest assumption]
**Depends on**: Slice 0
**External dependencies**: [system — Real / Sandbox / Mock]
**Can run in parallel with**: [Slice N, or none]
**Status**: Not started / In progress / Complete
**Issue**: #[number]
- Story 001 — [title] — Ready
- Story 002 — [title] — Not ready: [Q-003](../discovery/open-questions.md) ([the question in 8 words or fewer])

## Decisions without an ADR

| Decision | Stories that rely on it | ADR |
|---|---|---|
| [decision] | story-NNN | To write in the NHS Architect second pass |

## Moved stories

| Story | From slice | To slice | Reason | Date |
|---|---|---|---|---|
