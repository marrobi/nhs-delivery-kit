---
name: nhs-adr-writer
description: 'Use when documenting architectural decisions for an NHS digital service using the ADR format, or when reviewing technology choices for GDS assessment evidence. Do not use to log a discovery decision or an open question (use decision), or to design the architecture (use nhs-architecture-design). Never moves an ADR past Draft without a named person.'
---

# NHS ADR Writer — Architectural Decision Records

This skill generates Architectural Decision Records (ADRs) for NHS digital services. ADRs provide the evidence trail required by GDS Service Standard point 11 ("Choose the right tools and technology") and point 12 ("Make new source code open").

## When to Use

- Documenting a technology choice (framework, hosting, database, auth strategy)
- Recording a design decision that affects the system architecture
- Preparing evidence for a GDS Alpha assessment
- Writing a new ADR that supersedes an existing ADR after a decision changes

## ADR Format

Use the MADR (Markdown Any Decision Records) format. Store ADRs as **new files** in `docs/adr/` with sequential three-digit numbering. Do **not** edit this skill file — it is a reference, not a template to fill in.

Each ADR records **one** decision. The overall design is in `docs/architecture/high-level-design.md` (see the `nhs-architecture-design` skill). It is not an ADR. Its "Decisions" table links to each ADR.

```
docs/adr/
├── README.md                     # Index of all ADRs
├── 001-dependency-strategy.md    # Always ADR-001: what is real, sandbox or mock
├── 002-backend-framework.md
├── 003-frontend-framework.md
├── 004-hosting-platform.md
├── 005-infrastructure-as-code.md
├── 006-service-identity.md
└── ...
```

## ADR Template

```markdown
# ADR-NNN: [Decision Title]

**Status**: Draft | Proposed | Accepted | Deprecated | Superseded by ADR-NNN

**Decision date**: [YYYY-MM-DD, the date a named person accepted the decision. Leave empty while the status is Draft or Proposed]

**Deciders**: [Named people and their roles. Leave empty while the status is Draft or Proposed]

## Summary

[2 to 4 sentences in Simplified Technical English for stakeholders: what we decided and why. No file paths or identifiers]

## Context

[The problem that needs a decision, and the forces on it. Include NHS-specific constraints that influenced the decision. Do not tell the story of how the team got here]

## Decision

[The decision in 1 to 5 sentences. Say what we chose, not how to build it. Put the implementation detail (resource settings, code structure, commands) in the high-level design, the code or the runbook, and link to it]

## Consequences

### Positive
- [What becomes easier or possible as a result of this change?]

### Negative
- [What becomes more difficult as a result of this change?]

### Risks
- [What risks does this decision introduce?]

## Alternatives Considered

### [Alternative 1]
- **Pros**: [advantages]
- **Cons**: [disadvantages]
- **Why rejected**: [reason]

### [Alternative 2]
- **Pros**: [advantages]
- **Cons**: [disadvantages]
- **Why rejected**: [reason]

## NHS Constraints

[Document any NHS-specific constraints that influenced this decision, such as:]
- Data sovereignty (UK hosting)
- NHS Digital standards compliance
- Clinical safety implications (DCB0129)
- Data protection (UK GDPR Art. 9 special category)
- NHS Design System requirements
- Integration with NHS systems (PDS, Spine, MESH)

## References

- [Links to relevant documentation, RFCs, NHS standards]
- [For each question in `discovery/open-questions.md` that this ADR follows: Q-NNN — the direction in one sentence]
```

## Standard ADRs for NHS Alpha Services

Every NHS Alpha should document at minimum the dependency strategy (ADR-001, see the `nhs-architecture-design` skill) and these decisions. Take the backend and frontend choices from `.github/instructions/tech-stack.instructions.md`. Do not assume a language or framework.

### ADR-002: Backend Framework — [backend from the tech stack]
- **Context**: Need an API framework with input validation at the boundary and strong typing
- **Decision**: [the backend language, framework and validation library from the tech stack]
- **NHS constraints**: The team can support it; it has a strong ecosystem for health data processing
- **Alternatives**: [2 other frameworks for the same language, or another language, with the reason each was not chosen]

### ADR-003: Frontend Framework — [frontend from the tech stack]
- **Context**: Need to build user-facing pages compliant with NHS Design System
- **Decision**: [the frontend framework and the NHS Design System library from the tech stack]
- **NHS constraints**: Must use NHS Design System components, WCAG 2.2 AA mandatory
- **Alternatives**: [for example server-side rendering with `nhsuk-frontend` templates, or another framework, with the reason each was not chosen]

### ADR-004: Hosting — Azure App Service (UK South)
- **Context**: NHS data sovereignty requires UK-based hosting; team has Azure subscription
- **Decision**: Azure App Service on Linux in UK South region
- **NHS constraints**: Data must remain in UK, Managed Identity for authentication, Key Vault for secrets
- **Alternatives**: Azure Container Apps (more complex), NHS Cloud Centre of Excellence recommends Azure

### ADR-005: Infrastructure as Code — Terraform
- **Context**: Infrastructure must be reproducible and auditable
- **Decision**: Terraform with azurerm provider, state stored remotely
- **NHS constraints**: Multiple Alpha teams may share a subscription; naming convention uses `var.app_name` for isolation
- **Alternatives**: Bicep (Azure-only, less portable), Pulumi (smaller community)

### ADR-006: Service Identity — Managed Identity
- **Context**: Service-to-service auth needed for Key Vault, Application Insights
- **Decision**: User Assigned Managed Identity, no service principal secrets
- **NHS constraints**: No client secrets in code or CI/CD; aligns with NHS Cloud Centre of Excellence guidance
- **Alternatives**: Service Principal with client secret (less secure, secret rotation burden)

## ADR Index Template (`docs/adr/README.md`)

```markdown
# Architectural Decision Records

This directory contains the Architectural Decision Records (ADRs) for this service.

| ADR | Title | Status | Decision date |
|---|---|---|---|
| [001](001-dependency-strategy.md) | Dependency strategy for the alpha | Draft | — |
| [002](002-backend-framework.md) | Backend Framework — [backend] | Draft | — |
| [003](003-frontend-framework.md) | Frontend Framework — [frontend] | Draft | — |
| [004](004-hosting-platform.md) | Hosting — Azure App Service UK South | Draft | — |
| [005](005-infrastructure-as-code.md) | Infrastructure as Code — Terraform | Draft | — |
| [006](006-service-identity.md) | Service Identity — Managed Identity | Draft | — |

The overall design is in the [high-level design](../architecture/high-level-design.md).

## What is an ADR?

An Architectural Decision Record captures a significant design decision along with
its context and consequences. See [GDS Service Standard point 11](https://www.gov.uk/service-manual/service-standard/point-11-choose-the-right-tools-and-technology).
```

## Status Lifecycle

| Status | Meaning | Who sets it | Can you edit the ADR? |
|---|---|---|---|
| `Draft` | An agent or a person is still writing it. Options and facts can change | The agent, when it creates the ADR | Yes |
| `Proposed` | The team confirms that the ADR is complete and ready for a decision | The agent, only when a named person tells it to | No. Change the status only |
| `Accepted` | A named person made the decision | The agent, only when the named person tells it to. Write the name in "Deciders" and the date in "Decision date" | No. Change the status only |
| `Deprecated` or `Superseded by ADR-NNN` | The decision no longer applies | The agent, when a named person accepts the new ADR | No. Change the status only |

1. Create each new ADR with the status `Draft`. Never create an ADR as `Proposed` or `Accepted`.
1. Keep the ADR `Draft` until the team confirms it. You can change a `Draft` ADR as the options and the facts change.
1. After an ADR is `Proposed` or `Accepted`, do not edit its content. If the decision or its reasons change, write a new `Draft` ADR that supersedes it. When a named person accepts the new ADR, change the old status line to `Superseded by ADR-NNN`. A typo fix or a broken link fix is the only other permitted change.

## Rules

- Number ADRs sequentially with three digits — never reuse a number
- Record one decision in each ADR — never put the whole architecture in one ADR
- Keep each ADR on the decision: the context, the options, the choice and the consequences. Do not put the full technical implementation in an ADR
- Do not add a change log, a narrative or a date for each edit. The ADR has one date: the decision date. Git history has the rest
- Set status to "Accepted" only when a named person accepts it. Write their name in "Deciders"
- Add each ADR to the "Decisions" table in `docs/architecture/high-level-design.md`
- When a decision changes, create a new ADR that supersedes the old one — never delete ADRs
- Include NHS-specific constraints — assessors look for evidence of constraint-aware decision making
- Keep ADRs concise — 1–2 pages maximum
- Write the Summary in Simplified Technical English (see the `simplified-technical-english` skill) — ADRs may be read by non-technical assessors and stakeholders

## References

- [MADR — Markdown Any Decision Records](https://adr.github.io/madr/)
- [GDS Service Standard Point 11](https://www.gov.uk/service-manual/service-standard/point-11-choose-the-right-tools-and-technology)
- [GDS Service Standard Point 12](https://www.gov.uk/service-manual/service-standard/point-12-make-new-source-code-open)
- [NHS Cloud Centre of Excellence](https://digital.nhs.uk/services/cloud-centre-of-excellence)
