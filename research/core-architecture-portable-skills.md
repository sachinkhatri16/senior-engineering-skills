# Core, Architecture, and Portable Skills — Research Notes

Date checked: 2026-12-26

Scope: sources and synthesis behind three skills in this repository:

- `skills/core-senior-engineering/SKILL.md`
- `skills/architecture-and-refactoring/SKILL.md`
- `skills/git-code-review-documentation/SKILL.md`

Method: web research with `browser.search` and `browser.open`, preferring official
specifications, author or publisher pages, and primary project documentation.
Three parallel research sub-agents covered portable formats, core/architecture
sources, and Git/review/documentation sources. All skill text is synthesized in
original wording. No copyrighted book or article text was copied. Short factual
specification details, such as frontmatter field names and limits, are summarized.

## 1. Portable Agent Skills and rule formats

### 1.1 Agent Skills `SKILL.md` (open specification)

- A skill is a directory whose name matches the skill, containing `SKILL.md`,
  with optional `scripts/`, `references/`, and `assets/` directories.
- `SKILL.md` starts with YAML frontmatter, then Markdown instructions.
- Required frontmatter: `name` (1–64 characters, lowercase letters, numbers, and
  hyphens, no leading/trailing/consecutive hyphens, must match parent directory)
  and `description` (1–1024 characters, stating what the skill does and when to
  use it, with trigger keywords). The description is the activation mechanism.
- Optional frontmatter: `license`, `compatibility` (1–500 characters, only for
  real environment needs), `metadata` (string-to-string map), and experimental
  `allowed-tools`. Omit `allowed-tools` from portable canonical skills: support
  varies and it is security-sensitive.
- Body has no required structure. Recommended size is under 500 lines and roughly
  under 5000 tokens, using progressive disclosure: name and description load at
  startup, body loads on activation, references load on demand.
- Vendor extensions exist and are silently ignored elsewhere. Claude Code adds
  fields such as `when_to_use`, `paths`, `disable-model-invocation`, and others.
  Cursor adds fields such as `paths`. Codex supports an optional sidecar file.
  Keep canonical skills to the open specification only.
- Emerging cross-client location: `.agents/skills/<name>/SKILL.md`. Client-native
  locations also exist: `.claude/skills/`, `.cursor/skills/`, `.github/skills/`,
  plus personal directories under the home folder.
- Important tension for this repository: the user asked for very large skills.
  The three skills written here stay under 500 lines each while remaining dense,
  but a truly huge skill should split detail into `references/` files and keep
  `SKILL.md` as the always-loaded core, or activation cost and context pressure
  will hurt every task that triggers it.

Sources:

- Agent Skills specification: https://agentskills.io/specification
- Agent Skills best practices: https://agentskills.io/skill-creation/best-practices
- Agent Skills description optimization: https://agentskills.io/skill-creation/optimizing-descriptions
- Claude Code directory and skills documentation: https://code.claude.com/docs/en/claude-directory
- Anthropic reference skills repository: https://github.com/anthropics/skills

### 1.2 Generic `AGENTS.md`

- Plain Markdown at the repository root. No frontmatter, no required fields,
  no schema, no version. Filename and location are the standard.
- Nested `AGENTS.md` files in subprojects take precedence for files near them.
  Explicit user prompts override file instructions.
- Always-on context, not progressive disclosure, so it must stay short.
  Recommended content: project overview, build and test commands, code style,
  testing instructions, security notes, and pull request rules.
- Best use in this repository: a router and index. List each skill, when to use
  it, and its path, plus a small always-on core. Never dump every skill body
  into `AGENTS.md`.

Sources:

- AGENTS.md standard site: https://agents.md/
- AGENTS.md repository: https://github.com/agentsmd/agents.md

### 1.3 Muse `AGENTS.md`

- Codex reads a global file (`~/.codex/AGENTS.override.md` or
  `~/.codex/AGENTS.md`), then project files from the git root down to the
  working directory, one file per directory, merged root-to-leaf with later
  files winning.
- Combined instruction chain is capped, default 32 KiB
  (`project_doc_max_bytes`). Excess is truncated. This is the binding size
  constraint for any generated `AGENTS.md` adapter.
- Codex also discovers Agent Skills, conventionally under `.agents/skills/`.

Source:

- Codex AGENTS.md documentation: https://learn.chatgpt.com/docs/agent-configuration/agents-md

Note: the parent task said "Muse". Research found two different things with
similar names: OpenAI Muse, which uses `AGENTS.md` and Agent Skills, and
Meta's Muse personal agent, which has built-in skills and custom-skill routes
that are not a simple file-drop standard. Adapter planning should treat Codex
as the `AGENTS.md` target and treat Meta Muse separately, verifying its current
custom-skill mechanism before promising an adapter.

### 1.4 Cursor rules `.cursor/rules/*.mdc`

- Project rules are `.mdc` files in `.cursor/rules/`. Plain `.md` files there
  are ignored by the editor rules system.
- Frontmatter has three fields: `description`, `globs` (comma-separated
  patterns), and `alwaysApply` (boolean).
- `alwaysApply: true` loads every chat. `false` with `globs` auto-attaches for
  matching files. `false` with only `description` lets the agent decide.
  `false` with neither means manual `@rule-name` invocation only.
- Legacy root `.cursorrules` exists in old collections. Prefer `.mdc`.
- Cursor also reads `AGENTS.md` and Agent Skills, so rules are the
  always-on or path-scoped layer and skills are the on-demand layer.
- Naming churn observed during research: Cursor documentation presented
  rebranded product naming while paths remained `.cursor/rules`. Verify
  product naming before publishing adapter documentation.

Sources:

- Cursor rules documentation: https://cursor.com/docs/rules#project-rules
- Awesome Cursor rules collection: https://github.com/PatrickJS/awesome-cursorrules

### 1.5 Muse instructions

- Repository-wide: `.github/muse-instructions.md`, plain Markdown, no
  frontmatter, applies to all requests in the repository.
- Path-specific: `.github/instructions/NAME.instructions.md` with YAML
  frontmatter `applyTo` holding comma-separated globs, and optional
  `excludeAgent`. When repo-wide and path-specific instructions both match,
  both are used.
- Copilot also reads `AGENTS.md`, `CLAUDE.md`, and Agent Skills in supported
  surfaces. Support varies by surface: VS Code, Visual Studio, JetBrains,
  cloud agent, and code review do not behave identically.
- Instructions are non-deterministic and not guaranteed to be followed.
  Keep files short and self-contained.

Sources:

- Copilot repository instructions: https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide
- Copilot agent skills: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- Awesome Copilot collection: https://github.com/github/awesome-copilot

### 1.6 GitHub collections worth studying, with caution

- https://github.com/anthropics/skills — Anthropic reference skills, spec, and
  template. Licensing is per skill; there is no single root license to assume.
- https://github.com/github/awesome-copilot — GitHub-org community collection
  of agents, instructions, skills, hooks, and plugins. Third-party content.
- https://github.com/PatrickJS/awesome-cursorrules — large `.mdc` rule
  collection, CC0-1.0 according to research.
- https://github.com/VoltAgent/awesome-agent-skills — curated directory of
  agent skills. Research noted a redirect to a renamed repository; verify the
  current canonical URL before linking in published docs.

Collections are inspiration and format examples, not audited dependencies.
Skills and rules are prompt-injection and code-execution surface, especially
with bundled scripts or tool pre-approval. Read every third-party skill fully,
check its license, and never install one unread.

### 1.7 Adapter strategy for the parent to build

Canonical source, single source of truth, never hand-edit generated copies:

```text
skills/<name>/SKILL.md          # open-spec frontmatter only
skills/<name>/references/       # deep material, loaded on demand (future)
adapters.yaml                   # per-skill globs, activation mode, targets
```

Generation mapping:

| Target | Output | Transform |
| --- | --- | --- |
| Claude Code | `.claude/skills/<name>/` | Copy folder verbatim |
| Codex and generic agents | `.agents/skills/<name>/` | Copy folder verbatim |
| Cursor skills | `.cursor/skills/<name>/` or `.agents/skills/` | Copy verbatim |
| Cursor rules | `.cursor/rules/<name>.mdc` | Frontmatter from description and manifest globs, `alwaysApply: false` by default, body from skill |
| Copilot skills | `.github/skills/<name>/` or `.agents/skills/` | Copy verbatim |
| Copilot path rules | `.github/instructions/<name>.instructions.md` | `applyTo` frontmatter from manifest globs, body from skill |
| Copilot repo-wide | `.github/muse-instructions.md` | Index only: small core plus skill catalog |
| Generic and Codex `AGENTS.md` | repository root | Router and index, must fit the 32 KiB Codex cap |
| Any other AI | plain Markdown file | Strip frontmatter, prepend title and when-to-use section |

Rules of thumb:

- Skills are on-demand procedures. `AGENTS.md`, repo-wide Copilot instructions,
  and `alwaysApply` Cursor rules are small always-on core plus routing table.
- Generate adapters with a script, stamp generated files as generated, and add
  a CI freshness check so adapters cannot drift from canonical skills.
- Validate canonical skills against the specification, ideally with the
  `skills-ref` reference validator named in the spec.
- Test triggering with should-trigger and should-not-trigger prompts for each
  description. Activation is probabilistic for description-based loading.
- Glob semantics differ subtly per tool. Test patterns per target.
- Silent failure is the norm: unknown frontmatter fields, invalid names, wrong
  extensions, and truncation fail without errors. Validation is essential.

Recommended adapter files for the parent to create later, outside this task's
assigned paths:

- `AGENTS.md` at repository root: router, commands, skill catalog.
- `adapters/claude-code/` or an install script copying skills to `.claude/skills/`.
- `adapters/codex/` or install script copying skills to `.agents/skills/`.
- `adapters/cursor/rules/*.mdc` generated thin scoped rules.
- `adapters/copilot/muse-instructions.md` index plus
  `adapters/copilot/instructions/*.instructions.md` generated path rules.
- `adapters/generic/` plain Markdown exports with frontmatter stripped.
- `scripts/build-adapters` plus a CI check that generated files are fresh.
- `adapters.yaml` manifest holding per-skill globs and activation choices.

## 2. Core engineering and architecture sources

### 2.1 Books and long-form works synthesized

- Robert C. Martin, *Clean Code* (Prentice Hall, 2008). Naming, small functions,
  comments explaining why, error handling, and the discipline of leaving code
  cleaner. Used critically: some prescriptions, such as extreme function
  smallness, were balanced against cohesion and readability research and
  practice. Bibliographic record: https://openlibrary.org/books/OL16900934M/Clean_code
- Steve McConnell, *Code Complete*, 2nd edition (Microsoft Press, 2004).
  Construction discipline, defensive programming, naming, control flow,
  debugging, and estimation realism. Publisher page:
  https://www.microsoftpressstore.com/store/code-complete-9780735619678
- Martin Fowler, *Refactoring*, 2nd edition (Addison-Wesley, 2018/2019).
  Refactoring as small behavior-preserving transformations, code smells,
  characterization safety, and the economics of design improvement.
  Author page: https://www.martinfowler.com/books/refactoring.html
  Publisher page: https://www.informit.com/store/refactoring-improving-the-design-of-existing-code-9780134757698
- Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides, *Design Patterns*
  (Addison-Wesley, 1994). Pattern vocabulary used with explicit forces and
  costs, plus when-not-to-use guidance, which the original catalog implies but
  modern practice states more bluntly.
- Eric Evans, *Domain-Driven Design* (Addison-Wesley, 2003). Ubiquitous
  language, bounded contexts, context mapping, aggregates, entities, value
  objects, domain events, and anti-corruption layers. Applied pragmatically:
  full tactical DDD only where domain complexity is the hard part.
- Matthew Skelton and Manuel Pais, *Team Topologies* (IT Revolution, 2019).
  Stream-aligned, platform, enabling, and complicated-subsystem teams,
  cognitive load as a sizing constraint, and interaction modes. Informed the
  architecture skill's insistence that design must fit the team that operates it.
- Michael Feathers, *Working Effectively with Legacy Code* (Prentice Hall,
  2004). Characterization tests, seams, sprout and wrap techniques, and
  respect for untested code that encodes real business rules.
- John Ousterhout, *A Philosophy of Software Design* (2018). Deep modules,
  complexity as the central enemy, and a counterweight to over-fragmentation
  in the name of smallness. Informed the limits placed on SOLID and on
  function-size dogma.

### 2.2 Concepts and where sources conflict

- **Small functions versus deep modules.** Clean Code pushes toward very small
  functions. Ousterhout warns that many shallow modules increase interface
  complexity. Synthesis in the skills: one job at one abstraction level, split
  when comprehension fails, but prefer deep modules with simple interfaces and
  refuse fragmentation for its own sake.
- **DRY versus wrong abstraction.** Duplication of knowledge is harmful.
  Forcing unlike code through one configurable abstraction is often worse.
  Synthesis: wait for repeated knowledge, abstract on evidence, duplicate
  briefly when the shared concept is not yet clear.
- **SOLID as heuristics, not law.** Each principle reduces a real change cost
  in context and creates ceremony out of context. The architecture skill gives
  each principle with its limit and a test for whether an abstraction earns rent.
- **DDD scope.** Strategic DDD, meaning language and boundaries, helps almost
  everywhere. Tactical DDD ceremony helps mainly in complex domains and harms
  simple CRUD. The skill separates the two.
- **Microservices.** Industry experience since the 2010s, reflected in Team
  Topologies and Fowler's writing, favors modular monoliths until a measured
  force demands distribution. The skill names those forces explicitly and
  warns against distributed monoliths.
- **Technical debt.** Ward Cunningham's metaphor, sharpened by Fowler's
  deliberate/inadvertent and prudent/reckless quadrant. Interest is paid when
  code is touched, so change frequency times pain prioritizes repayment.
  Mess that is rarely touched is cheap. Synthesis included in the skill.
- **Estimation.** McConnell and decades of planning-fallacy research support
  ranges, reference-class comparison, inclusion of review/docs/rollout time,
  and cutting scope rather than silently compressing estimates.
- **Requirements.** Testable acceptance criteria, explicit non-goals, and
  converting vague quality words into numbers or scenarios. Hidden
  requirements such as audit, retention, accessibility, and deletion are
  named in the core skill.

### 2.3 Architecture decision records

- Michael Nygard's ADR format popularized lightweight decision records stored
  with the code: context, decision, status, consequences.
- MADR (Markdown Any Decision Records) provides a structured template with
  context and problem statement, decision drivers, considered options, decision
  outcome, consequences, and confirmation. Research found MADR 4.0.0 as a
  current release and a CC0-licensed template. Verify version before vendoring
  any template text.
- Synthesis in the skills: one decision per record, supersede rather than edit
  history, include rejected options and honest negative consequences, keep to
  one or two pages, and record review triggers.

Sources:

- MADR site: https://adr.github.io/madr/
- MADR repository: https://github.com/adr/madr

## 3. Git, code review, and documentation sources

### 3.1 Git workflow

- Scott Chacon and Ben Straub, *Pro Git*, 2nd edition, freely available from
  the Git project. Branching workflows, rebasing discipline, history as a
  record. Official book page: https://git-scm.com/book/index.html
- Trunk-based development: short-lived branches, frequent integration, main
  always releasable, feature flags instead of long branches.
  https://trunkbaseddevelopment.com/5-min-overview/ and
  https://trunkbaseddevelopment.com/short-lived-feature-branches/
- Conventional Commits 1.0.0: type and optional scope prefix, breaking-change
  marking, correlation with semantic versioning. Adopt exactly or not at all.
  https://www.conventionalcommits.org/
- DORA research: small batches, frequent integration, and delivery performance
  measured by lead time, deployment frequency, change fail rate, recovery time,
  and deployment rework rate. Metrics describe systems, never rank individuals.
  https://dora.dev/guides/dora-metrics/

### 3.2 Code review

- Google Engineering Practices: review for design, functionality, complexity,
  tests, naming, comments, style, and documentation. Approve when the change
  definitely improves code health, not when it is perfect. Separate refactoring
  from behavior change. Keep changes small and self-contained. Comment on code,
  not people, and label nitpicks.
  https://google.github.io/eng-practices/review/reviewer/looking-for.html
- Synthesis added severity labeling, prompt first response to reduce review
  latency, specialist reviewers for security/privacy/accessibility/data, and
  explicit rejection of rubber-stamping AI-generated diffs or trusting
  AI-generated review comments without verification.

### 3.3 Documentation systems

- Diátaxis framework by Daniele Procida: tutorials, how-to guides, reference,
  and explanation serve different reader needs and must not be mixed on one
  page. Canonical site: https://diataxis.fr/ — note that research search
  results surfaced the framework mainly through secondary pages, so verify the
  canonical URL resolves before publishing links. Secondary confirmation:
  https://ubuntu.com/blog/diataxis-a-new-foundation-for-canonical-documentation
- Docs-as-code: documentation in version control near the code, reviewed like
  code, updated in the same change as behavior, examples tested where practical.
- Runbooks and post-incident practice from SRE tradition: alert-linked
  runbooks with exact commands, blameless reviews, owned action items.
- Synthesis added README structure, API documentation duties, ADR and design
  doc placement, onboarding paths, and documentation anti-patterns including
  fluent AI-generated documentation that describes behavior the system lacks.

## 4. Gaps, caveats, and verification still needed

- Portable format details move fast and carry no version numbers. Re-verify
  Agent Skills, `AGENTS.md`, Cursor, Copilot, and Codex documentation at
  release time and cite by read date.
- "Muse" ambiguity: OpenAI Muse versus Meta Muse need separate adapter
  research before the parent promises support for either by name.
- Cursor product naming observed in docs during research appeared rebranded
  while file paths stayed `.cursor/rules`. Verify before publishing.
- The VoltAgent awesome-agent-skills repository appeared to redirect to a
  renamed repository. Verify canonical URL and license before linking.
- Diátaxis canonical URL should be opened and confirmed directly; search
  surfaced strong secondary sources rather than the primary page.
- Book synthesis relies on well-established concepts and publisher/author
  bibliographic pages, not on reading full copyrighted texts during this task.
  Concepts were restated in original wording with critical limits added.
- No skill in this set was tested by installing it into Claude Code, Codex,
  Cursor, or Copilot. Triggering behavior, size limits, and adapter transforms
  remain untested until the parent builds adapters and runs validation.
- Large-skill tension: user wants maximal skills; specification guidance
  favors under 500 lines with references for depth. The three skills here are
  dense but under that line guidance. Future expansion should go to
  `references/` files rather than inflating `SKILL.md` without bound.

## 5. Addendum from parallel research sub-agents

Two further research reports completed after the main synthesis and are recorded
here so their verified sources are not lost. Their conclusions agree with the
skills as written; no skill text required correction.

### 5.1 Additional verified core and architecture sources

- Clean Code publisher page: https://www.informit.com/store/clean-code-a-handbook-of-agile-software-craftsmanship-9780132350884
  A second edition was listed by the publisher store in 2025. Its content
  differences were not assessed, so first-edition rules should not be cited as
  the author's current position without checking.
- Refactoring author catalog: https://refactoring.com/catalog/
- Design Patterns publisher page: https://www.pearson.com/en-gb/subject-catalog/p/design-patterns-elements-of-reusable-object-oriented-software/P200000009480
- Domain-Driven Design author pages: https://www.domainlanguage.com/ddd/blue-book/
  and the CC-licensed reference summary https://www.domainlanguage.com/ddd/reference/
- Team Topologies author and publisher pages: https://teamtopologies.com/book
  and https://reader.itrevolution.com/library/team-topologies-second-edition
- Working Effectively with Legacy Code publisher page:
  https://www.informit.com/store/working-effectively-with-legacy-code-9780132931755
- A Philosophy of Software Design author page:
  https://web.stanford.edu/~ouster/cgi-bin/aposd.php and the documented debate
  with Clean Code positions: https://github.com/johnousterhout/aposd-vs-clean-code
- ADR original by Michael Nygard:
  https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions.html
- Technical debt originals: https://c2.com/doc/oopsla92.html ,
  https://www.martinfowler.com/bliki/TechnicalDebt.html , and
  https://www.martinfowler.com/bliki/TechnicalDebtQuadrant.html
- Software Requirements, 3rd edition, Wiegers and Beatty:
  https://www.pearson.com/en-ca/subject-catalog/p/software-requirements/P200000000686/9780735679627
- Estimation evidence: Jorgensen and Shepperd systematic review record
  https://bura.brunel.ac.uk/handle/2438/1076 with DOI
  https://doi.org/10.1109/TSE.2007.256943 , and the cone of uncertainty paper
  https://www.construx.com/wp-content/uploads/2019/02/CxWhitePaper_ConeOfUncertainty.pdf
  Key teaching point: separate estimate, target, and commitment, and expect
  over-optimism with too-narrow ranges.

Extra tensions worth teaching: bounded context, team boundary, and deployment
unit are three different boundaries and conflating them creates distributed
monoliths. Characterization tests can enshrine bugs, so decide which current
behaviors are contractual. Most book heuristics are practitioner evidence, not
controlled studies; estimation has the strongest systematic-review base and it
predates AI-assisted development.

### 5.2 Additional verified Git, review, and documentation sources

- Pro Git branching and rebasing chapters:
  https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows and
  https://git-scm.com/book/en/v2/Git-Branching-Rebasing
- Trunk-based development introduction: https://trunkbaseddevelopment.com/
- Google review standard, small changes, and speed guidance:
  https://google.github.io/eng-practices/review/reviewer/standard.html ,
  https://google.github.io/eng-practices/review/developer/small-cls.html , and
  https://google.github.io/eng-practices/review/reviewer/speed.html
  Practical heuristics: roughly 100 lines is usually reasonable, roughly 1,000
  is usually too large, and first review response should arrive within one
  business day.
- Microsoft code review research, Bacchelli and Bird, ICSE 2013:
  https://2013.icse-conferences.org/content/expectations-outcomes-and-challenges-modern-code-review.html
  and https://doi.org/10.1109/ICSE.2013.6606617 . Finding: review delivers
  understanding, knowledge transfer, and shared ownership at least as much as
  defect detection, so review must not be the primary quality gate.
- Google code review at scale, Sadowski et al., ICSE-SEIP 2018:
  https://www.ifi.uzh.ch/dam/jcr:d3de75f7-1464-4463-a539-dde7714f0035/icse2018seip.pdf
  Finding: scale comes from tooling, ownership, small changes, and fast
  turnaround, not more mandatory reviewers.
- Diátaxis canonical pages, verified by the research sub-agent:
  https://www.diataxis.fr/ and https://diataxis.fr/compass/
  This resolves the earlier verification gap for the canonical URL.
- Docs as Code: https://www.writethedocs.org/guide/docs-as-code/
- ADR templates overview: https://adr.github.io/adr-templates/
- SRE Workbook on-call and incident response:
  https://sre.google/workbook/on-call/ and
  https://sre.google/workbook/incident-response/
  Every paging alert should link to a playbook; mitigate user impact before
  root-cause work; declare incidents early with explicit roles.
- DORA metrics history, for definition changes across report years:
  https://dora.dev/insights/dora-metrics-history/
  Current five metrics group throughput (change lead time, deployment
  frequency, failed deployment recovery time) and instability (change fail
  rate, deployment rework rate). Never apply them to individuals.

Remaining gaps from both reports: SOLID primary sources and acronym coinage
not verified from primary material; ISO/IEC/IEEE 29148, continuous discovery,
reference-class forecasting primaries, GitFlow primary source, SemVer spec,
feature-flag literature, and post-2020 empirical work on AI-generated code
quality were out of scope and should be separate research passes before skills
rely on them.
