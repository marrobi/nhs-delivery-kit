# NHS Delivery Kit

A template for designing and building an NHS digital service with GitHub Copilot.

## Scope: discovery, alpha and into beta

The kit supports the **discovery** and **alpha** phases of the [GDS service lifecycle](https://www.gov.uk/service-manual/agile-delivery), and continues **into beta**. The code is production quality. The kit gives CI/CD with environments and approvals, Azure deployment behind a security gate, a threat model, alerting, a runbook, and the readiness issues after each slice.

```mermaid
flowchart LR
    D["Discovery<br/>problem, users, journeys"] --> A["Alpha<br/>design, build, harden, assess"]
    A --> B["Beta<br/>hardening, CI/CD, operations"]

    classDef phase fill:#005eb8,stroke:#003087,color:#ffffff
    class D,A,B phase
```

The kit supports the team's work in each phase. It does not replace it. For example, the team still does user research with real users to test the alpha, gets clinical safety and DPIA sign-off, and gets a penetration test before beta.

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
| Optional: Azure SRE Agent | The subscription must be registered. Check it early with "Check availability" in the [`azure-sre-agent` skill](.github/skills/azure-sre-agent/SKILL.md) |

### Azure permissions

The Terraform creates role assignments for managed identities. `Contributor` cannot create role assignments, so `Contributor` alone is not sufficient.

| Who | Role | Scope |
|---|---|---|
| Each engineer who deploys from a local machine | `Contributor`, and `Role Based Access Control Administrator` with a condition that limits the roles it can assign. `Owner` also works, but it gives more access than necessary | The resource group for the service, or the subscription if the Terraform creates the resource group |
| The CI/CD identity (GitHub OIDC federated credential) | The same roles as the engineers | The same scope |
| Each engineer and the CI/CD identity | `Storage Blob Data Contributor`, because Terraform reads and writes the state with Entra ID (`use_azuread_auth = true`) | The Terraform state storage account or container |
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
