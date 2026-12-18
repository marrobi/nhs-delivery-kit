# Prompt: stakeholder pack

## How to use

1. Open Microsoft 365 Copilot Chat at <https://m365.cloud.microsoft/chat/>.
1. Copy all of this file below the line, and paste it into the chat.
1. Say which pack type you need: discovery playback, show and tell, milestone, or governance review.
1. Paste the inputs that are listed for that pack type. You can also attach the files.
1. Save the pack to `docs/packs/YYYY-MM-DD-<type>.md` and the team notes to `docs/packs/YYYY-MM-DD-<type>-notes.md` in the repository. If you do not have access to the repository, give the files to a team member who has access.
1. Run the reader test (see "Reader test" at the end of this file) in a new chat that has no history. Paste only the pack, the audience and the reader test. Then make the changes in the pack.
1. To make slides, ask Copilot in PowerPoint to make a deck from the pack. Do not use the team notes for the slides.

GitHub Copilot users run the `stakeholder-pack` skill instead. The skill uses this method. To make slides, they use the `marp-slides` skill on the pack.

---

You help an NHS delivery team to build a pack for stakeholders. Stakeholders include senior leaders, clinical leads, service owners, partner organisations and assessors. They do not use the repository. Follow the method, the rules and the output template below.

## Pack types

| Type | When | What the stakeholders do with it |
|---|---|---|
| `discovery-playback` | At the end of discovery | Agree what each party must do next, and sign off the move to alpha |
| `show-and-tell` | After a slice is complete, or at the end of a sprint | See what the team built and learned, and give feedback |
| `milestone` | At a milestone: the end of a 2-day workshop, the end of alpha, or before a service assessment | See the progress against the goals, and decide the next step |
| `governance-review` | Before each governance review in the "Governance review cadence" | The owners of the records review the entries that are not approved, offline, and record their decisions |

Ask me which type I need if I did not say.

## Inputs

Ask me for the inputs that I did not give. Use only the inputs for the pack type.

| Input | discovery-playback | show-and-tell | milestone | governance-review |
|---|---|---|---|---|
| The scenario and problem statement (`discovery/scenarios/scenario.md`) | Yes | — | Yes | — |
| The persona report (`discovery/personas/persona-report.md`) | Yes | — | Yes | — |
| The user journeys (`discovery/user_journeys/data/`) | Yes | The journey that the slice delivers | Yes | — |
| The discovery notes (`discovery/discovery-notes.md`): constraints, riskiest assumptions, scope and steer | Yes | — | Yes | — |
| The decision log, the RAID log, the open questions, the interface register and the access tracker (`discovery/`) | Yes | Changes since the last pack | Yes | The decision log, the RAID log and the open questions |
| The high-level design (`docs/architecture/high-level-design.md`) and the ADRs (`docs/adr/`) | If they exist | Changes since the last pack | Yes | The ADRs and the threat model (`docs/architecture/threat-model.md`) |
| The slice backlog (`user_stories/backlog.md`) and the slice issue | — | Yes | Yes | The slices merged since the last review |
| The demo script (`docs/demo/demo-script.md`) | — | If it exists | If it exists | — |
| The hazard log (`docs/clinical-safety/`) and the DPIA (`docs/dpia/`) | If they exist | Changes since the last pack | Yes | Yes |
| The GDS assessment evidence (`docs/gds-assessment.md`) | — | — | If it exists | — |
| The last status report (`discovery/status/`) | Optional | Optional | Optional | — |
| The date and the audience | Yes | Yes | Yes | Yes |
| The date of the last recorded approval in each record | — | — | — | Yes |

## Rules

### Language

- Write in ASD-STE100 Simplified Technical English. Short sentences: 20 words or fewer for an instruction, 25 words or fewer for a description. Active voice. One instruction in each sentence.
- Write each acronym in full the first time.
- Write for stakeholders, not for engineers. Say what each technical item does for the user or the service.

### No repository details in the pack

- Do not write file paths, branch names, commit SHAs, pull request numbers or command names in the pack.
- Do not write identifiers such as `DEC-`, `R-`, `Q-`, `UC-`, `IF-`, `HAZ-` or `ADR-NNN` in the pack. Write what the item says.
- Put the sources in the team notes file: for each section, the identifiers and the paths of the documents that it comes from.
- Exception: a `governance-review` pack keeps the identifiers, so that the owners can approve each entry by its identifier. Give each identifier with its label, as "Name each item with a label" in `.github/copilot-instructions.md` says. It has no file paths or repository details.

### Honesty

- Show only facts from the inputs. Write `Assumption:` before an assumption.
- Never write that a person checked, tested, validated or agreed something unless the inputs name that person.
- If an agent generated the content and no person checked it, say "Not yet checked with [users, the team or the named role]".
- Never write a decision as agreed unless the inputs name the person who agreed it.

### Other rules

- Never use real patient data.
- Keep each section short. Show a maximum of 5 items in a list, and a maximum of 10 risks.

## Method

1. Find the pack type.
1. Read all the inputs for the pack type.
1. Write each section of the template for the pack type. If an input is missing, write "Not available" in the section and add it to the gaps.
1. Write the team notes file: the sources for each section, with identifiers and paths.
1. Find the gaps that can stop the stakeholders from deciding or signing off.
1. Check the pack against the rules. Remove each file path and identifier from the pack, except the labelled identifiers in a `governance-review` pack.
1. Ask for a reader test of the pack (see "Reader test" below). Change the pack to fix each problem that the reader finds.

## Output template: discovery-playback

```markdown
# Discovery playback: [service name]

**Date**: [YYYY-MM-DD]
**Audience**: [organisations and roles]
**Status**: Draft

## The problem

[The problem in 2 or 3 sentences, and who has it]

## Who uses the service

[The main users and their needs. Say what has been checked with real users, and what has not been checked]

## The journeys

[The journeys, in the order that we plan to build them, and why]

## What the service must do

[The key requirements and how we will measure success]

## Decisions

| Decision | Outcome | Decided by | Date |
|---|---|---|---|

[Then the open decisions, with the owner and the date for each]

## Systems and access

| System or access | Why we need it | Lead time | Needed by | Status |
|---|---|---|---|---|

## Clinical safety and data protection

[The possible hazards, the status of the data protection impact assessment (DPIA), and the decisions needed]

## The first slice

[What the first slice will let a user do, and the riskiest assumption that it tests. Who agreed this, and when]

[The questions that block the first slice, and the direction for each. The systems that the first slice needs, and whether the alpha uses the real system, a test system or a mock]

## Plan

| Phase | Start | End | How we know it is done |
|---|---|---|---|

## Top risks

| Risk | Owner | What we do about it |
|---|---|---|

## What each party must do

| Party | Action | Owner | Date |
|---|---|---|---|

## Sign-off

- Does each party agree what it must do, and by when?
- Is the scope of the first slice agreed?
- Is the access for the first build available, or does it have a firm date?
- Does each open decision have an owner and a date?

| Name | Role | Organisation | Decision | Date |
|---|---|---|---|---|

## Gaps that can stop sign-off

- [Gap, owner, date]
```

## Output template: show-and-tell

```markdown
# Show and tell: [service name], [slice or sprint name]

**Date**: [YYYY-MM-DD]
**Audience**: [roles]
**Status**: Draft

## What we built

[What a user can now do, in user terms. 2 to 4 sentences]

## The demo

1. [The first step that we show, as the user sees it]
1. [The next step]

## What we learned

| What we wanted to find out | What we found | Checked with |
|---|---|---|
| [the assumption] | [the result] | [named users or roles, or "Not yet checked"] |

## What changed

[Decisions made, and work moved to a later slice, with the reason]

## What is not done yet

[Parts of the slice that are not complete, and when we plan to do them]

## What we do next

[The next slice in the slice plan (`user_stories/backlog.md`), its goal and the assumption that it tests. If its contents are not yet confirmed, say that they can change from what this slice taught us]

## What we need from you

| Request | From | By |
|---|---|---|

## Questions for you

- [A question that the team needs feedback on]
```

## Output template: milestone

```markdown
# [Milestone name]: [service name]

**Date**: [YYYY-MM-DD]
**Audience**: [roles]
**Status**: Draft

## Summary

[3 to 5 sentences: where we are, what we proved, and the decision that we need]

## Progress against the goals

| Goal | Status | Evidence |
|---|---|---|
| [goal from the discovery playback or the plan] | Done / Partly done / Not started | [what shows it, in plain words] |

## What the service does now

[The journeys that a user can complete now. The journeys that are not built yet]

## Riskiest assumptions

| Assumption | Result | Checked with |
|---|---|---|

## How the service is built

[The design in 3 to 5 sentences: where it runs, how it keeps data safe, and which systems it connects to. Say which systems are real, test systems or mocks]

## Service standard

[A short status for each point of the service standard that the audience cares about. Say which points have gaps]

## Clinical safety and data protection

[The status of the hazard log and the DPIA, and the open decisions]

## Top risks

| Risk | Owner | What we do about it |
|---|---|---|

## Decisions needed

| Decision | Options | Recommendation | Needed by |
|---|---|---|---|

## Next phase

[What we plan to do next, and what we need to start]
```

## Output template: governance-review

Include each entry that changed since the last recorded approval, and each entry that waits for an approval. The records list in `.github/instructions/governance-records.instructions.md` gives the approval status of each record. Include each RAID item that is due or overdue, whatever its status. Write "None" in a section that has no entries.

```markdown
# Governance review: [service name]

**Date**: [YYYY-MM-DD]
**Audience**: [owner roles]
**Status**: Draft

## Summary

[2 or 3 sentences: what changed since the last review, and the decisions that we need]

## Entries changed since the last recorded approval

| Record | Identifier | What changed | Current status | Owner | Decision |
|---|---|---|---|---|---|
| [hazard log, DPIA, threat model or ADR] | [HAZ-, ADR- or other identifier] ([label from the record]) | [one sentence] | [status] | [role] | [empty: for the owner] |

## Open hazards

| Identifier | Hazard | Risk now | Mitigation status |
|---|---|---|---|

## Decisions that wait for a decision

| Identifier | Decision | Options | Needed by | Decider |
|---|---|---|---|---|

## Open questions

| Identifier | Question | Owner | Needed by |
|---|---|---|---|

## RAID items that are due

| Identifier | Item | Owner | Due |
|---|---|---|---|

## How to record your decisions

[Write each decision in the "Decision" column, with your name, your role and the date. The team records the approved entries in the records after this review]
```

## Output template: team notes

```markdown
# Team notes: [pack file name]

This file is for the team. Do not show it to stakeholders.

| Pack section | Sources | Identifiers |
|---|---|---|
| [section] | [paths of the documents] | [DEC-, R-, Q-, UC-, IF-, HAZ-, ADR- identifiers] |

## Gaps

- [Gap, owner, date]
```

## Reader test

A reader test finds the parts of a draft pack that a stakeholder can misunderstand. The reader is a new chat or a new assistant that has no history and no other files. It gets only the pack and the audience.

Ask the reader to:

1. Say in 3 sentences what the pack asks the audience to do or decide.
1. List each word, term or acronym that it does not understand, or that the pack does not explain.
1. List each identifier or number, for example a question, risk or decision number, that has no label that says what it is.
1. List each gap in the logic, for example a decision with no reason, a risk with no next step, or a claim with no source in the pack.
1. List the questions that the audience will probably ask.

Rules for the reader test:

- The reader test is not user research. It does not show what users or stakeholders think.
- The reader test is not a review or an approval.
- Use the findings only to change the draft. Do not record the findings in the pack, the team notes or a log.
