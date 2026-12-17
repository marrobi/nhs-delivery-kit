---
applyTo: "discovery/**,docs/packs/**,docs/architecture/**,docs/adr/**,docs/dpia/**,docs/clinical-safety/**"
---

# Governance Records

This file owns the list of governance records, how they change with the code, the governance review and how an approval is recorded. Other files link here.

The owners of some records, for example the Clinical Safety Officer (CSO) and the DPO or IG lead, may not use GitHub. They review and approve offline. A pull request review or a merge is not their approval.

## Records

| Record | Path | Owner | Reviewed at | Approval: the status and who sets it |
|---|---|---|---|---|
| RAID log | `discovery/raid-log.md` | Delivery lead | Each governance meeting: the items that are due | No approval. The owner of each item sets `Open`, `In progress` or `Closed` |
| Decision log | `discovery/decision-log.md` | Product owner | Each governance meeting: the open decisions | `Decided`, with the name and the role in "Decided by" and the date in "Date decided". The named person who decides |
| Open questions | `discovery/open-questions.md` | Product owner | Each governance meeting | `Direction given`, with the name and the role in "Decided by". The named person who gives the direction |
| Hazard log and safety case | `docs/clinical-safety/` | Clinical Safety Officer | Each slice, and the full review before each milestone | "Accepted risk" or `Closed`, and the Approval field. The CSO, offline |
| DPIA | `docs/dpia/` | DPO or IG lead | Each slice, and the full review before each milestone | "Accepted risk" in "Effect on Risk", and the Approval field. The DPO or IG lead, offline |
| Threat model | `docs/architecture/threat-model.md` | The security risk owner that the team names | Each slice that changes it, and the full review before each milestone | `Accepted risk`. The security risk owner |
| ADRs | `docs/adr/` | Architect or tech lead | Each governance meeting, while an ADR is `Draft` or `Proposed` | `Proposed` and `Accepted`. The named person in "Status Lifecycle" in the `nhs-adr-writer` skill |
| Status reports | `discovery/status/` | Delivery lead | Not reviewed | No approval. Each report is a record of its week |
| Stakeholder packs | `docs/packs/` | Delivery lead | Before the pack is shared | A named person reviews the pack before it is shared. The sign-off table in a pack records the stakeholders' decisions |

The governance meetings, the slice reviews and the full reviews follow the "Governance review cadence" in `delivery-mode.instructions.md`.

## Change a record with the code

When a pull request changes what a record describes, draft the change to the record in the same pull request. Examples: a new hazard or mitigation, a new personal data field, a new trust boundary, a new decision or an answer to an open question.

- Give a new entry the first status from its template or skill: `Open` for a decision or a question, `Draft` for an ADR, `Designed` or `Implemented` for a threat, and "Open risk — acceptance pending" with "Not yet approved" for a hazard or a DPIA risk that is not fully mitigated.
- Do not set an approval status from the table in that pull request. The exception is a decision that a named person gives in the chat, as "People decide; agents record" in `.github/copilot-instructions.md` says.
- If an approved hazard or DPIA risk changes, set it back to "Open risk — acceptance pending" and its Approval to "Not yet approved". The next review looks at it again. For a threat with `Accepted risk`, follow "Status rules" in the `threat-model` skill.
- Do not edit a `Proposed` or `Accepted` ADR, or a `Decided` decision. Write a new entry that supersedes it, as its owning skill says.

## Governance review

Before each review, make the review pack from `main` with the `stakeholder-pack` skill and the type `governance-review`. The pack lists:

- the entries that changed since the last recorded approval in each record, and each entry that waits for an approval in the table above
- the open hazards
- the open questions
- the decisions that wait for a decision
- the RAID items that are due

The owners review the pack offline and record their decisions in it, or in their own records.

## Record an approval

If a named person gives the approval in the chat, follow "People decide; agents record" in `.github/copilot-instructions.md`.

Record each approval from an offline review in a small follow-up pull request. That pull request changes only the status and the approval fields of the approved entries, and names its issue as "Name the issue in each pull request" in `.github/copilot-instructions.md` says. For each approval, write:

1. The new status.
1. The name and the role of the approver.
1. The date of the decision.
1. A reference to the offline evidence, for example "Governance review pack 2026-01-15, signed copy in the project document store". Do not copy the evidence or personal data into the repository.

If an agent writes it, add "Recorded by agent on the instruction of [name]".

An agent records an offline approval only when the user gives all four details. If a detail is missing, ask for it and do not change the status. Never assume an approval from a meeting, a merge, a pull request review or no reply. An entry that the review did not approve keeps its status and stays in the next review pack.
