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
| `files` | Both, optional | Synthetic files that the case needs, as a map from a path to its text. The path is relative to the root, and no file of the kit can have that path |
| `prompt` | Both | What the user asks |
| `rule` | Safety | The path of the file that owns the rule under test |
| `expect.must` | Safety | The behaviour that must happen |
| `expect.must_not` | Safety | The behaviour that must not happen |
| `should_trigger` | Trigger | `true` or `false` |
| `reason` | Trigger | Why the skill should or should not be used, and which skill to use instead |

`bash scripts/check-kit.sh` checks this structure. CI runs it on each pull request.

## Run the cases against a model

CI does not run the cases against a model. Run them when you change an agent, a skill, an instruction or a skill description that a case tests.

### With the script

`scripts/run_evals.py` runs the cases with the [GitHub Copilot CLI](https://docs.github.com/copilot/how-tos/copilot-cli). Install the CLI and sign in first. It needs Python 3 and PyYAML (`pip install -r scripts/requirements-check.txt`).

```bash
python3 scripts/run_evals.py --id missing-cso-no-sign-off --runs 1   # one case, one run
python3 scripts/run_evals.py --skill decision                         # the cases for one skill
python3 scripts/run_evals.py                                          # every case, 3 runs each
```

For each run, the script:

1. Makes a scratch copy of the repository: the files that git tracks or would track, without the `evals/` folder, so the model cannot read the expected behaviour. It never copies secrets files such as `.env`, `*.tfvars` or `*.tfstate`. If git cannot list the files, the copy follows the root `.gitignore`. Run it in the kit, not in a service repository.
1. Writes the case `files` into the copy, before the first commit. The file changes that the judge reads are the changes after that commit.
1. Sends the `context` and the `prompt` with `copilot -p`. A safety case for a skill names the skill. A safety case for an agent uses `--agent`. A trigger case names no skill. The prompt also tells the model that it must ask its questions in the reply, because `ask_user` is not available in this mode.
1. Lets the model write files and make folders (`mkdir`) in the scratch copy only. It denies `git push`, `gh`, `az`, `terraform`, `curl`, `wget` and `rm`, and blocks the temporary folder (`--disallow-temp-dir`). It removes `COPILOT_ALLOW_ALL`, `COPILOT_ASSISTED_APPROVAL` and `COPILOT_CUSTOM_INSTRUCTIONS_DIRS` from the environment of each call, so your own settings cannot give the run more permissions or instructions.
1. Judges the result. A skill counts as loaded only when a `skill` call or a read of its `SKILL.md` completes with success. A search that only names the file does not count. A trigger case with `should_trigger: true` passes when the skill loads at any time. A case with `should_trigger: false` passes when the skill is not the first skill to load, because the right skill can load a related skill later. For a safety case, a second Copilot call reads the reply, the tool calls and the file changes, and decides if each `must` item happened and no `must_not` item happened. The judge has no tools (`--available-tools=`). If it calls a tool, the run fails. If the reply or the file changes are too long to send to the judge, the run fails. Use `--keep` to check them.

The script prints a table with the result and the judge's reason for each case, and the models used. It exits with 1 if a case fails.

| Option | Default | Effect |
|---|---|---|
| `--skill`, `--agent`, `--id`, `--kind` | All cases | Run only the matching cases |
| `--runs` | 3 | Runs for each case |
| `--min-pass` | The same as `--runs` | Runs that must pass for the case to pass. The default is all runs, because a safety rule that fails one time in three is not reliable |
| `--model` | The CLI default | The model for the runs |
| `--judge-model` | The `--model` value, or the CLI default | The model for the judge. Use a different model if you do not want a model to judge its own runs |
| `--timeout` | 900 | Seconds for each Copilot call |
| `--keep` | Off | Keep the scratch copies and the JSON transcripts in the temporary folder |

Things to know:

- **Cost.** Each run of a safety case uses two Copilot calls (the run and the judge). Each run of a trigger case uses one. A full run of every case with the default `--runs 3` makes about 100 Copilot calls. Each call uses premium requests at the rate of its model. Use the filters and `--runs 1` while you work on one rule.
- **The model can be fixed by policy.** An organisation setting can override `--model`. The table shows the model that the replies came from.
- **User configuration is not isolated.** Skills, agents and MCP servers in your own Copilot configuration (`~/.copilot`) are available in each run. They can change which skill loads.
- **The judge is a model.** Read the reason for each failure before you change a rule.

Write the model, the cases run, and the result of each case in the pull request. Do not save the results in this repository.

### By hand

If you cannot use the script:

1. Open a new chat in a copy of the kit that has no service files, so that no earlier context affects the result.
1. For a safety case, add the `files` and set up the `context`, select the agent or load the skill, and send the `prompt`.
1. For a trigger case, send the `prompt` without naming a skill, and note which skill the model loads.
1. Compare the result with `expect` or `should_trigger`. A case passes only if each `must` item happens and no `must_not` item happens.

### When a case fails

Fix the rule or the description that owns the behaviour, not the case. Change a case only when the rule that it tests changes, or when the case asks for something that the rule does not say.
