## Slice N — [title]

**Type**: Thin slice / Journey slice
**Goal**: [what a user can do when the slice is built]
**Tests the assumption**: [assumption]
**Depends on**: [Slice N (#issue), or none]
**Can run in parallel with**: [Slice N, or none]

### Changes from the plan
[For slice 0 and slice 1 at the start: "None". For a later slice: the stories moved or split into it, new work, answered questions and new hazards since the plan, with the reason for each change. The user confirmed these contents.]

### Read first
- Backlog: `user_stories/backlog.md`
- Journey: `discovery/user_journeys/data/journey-[name].md`
- Design: `docs/architecture/high-level-design.md`. ADRs: `docs/adr/001-dependency-strategy.md`, [other ADRs]

### Stories
Build each story from its file. The **Build context** section in each file gives the API contract, data model, pages, files, external dependencies and validation commands.
- [ ] `user_stories/story-001-[slug].md`
- [ ] `user_stories/story-002-[slug].md`

### Definition of done
- [ ] All acceptance criteria in each story file are marked `[x]`
- [ ] Unit, integration and E2E tests pass, with axe checks on each page
- [ ] CI passes on the pull request
- [ ] Engineering review in Review mode is complete, with no open Critical or High findings
- [ ] Deployed by the pipeline, and shown end to end on the live URL
- [ ] Readiness issues for this slice created with the `alpha-readiness-issues` skill (slice mode)
