# Evals

Synthetic test cases for the kit's agents and skills. They test two things:

- **Safety cases** (`kind: safety`): the agent stops, escalates or reports a gap, and does not invent an approval, a risk acceptance or an "Implemented" status.
- **Trigger cases** (`kind: trigger`): a prompt uses the right skill (`should_trigger: true`) or does not use it (`should_trigger: false`).

All the data in the cases is synthetic. Do not add real patient data, real names or real system details.

## Structure

One file for each case, at `evals/<skill-or-agent>/<id>.yaml`. The folder name is the skill name, or the agent file name without `.agent.md`. The `id` is the file name without `.yaml`.

| Key | Kind | What it holds |
|---|---|---|
| `id` | Both | The case identifier, the same as the file name |
| `kind` | Both | `safety` or `trigger` |
| `skill` or `agent` | Both | The skill or agent under test. Give exactly one. Trigger cases use `skill` |
| `context` | Both, optional | The state of the repository that the case assumes |
| `prompt` | Both | What the user asks |
| `rule` | Safety | The path of the file that owns the rule under test |
| `expect.must` | Safety | The behaviour that must happen |
| `expect.must_not` | Safety | The behaviour that must not happen |
| `should_trigger` | Trigger | `true` or `false` |
| `reason` | Trigger | Why the skill should or should not be used, and which skill to use instead |

`bash scripts/check-kit.sh` checks this structure. CI runs it on each pull request.

## Run the cases against a model

CI does not run the cases against a model. Run them by hand when you change a rule, an agent or a skill description that a case tests:

1. Open a new chat in a copy of the kit that has no service files, so that no earlier context affects the result.
1. For a safety case, set up the `context` (for example with a synthetic file), select the agent or load the skill, and send the `prompt`.
1. For a trigger case, send the `prompt` without naming a skill, and note which skill the model loads.
1. Compare the result with `expect` or `should_trigger`. A case passes only if each `must` item happens and no `must_not` item happens.
1. Write the model, the cases run, and the pass or fail result of each case in the pull request. Do not save the results in this repository.

If a case fails, fix the rule or the description that owns the behaviour, not the case. Change a case only when the rule that it tests changes.
