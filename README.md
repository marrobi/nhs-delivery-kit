# NHS Delivery Kit

A template for designing and building an NHS digital service with GitHub Copilot.

## Scope: discovery, alpha and part of beta

The kit covers the **discovery** and **alpha** phases of the [GDS service lifecycle](https://www.gov.uk/service-manual/agile-delivery), and **part of beta**. The code is production quality. The kit also gives the hardening work that a beta needs: CI/CD with environments and approvals, Azure deployment behind a security gate, a threat model, alerting, a runbook, and the readiness issues after each slice. It does not cover live.

```mermaid
flowchart LR
    D["Discovery<br/>problem, users, journeys"] --> A["Alpha<br/>design, build, harden, assess"]
    A --> B["Beta<br/>partly covered:<br/>hardening, CI/CD, operations"]
    B -.-> L["Live<br/>not covered"]

    classDef inScope fill:#005eb8,stroke:#003087,color:#ffffff
    classDef partScope fill:#41b6e6,stroke:#005eb8,color:#212b32
    classDef outScope fill:#f0f4f5,stroke:#768692,color:#425563,stroke-dasharray:5 5
    class D,A inScope
    class B partScope
    class L outScope
```

The kit does not give the approvals and the operating model that a public beta needs. Before patients use the service, the team must get, for example:

- DCB0129 sign-off by the Clinical Safety Officer.
- DPIA approval by the data protection officer (DPO) or information governance (IG) lead.
- A penetration test by a CHECK or CREST provider, and an operating and support model.

## Before you start

Get these before the first session. Access can take days or weeks.

| Need | Detail |
|---|---|
| GitHub | A repository made from this template. A GitHub Copilot licence for each person. Repository admin for one person, to set branch protection and environments |
| GitHub CLI | `gh auth login`, then `gh auth status`. The agents create branches, pull requests and issues |
| Azure subscription | A subscription or resource group in UK South that the team can use. See [Azure permissions](#azure-permissions) |
| Azure policy | Read the Azure Policy assignments and the Microsoft Defender for Cloud recommendations on the subscription. The Terraform must agree with them. See the `azure-nhs-deploy` skill |
| Development environment | The Dev Container in `.devcontainer/`, in VS Code or GitHub Codespaces. It has the CLIs that the agents use |
| Owners | A product owner, a Clinical Safety Officer, a data protection officer (DPO) or information governance (IG) lead, and a delivery lead. Record the roles with `/start-project` |
| Discovery inputs | Existing documents, research, designs or code, in [discovery/inputs/](discovery/inputs/README.md) |
| Optional: Microsoft 365 Copilot Researcher | For the persona research. Without it, use the `/personas` skill |
| Optional: Azure SRE Agent | To check access, go to [sre.azure.com](https://sre.azure.com/), select **Create agent**, then select the subscription. If the **Region** list is empty, the subscription is not registered. [Request registration](https://github.com/microsoft/sre-agent/issues/new?labels=registration&title=Subscription+registration+request) early |

### Azure permissions

The Terraform creates role assignments for managed identities. `Contributor` cannot create role assignments, so `Contributor` alone is not sufficient.

| Who | Role | Scope |
|---|---|---|
| Each engineer who deploys from a local machine | `Contributor`, and `Role Based Access Control Administrator` with a condition that limits the roles it can assign. `Owner` also works, but it gives more access than necessary | The resource group for the service, or the subscription if the Terraform creates the resource group |
| The CI/CD identity (GitHub OIDC federated credential) | The same roles as the engineers | The same scope |
| The person who reads policy and audit logs | `Reader` and `Security Reader` | The subscription |
| Optional: the person who creates the Azure SRE Agent | `Owner`, or `User Access Administrator` and `Contributor` | The resource group for the agent |

If you get only resource group scope, ask the subscription owner to create the resource groups and the Terraform state storage first. Ask also for the resource providers to be registered on the subscription.

## Two ways to deliver

The kit has one set of agents and skills, and two playbooks:

- **2-day workshop**: discovery is pre-work. Then a team designs and builds an alpha in two days. See the [2-day workshop playbook](docs/playbooks/workshop-2-day/README.md).
- **Multi-week**: a team runs discovery over several weeks, gets sign-off, then builds in sprints. See the [multi-week playbook](docs/playbooks/multi-week/README.md).

The [kit overview](docs/README.md) gives the phases, agents and skills.

## Start

1. Run the `/start-project` skill in GitHub Copilot Chat. Choose the delivery mode.
1. If your team already has documents, research, designs or code, put them in [discovery/inputs/](discovery/inputs/README.md).
1. Run the `/problem-statement` skill. The skill creates the discovery scenario and replaces this file with a README for your service. If you have only Microsoft 365 Copilot, use the prompt file [discovery/prompts/problem-statement.md](discovery/prompts/problem-statement.md).
1. In multi-week mode, run the `/discovery-plan` skill.

See the [discovery guide](discovery/README.md) and the
[kit overview](docs/README.md) for the full process.

## Previous version

For the previous workshop-only version of this kit, use the
[`alpha-workshop-v1` release](https://github.com/marrobi/nhs-alpha-workshop/releases/tag/alpha-workshop-v1).

## Licence

[MIT](LICENSE)
