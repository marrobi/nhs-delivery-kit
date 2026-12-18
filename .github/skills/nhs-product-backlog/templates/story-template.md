# Story NNN — [Title]

**Journey**: [journey name/file reference]
**Priority**: [number from the journey priority in the high-level design]
**Slice**: [slice number, added in Step 6]
**Status**: Not ready — build context incomplete
**Source**: [for a story added or moved after the plan: the pull request that found it. Otherwise "Plan"]

## User Story

As a [persona],
I need to [action],
So that [benefit].

## Acceptance Criteria

### Functional
- [ ] Given [context], when [action], then [outcome]
- [ ] Given [context], when [action], then [outcome]

### Accessibility
- [ ] Keyboard navigable (Tab, Enter, Escape, Arrow keys)
- [ ] Screen reader announces purpose and state changes
- [ ] Meets WCAG 2.2 Level AA (verified via axe-core)
- [ ] Uses NHS Design System components

### Clinical Safety
- [ ] [criteria or N/A]

### Data Protection
- [ ] [criteria]

## Build Context

<!-- The NHS Product Owner fills the first 3 fields. The NHS Architect completes the rest in its second pass. -->

- **Depends on**: [story-NNN, or none]
- **Answered questions**: [Q-NNN — the direction in one sentence, or none]
- **Out of scope**: [what this story does not do]
- **ADRs**: [ADR-NNN — the decision in one sentence]
- **API contract**: [METHOD /path — request fields and types — response fields and types]
- **Data model**: [entities and fields read or written]
- **Pages and components**: [route — NHS Design System components]
- **Files to create or change**: [paths]
- **External dependencies**: [system — Real / Sandbox / Mock, from [ADR-001](../docs/adr/001-dependency-strategy.md) (dependency strategy) — `[SYSTEM]_BASE_URL`]
- **Synthetic data**: [records the story needs]
- **Validation commands**: [exact test and lint commands]
