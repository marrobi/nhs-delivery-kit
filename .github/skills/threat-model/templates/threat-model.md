# Threat model: [service name]

**Status**: Draft
**Reviewed by**: [name and role, and the date of the review]

> Draft, AI-generated, not yet checked.

## Summary

[Plain-English summary for stakeholders: what the service protects, the main threats and how the design mitigates them. Use the `simplified-technical-english` skill]

## Assets

| Asset | Why it matters |
|---|---|
| [Personal and health data] | [UK GDPR special category data] |
| [Credentials and tokens] | |
| [Audit logs] | |
| [The service] | [Availability for patients and staff] |

## Trust boundaries

| ID | Boundary | From | To |
|---|---|---|---|
| TB-01 | [Internet to web app] | [Browser] | [App Service] |

## Data flows that cross a trust boundary

| ID | Data flow | Boundary | Data |
|---|---|---|---|
| DF-01 | [Browser to web app] | TB-01 | [Form data, session cookie] |

## Threats

| ID | Data flow | STRIDE category | Threat | Mitigation | Where it is implemented | Status | Links |
|---|---|---|---|---|---|---|---|
| TH-001 | DF-01 | Spoofing | [A person uses another person's session] | [Secure, httponly, samesite strict session cookies; authorization on each request] | [Design section or ADR; the file after the build] | Designed | [DPIA risk, HAZ-] |

## Reviews

Record only reviews by a named person. Git history has each change.

| Date | Sections reviewed | Reviewed by (name and role) | Result |
|---|---|---|---|
