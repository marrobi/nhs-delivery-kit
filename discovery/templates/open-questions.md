# Open questions

<!-- Copy this file to discovery/open-questions.md. Delete the example row and this comment. -->

**Service**: [service name]
**Owner**: [named person or role]

The open questions log collects the questions that discovery and design find in one place. Its purpose is to get a direction for each question before the build, so that the agents that build the service do not guess.

## When to update

- Collate the questions at the end of discovery, before the design phase. Use the `decision` skill in collate mode.
- Collate again after the NHS Product Owner writes the stories, and after the second pass of the NHS Architect.
- Add a question when a workshop, a story or an ADR finds a new question.

This file is the only list of open questions. The collate method in `discovery/prompts/decision.md` gives the sort order, and how to link a direction to the decision log.

## Columns

| Column | Content |
|---|---|
| ID | `Q-NNN` |
| Question | The question, in one sentence |
| Source | Where the question came from. Example: `journey-book-appointment`, `A-004`, `DEC-002`, a workshop file, `story-007` |
| Blocks | The slice or the story that cannot start without a direction. Write "None" if the question does not block work |
| Direction from | The named person or role who can give the direction |
| Date needed | The date that we need the direction. Write "Date needed" if it is not known |
| Direction | The answer, or the direction that the team gives. Write `Assumption:` before an assumption that the team agrees to use until the answer is known |
| Decided by | The named person who gave the direction, and the date |
| Linked decision | The `DEC-` identifier, if the direction is a decision for the decision log. If a later answer supersedes it, keep the old identifier and add the new one, for example "DEC-003 (superseded), DEC-007" |
| Applied in | The pull request that applies the direction to the work that it blocked, with "(nothing to apply)" if no reference needed a change. Leave it empty until apply mode runs |
| Status | Open, Direction given, Assumed or Closed |

## Rules

- Each question has an owner in "Direction from", and a date needed.
- A question that blocks a slice must have the status "Direction given" or "Assumed" before the slice starts.
- If a direction is a large decision, record it in `discovery/decision-log.md` with the `decision` skill. Put the `DEC-` identifier in "Linked decision".
- If a direction is an assumption, add it to the RAID log with the next free `A-` identifier.
- When a question gets the status "Direction given" or "Assumed", apply the direction to the work that it blocked. Use the `decision` skill in apply mode, and write the result in "Applied in".
- Do not delete a question. Change its status to "Closed" and give the reason. An "Assumed" question stays open until a named person gives the answer. A question with a direction is "Closed" only when "Applied in" is filled and the closing rule in the apply mode method of `discovery/prompts/decision.md` is met.
- Never add real patient data.

## Questions

| ID | Question | Source | Blocks | Direction from | Date needed | Direction | Decided by | Linked decision | Applied in | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| Q-001 | Example: can patients book for a family member? | journey-book-appointment | Slice 1 | Product owner | YYYY-MM-DD | | | | | Open |
