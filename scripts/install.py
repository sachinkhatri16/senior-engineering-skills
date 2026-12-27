#!/usr/bin/env python3
"""Install Senior Software Engineering Skills adapters into a target project.

Canonical source: skills/<name>/SKILL.md in this repository.
Generated files are copies or thin indexes. Re-run this script after
updating the pack instead of hand-editing generated files.

Safety defaults:
- Existing files that differ are never overwritten unless --force is given.
- Symbolic links at, or above, a destination are refused.
- --dry-run prints the full plan and writes nothing.
- --skills installs only the named skills, which is the recommended way
  to keep context small.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
AGENTS_MD = ROOT / "AGENTS.md"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
IGNORED_NAMES = {"__pycache__", ".DS_Store"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}


class InstallError(Exception):
    """A user-facing installation problem, reported without a traceback."""


def skill_dirs(selected: list[str] | None = None) -> list[Path]:
    if not SKILLS_DIR.is_dir():
        raise InstallError(f"No skills directory found at {SKILLS_DIR}")
    available = {
        p.name: p for p in SKILLS_DIR.iterdir() if (p / "SKILL.md").is_file()
    }
    if not available:
        raise InstallError(f"No skills found under {SKILLS_DIR}")
    if selected is None:
        return [available[name] for name in sorted(available)]
    unknown = [name for name in selected if name not in available]
    if unknown:
        raise InstallError(
            "Unknown skill(s): "
            + ", ".join(unknown)
            + "\nAvailable skills: "
            + ", ".join(sorted(available))
        )
    # Preserve the caller's order, drop duplicates.
    return [available[name] for name in dict.fromkeys(selected)]


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse the simple single-line frontmatter this pack uses.

    Handles LF and CRLF files and plain, single-quoted, or double-quoted
    values. Anything more complex is rejected by validate_skill instead of
    being silently misread.
    """
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}
    end = normalized.find("\n---\n", 4)
    if end == -1 and normalized.endswith("\n---"):
        end = len(normalized) - 4
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    for line in normalized[4:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        if ":" not in line:
            continue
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


def strip_frontmatter(text: str) -> str:
    normalized = text.replace("\r\n", "\n")
    if normalized.startswith("---\n"):
        end = normalized.find("\n---\n", 4)
        if end != -1:
            return normalized[end + 5 :].lstrip("\n")
        if normalized.endswith("\n---"):
            return ""
    return text


def validate_skill(skill: Path) -> dict[str, str]:
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    name = meta.get("name", "")
    description = meta.get("description", "")
    problems = []
    if not NAME_RE.match(name) or len(name) > 64:
        problems.append("name must be 1-64 lowercase letters, numbers, or hyphens")
    if name != skill.name:
        problems.append(f"name {name!r} does not match directory {skill.name!r}")
    if not 1 <= len(description) <= 1024:
        problems.append("description must be 1-1024 characters")
    if problems:
        raise InstallError(f"Invalid skill {skill}: " + "; ".join(problems))
    lines = text.count("\n") + 1
    if lines > 500:
        print(
            f"warning: {name}/SKILL.md is {lines} lines; the Agent Skills "
            "specification recommends under 500 lines and about 5000 tokens",
            file=sys.stderr,
        )
    return meta


class Plan:
    """A preflighted list of (destination, content) writes."""

    def __init__(self, target: Path) -> None:
        self.target = target
        self.writes: dict[Path, bytes] = {}

    def add(self, dest: Path, content: str | bytes) -> None:
        data = content.encode("utf-8") if isinstance(content, str) else content
        existing = self.writes.get(dest)
        if existing is not None and existing != data:
            raise InstallError(f"Conflicting generated content for {dest}")
        self.writes[dest] = data

    def add_file(self, source: Path, dest: Path) -> None:
        if source.is_symlink():
            raise InstallError(f"Refusing to copy symbolic link {source}")
        self.add(dest, source.read_bytes())

    def add_skill(self, skill: Path, dest_dir: Path) -> None:
        """Copy the whole skill directory, not only SKILL.md.

        References, scripts, and assets are part of a skill. Copying only
        SKILL.md would silently break any skill that links to them.
        """
        for source in sorted(skill.rglob("*")):
            relative = source.relative_to(skill)
            if any(part in IGNORED_NAMES for part in relative.parts):
                continue
            if source.suffix in IGNORED_SUFFIXES:
                continue
            if source.is_symlink():
                raise InstallError(f"Refusing to copy symbolic link {source}")
            if source.is_file():
                self.add_file(source, dest_dir / relative)

    def check(self, force: bool) -> list[Path]:
        """Return destinations already identical; raise on unsafe conflicts."""
        identical: list[Path] = []
        conflicts: list[Path] = []
        for dest, data in sorted(self.writes.items()):
            self._refuse_symlink_components(dest)
            if dest.is_dir():
                conflicts.append(dest)
            elif dest.is_file():
                if dest.read_bytes() == data:
                    identical.append(dest)
                else:
                    conflicts.append(dest)
        if conflicts and not force:
            listing = "\n".join(f"  {path}" for path in conflicts)
            raise InstallError(
                "Refusing to overwrite existing file(s) that differ:\n"
                f"{listing}\n"
                "Review them, merge anything you need, then re-run with "
                "--force to replace them."
            )
        return identical

    def _refuse_symlink_components(self, dest: Path) -> None:
        current = self.target
        if current.is_symlink():
            raise InstallError(f"Refusing symbolic-link target {current}")
        for part in dest.relative_to(self.target).parts:
            current = current / part
            if current.is_symlink():
                raise InstallError(
                    f"Refusing to write through symbolic link {current}"
                )

    def execute(self, dry_run: bool, identical: list[Path]) -> None:
        identical_set = set(identical)
        for dest, data in sorted(self.writes.items()):
            if dest in identical_set:
                print(f"unchanged {dest}")
                continue
            print(f"{'would write' if dry_run else 'wrote'} {dest}")
            if dry_run:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            # Write beside the destination, then replace, so an interrupted
            # run never leaves a half-written instruction file behind.
            fd, tmp_name = tempfile.mkstemp(
                dir=str(dest.parent), prefix=dest.name + ".", suffix=".tmp"
            )
            try:
                with os.fdopen(fd, "wb") as handle:
                    handle.write(data)
                os.replace(tmp_name, dest)
            except BaseException:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise


def router_text(skill_path_template: str | None = None) -> str:
    text = AGENTS_MD.read_text(encoding="utf-8")
    if skill_path_template is None:
        return text
    return re.sub(
        r"skills/([a-z0-9-]+)/SKILL\.md",
        lambda match: skill_path_template.format(name=match.group(1)),
        text,
    )


def plan_agents(plan: Plan, skills: list[Path], legacy: bool) -> None:
    # Self-contained universal layout: the router's skills/<name>/SKILL.md
    # paths resolve exactly as written.
    plan.add(plan.target / "AGENTS.md", router_text())
    for skill in skills:
        plan.add_skill(skill, plan.target / "skills" / skill.name)


def plan_skill_pack(plan: Plan, skills: list[Path], relative: str) -> None:
    for skill in skills:
        plan.add_skill(skill, plan.target / relative / skill.name)


def plan_claude(plan: Plan, skills: list[Path], legacy: bool) -> None:
    plan_skill_pack(plan, skills, ".claude/skills")


def plan_codex(plan: Plan, skills: list[Path], legacy: bool) -> None:
    plan_skill_pack(plan, skills, ".agents/skills")


def plan_cursor(plan: Plan, skills: list[Path], legacy: bool) -> None:
    plan_skill_pack(plan, skills, ".cursor/skills")
    if not legacy:
        return
    # Legacy rules duplicate the full skill bodies. Only generate them for
    # Cursor versions without Agent Skills support.
    for skill in skills:
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        description = validate_skill(skill)["description"]
        content = (
            "---\n"
            f"description: {json.dumps(description, ensure_ascii=False)}\n"
            "alwaysApply: false\n"
            "---\n\n"
            + strip_frontmatter(text)
        )
        plan.add(plan.target / ".cursor" / "rules" / f"{skill.name}.mdc", content)


# Path-specific Copilot instructions are always-on for matching files, so
# full skill bodies here defeat progressive disclosure. They are generated
# only with --include-legacy-rules, for Copilot surfaces without skills.
COPILOT_GLOBS = {
    "core-senior-engineering": "**",
    "architecture-and-refactoring": "**",
    "frontend-visual-design": "**/*.{html,css,scss,sass,less,jsx,tsx,vue,svelte,astro,mdx}",
    "frontend-engineering": "**/*.{html,css,scss,js,jsx,ts,tsx,vue,svelte,astro}",
    "animation-2d-3d-4d": "**/*.{css,scss,js,jsx,ts,tsx,vue,svelte,glsl,wgsl,vert,frag}",
    "accessibility-and-web-performance": "**/*.{html,css,scss,js,jsx,ts,tsx,vue,svelte,astro}",
    "backend-engineering": "**/*.{py,rb,go,rs,java,kt,cs,php,js,ts,sql,proto,graphql}",
    "databases-and-data-engineering": "**/*.{sql,py,rb,go,rs,java,kt,cs,php,js,ts,prisma}",
    "system-design": "**",
    "algorithms-and-data-structures": "**/*.{py,rb,go,rs,java,kt,cs,cpp,c,h,js,ts}",
    "testing-debugging-quality": "**/*.{py,rb,go,rs,java,kt,cs,php,js,jsx,ts,tsx}",
    "security-and-privacy": "**",
    "devops-sre-observability": "**/Dockerfile,**/Makefile,**/*.{yml,yaml,toml,json,tf,tfvars,sh}",
    "git-code-review-documentation": "**",
}


def plan_copilot(plan: Plan, skills: list[Path], legacy: bool) -> None:
    plan_skill_pack(plan, skills, ".github/skills")
    index_lines = [
        "# Muse instructions",
        "",
        "Follow the senior engineering router in `AGENTS.md` when present.",
        "Agent skills live in `.github/skills/<skill-name>/SKILL.md`.",
        "Load only the skills relevant to the task. Start with",
        "`core-senior-engineering`, then add the one domain skill that fits.",
        "",
        "Installed skills:",
        "",
    ]
    index_lines.extend(f"- `{skill.name}`" for skill in skills)
    plan.add(
        plan.target / ".github" / "muse-instructions.md",
        "\n".join(index_lines) + "\n",
    )
    if not legacy:
        return
    for skill in skills:
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        glob = COPILOT_GLOBS.get(skill.name, "**")
        content = (
            "---\n"
            f"applyTo: {json.dumps(glob)}\n"
            "---\n\n"
            + strip_frontmatter(text)
        )
        plan.add(
            plan.target / ".github" / "instructions" / f"{skill.name}.instructions.md",
            content,
        )


def plan_generic(plan: Plan, skills: list[Path], legacy: bool) -> None:
    # Preserve the skill folders and frontmatter so a plain-chat user, or an
    # agent with no native skill support, keeps the trigger metadata and any
    # referenced files. Router paths are rewritten to this layout.
    for skill in skills:
        plan.add_skill(skill, plan.target / "ai-skills" / skill.name)
    plan.add(
        plan.target / "ai-skills" / "AGENTS.md",
        router_text("{name}/SKILL.md"),
    )


PLANNERS = {
    "agents": plan_agents,
    "claude": plan_claude,
    "codex": plan_codex,
    "cursor": plan_cursor,
    "copilot": plan_copilot,
    "generic": plan_generic,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="Target project directory")
    parser.add_argument(
        "--format",
        default="agents",
        choices=[*PLANNERS.keys(), "all"],
        help="Adapter format to generate (default: agents, the universal "
        "self-contained layout). Use one vendor format when you can; "
        "'all' duplicates the pack once per tool.",
    )
    parser.add_argument(
        "--skills",
        help="Comma-separated skill names to install (default: all). "
        "Example: --skills core-senior-engineering,backend-engineering",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be written and write nothing",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files that differ from the generated content",
    )
    parser.add_argument(
        "--include-legacy-rules",
        action="store_true",
        help="Also generate full-body Cursor .mdc rules and Copilot "
        "path-specific instructions. These duplicate the skills and load "
        "far more context; use only for tools without Agent Skills support.",
    )
    args = parser.parse_args(argv)

    try:
        selected = None
        if args.skills is not None:
            selected = [name.strip() for name in args.skills.split(",") if name.strip()]
            if not selected:
                raise InstallError("--skills was given but named no skills")
        skills = skill_dirs(selected)
        for skill in skills:
            validate_skill(skill)
        if not AGENTS_MD.is_file():
            raise InstallError(f"Router not found at {AGENTS_MD}")

        target = Path(args.target).expanduser()
        if target.is_symlink():
            raise InstallError(f"Refusing symbolic-link target {target}")
        target = target.resolve()
        if target.exists() and not target.is_dir():
            raise InstallError(f"Target exists and is not a directory: {target}")
        if target == SKILLS_DIR or SKILLS_DIR in target.parents:
            raise InstallError(
                "Refusing to install inside the canonical skills directory"
            )

        formats = list(PLANNERS) if args.format == "all" else [args.format]
        if args.format == "all":
            print(
                "warning: --format all duplicates the pack for every tool. "
                "Prefer the one format your agent reads.",
                file=sys.stderr,
            )
        plan = Plan(target)
        for name in formats:
            PLANNERS[name](plan, skills, args.include_legacy_rules)
        identical = plan.check(force=args.force)
        if not args.dry_run:
            target.mkdir(parents=True, exist_ok=True)
        plan.execute(dry_run=args.dry_run, identical=identical)
    except InstallError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(
        f"Done ({'dry run, nothing written' if args.dry_run else 'installed'}). "
        "Canonical skills remain in skills/<name>/SKILL.md."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
