---
applyTo: "**"
---

# Organisational Principles

These principles apply to every design and every change. The detailed organisational standards are in `org-standards.instructions.md`, which applies to code, test and infrastructure files. Read it also when a design, an ADR or a readiness issue needs a standard, for example a coverage threshold, the deployment strategy or the RPO and RTO.

## Architecture Principles

*Source: [NHS Architecture Manual](https://architecture.digital.nhs.uk/)*

- **Cloud First** — all services must be hosted on public cloud unless a clear, documented justification exists for an alternative; align with the [UK Government Cloud First policy](https://www.gov.uk/guidance/government-cloud-first-policy)
- **Open Standards** — use open web standards, open APIs, and open data formats by default; prefer FHIR R4 UK Core when exchanging clinical data
- **Reuse Before Buy Before Build** — demonstrate that existing NHS or government platforms (e.g. NHS Login, NHS Notify, NHS FHIR API) were evaluated before procuring or building new capability
- **Interoperability by Default** — expose data via versioned, documented APIs; avoid proprietary formats or protocols that prevent integration
- **Sustainable Services** — minimise resource consumption (compute, storage, data retention); consider environmental impact at design time
- **User-Centred Design** — all design decisions must be grounded in user research; services must meet the [GDS Service Standard](https://www.gov.uk/service-manual/service-standard) 14 points
- **Design for Accessibility** — WCAG 2.2 Level AA is the minimum; follow [NHS accessibility guidance](https://service-manual.nhs.uk/accessibility) and the [NHS Design System](https://service-manual.nhs.uk/design-system)
