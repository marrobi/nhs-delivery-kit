# Alpha readiness issues

The **NHS Delivery Lead** fills this directory with the `alpha-readiness-issues` skill. The readiness work is a loop:

- **Foundation mode** runs once, after slice 0b or slice 1. It writes `foundation/F01`–`F04`: CI/CD hardening, alerting and the Azure SRE Agent (optional), the infrastructure security review and the runbook.
- **Slice mode** runs after each slice is merged. It writes `slice-N/S01`–`S09`: test gaps, code quality, security, accessibility, performance, content, clinical safety, the DPIA and the GDS evidence for that slice. Add S10 for changed infrastructure or deployed dependencies, and S11 for changed operational guidance; the order is in "Order of the slice issues" in the `alpha-readiness-issues` skill. `S12` closes the slice: it checks that the other issues are closed, each owner approval is recorded or listed as pending, the documents match the code, the backlog is updated and the show and tell is done. The infrastructure baseline review runs in slice 0a, before the first deploy.

The skill reads the actual tech stack, architecture, organisational standards and code. In slice mode, it reads the slice's stories and the diff of its merged pull request. It prepares one issue file for each piece of work, with precise acceptance criteria.

## How to use

1. Switch to the **NHS Delivery Lead** agent in VS Code.
1. Ask it to use `alpha-readiness-issues` in foundation mode, or in slice mode for slice N.
1. Review the files in this directory. In multi-week mode, review the proposed sprint for each issue.
1. Confirm the list. The agent then creates the issues on GitHub. It does not assign them.
1. Before work on an issue starts, the agent that does the work assigns it to you (`gh issue edit <number> --add-assignee @me`). To use the Copilot coding agent instead, assign Copilot with the role agent and skill that the issue gives. The skill's "Assign before work starts" says how this works for each **Readiness pull requests** value.
1. Deliver the slice issues as the **Readiness pull requests** setting in `.github/instructions/delivery-mode.instructions.md` says: one pull request for the slice or one for each issue (see "Deliver the slice issues" in the `alpha-readiness-issues` skill). Close `S12` last, when the slice is complete. Owner approvals given offline after merge do not stop it from closing.

## Schedule

- 2-day workshop: on Day 2, run foundation mode, then slice mode for each slice built on Day 1. See the [Day 2 guide](../playbooks/workshop-2-day/day2-guide.md).
- Multi-week: run foundation mode in the first build sprint, and slice mode after each slice. See the [multi-week playbook](../playbooks/multi-week/README.md#hardening-sprints).
