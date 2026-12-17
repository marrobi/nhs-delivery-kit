---
applyTo: "**"
---

# Delivery Mode

This file is the **single source of truth** for how the project runs. Agents and skills read this file. They do not assume a schedule. Change this file with the `start-project` skill.

| Setting | Value |
|---|---|
| Mode | `workshop-2-day` |
| Discovery length | Pre-work before the workshop |
| Sprint length | Not used in workshop mode |
| Engineering review cadence | After each slice (2 engineers). The slice is the unit of delivery and review |
| Governance review cadence | Governance meeting: a short review at the end of each day. The day 2 meeting also does the slice reviews and the full review before the milestone pack |
| Governance records required | RAID (risks, assumptions, issues and dependencies) log, decision log, weekly status and playback sign-off: optional |
| Readiness pull requests | `one-per-slice` |
| Owners | Product owner: not recorded. Clinical Safety Officer: not recorded. Data protection officer (DPO) or information governance (IG) lead: not recorded. Delivery lead: not recorded |
| Playbook | [2-day workshop playbook](../../docs/playbooks/workshop-2-day/README.md) |

## Values

- **Mode**: `workshop-2-day` or `multi-week`. The default is `workshop-2-day`.
- **Governance review cadence**: `workshop-2-day`: "Governance meeting: a short review at the end of each day. The day 2 meeting also does the slice reviews and the full review before the milestone pack". `multi-week`: "Governance meeting: each week, for questions and decisions. Slice review: the hazard log and the DPIA, after each slice. Full review: all records, before each milestone". [governance-records.instructions.md](governance-records.instructions.md) gives the records and how an approval is recorded.
- **Governance records required**: optional in `workshop-2-day` mode. Required in `multi-week` mode.
- **Readiness pull requests**: `one-per-slice` (one pull request closes all the readiness issues of a slice) or `one-per-issue` (one pull request for each readiness issue). The default is `one-per-slice` in `workshop-2-day` mode and `one-per-issue` in `multi-week` mode. The `alpha-readiness-issues` skill uses it.
- **Owners**: record the roles. Record names only if the team chooses.
- **Playbook**: [2-day workshop playbook](../../docs/playbooks/workshop-2-day/README.md) or [multi-week playbook](../../docs/playbooks/multi-week/README.md).
