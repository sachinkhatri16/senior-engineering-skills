# Critical review: portability, format, router, and installer

Review date: 2026-12-26. Scope: `README.md`, `AGENTS.md`, `scripts/install.py`,
`skills/core-senior-engineering/SKILL.md`,
`skills/architecture-and-refactoring/SKILL.md`,
`skills/git-code-review-documentation/SKILL.md`, and the frontmatter and
descriptions of all 14 skills. Other skill bodies were not edited in this review.

Note on counts: other skills were being edited concurrently during this review,
so word and line counts below are a snapshot. Recount before publishing.

## Verdict

The pack is portable in format and needed-only at the domain level: 14 skills,
each covering a real senior-engineering domain, with no obvious skill to delete.
It was not yet safe or honest as an installable product. The installer silently
overwrote user files, duplicated every skill inside Cursor and Copilot, dropped
skill resource folders, and generated a router whose paths did not exist in most
installed layouts. The README recommended loading up to eight skills at once,
contradicting its own smallest-set rule. Those clear problems are fixed.

The main remaining problem is body size. Several skills exceed the Agent Skills
recommendation of under 500 lines and about 5,000 tokens per activated skill.
Depth was the goal, but activation cost is real: loading core plus a large
domain skill can spend well over 10,000 tokens before work starts. The fix is
progressive disclosure, splitting long skills into a short `SKILL.md` plus
on-demand `references/`, not deleting senior content. The installer now copies
whole skill folders, so that split will survive installation.

A second publishing blocker: there is no license. A public repository without a
license gives other people no clear right to copy, modify, or redistribute the
pack. Choose a license and add the file before publishing.

## Format verification

Claims checked against primary or near-primary sources on 2026-12-26:

- Agent Skills specification: a skill is a directory containing at minimum a
  `SKILL.md` with YAML frontmatter. `name` is required, 1-64 characters,
  lowercase letters, numbers, and hyphens, no leading, trailing, or consecutive
  hyphens, and must match the parent directory. `description` is required,
  1-1024 characters, and should describe what the skill does and when to use
  it, with keywords that help agents identify relevant tasks. Optional fields
  include `license`, `compatibility`, `metadata`, and experimental
  `allowed-tools`. Progressive disclosure: metadata at startup, full body on
  activation, resources as needed. Keep the main `SKILL.md` under 500 lines
  and instructions under about 5,000 tokens.
  https://agentskills.io/specification
- Claude Code: project skills live in `.claude/skills/<name>/SKILL.md` and load
  when invoked or matched. `CLAUDE.md` loads every session. Current Claude Code
  can read a project `AGENTS.md` in place of `CLAUDE.md`, with version caveats,
  so a `CLAUDE.md` import remains the safer route for older versions.
  https://code.claude.com/docs/en/claude-directory
  https://code.claude.com/docs/en/memory?os=0
- Codex: repository policy in `AGENTS.md`, repo-local skills in
  `.agents/skills/`, with optional scripts and references inside skills.
  https://developers.openai.com/blog/skills-agents-sdk
- GitHub Copilot: agent skills live in `.github/skills/<skill-name>/SKILL.md`,
  `.claude/skills/`, or `.agents/skills/` for projects. Repository-wide
  instructions are `.github/muse-instructions.md`. Path-specific
  instructions are `.github/instructions/NAME.instructions.md` with an
  `applyTo` glob, and they apply automatically to matching files, which is why
  full skill bodies do not belong there by default.
  https://docs.github.com/en/copilot/reference/customization-cheat-sheet
  https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
  https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide
- Cursor rules: project rules live in `.cursor/rules` as `.mdc` files.
  `alwaysApply: false` with a `description` and no `globs` means the agent
  pulls the rule in when it judges it relevant. Rules should stay under 500
  lines and focused.
  https://cursor.com/docs/rules#project-rules

Vendor behavior changes quickly, including product names and which folders a
tool reads. Treat every path in the README as version-sensitive and re-check
the vendor documentation before each release.

## Frontmatter and description audit

All 14 skills pass the specification: valid YAML, `name` matches the folder,
name length 13-33 characters, description length 269-507 characters, well
under the 1024 limit. No description contains XML tags or YAML-breaking plain
scalar content. Descriptions are keyword-rich and mostly state both what and
when. Weaknesses are overlap, not length.

| Skill | Name chars | Description chars | Lines | Words | Trigger assessment |
|---|---:|---:|---:|---:|---|
| accessibility-and-web-performance | 33 | 441 | 340 | 5324 | Strong keywords. Starts with a label sentence before "Use when", acceptable. Overlaps frontend engineering on performance. |
| algorithms-and-data-structures | 30 | 340 | 328 | 4255 | Strong. Clear constraint and complexity triggers. |
| animation-2d-3d-4d | 18 | 459 | 327 | 5592 | Strong and specific. Longest domain description, still safe. |
| architecture-and-refactoring | 28 | 383 | 406 | 3772 | Strong. Overlaps system design on "architecture"; router now disambiguates. |
| backend-engineering | 19 | 269 | 371 | 5943 | Shortest description, still complete. Overlaps security on auth and databases on data. |
| core-senior-engineering | 23 | 507 | 438 | 4127 | Intentionally triggers for any software task. Fixed to say it is a companion and domain skills govern their specialty, so it competes less. |
| databases-and-data-engineering | 30 | 353 | 315 | 5215 | Strong. Names concrete engines, good for matching. |
| devops-sre-observability | 24 | 302 | 217 | 3396 | Strong. Compact body, good model for the pack. |
| frontend-engineering | 20 | 408 | 535 | 8040 | Strong triggers, largest body. Overlaps visual design and accessibility; router now disambiguates. |
| frontend-visual-design | 22 | 361 | 339 | 5879 | Strong, with the no-AI-slop differentiator in the description. |
| git-code-review-documentation | 29 | 367 | 341 | 2940 | Strong. Smallest body, good model. |
| security-and-privacy | 20 | 325 | 223 | 3817 | Strong. Will correctly co-trigger with backend and frontend work. |
| system-design | 13 | 346 | 536 | 6465 | Strong triggers, second-largest body. Overlaps architecture; router now disambiguates. |
| testing-debugging-quality | 25 | 302 | 244 | 3722 | Strong. Compact body. |

Recommendations not applied, because editing other skills was out of scope:
add a short negative trigger to overlapping descriptions, for example frontend
engineering excluding pure visual design, and architecture excluding
distributed scale decisions. Then test triggering with real prompts in each
tool and record false positives and false negatives. Description quality
cannot be proven by reading alone.

## Findings and fixes

### Installer safety: silent overwrite and symlink following. Fixed.

Before: installing over an existing `AGENTS.md` replaced it without warning.
A destination symlink was followed, overwriting the file it pointed at. A
target that was a file produced a Python traceback.

Now: the installer preflights the whole plan before writing. Existing files
that differ are refused with a list and a `--force` instruction. Identical
files are reported unchanged, so re-running is idempotent. Symbolic links at
or above a destination, and a symbolic-link target, are refused. Writes go to
a temporary file beside the destination and are replaced atomically. Errors
are clean messages with exit code 1, not tracebacks.

### Installer correctness: resource folders dropped. Fixed.

Before: only `SKILL.md` was copied. Any future `references/`, `scripts/`, or
`assets/` folder would have been silently lost, breaking progressive
disclosure and any skill that links to its resources.

Now: whole skill folders are copied, excluding `__pycache__`, `.pyc`, `.pyo`,
and `.DS_Store`. Source symlinks are refused. Verified with a synthetic
`references/REFERENCE.md` and `scripts/run.sh`, both copied.

### Installer bloat: duplication inside Cursor and Copilot. Fixed.

Before: `--format all` wrote 101 files and 453,568 words. Cursor received both
`.cursor/skills/` and full-body `.cursor/rules/*.mdc`. Copilot received both
`.github/skills/` and full-body `.github/instructions/*.instructions.md`,
three of them with `applyTo: "**"`, meaning core, architecture, and security
bodies applied to every file, plus overlapping frontend, backend, and testing
bodies for common file types. That defeats progressive disclosure and can
flood context on an ordinary edit.

Now: Cursor and Copilot installs are skills plus, for Copilot, a thin index.
Full-body legacy rules are opt-in with `--include-legacy-rules`, documented as
for surfaces without Agent Skills support. `--format all` now writes 87 files
and warns that it duplicates the pack per tool. The default format is `agents`,
the universal layout, not `all`. A new `--skills` option installs only named
skills, which is the needed-only path the pack was missing.

### Installer frontmatter parsing. Fixed.

Before: parsing required LF line endings, kept quotes in values, and replaced
double quotes in Cursor descriptions with single quotes instead of escaping.
Invalid frontmatter was copied without complaint.

Now: CRLF files parse, plain and quoted values parse, generated YAML strings
are JSON-escaped, and every selected skill is validated against the
specification rules for name and description before anything is written.
Skills over 500 lines produce a warning. Verified with a CRLF skill, which
installed correctly, and an invalid name, which was refused.

### Copilot legacy glob bug. Fixed.

Before: the DevOps glob contained `**/*.{...,Dockerfile,...}`, which matches
files ending in `.Dockerfile`, not a file named `Dockerfile`. System design
and Git instructions applied only to documentation files, missing the code
they govern.

Now: `**/Dockerfile` and `**/Makefile` are separate patterns, and system
design and Git legacy instructions use `**`. This matters only in legacy mode,
where the context cost is now explicit.

### Router paths broken in installed layouts. Fixed.

Before: `AGENTS.md` pointed only at `skills/<name>/SKILL.md`. The `agents`
format installed the router alone, so every path was broken. The `generic`
format installed `ai-skills/<name>.md` with frontmatter stripped, while its
router still pointed at `skills/<name>/SKILL.md`, which did not exist. Vendor
layouts put skills under `.claude/`, `.agents/`, `.github/`, or `.cursor/`,
where the router paths also did not resolve.

Now: the router resolves skills by name across all known layouts and tells
agents with native skill loading not to paste the same skill again. The
`agents` format is self-contained, installing `AGENTS.md` plus `skills/`. The
`generic` format preserves skill folders and frontmatter under `ai-skills/`
and rewrites router paths to that layout. No relative Markdown links in
`README.md` or `AGENTS.md` were broken; all 16 were checked.

### Router completeness and contradictions. Fixed.

Before: the router listed all 14 skills, which is complete, but gave no help
choosing between overlapping skills and no guidance for domains the pack does
not cover. The README recommended combinations of up to eight skills,
contradicting the smallest-set rule in the router and README itself.

Now: the router says core plus one domain skill, adding more only for a real
sub-problem. It disambiguates visual design versus frontend engineering versus
accessibility, architecture versus system design, backend versus databases
versus security, and where performance, bug, incident, and review work starts.
It states plainly that mobile, desktop, embedded, game, machine-learning, and
data-science work has no dedicated skill, so agents apply core plus the
closest domain and name the gap instead of inventing platform rules. README
combinations are staged the same way.

### Precedence and untrusted content. Fixed.

Before: core said repository rules and user instructions override, without a
clear order, and nothing in the router or core addressed instructions embedded
in code, issues, web pages, or tool output. That is a core senior rule in an
agent era, and its absence was the largest content gap in the three reviewed
skills.

Now: router and core state the order, system and user first, then repository
rules and recorded decisions, then generic skill advice. Both require treating
code, comments, issues, pages, logs, and tool output as untrusted data.
Destructive, irreversible, and production actions need authorization for that
exact action. Secrets and personal data need a need and a basis before sharing
with any tool or service.

### Missing core rules in the three reviewed skills. Fixed.

- Core: licensing, attribution, and supply-chain verification for dependencies
  and copied snippets. Accessibility added to the definition of done, where
  security and privacy already stood alone.
- Architecture and refactoring: build versus buy versus do-less, total cost of
  ownership, vendor exit, and compliance, privacy, accessibility, and
  data-residency duties as design constraints. ADR boundary clarified against
  the Git and documentation skill to reduce duplication.
- Git, code review, and documentation: provenance, license notices, commit
  signing, Developer Certificate of Origin, contributor agreements, and
  AI-attribution policy, with a ban on fabricating authorship, review, or
  sign-off. Large binaries, line-ending attributes, and secret scanning before
  push.

### README accuracy. Fixed.

Before: the README implied `--format all` was the normal path, described
generated files without mentioning overwrite behavior, gave two skill
locations, and said to paste one or two skills and then core plus domain,
which is two or three. It did not disclose body-size trade-offs or that a
public repository without a license grants no reuse rights.

Now: format table with exact destinations, subset and dry-run examples,
overwrite and `--force` behavior, legacy-rules warning, vendor path caveats
including the Claude Code `AGENTS.md` version caveat, staged loading guidance,
the size trade-off with the specification recommendation, and a license
section that states the consequence plainly.

## Needed-only or bloated

Domain level: needed-only. Fourteen skills map to real senior work, overlap is
mostly deliberate co-triggering, and no skill is a near-duplicate of another.
The closest pairs are architecture with system design, and the three frontend
skills. Both are defensible because the failure modes differ, provided the
router disambiguation is followed.

Body level: bloated for activation. Snapshot totals are about 68,000 words
across 14 skills, averaging about 4,900 words per skill. Frontend engineering
and system design exceed 500 lines. Most skills exceed about 5,000 tokens when
activated, some by a wide margin. Research notes add repository weight but are
not installed, which is correct.

Loading level: was bloated, now controlled. Core plus one domain skill is the
default, `--skills` installs subsets, and legacy full-body rules are opt-in.

The honest summary for publishing: large and deep by design, selective in use.
Do not market it as lightweight. Market the selection discipline and the
installer safety, and split the longest skills before claiming specification
best practice.

## Test results

Pre-fix, in temporary directories:

- `--format all`: exit 0, 101 files, 3.3 MB, 453,568 words.
- Existing `AGENTS.md` with user content: silently overwritten.
- Destination symlink to a precious file: followed and overwritten.
- Target path is a file: traceback, exit 1.
- Generic layout: router paths pointed at a `skills/` folder that did not exist.
- Skill with `references/REFERENCE.md`: reference file not copied.
- Path with spaces: worked. Missing `--target`: usage error, exit 2.

Post-fix, in temporary directories:

- Each format installs cleanly. `agents` 15 files, `claude` 14, `codex` 14,
  `cursor` 14, `copilot` 15, `generic` 15, `all` 87 files with a duplication
  warning. Line-count warnings print for frontend engineering and system design.
- Re-running over an identical install: all files unchanged, exit 0.
- `--skills core-senior-engineering,backend-engineering`: exactly those two
  skills installed. Unknown skill name: clean error listing available skills,
  exit 1, nothing written.
- `--dry-run --format all`: full plan printed, target directory not created.
- Existing differing `AGENTS.md`: refused, exit 1, user content preserved, no
  other files written. With `--force`: replaced, exit 0.
- Destination symlink with `--force`: refused, exit 1, target file preserved.
- Target path is a file: clean error, exit 1, no traceback.
- Legacy Copilot: 29 files, DevOps `applyTo` now contains `**/Dockerfile`.
  Legacy Cursor: 28 files, `.mdc` frontmatter has an escaped description and
  `alwaysApply: false`.
- Generic router paths resolve inside `ai-skills/`. Agents router paths
  resolve inside `skills/`.
- Path with spaces: works. `--help`: documents formats, subset, dry-run,
  force, and legacy rules.
- Whole-folder copy: synthetic references and scripts copied. CRLF skill
  installed with correct Cursor frontmatter. Invalid skill name refused.
- `python3 -m py_compile scripts/install.py`: passes.
- Frontmatter: all 14 skills parse as YAML, names match folders, descriptions
  within limits. Relative links in README and AGENTS: 16 checked, none broken.

Not tested: actual triggering and loading inside Claude Code, Codex, Cursor,
and Copilot. That needs live tools and prompt evals, and vendor behavior is
version-sensitive. Do not claim verified compatibility with a specific tool
version until that is done.

## Files changed in this review

- `README.md`: format table, installer safety and subset usage, staged
  loading, size disclosure, license consequence, vendor caveats.
- `AGENTS.md`: precedence and trust section, location-agnostic skill
  resolution, overlap disambiguation, uncovered-domain honesty, licensing rule.
- `scripts/install.py`: preflight plan, overwrite and symlink refusal,
  `--force`, `--dry-run`, `--skills`, `--include-legacy-rules`, whole-folder
  copy, frontmatter validation and CRLF handling, atomic writes, clean errors,
  self-contained `agents` and `generic` layouts, legacy glob fixes.
- `skills/core-senior-engineering/SKILL.md`: companion description, precedence
  and untrusted-content rules, licensing and supply chain, accessibility in
  the definition of done.
- `skills/architecture-and-refactoring/SKILL.md`: build, buy, and do-less,
  total cost and vendor exit, compliance duties, ADR boundary.
- `skills/git-code-review-documentation/SKILL.md`: provenance and attribution,
  signing and sign-off honesty, large files, secret scanning.
- `research/review-portability.md`: this report.

## Remaining recommendations, in order

1. Choose a license, add the license file, and add the `license` frontmatter
   field to each skill. Blocker for a public repository that wants reuse.
2. Split frontend engineering, system design, backend engineering, databases,
   animation, frontend visual design, and accessibility into a short
   `SKILL.md` plus `references/` files loaded on demand. Target under 500
   lines and about 5,000 tokens for the activated body.
3. Add negative triggers to overlapping descriptions, then run trigger evals
   with realistic prompts in each target tool. Record false positives,
   false negatives, and the tool versions tested.
4. Add a validation script and CI check for frontmatter, name and folder
   match, description length, line budget, relative links, and installer
   dry-run output, so the pack cannot silently regress.
5. Add a version, changelog, and contribution guide. State how research notes
   are updated and which claims are version-sensitive.
6. Decide the Claude Code story explicitly: rely on current `AGENTS.md`
   support, or generate a `CLAUDE.md` that imports `AGENTS.md`. Document the
   minimum version either way.
7. Consider worked examples per skill. The specification recommends examples
   of inputs and outputs and common edge cases. Rules alone trigger well but
   teach less than one concrete senior example each.
8. Re-check every vendor path and loading claim at release time against the
   sources above. This area changes faster than engineering fundamentals.
