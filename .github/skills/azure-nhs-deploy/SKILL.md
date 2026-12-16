---
name: azure-nhs-deploy
description: 'Use when deploying an NHS service to Azure with Terraform: writing the Terraform for the architecture, the security gate before apply, configuring App Service, Key Vault or Application Insights, and the first deployment.'
---

# Azure NHS Deploy — Terraform to Azure UK South

This skill provides step-by-step guidance for deploying an NHS service to Azure using Terraform. All infrastructure uses Azure UK South for data sovereignty compliance. Azure and Terraform are fixed in this kit. The application build, package and startup commands depend on the language and framework, so they are in the implementation skill for the tech stack (for the current stack, `fastapi-react-azure`).

## When to Use

- Scaffolding Terraform for a new NHS service
- Deploying infrastructure with `terraform apply`
- Configuring App Service settings, Key Vault, or Application Insights
- Troubleshooting Azure deployment failures

## Naming

All resource names use `var.app_name` and `var.environment`, so that more than one alpha can share a subscription. Examples: `rg-{app_name}-{env}`, `app-{app_name}-{env}`, `kv-{app_name}-{env}`. The resources come from the architecture (see "Cover the Full Architecture").

### Local and hosted environments

The CI/CD pipeline owns the shared environments (`dev`, then `staging` and `prod`). Do not apply Terraform from a local machine to a pipeline environment, because the two deploys then conflict on the same names and the same state.

- For a local deploy, set `environment` to `dev-<initials>`, for example `dev-mr`. Each engineer has a separate environment.
- Use a separate state key for each local environment, for example `<app_name>/dev-mr.tfstate`.
- Keep `app_name` short. A Key Vault name has a maximum of 24 characters, and `kv-{app_name}-dev-mr` must fit.
- Destroy a local environment when the work ends: `terraform destroy -var="environment=dev-<initials>"`.

## Permissions

Read "Azure permissions" in the root `README.md`. The Terraform creates role assignments, so `Contributor` is not sufficient. The identity that runs `terraform apply` also needs `Role Based Access Control Administrator` (with a condition that limits the roles it can assign), `User Access Administrator` or `Owner`, at the resource group or the subscription scope. The CI/CD identity needs the same roles at the same scope.

Before step 1, check the roles of the signed-in identity:

```bash
az role assignment list --assignee "$(az ad signed-in-user show --query id -o tsv)" --all -o table
```

If a role is missing, stop and tell the user which role and scope to request. Do not change the design to avoid a role assignment.

## Deployment Steps

### 0. Read the Azure Policy and Defender for Cloud settings

Before you write Terraform, read the rules that the subscription already enforces. Use the Azure MCP server, or the Azure CLI:

```bash
az policy assignment list --scope "/subscriptions/<subscription-id>" -o table
az policy state summarize --subscription "<subscription-id>"
az security pricing list -o table
az security assessment list --query "[?status.code=='Unhealthy'].{name:displayName, resource:resourceDetails.id}" -o table
```

1. List each policy assignment with a `Deny` or `DeployIfNotExists` effect that applies to the resource types in the Components table. Examples: allowed locations, required tags, public network access disabled, diagnostic settings, TLS version, local authentication disabled.
1. List the Defender for Cloud plans that are on, and the recommendations for the resource types that the service uses.
1. Write the Terraform so that it obeys each policy and meets each recommendation. If a policy blocks the agreed architecture, stop and tell the NHS Architect. Do not ask for a policy exemption yourself.
1. Put the list in `docs/infra-security-review.md`, in the "Policy and Defender alignment" section, so that the `azure-infrastructure-review` skill can check it.

### 1. Scaffold Terraform

Create `infra/` with `main.tf`, `variables.tf`, `outputs.tf`. Define:
- `variable "app_name"` — required, the service name
- `variable "environment"` — required. The pipeline sets `dev`, `staging` or `prod`. A local deploy sets `dev-<initials>` (see "Local and hosted environments")
- All `azurerm` resources using `"${var.app_name}-${var.environment}"` naming

### 2. Initialise and Plan

```bash
cd infra
terraform init -backend-config="key=my-service/dev-mr.tfstate"
terraform plan -var="app_name=my-service" -var="environment=dev-mr" -out=tfplan
```

### 3. Check the security gate and review the plan before applying

Check the security gate (see "Security Gate" below). If it is not met, stop and tell the user.


**Always read the `tfplan` output before running `apply`.** Resources being
destroyed or recreated without warning have delayed deployments — never apply a
plan you have not inspected.

Generate a machine- and human-readable view of the plan:

```bash
terraform show tfplan            # full human-readable review of what will change
terraform show -no-color tfplan  # capture this output to summarise for the user
```

**The agent must summarise this plan back to the user and wait for explicit
confirmation before running `apply`.** Present the summary as:

- The final summary line, e.g. `Plan: 1 to add, 0 to change, 0 to destroy.`
- A short bullet list of every resource grouped by action, using the change symbols:
  - `+` create — a new resource
  - `~` update in place — safe change
  - `-` destroy — the resource will be **deleted**
  - `-/+` destroy and then create replacement — the resource will be **recreated**
    (existing data, such as Key Vault contents, may be lost)
- An explicit call-out of any `-` (destroy) or `-/+` (recreate) resources.

If anything is unexpectedly marked `-` or `-/+`, stop and investigate before
applying. Only proceed to apply once the user has confirmed the summary.

### 4. Apply

```bash
terraform apply tfplan
```

### 5. Build, Package and Deploy the Application

After slice 0b, the `deploy.yml` workflow does this step on each merge to `main` (see the `github-actions-pipeline` skill). Do it by hand only for the first deployment in slice 0b, or when the team agreed to deploy from VS Code because OIDC is not available.

Use the build, package, deploy and startup commands in the implementation skill for the tech stack. They depend on the language and framework.

### 6. Verify

```bash
curl "https://app-${APP_NAME}-${ENVIRONMENT}.azurewebsites.net/api/health"
```

### 7. Review the audit logs and resolve the findings

After each deployment, and at least once in each slice, read the logs for the service. Use the Azure MCP server, the Azure portal or the Azure CLI:

| Log | What to look for |
|---|---|
| Activity Log for the resource group | Failed operations, policy denials, role assignment changes that the Terraform did not make |
| Microsoft Entra sign-in logs | Failed sign-ins and blocked sign-ins for the managed identities, the CI/CD identity and the users of the service |
| Defender for Cloud alerts and recommendations | New alerts, and unhealthy recommendations for the service's resources |
| Application Insights and App Service logs | Failed requests, HTTP 401, 403 and 5xx responses, failed dependency calls, exceptions |
| Key Vault and data store diagnostic logs | Access denied events |

```bash
az monitor activity-log list --resource-group "rg-${APP_NAME}-${ENVIRONMENT}" --status Failed --offset 7d -o table
az security alert list --query "[?contains(resourceIdentifiers[0].azureResourceId, 'rg-${APP_NAME}-${ENVIRONMENT}')]" -o table
```

For each finding, fix the cause, or raise a GitHub issue with the finding, its severity and the owner. A Critical or High finding blocks the next deployment, as the security gate does. Do not copy personal data, tokens or NHS numbers from a log into an issue.

## Security Gate

Nothing is deployed until it is secure. Before each `terraform apply`, from VS Code or from a pipeline:

1. The NHS Quality Engineer has reviewed the Terraform that you will apply with the `azure-infrastructure-review` skill. The report is `docs/infra-security-review.md`, and it names the commit that it reviewed.
1. Before the **first** deployment (slice 0), the NHS Quality Engineer has also reviewed the scaffold with the `security-review` skill.
1. No Critical or High finding from these reviews is open.

If the Terraform changed after the review, the change needs a review first: issue F03 for the foundation changes, or issue S10 for a slice (see the `alpha-readiness-issues` skill).

## Cover the Full Architecture

The Terraform creates the whole architecture that the team agreed — no more and no less. The source is the **Components** table and the diagram in `docs/architecture/high-level-design.md`, and the ADRs. Do not use a fixed list of resources, and do not add resources that the architecture does not have.

1. For each row of the Components table, write the Terraform resource types in its "Terraform resource type" column.
1. Add the supporting resources that the row needs, from its other columns. Examples:
   - "Network access" is "Private endpoint only": the private endpoint, the private DNS zone and its VNet link, and the VNet and subnet if the architecture has them.
   - "Identity and roles" names a role: the managed identity and one role assignment for each role.
   - The component sends logs to monitoring that the architecture has: a diagnostic setting.
1. Add each external mock service in `docs/adr/001-dependency-strategy.md`.
1. If a component needs a resource that the Components table does not show, or the table does not agree with `.github/instructions/nhs-security.instructions.md`, stop and ask the NHS Architect to update the high-level design. Do not decide the architecture in Terraform.

Use RBAC authorisation for Key Vault, if the architecture has a Key Vault. Do not use `azurerm_key_vault_access_policy`.

### Check that the Terraform is complete

After `terraform plan -out=tfplan`, list the resources in the plan. Each line names one resource and what Terraform will do with it:

```bash
terraform show -no-color tfplan | grep -E '^ +# '
```

Make a table with one row for each row of the Components table: the component, the Terraform resource types that it needs, and whether each type is in the plan. Also list each resource in the plan that is not in the architecture. Put the table in the pull request description. If a component is missing, or the plan has a resource that the architecture does not have, fix it, or stop and ask the user. Do not open the pull request until the plan and the architecture agree.

## Rules

- Region: always `uksouth` — other regions might be allowd for development but production must be UK South
- Identity: always Managed Identity — never service principal secrets
- Secrets: always Key Vault — never hardcode or use app settings directly
- TLS: minimum 1.2, HTTPS only
- Tags: `project = var.app_name`, `environment = var.environment`
- Naming: always include `var.app_name` — multiple Alphas may share a subscription
- Local deploys: use `environment = dev-<initials>` and a separate state key. Never apply from a local machine to a pipeline environment
- Policy: the Terraform obeys the Azure Policy assignments and meets the Defender for Cloud recommendations (step 0)
- Audit logs: review them after each deployment and resolve each finding (step 7)
- Security gate: never apply Terraform until the security gate passes
- Completeness: the plan matches the architecture in the high-level design (see "Cover the Full Architecture")
- Plan review: always inspect `tfplan` before `apply`, summarise it for the user,
  and wait for confirmation — never apply a plan with unexpected `-` (destroy) or
  `-/+` (recreate) changes
- External mock services: deploy each mock listed in `docs/adr/001-dependency-strategy.md` with the same network, identity and naming rules as the application (for example `app-${APP_NAME}-mock-<system>-dev`). Never expose a mock with real data — synthetic data only
- Runbook: keep a "What is mocked in this alpha" section in `docs/runbook.md` that matches ADR-001

## References

- [Terraform azurerm provider](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs)
- [Azure App Service docs](https://learn.microsoft.com/azure/app-service/)
