---
name: next
description: 'Use to get the one next step: /next, what next, next step, where are we. Reads docs/delivery-state.md and the open gates, then gives one action, its owner and the reason. Proposes only. Owns the state record and the slice checkpoints. Not for doing the step: use its skill.'
---

# Next

Give the team one next action. Keep the work on the current slice. Many small steps that each look useful can take a team away from the slice; this skill and the state record stop that.

This skill **proposes and does not act**. It does not edit files, create or close issues, or change the state record.

## The state record

`docs/delivery-state.md` is the one record of where the work is now. The `start-project` skill creates it from [templates/delivery-state.md](templates/delivery-state.md). It holds:

- the phase: Discovery, Design, Build or Assessment
- the current slice and its build issue
- the slices in readiness: the merged slices whose S12 issue is open
- the current checkpoint
- the next step and its owner
- the "Moves" table: each move, its date and who decided

Do not copy the backlog, the stories or the issues into it. They stay in their owner files.

## Phases

A named person decides each phase move: the delivery lead, or the person that the playbook names. The step below records it, or an agent records it when that person tells it to.

| Phase | It starts when | The step that records it |
|---|---|---|
| Discovery | The project starts | `start-project` |
| Design | Discovery is done (in `multi-week` mode, the playback is signed off) | The first pass of the `nhs-architecture-design` skill, before it starts |
| Build | The design pull request is merged (after the second NHS Architect pass) and slice 0 starts | The slice 0 reference of the NHS Service Builder agent, before it starts |
| Assessment | The last planned slice is complete, or a named person chooses to prepare the assessment | An agent, when the delivery lead tells it to |

In the Discovery and Design phases, the slice checkpoints do not apply yet. Step 7 of the `nhs-product-backlog` skill records the slice 0 and slice 1 issues, and slice 0 is the current slice. To find the next step, read the playbook for the mode and find the first step that is not done. A step is done only when its output exists and each review, agreement or sign-off that the playbook needs for it is recorded with a name and a date. Do not report this as a difference in the record.

## Slice checkpoints

Each slice moves through these checkpoints in order. Do not skip one. Slice 0 has no stories and no readiness issues: it uses checkpoints 1, 2 and 6 only.

| # | Checkpoint | The step that moves the slice to it |
|---|---|---|
| 1 | Issue created | Step 7 of the `nhs-product-backlog` skill |
| 2 | Building | "Build a Slice" in the NHS Service Builder agent, or its slice 0 reference |
| 3 | Build pull request merged | A person merges it. The NHS Service Builder records it |
| 4 | Story gate passed | "Story gate" in the `alpha-readiness-issues` skill |
| 5 | Readiness issues created | Step 3 of the `alpha-readiness-issues` skill |
| 6 | Build issue closed | The step that meets the last item of the slice's definition of done (see "One slice at a time") |
| 7 | Slice complete | The agent that closes S12 (`references/issues.md` in the `alpha-readiness-issues` skill) |

## Update the state record

Each step in the tables above updates `docs/delivery-state.md` when it moves the work: it changes the phase or the current slice, the checkpoint, the next step and its owner, and adds a row to "Moves" with the date and who decided. At checkpoint 6, the slice moves from "Current slice" to "Slices in readiness". At checkpoint 7, it leaves "Slices in readiness". Creating an issue for a slice that is not next does not change the current slice: when Step 7 creates the slice 0 and slice 1 issues together, slice 0 stays current. Slice 0 has no readiness issues: at checkpoint 6 it leaves "Current slice" directly, and slice 1 becomes the current slice at "Issue created". When a named person chooses a parallel slice, add it to "Current slice" with its own checkpoint. Do not replace the slice that is already there. The `start-project` skill adds the first row. Ask who decided. Do not assume that it is the user. If the record does not exist, the step tells the user to run `start-project` first.

## One slice at a time

Only one slice build issue is open at a time. A slice build issue has the title `Slice N — [title]`. A readiness issue (`Slice N — S..`) is not a build issue.

**In scope** for the always-on rule "Work on the current slice only" in `.github/copilot-instructions.md`:

- each current slice (more than one only when a named person chose a parallel slice)
- the readiness issues (S01–S12) of each slice in "Slices in readiness"
- the foundation issues (F01–F04) of the `alpha-readiness-issues` skill
- in the Discovery and Design phases, the next playbook step

**The rule:**

- **Before you create a slice issue** (Step 7 of the `nhs-product-backlog` skill) **or start work on one** (the NHS Service Builder agent), run `gh issue list --state open --limit 200 --search "Slice in:title"` and remove the readiness issues. If another slice build issue is open, refuse, unless an exception below applies. Name that issue and the first item in its definition of done that is not met. Do not continue.
- **Exception: slice 0 and slice 1.** At the start, Step 7 creates the issues for slice 0 and slice 1 together. Both can be open, but work on slice 1 starts only when the slice 0 issue is closed.
- **Exception: parallel slices.** A slice that `user_stories/backlog.md` marks as parallel with the open slice can also be open, only when a named person chooses to start it. Record the choice in "Moves".
- **Close the build issue** when each item in its definition of done is met (the slice issue template in the `nhs-product-backlog` skill). The last item is often the deployment on the live URL, after S10 and the apply when the slice changes Terraform. The agent that meets the last item shows the list to the user and closes the issue after the user confirms. Readiness work (S01–S12) continues after the build issue closes.

## Workflow

### Step 1 — Read the state

1. Read `docs/delivery-state.md`. If it does not exist, the next action is `start-project` (owner: the delivery lead). Stop.
1. Read `.github/instructions/delivery-mode.instructions.md` for the mode and the playbook.
1. Read `user_stories/backlog.md` if it exists.
1. If `gh` is available and signed in, list the open issues and pull requests for the slices: `gh issue list --state open --limit 200 --search "Slice in:title"` and `gh pr list --state open --limit 200`. For each current build issue, also read the pull requests that link to it, in all states, including merged and closed ones: the `cross-referenced` events in `gh api repos/{owner}/{repo}/issues/N/timeline`. If `gh` is not available, say so and use only the files.

### Step 2 — Check the record against the facts

Compare the state record with the backlog, the issues and the pull requests. If they do not agree (for example, the record says "Building" but the build pull request is merged), report each difference. The next action is then to correct the record, with the step that owns the move. Do not correct it yourself.

### Step 3 — Find the open gate

In the Discovery and Design phases, use the playbook steps instead (see "Phases"), then go to Step 4.

Find the first gate that is not passed for the current slice, in this order. If there is more than one current slice, check each one in backlog order, give the action for the first, and name the others and their checkpoints.

1. More than one slice build issue is open, and no exception in "One slice at a time" applies.
1. A story in the slice is `Not ready` because of an open question.
1. A pull request waits for CI, a review or a person to merge it.
1. The "Story gate" is not passed.
1. A triggered S10 or S11 is not merged, or the apply is not done.
1. An item in the build issue's definition of done is not met.
1. An S-issue or S12 for a slice in readiness is open.

If no gate is open for the current slice, the next action is to plan the next slice with Step 7 of the `nhs-product-backlog` skill. If no slice remains, it is the assessment work in the playbook.

### Step 4 — Give one action

Reply with:

- **Next action**: one action, and the skill or agent that does it
- **Owner**: the role (and the name, if the state record has it)
- **Reason**: the gate or the checkpoint that needs it
- **Not now**: requests or ideas outside the current slice, recorded as "Record each follow-up where it is owned" in `.github/copilot-instructions.md` says

Do not give a list of options. If a person must decide first, the next action is that decision, and its owner is that person.

## Rules

- **Propose only** — do not do the action, and do not change the state record.
- **One action** — give the single next action, not a plan.
- **Facts first** — use the files and the issues, not memory of the chat.
- **Never claim a gate passed** that no record shows.
