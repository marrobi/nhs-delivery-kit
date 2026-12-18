---
name: decision
description: 'Use to record a decision or an open decision (decide, decision log), collate the open questions (/decision), or apply a direction to the work it blocked (apply Q-NNN, /decision apply). Do not use to write the ADR itself (nhs-adr-writer) or to make the decision: a named person decides.'
---

# Record a Decision

Follow the method, the rules and the output template in [discovery/prompts/decision.md](../../../discovery/prompts/decision.md). Read that file first. The columns agree with [discovery/templates/decision-log.md](../../../discovery/templates/decision-log.md).

The steps below add only the repository steps.

## Inputs

1. Use the decision or the question that the user gives. If there is none, ask for it.
1. Read `discovery/decision-log.md`. If it does not exist, copy `discovery/templates/decision-log.md` to `discovery/decision-log.md` first. Delete the example row.

## Questions

Ask for the missing facts with the ask questions tool, if it is available. Otherwise, ask in the chat. Stop and wait for the answers.

## Output

1. Add the row to `discovery/decision-log.md` with the next free `DEC-` identifier.
1. If the decision is large, draft an ADR in `docs/adr/` with the `nhs-adr-writer` skill. Set the status to "Draft" (see the status lifecycle in that skill). Add the ADR number to the decision log.
1. If the decision is open and its date needed is in the past, add a risk to `discovery/raid-log.md`.
1. If the decision changes clinical safety, tell the user to look at it with the `dcb0129-hazard-log` skill.
1. If the decision changes data protection, tell the user to look at it with the `nhs-dpia` skill.

## Validation

- Make sure that the identifier is not used already.
- Make sure that a decision with the status "Decided" has a named person in "Decided by".
- In collate mode, make sure that each question with a direction has a named person in "Decided by", and that each linked decision links both ways.
- Make sure that the table still has the same columns as the template.
- After a collate or an apply, run the "Check for directions that are not applied" in the prompt file on `discovery/open-questions.md`, `discovery/decision-log.md`, `user_stories/`, `docs/adr/`, `discovery/raid-log.md`, `discovery/interface-register.md`, the open GitHub issues and the apply pull requests that the check names. Show each item that you find.

## Collate mode

Use collate mode when the user asks to collate, collect or list the open questions. The method is in the "Collate mode" section of the prompt file.

1. Read `discovery/open-questions.md`. If it does not exist, copy `discovery/templates/open-questions.md` to `discovery/open-questions.md` first. Delete the example row.
1. Read the sources:
   - The "Open Questions" section of `discovery/scenarios/scenario.md` and of each file in `discovery/user_journeys/data/`. These sections hold only `Q-` identifiers. Make sure that each identifier is in `discovery/open-questions.md`.
   - `discovery/raid-log.md`: the assumptions and the open items.
   - `discovery/decision-log.md`: the open decisions.
   - `discovery/workshops/`.
   - `user_stories/` and `docs/adr/`, if they exist.
1. Read the priority journey and the first slice candidate from the "Steer" section of `discovery/discovery-notes.md`, or from `user_stories/backlog.md` if it exists.
1. Follow the collate method in the prompt file: the sort order, the names, and the links between questions and decisions. Use the ask questions tool for the directions, if it is available, with all the blocking questions in one form.
1. Write the result to `discovery/open-questions.md` and `discovery/decision-log.md`. For each direction that is an assumption, add a row to `discovery/raid-log.md`, if it exists.
1. If a story in `user_stories/` is blocked by a question, set its status to `Not ready` with the `Q-` identifier.
1. Commit the result and open a pull request for it, and name the issue as `.github/copilot-instructions.md` says. After it merges, use apply mode for each question that has the status "Direction given" or "Assumed" and no open or merged pull request in "Applied in".

## Apply mode

Use apply mode straight after a question gets the status "Direction given" or "Assumed", and when the user asks to apply a direction ("apply Q-NNN", "/decision apply"). The method, the rules and the worked example are in the "Apply mode" section of the prompt file.

1. Check first, and do not change a file yet. If a named person gives the answer to an "Assumed" question, and the apply pull request for the assumption is still open, stop. Tell me to finish it first: if it has a "Pending: run [skill]" row, run that skill on its branch and finish the apply (the last step), then merge it. If it has no "Pending" row, merge or close it. Otherwise, look for an open apply pull request with `gh pr list --state open --limit 1000 --search "Apply Q-NNN in:title"`. If there is one, go to the last step and finish the apply on its branch. If "Applied in" is not empty, and this is not the answer to an "Assumed" question, do the search in the "Find the references" step, and keep only the references that are not in the reference table of an open or merged pull request in "Applied in" (read it with `gh pr view <number> --json body,state`). A pull request that was closed without a merge does not count. If none is left, stop: the direction is applied.
1. Assign the issue for the question before you change a file, as `.github/copilot-instructions.md` says. If it has no issue, create one and assign it. Work on one new branch from `main`, after the direction is merged, or from the branch that records the direction.
1. If a named person gives the answer to an "Assumed" question, replace the `Assumption:` text in "Direction" with the answer, change the status to "Direction given", change "Decided by", and empty "Applied in". If the question has a `DEC-` and the answer is different from the assumption, add a new `DEC-` that supersedes the old one, and keep both in "Linked decision", as the prompt file says.
1. Find the references. Search for the `Q-` and each of its `DEC-` identifiers, also a superseded one, in `user_stories/`, `docs/adr/`, `discovery/raid-log.md`, `discovery/interface-register.md`, `docs/clinical-safety/hazard-log.md`, `docs/dpia/dpia.md` and `docs/architecture/threat-model.md`. Search the open GitHub issues and pull requests with `gh issue list --state open --limit 1000 --search "Q-NNN"` and `gh pr list --state open --limit 1000 --search "Q-NNN"`. Repeat for each `DEC-`. The issue for the question, and each issue that an apply pull request names with `Closes #N` or `Part of #N`, is not a reference. If "Applied in" is not empty, use the references that are left from the first step, and add the new pull request after the earlier link.
1. Draft the changes to the stories, `user_stories/backlog.md` and the slice's GitHub issue (see Step 7 of the `nhs-product-backlog` skill), the ADRs, the RAID log and the interface register, as the prompt file says. Do not edit the hazard log, the DPIA or the threat model. List their entries, and tell the user to run the owning skill on the same branch.
1. Commit the changes. Open one pull request with the title "Apply Q-NNN: [short title]", and name the issue as `.github/copilot-instructions.md` says. Its description has the apply output from the prompt file. Its reference table also lists each record that this apply adds, for example a new `A-` row.
1. For each GitHub issue that waits only for the direction, add a comment with `gh issue comment` that links the pull request. Do not close it.
1. Commit the pull request link in "Applied in", and the status, to the same branch.
1. If a row is "Pending: run [skill]", do not merge the pull request. To finish the apply of an open pull request, check out its branch and do each step above that is not done: the issue comments, the link in "Applied in" and the status. For each "Pending" row, after the user runs that skill on the branch, check the entry, update the row in the pull request description with `gh pr edit`, and commit the new status. Do not search again or open a new pull request. If the "Check for directions that are not applied" names a reference that is not in the table, draft its change on the same branch and add it to the table.
