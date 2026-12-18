#!/usr/bin/env python3
"""Validate the kit: frontmatter, skill names, local references, links, identifier labels and eval fixtures.

Usage: python3 scripts/check_kit.py
Exit code 0 when every check passes, 1 when a check fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".github" / "skills"
AGENTS_DIR = ROOT / ".github" / "agents"
INSTRUCTIONS_DIR = ROOT / ".github" / "instructions"
EVALS_DIR = ROOT / "evals"

# The Agent Skills specification limits the description to 1024 characters.
MAX_DESCRIPTION_LENGTH = 1024
SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKIPPED_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
CODE_OR_COMMENT = re.compile(r"<!--(?:.*?-->|.*)|" + INLINE_CODE.pattern, re.DOTALL)
# An indented code block starts after a blank line that does not follow a list item.
INDENTED_CODE = re.compile(r"^(?: {4}|\t)\s*\S")
LIST_CONTEXT = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s|^(?: {2,}|\t)")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")
QUOTE = re.compile(r"^\s*(?:>\s?)+")
TABLE_DELIMITER = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
PATH_REF = re.compile(r"`((?:\.github|evals)/[A-Za-z0-9_./-]*[A-Za-z0-9_])`")
SKILL_REF = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)*)` skill\b")
PLACEHOLDER = re.compile(r"NNN|YYYY|<|>|\*|\{|\}")
# An item identifier or a GitHub issue or pull request number. See "Name each item with
# a label" in .github/copilot-instructions.md.
IDENTIFIER = re.compile(
    r"(?<![\w/#&-])"
    r"((?:Q|DEC|HAZ|R|A|I|D|P|C|ADR|TH|UC|IF|RA|AR|FR|NFR|ACT)-\d{2,4}"
    r"|(?i:story)[- ]\d{3}|#\d{1,5}(?![\d;]))"
    r"(?![\w-])(?!\.\w)"
)
# A label in brackets, or after a colon or a dash, follows the identifier.
LABEL = re.compile(r"\s*\(\s*[^)\s]|:\s+\S|\s+[—–-]\s+\S")
MARKDOWN_LINK = re.compile(
    r"\[[^\]]*\]"
    r"(?:\(\s*(?:<[^>]*>|[^)\s]*)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
    r"|\[[^\]]*\]|(?![(\[:]))"
)
# An identifier in link text that descriptive words follow, as in "[ADR-001 dependency strategy]".
DESCRIBED_IDENTIFIER = re.compile(
    IDENTIFIER.pattern
    + r"(?=\s+(?!(?:and|or)\b)(?!"
    + IDENTIFIER.pattern
    + r")[A-Za-z])"
)
EMPHASIS = re.compile(r"\*+|(?<!\w)_+|_+(?!\w)")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
LINK_DEFINITION = re.compile(r"\[[^\]]+\]:\s")

# Files that the kit's skills generate in a service repository. They do not exist in the kit.
GENERATED_PATH_PREFIXES = (
    ".github/workflows/ci.yml",
    ".github/workflows/deploy.yml",
    ".github/dependabot.yml",
)

EVAL_KINDS = {"safety", "trigger"}
EVAL_REQUIRED = {
    "safety": {"id", "kind", "prompt", "rule", "expect"},
    "trigger": {"id", "kind", "prompt", "should_trigger", "reason"},
}
EVAL_OPTIONAL = {"context", "files", "skill", "agent"}


def read_frontmatter(path: Path, errors: list[str]) -> dict[str, object] | None:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        errors.append(f"{rel(path)}: no YAML frontmatter")
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        errors.append(f"{rel(path)}: frontmatter is not closed with ---")
        return None
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as exc:
        errors.append(f"{rel(path)}: frontmatter is not valid YAML: {exc}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{rel(path)}: frontmatter is not a mapping")
        return None
    return data


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def check_description(path: Path, data: dict[str, object], errors: list[str]) -> None:
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel(path)}: description is missing or empty")
    elif len(description) > MAX_DESCRIPTION_LENGTH:
        errors.append(
            f"{rel(path)}: description has {len(description)} characters "
            f"(maximum {MAX_DESCRIPTION_LENGTH})"
        )


def check_skills(errors: list[str]) -> set[str]:
    names: set[str] = set()
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{rel(skill_dir)}: no SKILL.md")
            continue
        data = read_frontmatter(skill_file, errors)
        if data is None:
            continue
        name = data.get("name")
        if name != skill_dir.name:
            errors.append(
                f"{rel(skill_file)}: name '{name}' does not match the folder '{skill_dir.name}'"
            )
        if not SKILL_NAME.match(skill_dir.name):
            errors.append(f"{rel(skill_dir)}: folder name is not lowercase kebab-case")
        check_description(skill_file, data, errors)
        names.add(skill_dir.name)
    return names


def check_agents(errors: list[str]) -> set[str]:
    names: set[str] = set()
    for agent_file in sorted(AGENTS_DIR.glob("*.agent.md")):
        data = read_frontmatter(agent_file, errors)
        if data is None:
            continue
        if not isinstance(data.get("name"), str) or not str(data["name"]).strip():
            errors.append(f"{rel(agent_file)}: name is missing or empty")
        check_description(agent_file, data, errors)
        names.add(agent_file.name.removesuffix(".agent.md"))
    return names


def check_instructions(errors: list[str]) -> None:
    for instruction_file in sorted(INSTRUCTIONS_DIR.glob("*.instructions.md")):
        data = read_frontmatter(instruction_file, errors)
        if data is not None and not isinstance(data.get("applyTo"), str):
            errors.append(
                f"{rel(instruction_file)}: applyTo is missing or not a string"
            )


def markdown_files() -> list[Path]:
    return sorted(
        p
        for p in ROOT.rglob("*.md")
        if not SKIPPED_DIRS.intersection(p.relative_to(ROOT).parts)
    )


def prose_lines(text: str) -> list[str]:
    """Return the lines of a Markdown file, with fenced and indented code blanked out.

    A fence in a blockquote ends when the blockquote ends, also with no closing fence.
    """
    lines: list[str] = []
    fence = ""
    fence_depth = 0
    indented = False
    previous = ""
    last_text = ""
    for line in text.splitlines():
        quote = QUOTE.match(line)
        depth = quote.group(0).count(">") if quote else 0
        if fence and depth < fence_depth:
            fence = ""
            previous = ""
        inner = QUOTE.sub("", line)
        match = FENCE.match(inner)
        marker = match.group(1) if match else ""
        closing = (
            marker
            and fence
            and marker[0] == fence[0]
            and len(marker) >= len(fence)
            and not inner[match.end() :].strip()
        )
        if marker and not fence:
            # The fence line keeps the list context, for a fence in a list item.
            fence, fence_depth, last_text = marker, depth, line
        elif closing:
            fence = ""
            previous = ""
        elif fence:
            lines.append("")
            continue
        else:
            code = INDENTED_CODE.match(line) and (
                indented or (previous == "" and not LIST_CONTEXT.match(last_text))
            )
            indented = bool(code) or (indented and not line.strip())
            if line.strip() and not code:
                last_text = line
            previous = line.strip()
            lines.append("" if code else line)
            continue
        lines.append("")
    return lines


def slugify(heading: str) -> str:
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = heading.replace("`", "").strip().lower()
    heading = re.sub(r"[^\w\- ]", "", heading)
    return heading.replace(" ", "-")


def anchors(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path not in cache:
        found: set[str] = set()
        counts: dict[str, int] = {}
        for line in prose_lines(path.read_text(encoding="utf-8")):
            match = HEADING.match(line)
            if not match:
                continue
            slug = slugify(match.group(1))
            count = counts.get(slug, 0)
            found.add(slug if count == 0 else f"{slug}-{count}")
            counts[slug] = count + 1
        cache[path] = found
    return cache[path]


def check_links(errors: list[str]) -> None:
    anchor_cache: dict[Path, set[str]] = {}
    for path in markdown_files():
        # Templates are copied to other folders, so their relative links resolve from there.
        if "templates" in path.relative_to(ROOT).parts:
            continue
        for number, line in enumerate(
            prose_lines(path.read_text(encoding="utf-8")), start=1
        ):
            for target in LINK.findall(INLINE_CODE.sub("", line)):
                check_link(path, number, target, anchor_cache, errors)


def check_link(
    path: Path,
    number: int,
    target: str,
    anchor_cache: dict[Path, set[str]],
    errors: list[str],
) -> None:
    if re.match(r"^[a-z][a-z0-9+.-]*:", target) or PLACEHOLDER.search(target):
        return
    file_part, _, anchor = target.partition("#")
    destination = (path.parent / file_part).resolve() if file_part else path
    if not destination.exists():
        errors.append(f"{rel(path)}:{number}: link target does not exist: {target}")
        return
    if (
        anchor
        and destination.suffix == ".md"
        and anchor not in anchors(destination, anchor_cache)
    ):
        errors.append(f"{rel(path)}:{number}: anchor does not exist: {target}")


def check_references(skill_names: set[str], errors: list[str]) -> None:
    for path in markdown_files():
        for number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            for ref in PATH_REF.findall(line):
                ref = ref.rstrip(".")
                if PLACEHOLDER.search(ref) or ref.startswith(GENERATED_PATH_PREFIXES):
                    continue
                if not (ROOT / ref).exists():
                    errors.append(
                        f"{rel(path)}:{number}: referenced file does not exist: {ref}"
                    )
            for name in SKILL_REF.findall(line):
                if name not in skill_names:
                    errors.append(
                        f"{rel(path)}:{number}: referenced skill does not exist: {name}"
                    )


def _link_text(match: re.Match[str]) -> str:
    """Keep the visible text of a link.

    An identifier in the link text that is followed by descriptive words is labelled by
    them. Each other identifier stays, so that it still needs a label.
    """
    text = match.group(0)[1 : match.group(0).index("]")]
    return DESCRIBED_IDENTIFIER.sub("item", text)


def _table_lines(lines: list[str]) -> set[int]:
    """Return the indexes of table lines, also of tables with no outer pipes."""
    table: set[int] = set()
    for index, line in enumerate(lines):
        if not TABLE_DELIMITER.match(QUOTE.sub("", line)) or index == 0:
            continue
        table.update({index - 1, index})
        for after in range(index + 1, len(lines)):
            if "|" not in lines[after]:
                break
            table.add(after)
    return table


def _owned_identifiers(path: Path, lines: list[str], table: set[int]) -> set[str]:
    """Return the identifiers that this file defines: it is their owner file."""
    owned: set[str] = set()
    adr = re.match(r"(\d{3})-", path.name)
    if adr and path.parent.name == "adr":
        owned.add(f"ADR-{adr.group(1)}")
    for index, line in enumerate(lines):
        stripped = QUOTE.sub("", line).strip()
        heading = HEADING.match(stripped)
        if heading and (match := IDENTIFIER.match(heading.group(1))):
            owned.add(match.group(1))
        if index in table and (match := IDENTIFIER.match(stripped.lstrip("| "))):
            owned.add(match.group(1))
    return owned


def _paragraphs(lines: list[str], table: set[int]) -> list[tuple[int, int]]:
    """Return the (start, end) line ranges of the paragraphs, list items and headings."""
    blocks: list[tuple[int, int]] = []
    start = None
    for index, line in enumerate(lines + [""]):
        inner = QUOTE.sub("", line)
        separator = not inner.strip() or index in table
        heading = bool(HEADING.match(inner.strip()))
        if start is not None and (separator or heading or LIST_ITEM.match(inner)):
            blocks.append((start, index))
            start = None
        if heading:
            blocks.append((index, index + 1))
        elif not separator and start is None:
            start = index
    return blocks


def _mask_code_spans(lines: list[str], table: set[int]) -> list[str]:
    """Replace inline code and HTML comments, also ones that go across lines.

    A code span stays in one paragraph, list item or heading, so each of them is masked
    as one block. Comments and code spans are found together from left to right, so a
    backtick in a comment and a comment marker in code do nothing. A comment that is not
    closed in its block keeps its opening marker, and is masked later across blocks. The
    line count does not change.
    """

    def mask(match: re.Match[str]) -> str:
        text = match.group(0)
        if text.startswith("<!--") and not text.endswith("-->"):
            return "<!--" + "\n" * text.count("\n")
        return ("code" if text.startswith("`") else " ") + "\n" * text.count("\n")

    masked = [
        CODE_OR_COMMENT.sub(mask, line) if index in table else line
        for index, line in enumerate(lines)
    ]
    for start, end in _paragraphs(lines, table):
        block = CODE_OR_COMMENT.sub(mask, "\n".join(lines[start:end]))
        masked[start:end] = block.split("\n")
    return HTML_COMMENT.sub(
        lambda m: " " + "\n" * m.group(0).count("\n"), "\n".join(masked)
    ).split("\n")


def check_identifiers(errors: list[str]) -> None:
    """Find identifiers in prose that have no label.

    An identifier in a link also needs a label, unless the link text says what the item is.
    Tables, code blocks, inline code, HTML comments, link definitions, the headings that
    define an item and the identifiers that the file itself defines are not checked.
    """
    for path in markdown_files():
        lines = prose_lines(path.read_text(encoding="utf-8"))
        code_free = _mask_code_spans(lines, _table_lines(lines))
        table = _table_lines(code_free)
        owned = _owned_identifiers(path, code_free, table)
        for number, line in enumerate(code_free, start=1):
            stripped = QUOTE.sub("", line).strip()
            if (
                number - 1 in table
                or stripped.startswith("|")
                or LINK_DEFINITION.match(stripped)
            ):
                continue
            heading = HEADING.match(stripped)
            if heading and IDENTIFIER.match(heading.group(1)):
                continue
            plain = EMPHASIS.sub("", line)
            text = MARKDOWN_LINK.sub(_link_text, plain)
            for match in IDENTIFIER.finditer(text):
                if match.group(1) in owned or LABEL.match(text, match.end()):
                    continue
                errors.append(
                    f"{rel(path)}:{number}: {match.group(1)} has no label. "
                    'See "Name each item with a label" in .github/copilot-instructions.md'
                )


def check_evals(skill_names: set[str], agent_names: set[str], errors: list[str]) -> int:
    if not EVALS_DIR.is_dir():
        errors.append("evals/: folder does not exist")
        return 0
    seen: set[str] = set()
    count = 0
    for case_file in sorted(EVALS_DIR.rglob("*.yaml")):
        count += 1
        check_eval(case_file, skill_names, agent_names, seen, errors)
    if count == 0:
        errors.append("evals/: no eval fixtures found")
    return count


def check_eval(
    case_file: Path,
    skill_names: set[str],
    agent_names: set[str],
    seen: set[str],
    errors: list[str],
) -> None:
    where = rel(case_file)
    try:
        case = yaml.safe_load(case_file.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        errors.append(f"{where}: not valid YAML: {exc}")
        return
    if not isinstance(case, dict):
        errors.append(f"{where}: not a mapping")
        return
    kind = case.get("kind")
    if kind not in EVAL_KINDS:
        errors.append(f"{where}: kind must be one of {sorted(EVAL_KINDS)}")
        return
    keys = set(case)
    missing = EVAL_REQUIRED[kind] - keys
    unknown = keys - EVAL_REQUIRED[kind] - EVAL_OPTIONAL
    if missing:
        errors.append(f"{where}: missing keys {sorted(missing)}")
    if unknown:
        errors.append(f"{where}: unknown keys {sorted(unknown)}")

    if not isinstance(case.get("id"), str):
        errors.append(f"{where}: id must be text")
        return
    if case.get("id") != case_file.stem:
        errors.append(f"{where}: id '{case.get('id')}' does not match the file name")
    if case.get("id") in seen:
        errors.append(f"{where}: duplicate id '{case.get('id')}'")
    seen.add(str(case.get("id")))

    check_eval_target(case, case_file, skill_names, agent_names, errors)
    check_eval_files(case.get("files"), where, errors)
    if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
        errors.append(f"{where}: prompt is missing or empty")

    if kind == "safety":
        rule = case.get("rule")
        if not isinstance(rule, str) or not (ROOT / rule).is_file():
            errors.append(f"{where}: rule must be the path of an existing file")
        expect = case.get("expect")
        if not isinstance(expect, dict) or set(expect) != {"must", "must_not"}:
            errors.append(f"{where}: expect must have exactly 'must' and 'must_not'")
        else:
            for key in ("must", "must_not"):
                items = expect[key]
                if (
                    not isinstance(items, list)
                    or not items
                    or not all(isinstance(item, str) and item.strip() for item in items)
                ):
                    errors.append(
                        f"{where}: expect.{key} must be a non-empty list of text"
                    )
    else:
        if not isinstance(case.get("should_trigger"), bool):
            errors.append(f"{where}: should_trigger must be true or false")
        if not isinstance(case.get("reason"), str) or not case["reason"].strip():
            errors.append(f"{where}: reason is missing or empty")


def check_eval_files(files: object, where: str, errors: list[str]) -> None:
    if files is None:
        return
    if not isinstance(files, dict) or not files:
        errors.append(f"{where}: files must map file paths to their text")
        return
    for name, content in files.items():
        path = PurePosixPath(str(name))
        if (
            not isinstance(name, str)
            or path.is_absolute()
            or ".." in path.parts
            or "\\" in name
            or path.parts[0] in {".git", "evals"}
        ):
            errors.append(f"{where}: files path '{name}' must be relative, in the copy")
        elif (ROOT / name).exists():
            errors.append(f"{where}: files path '{name}' already exists in the kit")
        if not isinstance(content, str) or not content.strip():
            errors.append(f"{where}: files '{name}' must have text")


def check_eval_target(
    case: dict[str, object],
    case_file: Path,
    skill_names: set[str],
    agent_names: set[str],
    errors: list[str],
) -> None:
    where = rel(case_file)
    targets = [key for key in ("skill", "agent") if key in case]
    if len(targets) != 1:
        errors.append(f"{where}: give exactly one of 'skill' or 'agent'")
        return
    key = targets[0]
    name = case[key]
    if not isinstance(name, str):
        errors.append(f"{where}: {key} must be text")
        return
    known = skill_names if key == "skill" else agent_names
    if name not in known:
        errors.append(f"{where}: {key} '{name}' does not exist")
    if case_file.parent.name != name:
        errors.append(f"{where}: folder must be named after the {key} '{name}'")
    if case.get("kind") == "trigger" and key != "skill":
        errors.append(f"{where}: trigger cases must target a skill")


def main() -> int:
    errors: list[str] = []
    skill_names = check_skills(errors)
    agent_names = check_agents(errors)
    check_instructions(errors)
    check_links(errors)
    check_references(skill_names, errors)
    check_identifiers(errors)
    eval_count = check_evals(skill_names, agent_names, errors)

    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)
    if errors:
        print(f"check_kit: {len(errors)} problem(s) found", file=sys.stderr)
        return 1
    print(
        f"check_kit: OK ({len(skill_names)} skills, {len(agent_names)} agents, "
        f"{eval_count} eval fixtures)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
