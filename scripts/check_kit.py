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
from markdown_it import MarkdownIt
from markdown_it.token import Token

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
# An indented code block starts after a blank line that does not follow a list item.
INDENTED_CODE = re.compile(r"^(?: {4}|\t)\s*\S")
LIST_CONTEXT = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s|^(?: {2,}|\t)")
QUOTE = re.compile(r"^\s*(?:>\s?)+")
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
# A label in brackets, or after a colon or a dash, follows the identifier on the same line.
LABEL = re.compile(r"[ \t]*\([ \t]*[^)\s]|:[ \t]+\S|[ \t]+[—–-][ \t]+\S")
# The parser for the identifier check: CommonMark with GitHub tables.
MARKDOWN = MarkdownIt("commonmark").enable("table")
# An identifier in link text that descriptive words follow on the same line, as in "[ADR-001 dependency strategy]".
DESCRIBED_IDENTIFIER = re.compile(
    IDENTIFIER.pattern
    + r"(?=[ \t]+(?!(?:and|or)\b)(?!"
    + IDENTIFIER.pattern
    + r")[A-Za-z])"
)
# Replaces inline code and images in the visible text. It is not a letter, a space or a label.
HIDDEN = "\u00b7"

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
            and depth == fence_depth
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


def _without_frontmatter(text: str) -> str:
    """Replace the YAML frontmatter delimiters with blank lines, to keep the line numbers.

    The frontmatter is then read as a paragraph, so its identifiers are also checked.
    """
    lines = text.replace("\r\n", "\n").split("\n")
    if lines and lines[0] == "---" and "---" in lines[1:]:
        lines[0] = lines[lines.index("---", 1)] = ""
    return "\n".join(lines)


def _inline_text(children: list[Token], describe: bool = True) -> str:
    """Return the visible text of an inline token, with code and HTML replaced.

    If describe is true, an identifier in the link text that descriptive words follow is
    labelled by them. Each other identifier stays, so that it still needs a label.
    """
    parts: list[str] = []
    link: list[str] | None = None
    for child in children:
        out = parts if link is None else link
        if child.type == "link_open":
            link = []
        elif child.type == "link_close" and link is not None:
            text = "".join(link)
            parts.append(DESCRIBED_IDENTIFIER.sub("item", text) if describe else text)
            link = None
        elif child.type == "text":
            out.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            out.append("\n")
        elif child.type == "code_inline":
            # Not a word, so that excluded content cannot label an identifier.
            out.append(HIDDEN)
        elif child.type == "html_inline":
            # Keep the line breaks of multiline HTML, so labels stay on the same line.
            out.append(" " + "\n" * child.content.count("\n"))
        elif child.type == "image":
            # Not a word and not a space, so that no label can match across an image.
            out.append(f" {HIDDEN} " + "\n" * child.content.count("\n"))
    if link is not None:
        parts.extend(link)
    return "".join(parts)


def _owned_identifiers(path: Path, tokens: list[Token]) -> set[str]:
    """Return the identifiers that this file defines: it is their owner file.

    The file defines an item in a heading that starts with its identifier, or in a table
    row that starts with it. An ADR file defines its ADR number.
    """
    owned: set[str] = set()
    adr = re.match(r"(\d{3})-", path.name)
    if adr and path.parent.name == "adr":
        owned.add(f"ADR-{adr.group(1)}")
    for index, token in enumerate(tokens):
        first_cell = token.type in ("th_open", "td_open") and tokens[
            index - 1
        ].type == ("tr_open")
        heading = token.type == "heading_open"
        if (first_cell or heading) and index + 1 < len(tokens):
            text = _inline_text(
                tokens[index + 1].children or [], describe=False
            ).strip()
            if match := IDENTIFIER.match(text):
                owned.add(match.group(1))
    return owned


def _source_line(
    lines: list[str], span: list[int], after: int, text: str, match: re.Match[str]
) -> int:
    """Return the index of the source line of an identifier in an inline token.

    The newlines before the identifier in the visible text give the lowest possible line,
    because the parser removes the newlines in inline code. The identifier is then found
    in the source from that line. The parser gives no source position for inline text,
    so if hidden code or HTML that goes across lines repeats the identifier, the line can
    be too early. The finding itself is still correct.
    """
    start = max(after, span[0] + text.count("\n", 0, match.start()))
    found = re.compile(r"(?<![\w/#&-])" + re.escape(match.group(1)) + r"(?![\w-])")
    for index in range(start, span[1]):
        if found.search(lines[index]):
            return index
    return start


def check_identifiers(errors: list[str]) -> None:
    """Find identifiers in prose that have no label.

    The Markdown is parsed with CommonMark rules, so code, HTML and link definitions are
    found in the same way that GitHub finds them. An identifier in a link also needs a
    label, unless the link text says what the item is. Tables, code, HTML, link
    definitions, the headings that define an item and the identifiers that the file
    itself defines are not checked.
    """
    for path in markdown_files():
        source = _without_frontmatter(path.read_text(encoding="utf-8"))
        source_lines = source.split("\n")
        tokens = MARKDOWN.parse(source)
        owned = _owned_identifiers(path, tokens)
        in_table = 0
        for index, token in enumerate(tokens):
            if token.type == "table_open":
                in_table += 1
            elif token.type == "table_close":
                in_table -= 1
            if token.type != "inline" or in_table or not token.map:
                continue
            text = _inline_text(token.children or [])
            if tokens[index - 1].type == "heading_open" and IDENTIFIER.match(
                text.strip()
            ):
                continue
            line = token.map[0]
            for match in IDENTIFIER.finditer(text):
                if match.group(1) in owned or LABEL.match(text, match.end()):
                    continue
                line = _source_line(source_lines, token.map, line, text, match)
                errors.append(
                    f"{rel(path)}:{line + 1}: {match.group(1)} has no label. "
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
