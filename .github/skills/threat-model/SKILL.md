---
name: threat-model
description: 'Use when you create or update the STRIDE threat model for an NHS service in docs/architecture/threat-model.md. Create mode: from the high-level design. Update mode: for one slice or one new ADR (alpha readiness issue S03, or a change of track). Triggers: threat model, STRIDE, trust boundary, TH- threats.'
---

# Threat Model

This skill writes and maintains `docs/architecture/threat-model.md`. It uses STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege. It owns the `TH-` identifiers (see "One item, one place" in `.github/instructions/discovery-docs.instructions.md`).

## When to Use

| Mode | When | Who |
|---|---|---|
| **Create** | After the high-level design and its ADRs are drafted (`nhs-architecture-design`, Step 6) | NHS Architect |
| **Update** | A slice adds a data flow, an endpoint, a dependency or a trust boundary (alpha readiness issue S03). A new ADR changes a component. Discovery changes the track | NHS Quality Engineer for S03. NHS Architect for a design change |

## Inputs

- `docs/architecture/high-level-design.md`: the Components table, the data flows and the journeys mapped to APIs
- `docs/adr/`: the decisions on hosting, identity, network and data stores
- `docs/adr/001-dependency-strategy.md`: the external systems and the mock services
- Update mode only: the code and the Terraform of the slice (`git diff origin/main...HEAD`, or the slice's pull request)

## Create mode

1. Copy [templates/threat-model.md](templates/threat-model.md) to `docs/architecture/threat-model.md`.
1. List the assets: personal and health data, credentials, audit logs and the service itself.
1. List the trust boundaries: the internet to the web app, the web app to each data store, the service to each external system or mock service, and the CI/CD pipeline to Azure.
1. List each data flow that crosses a trust boundary.
1. For each of these data flows, check each STRIDE category. Write one `TH-NNN` row for each real threat. Do not write a row for a category that does not apply.
1. Give each threat a mitigation. Write the design section or the ADR that has it.
1. Set the status of each threat (see "Status rules").
1. Link each threat that affects personal data to the DPIA, and each threat that can harm a patient to the hazard log (`HAZ-`). If the DPIA or the hazard log does not exist yet, write "DPIA needed" or "Hazard log needed".
1. Tell the user about each threat that has no mitigation. It is a gap.

## Update mode

1. Read the current `docs/architecture/threat-model.md`. If it does not exist, use create mode.
1. Find the new or changed components, data flows, endpoints, dependencies and trust boundaries in the slice or the ADR.
1. Add `TH-` rows for the new threats, with the next free numbers. Do not renumber the rows.
1. For each threat that the slice mitigates, search the code and the Terraform. Change the status to `Implemented` only when you find the file that does it, and give the file.
1. For a threat that no longer applies, change its status to `Closed` and give the reason. Do not delete the row.
1. Update the DPIA and hazard log links for each new threat.
1. List the changed `TH-` rows in the S03 issue or the pull request.

## Status rules

| Status | Meaning | Who sets it |
|---|---|---|
| `Designed` | The design has a mitigation, but the code or the Terraform does not have it yet | The agent |
| `Implemented` | The code or the Terraform has the mitigation. The row gives the file | The agent, only after it finds the file |
| `Accepted risk` | The team accepts the threat without a full mitigation | The agent, only when a named person tells it to. Write the name, the role and the decision date in the row |
| `Closed` | The threat no longer applies, for example the component is removed | The agent, with the reason |

- Never write `Implemented` from an ADR or a design document alone. A design is not evidence of code.
- Do not change an `Accepted risk` row unless a named person with the same role tells you to. Exception: if the threat in the row changes, set the row to `Designed` with the reason. The next governance review looks at it again.
- Keep the threat model on the current design. Do not add a change log. Git history has each change.

## Rules

- Use synthetic examples only. Do not write real personal data, NHS numbers, secrets or internal hostnames in the threat model.
- The threat model does not replace the `security-review` skill. That skill checks the code against OWASP. This skill records the threats and where the code mitigates them.
- A named person reviews the threat model. Record the review in the "Reviews" table of the file.
