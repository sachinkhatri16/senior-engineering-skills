# Changelog

All notable changes to this pack are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) once the first
release is tagged. Skill content changes are user-visible: a changed rule can
change what an agent does, so it belongs here.

## [Unreleased]

### Added

- Community and repository files: contributing guide, code of conduct,
  security policy, support guide, issue and pull request templates.
- Worked examples showing the no-AI-slop design rules and a senior API review
  applied to illustrative briefs.
- Trigger evaluation prompts: should-trigger and should-not-trigger cases per
  skill area.
- `scripts/validate.py`, a standard-library-only checker for skill
  frontmatter, description length, relative links, placeholder text, catalog
  completeness, and installer behavior, plus a CI workflow that runs it on
  pushes and pull requests.

### Changed

- Nothing yet.

### Fixed

- Nothing yet.

## [0.1.0] - Planned, not yet released

The first public release is planned but has not been tagged. Nothing below is
available as a versioned release until a `v0.1.0` tag exists.

Planned contents:

- The initial skill pack: core senior engineering, architecture and
  refactoring, frontend visual design, frontend engineering, animation,
  accessibility and web performance, backend engineering, databases and data
  engineering, system design, algorithms and data structures, testing and
  debugging, security and privacy, DevOps/SRE/observability, and Git, code
  review, and documentation, product design and UX research, mobile app
  engineering, and AI/ML engineering.
- The `AGENTS.md` universal router and the `scripts/install.py` adapter
  installer for common agent layouts.
- Research notes recording sources, verification status, and known gaps.
- MIT license for the whole pack, named in each skill's frontmatter.

Known limitations planned for later releases:

- Some skills exceed the Agent Skills guidance of roughly 500 lines; splitting
  the longest into a short `SKILL.md` plus on-demand references is the known
  next improvement.
- Triggering has been checked by hand, not yet by an automated evaluation
  harness across agents.
