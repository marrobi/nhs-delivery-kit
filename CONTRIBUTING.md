# Contributing

Thank you for your interest in contributing to this project. We welcome contributions from the community.

## How to contribute

1. Fork the repository
2. Create a feature branch from `main`
3. Make your changes
4. Run the kit check (see "Check your changes") and make sure it passes
5. Submit a pull request. Name its issue with `Closes #N` or `Part of #N`, as the pull request template shows

## Check your changes

This repository is a kit of agents, skills, instructions and playbooks. It has no application code until a team builds its service from it. One command checks the kit. CI runs the same command on each pull request (`.github/workflows/check-kit.yml`):

```bash
pip install -r scripts/requirements-check.txt
bash scripts/check-kit.sh
```

The check needs Python 3.12. The requirements file pins `ruff` and `shellcheck` (through `shellcheck-py`), and the check stops if your versions are not the pinned ones, so your result matches CI. It validates:

- the frontmatter of each skill, agent and instruction file, and that each skill folder name matches its `name`
- each relative link and anchor in the Markdown files
- each `.github/` and `evals/` path, and each skill that a file names
- that each identifier in prose has a label (in brackets, or after a colon or a dash), as "Name each item with a label" in `.github/copilot-instructions.md` says. An identifier in a link also needs a label, unless descriptive words follow it in the link text, as in `[ADR-001 dependency strategy](...)`. The check reads the Markdown with CommonMark rules (`markdown-it-py`), as GitHub does. Tables, code, HTML (also comments), link definitions, the headings that define an item and the identifiers that the file itself defines are not checked
- the structure of each eval fixture in `evals/`
- the scripts in `scripts/` and `.devcontainer/`, with `ruff` and `shellcheck`

The workflow runs only in the template repository (`github.event.repository.is_template`). In a project made from the kit, the `start-project` skill removes these kit check files and `evals/`, and the service's own CI comes from slice 0.

## Evals

`evals/` has synthetic test cases for safety behaviour and for when each skill is used. CI checks their structure only. Run them against a model with `python3 scripts/run_evals.py` when you change an agent, a skill or an instruction. Each run uses Copilot premium requests. See [evals/README.md](evals/README.md) for the options and the manual steps. Add or update a case when you change a rule that it tests.

## Pull request process

- At least one approving review is required before merging
- The kit check must pass
- Follow "Review locally before you push" in [.github/copilot-instructions.md](.github/copilot-instructions.md)
- Name the issue in each pull request, as [.github/copilot-instructions.md](.github/copilot-instructions.md) says
- Keep PRs focused — one change per PR where possible
- Write meaningful commit messages

## Code standards

- Follow the "Working with People" rules and the writing rules in [.github/copilot-instructions.md](.github/copilot-instructions.md). Write records of the current position, not narrative
- Give each rule one owner. Other files link to the owner and do not repeat the rule
- Keep each `SKILL.md` to the trigger, the inputs, the stop conditions and the workflow. Put long examples, checklists and templates in `references/` or `templates/` in the skill folder
- The standards for the service code that teams build are in [.github/copilot-instructions.md](.github/copilot-instructions.md) and `.github/instructions/`

## Releases

Teams copy the kit into their own repository, so they need to know what changed between versions. The maintainers:

1. Tag a release on `main` with a version, for example `v1.4.0`. Increase the first number for a change that teams must act on, the second for new agents, skills or rules, and the third for fixes.
1. Publish a [GitHub Release](https://docs.github.com/repositories/releasing-projects-on-github/managing-releases-in-a-repository) for the tag, with migration notes:
   - **Compatibility**: renamed or removed agents, skills, files and folders, and changed file structures that a team's existing records must follow.
   - **Safety-relevant changes**: changes to the rules for approvals, risk acceptance, clinical safety, data protection, security and accessibility.
   - **What a team must do** to update a copy that it made from an earlier version.

The release notes are the change history. Do not add change narratives, version tables or "last updated" lines to the kit's documents.

## Reporting issues

Open a GitHub Issue with a clear description, steps to reproduce, and expected behaviour.

## Code of conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code.

## Licence

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
