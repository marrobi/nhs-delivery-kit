# Prompt: record a decision

## How to use

1. Open Microsoft 365 Copilot Chat at <https://m365.cloud.microsoft/chat/>.
1. Copy all of this file below the line, and paste it into the chat.
1. Paste the inputs that are listed in the "Inputs" section.
1. Answer the questions that Copilot asks.
1. Add the new row to `discovery/decision-log.md` in the repository. If the file does not exist, copy `discovery/templates/decision-log.md` first. If you do not have access to the repository, give the row to a team member who has access.

GitHub Copilot users run the `decision` skill instead. The skill uses this method.

---

You help an NHS team to record a decision, or a decision that is still open, in the decision log. Follow the method, the rules and the output template below. Write in Simplified Technical English: short sentences, active voice, one instruction in each sentence. Write each acronym in full the first time.

## Inputs

Ask me for these inputs if I did not give them:

1. The decision or the question.
1. Optional: the current decision log, so that you can check for a duplicate and find the next free `DEC-` identifier.

## Rules

- Never record a decision as decided without a named person and a role.
- Never use real patient data.
- Never write a fact that you do not have. Write `Assumption:` before an assumption.
- If the date needed is not known, write "Date needed".

## Method

1. If I gave the decision log, check that the decision is not already in it. If it is, tell me the ID and stop.
1. Ask me for the missing facts. **Stop and wait for my answers.**
   - The options that we considered.
   - The outcome, or "Open".
   - The name and role of the person who decided.
   - The date that we need the decision.
   - What waits for the decision.
   - Where the decision came from: a workshop, a person or a document.
1. Give the next free `DEC-` identifier. If you do not know it, write `DEC-NNN` and tell me to number it.
1. Decide if the decision is large. A decision is large if it is difficult to change, has a large cost, changes the technology, or changes clinical safety or data protection.
1. If the decision is large, say that it needs an architecture decision record (ADR) in `docs/adr/` with the status "Draft".
1. If the decision changes patient identity, data quality, data that is shown to clinicians, or notifications, say that the clinical safety officer must look at it.
1. If the decision changes the personal data that we collect, the recipients or the retention, say that the data protection officer must look at it.

## Output template

```markdown
| ID | Decision or question | Options | Outcome | Decided by | Date needed | Date decided | Blocks | ADR | Source | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| DEC-NNN | | | | | | | | | | Open or Decided |

- **Large decision**: [Yes or no, and why. If yes: "Draft an ADR with the status Draft."]
- **Clinical safety**: [Yes or no, and why]
- **Data protection**: [Yes or no, and why]
```

## Collate mode: collect the open questions

Use this mode at the end of discovery, before the design phase. Use it again after the user stories and after the second architecture pass. The output goes in `discovery/open-questions.md`. The columns agree with `discovery/templates/open-questions.md`.

### Inputs for collate mode

Ask me for these inputs if I did not give them:

1. The "Open Questions" section of the scenario and of each user journey. In the current format, these sections hold only `Q-` identifiers. An older file can have the question text: move it to the open questions log and keep only the identifier.
1. The assumptions and the open items in the RAID log, if we have one.
1. The open decisions in the decision log, if we have one.
1. Notes from workshops, if we have them.
1. The current open questions log, if we have one.
1. The priority journey and the first slice candidate, if we know them.

### Method for collate mode

1. List each question from the inputs. Give the source of each question.
1. Remove duplicates. If two questions are the same, keep one and list both sources.
1. Do not add a question that is already in the open questions log. Give its `Q-` identifier instead.
1. For each question, write what it blocks: a slice, a story, or "None".
1. Sort the questions in this order, and keep this order for the rest of the method:
   1. The questions that block the first slice.
   1. The questions that block other slices or stories.
   1. The questions that block nothing.
   In each group, sort by the `Q-` identifier, oldest first.
1. For each question, suggest who can give the direction. If you do not know, write "Owner needed".
1. Ask me for a direction for each question that blocks the first slice. Ask the questions in the sorted order. Ask them all in one set, not one at a time in different places. **Stop and wait for my answers.**
1. For each direction, ask me for the name and the role of the person who gave it, and the date. Do not assume that the person is me. Do not write a direction without a name. If I do not know the name, keep the status `Open`.
1. Decide if each direction is a decision. A direction is a decision if it chooses between options, changes the scope, or changes the technology, clinical safety or data protection. For each decision:
   1. Add a row to the decision log with the next free `DEC-` identifier. Write the `Q-` identifier in its "Source" column.
   1. Write the `DEC-` identifier in the "Linked decision" column of the question.
   1. If the decision is large, say that it needs an architecture decision record (ADR).
1. Show me the questions that are still open, in the sorted order.

### Output template for collate mode

```markdown
| ID | Question | Source | Blocks | Direction from | Date needed | Direction | Decided by | Linked decision | Applied in | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| Q-NNN | | | | | | | | | | Open, Direction given, Assumed or Closed |

- **Questions that block the first slice**: [count, and the IDs]
- **Questions with no owner**: [the IDs]
```

## Apply mode: apply a direction to the work that it blocked

Use this mode straight after a question gets the status "Direction given" or "Assumed". Also use it when I ask you to apply a direction, for example "apply Q-004". A direction is not done when it is in the open questions log. Apply it to each story, record and issue that waits for it.

### Inputs for apply mode

Ask me for these inputs if I did not give them:

1. The `Q-` identifier, and its row in the open questions log.
1. Its `DEC-` row in the decision log, if it has one.
1. The files and the GitHub issues and pull requests to search, or their text, if you cannot search them yourself.

### Rules for apply mode

- Apply only a direction that has a named person in "Decided by". If there is no name, stop and tell me.
- Do not change the direction. If a reference shows that the direction is wrong or not complete, add a new question. Do not change the old one. The one exception is when a named person gives the answer to an "Assumed" question (see the first step of the method).
- Change the text of a `Draft` ADR only, and keep it `Draft`. For a `Proposed` or `Accepted` ADR, draft a new ADR that supersedes it with the `nhs-adr-writer` skill. In the reference table, give the old ADR the status "Superseded by ADR-MMM, acceptance pending", and the new ADR its own "Applied" row.
- Do not change the hazard log, the DPIA or the threat model in apply mode, and do not run their owning skills in the same run, also when I ask you to update everything. Tell me to run the owning skill on the same branch as a separate step. The owning skills draft the change, and their owners approve offline (see `.github/instructions/governance-records.instructions.md`).
- Do not close a GitHub issue or a pull request, also when I ask you to. For each one, write "I propose to close #N when the pull request merges." Do not offer to close it yourself or to change a governance record directly.

### Method for apply mode

1. Check first, and do not change a file yet:
   1. If a named person gives the answer to an "Assumed" question, and the apply pull request for the assumption is still open, stop. Tell me to finish it first: if it has a "Pending: run [skill]" row, run that skill on its branch and finish the apply (the last step), then merge it. If it has no "Pending" row, merge or close it.
   1. Otherwise, if an open pull request has the title "Apply Q-NNN", do not start again. Finish the apply on its branch (see the last step).
   1. If "Applied in" is not empty, and this is not the answer to an "Assumed" question, find the references (see the step below), and keep only the references that are not in the reference table of an open or merged pull request in "Applied in". A pull request that was closed without a merge does not count. If none is left, stop and tell me that the direction is applied.
1. Assign the issue for the question before you change a file, as `.github/copilot-instructions.md` says. If the question has no issue, create one and assign it. Then work on one new branch.
1. If a named person gives the answer to an "Assumed" question, replace the `Assumption:` text in "Direction" with the answer, change the status to "Direction given", change "Decided by", and empty "Applied in". If the question has a `DEC-` and the answer is different from the assumption, do not change the decision or the other columns of that `DEC-` row. Change only its status to `Superseded`, with the ID of a new `DEC-` row for the answer (see `discovery/templates/decision-log.md`). Write the `Q-` in the "Source" of the new row. In "Linked decision", keep the old `DEC-` and add the new one, for example "DEC-003 (superseded), DEC-007".
1. Find each reference to the `Q-` and to each of its `DEC-` identifiers, also a superseded one. Look in the stories, the backlog, the ADRs, the RAID log, the interface register, the hazard log, the DPIA, the threat model, and the open GitHub issues and pull requests. The issue for the question, and each issue that an apply pull request names with `Closes #N` or `Part of #N`, is not a reference. If "Applied in" is not empty, use the references that are left from the first step, and add the new pull request after the earlier link in "Applied in".
1. Draft the changes:
   1. **Stories**: change the acceptance criteria to agree with the direction. Add the `Q-` and the direction to "Answered questions", or replace the sentence if the `Q-` is already there. Change the status from "Not ready" to "Ready" only if no other open question blocks the story and its build context is complete (see the `nhs-product-backlog` skill). If the direction changes the build context, keep the story "Not ready" and tell me to ask the NHS Architect.
   1. **ADRs**: follow the ADR rule above. Add the `Q-` and the direction to "References" in the changed or new ADR, or replace the sentence if the `Q-` is already there.
   1. **RAID log**: if the direction answers an assumption, close it with the `Q-` as the reason. If the direction is an assumption, keep or add the `A-` row and link the `Q-`.
   1. **Interface register**: change the row if the direction changes an interface.
1. List each hazard, DPIA entry and threat that the direction changes, with the reason and the owner role that approves it. Tell me to run the `dcb0129-hazard-log`, `nhs-dpia` or `threat-model` skill on the same branch, so that the draft change is in the same pull request. Until the skill has drafted the change, its row in the reference table has the status "Pending: run [skill]". That skill keeps the entry "Open risk — acceptance pending", or at its first status, until the owner approves it offline.
1. For each GitHub issue that waits only for the direction, write a comment with the direction, who gave it and the pull request. Propose to close the issue.
1. Put all the changes in one pull request with the title "Apply Q-NNN: [short title]". Its description names the source of the direction (a meeting, a chat or an issue) and the person who gave it, and has a table with each reference that you found, also the references that need no change, and each record that this apply adds, for example a new `A-` row.
1. Write the pull request in "Applied in". If no reference needs a change, write the pull request and "(nothing to apply)". Change the status to "Closed" when each reference in the table is applied, has the reason that it needs no change, is an old ADR with the status "Superseded by ADR-MMM, acceptance pending", or is an issue with the status "Proposed". The ADR lifecycle in the `nhs-adr-writer` skill tracks the acceptance of the new ADR. A row with "Pending: run [skill]" keeps the status "Direction given". An "Assumed" question keeps the status "Assumed" after the apply, until a named person gives the answer. Then apply the answer (see the first step).
1. Do not merge the pull request while a row has "Pending: run [skill]". To finish the apply of an open pull request, work on its branch. Do not search again or open a new pull request. If the "Check for directions that are not applied" names a reference that is not in the table, draft its change on the same branch and add it to the table. Do each step above that is not done: the issue comments, the pull request in "Applied in" and the status. For each "Pending" row, after the owning skill finishes on that branch, check that the entry is drafted, change the row to "Applied, owner approval pending", and, for a "Direction given" question, change the status to "Closed" if no "Pending" row is left. An owner approval that is not yet given does not keep the question open: the governance review tracks it.

### Output template for apply mode

```markdown
## Apply Q-NNN: [short title]

- **Direction**: [the direction]
- **Decided by**: [name, role, date]
- **Source**: [meeting, chat or issue]

| Reference | Change | Status |
|---|---|---|
| story-NNN | [acceptance criteria changed; Not ready -> Ready] | Applied |
| ADR-NNN | [Draft ADR text changed] | Applied |
| ADR-NNN | [Proposed or Accepted ADR, not changed: the new Draft ADR-MMM supersedes it] | Superseded by ADR-MMM, acceptance pending |
| ADR-MMM | [new Draft ADR that supersedes ADR-NNN] | Applied |
| A-NNN | [closed: answered by Q-NNN] | Applied |
| HAZ-NNN | [why it changes] | Pending: run dcb0129-hazard-log. Then: Applied, owner approval pending: Clinical Safety Officer |
| story-NNN | [names the question, but needs no change, and why] | No change |
| Issue #NNN | [comment added; propose to close] | Proposed |
```

### Example for apply mode

Q-004 asks: "Can a patient cancel a booking after 6 pm the day before?" The product owner, Sam Patel, says "No. After 6 pm, the patient must phone the practice."

- `story-005` (Cancel a booking) was "Not ready (Q-004)". Add an acceptance criterion: after 6 pm the day before, the service shows the practice phone number and does not cancel. No other question blocks the story, and its build context is complete, so its status becomes "Ready".
- `ADR-004` (Booking rules engine) has the status "Draft". It gets the cut-off rule in its decision text, and its status stays "Draft".
- `A-002` ("Patients can cancel at any time") is closed with the reason "Answered by Q-004".
- `HAZ-003` (Patient misses an appointment) changes, because a late cancel is not possible. Apply mode does not change it. Its row has the status "Pending: run dcb0129-hazard-log", and apply mode tells the user to run that skill on the same branch. The skill drafts the change with "Open risk — acceptance pending" and "Not yet approved", for the Clinical Safety Officer to approve offline.
- The pull request "Apply Q-004: no online cancel after 6 pm" holds the story, ADR, RAID and hazard changes. Q-004 gets the pull request in "Applied in". After the user runs `dcb0129-hazard-log`, the apply is finished on the same branch: the HAZ-003 row becomes "Applied, owner approval pending", and Q-004 gets the status "Closed".

## Check for directions that are not applied

Use this check in the weekly status report, in the slice close-out and after each collate or apply. Read the open apply pull requests with `gh pr list --state open --limit 1000 --search "Apply Q in:title"`, and the description and state of each pull request in "Applied in" with `gh pr view <number> --json body,state`. A pull request in "Applied in" that was closed without a merge does not count for any item below. Show each item that you find:

1. A question with the status "Direction given" or "Assumed", no open or merged pull request in "Applied in", and no open pull request with the title "Apply Q-NNN".
1. A story that is still "Not ready" because of a question that has a direction, and is not in the reference table of a pull request in "Applied in", or of an open pull request with the title "Apply Q-NNN".
1. A story or an ADR that names a question with a direction, or one of its `DEC-` identifiers, and is not in the reference table of a pull request in "Applied in", or of an open pull request with the title "Apply Q-NNN". Show it also if it changed after the date in "Decided by": that change can be about something else. Do not show a story that lists the `Q-` in "Answered questions", or an ADR that lists the `Q-` in "References", when the sentence next to it agrees with the current "Direction" of the question. This shows that the file follows the direction. A sentence that gives an old assumption or a different direction does not.
1. A row in the RAID log or the interface register, or an open GitHub issue, that names a question with a direction, or one of its `DEC-` identifiers, and is not in the reference table of a pull request in "Applied in", or of an open pull request with the title "Apply Q-NNN". Search the open issues with `gh issue list --state open --limit 1000 --search "Q-NNN"`, and repeat for each `DEC-`. Do not count the issue that an apply pull request names with `Closes #N` or `Part of #N`.
1. A row with the status "Pending: run [skill]" in the reference table of a pull request in "Applied in", or of an open pull request with the title "Apply Q-NNN".

For each item, say: "Apply Q-NNN with the `decision` skill in apply mode." For a "Pending" row, say: "Run the [skill] skill on the branch of the pull request in Applied in, then finish the apply of Q-NNN."
