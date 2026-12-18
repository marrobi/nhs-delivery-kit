---
name: start-project
description: 'Use to start or set up a project from this kit, or change how it runs. Sets the delivery mode (workshop mode or multi-week), the lengths, the review cadence and the owners in delivery-mode.instructions.md, then gives the playbook and first skill. /start-project.'
---

# Start Project

Set how the project runs. Write the settings to `.github/instructions/delivery-mode.instructions.md`. Agents and skills read that file. They do not assume a schedule.

This skill does **not** replace the root `README.md`. The `problem-statement` skill does that.

## Inputs

1. Read `.github/instructions/delivery-mode.instructions.md`.
1. Read [docs/playbooks/README.md](../../../docs/playbooks/README.md) for the phases.

## Questions

Ask these questions with the ask questions tool, if it is available. Otherwise, ask them in the chat. Stop and wait for the answers.

1. **Mode.** Do you run a 2-day workshop (`workshop-2-day`) or deliver over several weeks (`multi-week`)?
1. **Discovery length.** How long is discovery? Example: "pre-work before the workshop" or "4 weeks".
1. **Sprint length.** How long is a sprint? In `workshop-2-day` mode, write "Not used in workshop mode".
1. **Existing work.** Does the team already have work to bring in: documents, research, designs or code?
1. **Owners.** Who is the product owner, the Clinical Safety Officer, the data protection officer (DPO) or information governance (IG) lead, and the delivery lead? Record the role. Record a name only if the team chooses.

If the user does not know an answer, use the default from the file. Write "Owner needed" for an owner that is not known.

## Rules

- If the file has values that are not the defaults, show them. Ask before you overwrite them.
- Never record real patient data.
- Never record secrets, tenant IDs or credentials.
- Do not change the other instruction files.
- Keep the file short. It loads on every request.

## Output

1. Update the table in `.github/instructions/delivery-mode.instructions.md`:
   - **Mode**: `workshop-2-day` or `multi-week`.
   - **Discovery length** and **Sprint length**: the answers.
   - **Engineering review cadence**: "After each slice (2 engineers). The slice is the unit of delivery and review", in both modes.
   - **Governance review cadence**: the value for the mode from the "Values" list in the file.
   - **Readiness pull requests**: the default for the mode from the "Values" list in the file, unless the user asks for the other value.
   - **Governance records required**: optional in `workshop-2-day` mode. Required in `multi-week` mode.
   - **Owners**: the answers.
   - **Playbook**: a link to the playbook for the mode.
1. Create `docs/delivery-state.md` from the template in the `next` skill (`.github/skills/next/templates/delivery-state.md`), if it does not exist. Set the phase to Discovery, the current slice to "None", the next step to the first skill below and its owner. Add the first row to "Moves" with who decided to start. If the file exists, do not overwrite it.
1. Remove the files that check the kit itself. They test the kit, not the service, and the service's own CI comes from slice 0. Do this only in a repository made from the template. Run `gh repo view --json isTemplate,isFork`:
   - If the command fails, delete nothing. Show the user the error and the fix that matches it, for example `gh auth login` or `gh repo set-default <owner>/<repo>`. Do this step again only after the fix, or leave the files if the user chooses.
   - If `isTemplate` or `isFork` is `true`, this is the kit or a fork of it. Delete nothing.
   - Only if both are `false`, remove the files that exist:
     - `.github/workflows/check-kit.yml`
     - `scripts/check-kit.sh`, `scripts/check_kit.py`, `scripts/run_evals.py` and `scripts/requirements-check.txt`
     - the `evals/` folder
     - in `CONTRIBUTING.md`, the "Check your changes", "Evals" and "Releases" sections, the step "Run the kit check", and the line "The kit check must pass". Keep the other content
1. Tell the user which playbook to follow:
   - `workshop-2-day`: [docs/playbooks/workshop-2-day/README.md](../../../docs/playbooks/workshop-2-day/README.md).
   - `multi-week`: [docs/playbooks/multi-week/README.md](../../../docs/playbooks/multi-week/README.md).
1. If the team has existing work, tell the user to put it in `discovery/inputs/` (see [discovery/inputs/README.md](../../../discovery/inputs/README.md)), then to ask the NHS Discovery Analyst to map it to the discovery documents. Do this before `problem-statement`.
1. Tell the user that the owners of the hazard log and the DPIA can review and approve offline. Approvals are recorded after each governance review: see `.github/instructions/governance-records.instructions.md`.
1. Tell the user to sign in to GitHub with `gh auth login` and to check it with `gh auth status`. Later steps create branches, pull requests and issues.
1. Tell the user to check "Before you start" in the root `README.md`: the Azure permissions, the Azure Policy and Defender for Cloud settings, and the optional Azure SRE Agent registration. Access can take days or weeks, so ask for it now.
1. Tell the user the first skill to run:
   - In both modes: `problem-statement`.
   - In `multi-week` mode, also: `discovery-plan`.

## Validation

- Make sure that the file has the frontmatter `applyTo: "**"`.
- Make sure that each setting in the table has a value.
- Make sure that the playbook link goes to a file that exists.
- Make sure that `docs/delivery-state.md` exists and has a row in "Moves".
- Make sure that the file has no real patient data, secrets or tenant IDs.
- In a repository made from the template, make sure that no file links to a kit check file that you removed.
