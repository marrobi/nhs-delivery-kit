---
applyTo: "discovery/**"
---

# Discovery Documents

Discovery outputs have fixed locations and fixed formats. Skills, prompt files and the design phase read these files as input. Do not change a format without a decision in the decision log.

Follow [GDS: how the discovery phase works](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works). Define the problem before you define a solution.

## Two entry points, one method

Each discovery method has one source:

- People with GitHub Copilot run the skill in `.github/skills/<skill-name>/`.
- People with only Microsoft 365 Copilot paste the prompt file from `discovery/prompts/<skill-name>.md` into Microsoft 365 Copilot Chat.

The skill follows the method in the prompt file. Both entry points make output in the same format. Do not copy the method into the skill.

## Locations

| File | Contents | Produced by |
|---|---|---|
| `discovery/inputs/` | Existing work that the team brings in: documents, research, designs, diagrams and code. Agents read it. They do not change it | The team. See `discovery/inputs/README.md` |
| `discovery/scenarios/scenario.md` | Scenario, problem statement, priority use cases, success measures, assumptions, out of scope | `problem-statement` skill or `discovery/prompts/problem-statement.md` |
| `discovery/personas/persona-report.md` | The users of the service and their needs | Microsoft 365 Copilot Researcher with `discovery/personas/persona-generation-prompt.md`, or the `personas` skill |
| `discovery/personas/data/*.json` and `discovery/personas/generated/personas-deck.md` | Persona slide data and the Marp deck that the script makes from it | `persona-slides` skill |
| `discovery/user_journeys/data/journey-<name>.md` | One user journey in each file | `user-journeys` skill or `discovery/prompts/user-journeys.md` |
| `discovery/plan.md` | Discovery plan of several weeks: how we work, weekly rhythm, workstreams, weekly checklists and the sign-off gate | `discovery-plan` skill or `discovery/prompts/discovery-plan.md` |
| `discovery/workshops/YYYY-MM-DD-<topic>.md` | Workshop packs and notes summaries | `workshop-prep` and `workshop-to-actions` skills, or their prompt files |
| `discovery/decision-log.md` | Decisions and open decisions | `decision` skill or `discovery/prompts/decision.md` |
| `discovery/discovery-notes.md` | Constraints, riskiest assumptions, scope and the steer. Agents draft, people review and agree | NHS Discovery Analyst from `discovery/templates/discovery-notes.md`, updates from the `workshop-to-actions` skill |
| `discovery/open-questions.md` | The only list of open questions: each question, what it blocks, and the direction given | `decision` skill in collate mode, or the collate mode in `discovery/prompts/decision.md` |
| `discovery/raid-log.md` | Risks, assumptions, issues, dependencies | `raid-and-traceability` skill |
| `discovery/traceability.md` | Use case to requirement to story to test | `raid-and-traceability` skill |
| `discovery/interface-register.md` | External systems and access lead times | `interface-register` skill |
| `discovery/access-tracker.md` | Access requests and their status | `access-tracker` skill or `discovery/prompts/access-tracker.md` |
| `discovery/status/YYYY-MM-DD.md` | Weekly status | `weekly-status` skill or `discovery/prompts/weekly-status.md` |
| `docs/packs/YYYY-MM-DD-<type>.md` | Stakeholder packs: discovery playback and sign-off, show and tell, milestone, governance review. A team notes file goes next to each pack | `stakeholder-pack` skill or `discovery/prompts/stakeholder-pack.md` |
| `<source-dir>/slides/<source-name>-deck.md` | A Marp deck made from one discovery document | `marp-slides` skill |
| `discovery/prompts/<skill-name>.md` | Prompt files for Microsoft 365 Copilot | Maintainers of this template |
| `discovery/templates/` | Blank templates for the logs and registers | Maintainers of this template |

The owner, the review and the approval of each governance record are in `.github/instructions/governance-records.instructions.md`.

## One item, one place

Write each item once, in the file that owns it. Other files refer to it by its identifier and a short label, as "Name each item with a label" in `.github/copilot-instructions.md` says. Do not copy its text.

| Item | Owner file | Other files |
|---|---|---|
| Open question (`Q-`) | `discovery/open-questions.md` | The scenario, the journeys, the high-level design and the stories give the `Q-` identifier and its label only |
| Assumption from the problem statement (`A-`) | `discovery/scenarios/scenario.md`, "Assumptions" | The RAID log tracks it by `A-` identifier with "See scenario". The discovery notes link to it from a `RA-` row |
| Assumption found later (`A-`) | `discovery/raid-log.md` | The discovery notes link to it from a `RA-` row |
| Out of scope for the service | `discovery/scenarios/scenario.md`, "Out of Scope" | The discovery notes list only the items out of scope for the alpha |
| Decision (`DEC-`) | `discovery/decision-log.md` | An ADR records a large decision and links to the `DEC-` row |
| Threat (`TH-`) | `docs/architecture/threat-model.md` | The DPIA, the hazard log and the security review link to it |

If you find the same item in two files, keep the item in the owner file. In the other file, replace the text with the identifier and its label.

## Change track when discovery changes

A new finding can change the problem, a riskiest assumption, the scope or the priority journey after the design or the build has started. Do these steps:

1. Record the finding and the proposed change in `discovery/decision-log.md` as an open decision, with the `decision` skill.
1. Update the owner files: the scenario, the journeys or the RAID log. Mark each changed row in `discovery/discovery-notes.md` as `Draft`, and set the "Steer" status to `Draft`.
1. Stop work on the slices that the change affects. Do not stop the slices that the change does not affect.
1. Ask the product owner to agree the changed steer. Record the decision, with the name and the date.
1. Ask the NHS Architect to write new `Draft` ADRs that supersede the ADRs that the change affects. Update the high-level design, and the threat model with the `threat-model` skill.
1. Ask the NHS Product Owner to update `user_stories/backlog.md`. Close or relabel the GitHub issues for slices that are no longer needed, and give the `DEC-` identifier as the reason.
1. Tell the stakeholders at the next show and tell, or at once if the change affects patient safety or personal data.

## Identifiers

Use a stable identifier for each item. Do not use an identifier again.

| Item | Format |
|---|---|
| Use case | `UC-01` |
| Persona | `P-01` |
| Requirement | `FR-001` (functional), `NFR-001` (non-functional) |
| User story | `story-001` |
| Interface | `IF-01` |
| Access request | `AR-01` |
| Risk, assumption, issue, dependency | `R-001`, `A-001`, `I-001`, `D-001` |
| Constraint | `C-01` |
| Riskiest assumption | `RA-01` |
| Decision | `DEC-001` |
| Open question | `Q-001` |
| Action | `ACT-001` |
| Possible hazard | `HAZ-001` |
| Threat | `TH-001` |

## Rules for all discovery documents

- Each item has an owner (a named person or role) and a date.
- Each item has a status: `Open`, `In progress`, `Done`, `Closed` or `Blocked`.
- Each item shows its source: the workshop, the person, or the document.
- Mark what we know and what we assume. Write `Assumption:` before an assumption.
- Link items by identifier and label. Example: "FR-004 (book a repeat prescription online) supports UC-02 (patient orders a repeat prescription)."
- Do not delete an item. Change its status to `Closed` and give the reason.
- Never add real patient data, real NHS numbers, real names of patients or real message content.
- Never add secrets, tenant IDs, internal IP addresses or credentials.
- Never write a decision as agreed unless a named person agreed it. Follow the "Working with People" rules in `.github/copilot-instructions.md`.
- The NHS Discovery Analyst owns `discovery/discovery-notes.md` and its "Steer" section. See "Who updates this file" in `discovery/templates/discovery-notes.md`.

## Mermaid diagrams

- Do not use parentheses `(` `)` in node labels or message text. Use square brackets.
- Do not use semicolons `;` in message text or labels. Use commas.
