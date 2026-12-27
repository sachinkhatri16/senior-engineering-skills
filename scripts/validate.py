#!/usr/bin/env python3
"""Validate the Senior Software Engineering Skills pack.

Standard library only. Checks:

- Every skills/<name>/SKILL.md has frontmatter whose name matches the
  folder, follows the naming rules, and whose description is present and
  within the Agent Skills length limit.
- Every skill is listed in README.md and routed in AGENTS.md, so a new
  skill cannot land half-integrated.
- Relative Markdown links across the repository resolve to real files or
  directories. External links are not fetched; this checker works offline.
- No placeholder text survives in shipped Markdown. Discussing placeholders
  as an anti-pattern is fine; leaving one in place of content is not.
- A license file exists. A public repository without one grants no rights,
  so its absence is a release blocker, reported as an error.
- The installer succeeds in dry-run mode and in a real install into a
  temporary directory, and the installed layout contains every skill.

Exit codes: 0 when every check passes, 1 when any check fails, 2 when the
validator itself cannot run (for example, the repository layout is missing).
Warnings never change the exit code.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024
RECOMMENDED_MAX_LINES = 500

# Placeholder patterns that mean "content was never written". Deliberately
# narrow: skills legitimately discuss TODO comments and filler text as
# anti-patterns, so a bare mention is not flagged. A marker at the start of
# a line, in brackets, or with an instruction after it is unfinished work.
PLACEHOLDER_PATTERNS = [
    (re.compile(r"^\s*(?:[-*]\s*)?(?:TODO|TBD|FIXME|XXX)\s*[:\-]", re.I),
     "unfinished-work marker at line start"),
    (re.compile(r"\[\s*(?:TODO|TBD|FIXME|insert[^\]]*|your[^\]]*here)\s*\]", re.I),
     "bracketed placeholder"),
    (re.compile(r"\{\{[^}]*\}\}"), "unrendered template placeholder"),
    (re.compile(r"<\s*insert\b[^>]*>", re.I), "insert-here placeholder"),
    (re.compile(r"\byour[-_ ](?:name|text|content|title|description)[-_ ]here\b", re.I),
     "your-text-here placeholder"),
    (re.compile(r"^\s*lorem ipsum\b", re.I), "filler text at line start"),
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^```.*?^```", re.M | re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "#", "data:")

errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse the simple single-line frontmatter this pack uses.

    Returns None when there is no well-formed frontmatter block. Mirrors the
    installer's parser so both tools agree on what a skill declares.
    """
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None
    end = normalized.find("\n---\n", 4)
    if end == -1 and normalized.endswith("\n---"):
        end = len(normalized) - 4
    if end == -1:
        return None
    fields: dict[str, str] = {}
    for line in normalized[4:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        if ":" not in line:
            return None
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            if value[0] == '"':
                try:
                    value = json.loads(value)
                except json.JSONDecodeError:
                    value = value[1:-1]
            else:
                value = value[1:-1].replace("''", "'")
        fields[key.strip()] = value
    return fields


def check_skills() -> list[str]:
    if not SKILLS_DIR.is_dir():
        print(f"fatal: no skills directory at {SKILLS_DIR}", file=sys.stderr)
        raise SystemExit(2)
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print(f"fatal: no skills found under {SKILLS_DIR}", file=sys.stderr)
        raise SystemExit(2)

    names: list[str] = []
    for skill in skill_dirs:
        skill_file = skill / "SKILL.md"
        if not skill_file.is_file():
            error(f"{skill.relative_to(ROOT)}: missing SKILL.md")
            continue
        text = skill_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if meta is None:
            error(f"{skill_file.relative_to(ROOT)}: missing or malformed frontmatter")
            continue
        name = meta.get("name", "")
        description = meta.get("description", "")
        if not name:
            error(f"{skill_file.relative_to(ROOT)}: frontmatter has no name")
        else:
            if name != skill.name:
                error(
                    f"{skill_file.relative_to(ROOT)}: name {name!r} does not "
                    f"match folder {skill.name!r}"
                )
            if not NAME_RE.match(name) or len(name) > MAX_NAME_LENGTH:
                error(
                    f"{skill_file.relative_to(ROOT)}: name {name!r} must be "
                    f"1-{MAX_NAME_LENGTH} lowercase letters, numbers, or hyphens"
                )
            names.append(skill.name)
        if not description:
            error(f"{skill_file.relative_to(ROOT)}: frontmatter has no description")
        elif len(description) > MAX_DESCRIPTION_LENGTH:
            error(
                f"{skill_file.relative_to(ROOT)}: description is "
                f"{len(description)} characters, limit is {MAX_DESCRIPTION_LENGTH}"
            )
        lines = text.count("\n") + 1
        if lines > RECOMMENDED_MAX_LINES:
            warn(
                f"{skill_file.relative_to(ROOT)}: {lines} lines; Agent Skills "
                f"guidance recommends under {RECOMMENDED_MAX_LINES}, with depth "
                "moved to on-demand references"
            )
    return names


def check_catalog(names: list[str]) -> None:
    for filename in ("README.md", "AGENTS.md"):
        path = ROOT / filename
        if not path.is_file():
            error(f"{filename}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        for name in names:
            if name not in text:
                error(
                    f"{filename}: skill {name!r} is not listed; add it to the "
                    "catalog and router so agents can find it"
                )


def markdown_files() -> list[Path]:
    files = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        files.append(path)
    return files


def check_links_and_placeholders() -> None:
    for path in markdown_files():
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")

        for lineno, line in enumerate(text.splitlines(), start=1):
            for pattern, label in PLACEHOLDER_PATTERNS:
                if pattern.search(line):
                    error(f"{relative}:{lineno}: placeholder text ({label}): {line.strip()[:100]}")

        # Links inside code are examples, not navigation. Strip fenced
        # blocks and inline code before looking for real links.
        prose = INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))
        for match in LINK_RE.finditer(prose):
            target = match.group(1).strip("<>")
            if target.startswith(EXTERNAL_PREFIXES):
                continue
            target_path = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target_path:
                continue
            resolved = (path.parent / target_path).resolve()
            if not resolved.exists():
                error(f"{relative}: relative link does not resolve: {target}")


def check_license() -> None:
    for candidate in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.md"):
        if (ROOT / candidate).is_file():
            return
    error(
        "no license file found (LICENSE, LICENSE.md, or COPYING); a public "
        "repository without a license grants no right to copy, modify, or "
        "redistribute the pack"
    )


def check_installer(names: list[str]) -> None:
    installer = ROOT / "scripts" / "install.py"
    if not installer.is_file():
        error("scripts/install.py: missing")
        return
    with tempfile.TemporaryDirectory(prefix="swe-skills-validate-") as tmp:
        dry_target = Path(tmp) / "dry-run"
        dry = subprocess.run(
            [sys.executable, str(installer), "--target", str(dry_target),
             "--format", "all", "--dry-run"],
            capture_output=True, text=True, timeout=120,
        )
        if dry.returncode != 0:
            error(
                "installer dry-run failed with exit code "
                f"{dry.returncode}: {(dry.stderr or dry.stdout).strip()[:500]}"
            )
            return
        if dry_target.exists() and any(dry_target.iterdir()):
            error("installer dry-run wrote files; --dry-run must write nothing")

        real_target = Path(tmp) / "installed"
        real = subprocess.run(
            [sys.executable, str(installer), "--target", str(real_target),
             "--format", "agents"],
            capture_output=True, text=True, timeout=120,
        )
        if real.returncode != 0:
            error(
                "installer failed with exit code "
                f"{real.returncode}: {(real.stderr or real.stdout).strip()[:500]}"
            )
            return
        if not (real_target / "AGENTS.md").is_file():
            error("installer output is missing AGENTS.md at the target root")
        for name in names:
            if not (real_target / "skills" / name / "SKILL.md").is_file():
                error(f"installer output is missing skills/{name}/SKILL.md")


def main() -> int:
    names = check_skills()
    check_catalog(names)
    check_links_and_placeholders()
    check_license()
    check_installer(names)

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}")

    if errors:
        print(f"\nValidation failed: {len(errors)} error(s), {len(warnings)} warning(s), {len(names)} skill(s) checked.")
        return 1
    print(f"Validation passed: {len(names)} skill(s) checked, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
