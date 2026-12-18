# Slice 0 — NHS Service Builder steps

The [NHS Service Builder](../nhs-service-builder.agent.md) follows these steps for slice 0. Slice 0a and slice 0b each have one pull request. Before you start, check that the design pull request is merged. Then update `docs/delivery-state.md`: set the phase to Build and the checkpoint for slice 0 to "Building", and add a row to "Moves" with who decided (see "Phases" and "Update the state record" in the `next` skill).

## Slice 0a — Scaffold and CI (one pull request)

1. Create a branch: `git checkout -b slice-0-scaffold`.
2. Read the implementation skill for current project structure and scaffold steps.
3. Install backend dependencies file with pinned versions (as specified in the implementation skill).
4. Create the backend API with a health endpoint.
5. Scaffold the frontend with NHS Design System components.
6. Write tests for the health endpoint using the `automated-testing` skill.
7. **Scaffold E2E test infrastructure** — read `.github/skills/playwright-nhs-e2e/SKILL.md` and install the Playwright test dependencies for the E2E language in `tech-stack.instructions.md`. Pin versions in the dependency file. Run `playwright install --with-deps chromium`. Create the directory structure and shared configuration from the skill.
8. **Local data stores** — add the container set-up for local development from `docs/adr/001-dependency-strategy.md` (for example a Compose file). Follow the ADR for parallel work: one shared container with one database for each worktree, or the recorded fallback.
9. Write IaC configuration, including every component in the Components table of the high-level design and every external mock service listed in `docs/adr/001-dependency-strategy.md`. Follow "Cover the Full Architecture" in the `azure-nhs-deploy` skill. Validate it with `terraform validate` and `terraform plan -out=tfplan`. Do not apply it in this pull request.
10. **Check that the Terraform matches the architecture**, as the `azure-nhs-deploy` skill says. Do not open the pull request until they agree.
11. **Quick infrastructure review** — check the IaC configuration against `.github/instructions/terraform-azure-nhs.instructions.md`: naming convention uses `var.app_name`, managed identity created (not service principal), HTTPS-only and TLS 1.2 on App Service, all resources tagged, provider version pinned. Fix any violations.
12. **CI pipeline** — use the `github-actions-pipeline` skill in CI mode to create `.github/workflows/ci.yml` (lint, type checks, unit tests, coverage gate, secret scanning, dependency audit) and `.github/dependabot.yml`. CI needs no Azure credentials.
13. Validate the CI pipeline locally with `act`, as the `github-actions-pipeline` skill says. Commit, push, and open a pull request with `gh pr create`. Link the slice 0 issue with `Part of #N`, not `Closes`, because slice 0b is still to do.
14. Stop. Report the pull request number and the validation results. The delivery team asks the **NHS Quality Engineer** to run:
    - `engineering-review` in Review mode on the pull request
    - the **security gate** in the `azure-nhs-deploy` skill, before the first deploy

    Fix the Critical and High findings from all three. A person merges the pull request after CI passes and no Critical or High finding is open. Nothing is deployed before this gate passes.

## Slice 0b — Azure deployment

1. Create a branch: `git checkout -b slice-0-deploy`.
2. Check the security gate in the `azure-nhs-deploy` skill. If it is not met, stop and tell the user. Then apply the Terraform from VS Code after the user signs in with `az login`. This provisions every component in the Components table of the high-level design and the external mock services. If an ADR specifies an AI or LLM service, include the IaC resource, the identity/access grant, and the endpoint as an app setting.
3. Set up OpenID Connect (OIDC) for GitHub Actions: an app registration or user-assigned managed identity with a federated credential, and a GitHub environment with `AZURE_CLIENT_ID`, `AZURE_TENANT_ID` and `AZURE_SUBSCRIPTION_ID`. If the user cannot create these, stop and ask. With the user's agreement, the fallback is to deploy from VS Code until OIDC is available.
4. Use the `github-actions-pipeline` skill in deploy mode to create `.github/workflows/deploy.yml`. It builds the frontend and deploys the application (and the external mock services) on merge to `main`.
5. Add a "What is mocked in this alpha" section to `docs/runbook.md`, copied from `docs/adr/001-dependency-strategy.md`. Include it in the deployment pull request.
6. Commit, push, and open a pull request that links the slice 0 issue with `Part of #N`. After a person merges it, check that the deploy workflow passes and that the health endpoint returns 200 on the live URL. Then close the slice 0 issue, and update `docs/delivery-state.md`: slice 0 leaves "Current slice" and slice 1 becomes the current slice (see "Update the state record" in the `next` skill). Slice 1 work starts only after this.
