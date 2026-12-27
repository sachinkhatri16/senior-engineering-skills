# Senior Engineering Skills

**Make your AI coding agent work like a senior software engineer.**

17 portable, research-backed skills for product design, frontend design with no AI slop, animation, mobile, frontend and backend engineering, databases, system design, algorithms, AI/ML, testing, security, DevOps, and code review. Use them with Claude Code, Codex, Cursor, Copilot, or any AI that reads Markdown instructions.

The goal is simple: give any AI the rules, judgment, checklists, and anti-patterns a strong senior engineer would apply, without tying the pack to one vendor, framework, or language.

## Quick start

Clone this repository, then install the skills into your project:

```bash
git clone https://github.com/sachinkhatri16/senior-engineering-skills.git
python3 senior-engineering-skills/scripts/install.py --target /path/to/your-project --format agents
```

Use `--format claude`, `codex`, `cursor`, or `copilot` for a vendor layout, and `--dry-run` to preview. Then ask your agent to build, review, or debug something. The router in [AGENTS.md](AGENTS.md) loads the core skill plus only the domain skill the task needs.

See [examples/](examples/) for what the skills change in practice, and [evals/](evals/) for prompts that should and should not trigger each skill.

## What is inside

| Skill | Use it for |
|---|---|
| [core-senior-engineering](skills/core-senior-engineering/SKILL.md) | Any coding task: clarification, requirements, naming, functions, types, errors, dependencies, AI-generated code verification |
| [architecture-and-refactoring](skills/architecture-and-refactoring/SKILL.md) | Boundaries, patterns, SOLID with limits, DDD, technical debt, legacy code, safe refactoring, ADRs |
| [frontend-visual-design](skills/frontend-visual-design/SKILL.md) | Beautiful, simple interfaces with no AI-slop copy, color, typography, or composition |
| [frontend-engineering](skills/frontend-engineering/SKILL.md) | Semantic HTML, CSS systems, components, state, routing, forms, TypeScript, rendering modes, tests |
| [animation-2d-3d-4d](skills/animation-2d-3d-4d/SKILL.md) | UI motion, Canvas, SVG, WebGL, WebGPU, Three.js, shaders, physics, time-based interaction |
| [accessibility-and-web-performance](skills/accessibility-and-web-performance/SKILL.md) | WCAG 2.2 AA, keyboard and focus, ARIA, Core Web Vitals, budgets, visual regression |
| [backend-engineering](skills/backend-engineering/SKILL.md) | APIs, auth, service boundaries, concurrency, queues, resilience, observability |
| [databases-and-data-engineering](skills/databases-and-data-engineering/SKILL.md) | Schema, indexing, transactions, migrations, backups, pipelines, data quality |
| [system-design](skills/system-design/SKILL.md) | Requirements, capacity math, consistency, availability, failure modes, cost, migration |
| [algorithms-and-data-structures](skills/algorithms-and-data-structures/SKILL.md) | Constraint-driven algorithm choice, invariants, complexity, implementation pitfalls, benchmarking |
| [testing-debugging-quality](skills/testing-debugging-quality/SKILL.md) | Risk-based testing, property and fuzz testing, debugging method, flaky tests, release gates |
| [security-and-privacy](skills/security-and-privacy/SKILL.md) | Threat modeling, auth, sessions, cryptography, secrets, supply chain, privacy engineering |
| [devops-sre-observability](skills/devops-sre-observability/SKILL.md) | CI/CD, releases, rollback, SLOs, alerts, incidents, postmortems, disaster recovery |
| [git-code-review-documentation](skills/git-code-review-documentation/SKILL.md) | Small reviewable changes, commits, pull requests, review discipline, docs that stay true |
| [product-design-and-ux-research](skills/product-design-and-ux-research/SKILL.md) | Problem framing, UX research, information architecture, flows, experiments, anti-dark-pattern product decisions |
| [mobile-app-engineering](skills/mobile-app-engineering/SKILL.md) | iOS, Android, React Native, Flutter, offline sync, permissions, store release, mobile accessibility |
| [ai-ml-engineering](skills/ai-ml-engineering/SKILL.md) | ML and LLM systems, leakage, evaluation, RAG, agents, drift, cost, safety, rollback |

Research notes and source trails live in [research/](research/). They explain where the rules came from, what was verified, and what must be re-checked because standards and vendor behavior change.

## How to use with any AI

### Agent Skills format

Each skill is a folder containing one `SKILL.md` with `name` and `description` frontmatter, following the [Agent Skills specification](https://agentskills.io/specification): the name matches the folder, and the description says what the skill does and when to use it. Copy the whole skill folder, not only `SKILL.md`, into the location your agent reads, for example:

```text
.agents/skills/<skill-name>/SKILL.md    Codex and other AGENTS.md agents
.claude/skills/<skill-name>/SKILL.md    Claude Code
.github/skills/<skill-name>/SKILL.md    GitHub Copilot
.cursor/skills/<skill-name>/SKILL.md    Cursor
```

Vendor locations and loading behavior change. Check your tool's current documentation before relying on a path. Some Claude Code versions read a project `AGENTS.md` directly; older ones need a `CLAUDE.md` that imports it.

### Universal router

[AGENTS.md](AGENTS.md) is a compact router. It states the always-on core rules and tells an agent which skill to load for which task. It finds skills by name in any of the layouts above, so it works beside a native skill install. Without native skill support, keep the canonical `skills/` folder beside it at the project root.

### Generate adapters

Use the installer to copy the pack into a target project in one tool's layout:

```bash
# Universal, self-contained: AGENTS.md plus skills/<name>/SKILL.md
python3 scripts/install.py --target /path/to/project --format agents

# One vendor layout, only the skills you need
python3 scripts/install.py --target /path/to/project --format codex \
  --skills core-senior-engineering,backend-engineering,security-and-privacy

# Preview first, write nothing
python3 scripts/install.py --target /path/to/project --format claude --dry-run
```

| Format | Writes |
|---|---|
| `agents` (default) | `AGENTS.md` and `skills/<name>/` |
| `claude` | `.claude/skills/<name>/` |
| `codex` | `.agents/skills/<name>/` |
| `cursor` | `.cursor/skills/<name>/` |
| `copilot` | `.github/skills/<name>/` and a thin `.github/muse-instructions.md` index |
| `generic` | `ai-skills/<name>/` and `ai-skills/AGENTS.md`, for tools with no skill support |
| `all` | Every layout above. This duplicates the pack once per tool, so prefer the one format your agent reads. |

The installer copies whole skill folders, including any references, scripts, or assets. It never overwrites an existing file that differs unless you pass `--force`, and it refuses symbolic-link destinations. Review conflicts, merge anything you need, then re-run with `--force`.

Generated files are copies or thin indexes. The canonical source of truth stays in `skills/<name>/SKILL.md`. Re-run the installer after updating this pack instead of hand-editing generated copies.

Older Cursor and Copilot surfaces without Agent Skills support can use full-body rule files instead. Generate them only when needed, because they duplicate every skill and load far more context:

```bash
python3 scripts/install.py --target /path/to/project --format cursor --include-legacy-rules
python3 scripts/install.py --target /path/to/project --format copilot --include-legacy-rules
```

### Plain chat AI

For an AI with no file or skill support, paste `AGENTS.md`, the core skill, and the one domain skill for the task. Do not paste the whole pack. Loading everything at once wastes context and weakens attention. Add another skill only when a real sub-problem needs it.

Start here, then add as the work demands:

- New web product: core and frontend visual design, then frontend engineering. Add accessibility and web performance before calling it done, backend when there is a service, security when there is auth or personal data.
- Animated or 3D site: core, frontend visual design, and animation. Add frontend engineering for the surrounding UI and accessibility and web performance for motion and frame budgets.
- API or platform: core and backend engineering. Add databases for stored data, security for auth, system design for scale decisions, testing for release risk, DevOps/SRE for operating it.
- Bug fix: core and testing/debugging, plus the domain skill where the bug lives.
- Refactor: core and architecture and refactoring. Add testing/debugging for the safety net and Git/code review/documentation for the change itself.
- Interview or design review: system design first. Add algorithms, databases, or backend only for the part under discussion.
- Mobile app: core and mobile app engineering. Add product design for the problem and flow, backend and security for accounts and sync.
- AI or ML feature: core and AI/ML engineering. Add security for tools and personal data, testing for evals, DevOps/SRE for serving and drift.
- New product idea: product design and UX research first. Add frontend visual design only when the problem, audience, and flow are clear.

Each skill is large by design. The Agent Skills specification recommends keeping a `SKILL.md` under 500 lines and about 5,000 tokens so activation stays cheap; a few skills in this pack exceed that. That is the trade-off of senior-level depth in one file, and it is why loading the smallest useful set matters. Splitting the longest skills into a short `SKILL.md` plus on-demand references is the known next improvement.

## Design law

Frontend work in this pack follows a strict no-AI-slop rule:

- No default purple-blue gradients, gradient blobs, glass cards, or glow effects.
- No buzzword copy, invented metrics, fake testimonials, or vague claims.
- No random rounded cards, emoji icons, or stock landing-page composition.
- Derive color, typography, layout, imagery, and words from the product, audience, real content, and constraints.
- Prefer plain language, honest hierarchy, generous spacing, and one clear action per view.

Beautiful means specific, calm, and usable. Simple means nothing on screen is there by habit.

## Engineering law

- Understand before changing. Read the code, the tests, and the constraints first.
- Make the smallest correct change that solves the real problem.
- Prefer boring, proven technology unless the requirements prove it insufficient.
- Treat security, accessibility, privacy, and operability as requirements, not polish.
- Verify with tests, measurements, and reading the result back. A claim is not evidence.
- State trade-offs, assumptions, and unknowns plainly.
- Leave the codebase easier to understand than you found it.

## Updating

Standards, framework behavior, and vendor skill formats change. Before relying on a version-sensitive rule, check the primary source named in the relevant research note. Update the canonical skill, note the change, and regenerate adapters.

## License

MIT. See [LICENSE](LICENSE). Use it, copy it, adapt it, and share it. Keep the copyright and license notice.
