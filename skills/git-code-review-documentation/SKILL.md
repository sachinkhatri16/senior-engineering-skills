---
name: git-code-review-documentation
description: Use when working with Git branches, commits, pull requests, code review as author or reviewer, changelogs, release notes, READMEs, API documentation, architecture decision records, runbooks, onboarding docs, or any technical writing for software. Apply senior rules for small reviewable changes, honest history, constructive review, and documentation that stays true.
license: MIT
---

# Git, Code Review, and Documentation

History, review, and documentation are how a team thinks together across time.
A clean history makes debugging, rollback, and archaeology possible. A good review
raises code health without blocking progress. Good documentation answers the next
person's question before they have to interrupt anyone. Treat all three as engineering
work, not clerical afterthoughts.

Repository rules, branch protection, and team agreements override generic advice.
Never bypass protections, force-push shared history, or merge your own unreviewed
work where review is required.

## 1. Git principles

1. **History is a product.** Future engineers will bisect, blame, and revert your
   commits during incidents. Write history for them.
2. **Small, coherent commits.** One logical change per commit, with its tests,
   leaving the system working. A commit should be revertible without collateral.
3. **Never commit secrets.** Keys, tokens, passwords, private certificates, and
   personal data do not enter history. If one does, rotate the secret first, then
   purge history with the team's incident process. Deleting the file is not enough.
4. **Protect the main branch.** Main should always be releasable, or as close as
   the team's deployment model allows. Integrate frequently in small slices.
5. **Prefer trunk-based flow with short-lived branches.** Long-lived branches
   accumulate merge pain, stale assumptions, and integration risk. Branch, change,
   review, merge, delete, in days not months.
6. **Rebase your own unpublished work freely. Never rewrite shared history**
   without explicit team agreement. Force-push only to your own feature branch,
   preferably with lease protection.
7. **Commit what belongs, nothing else.** Review the staged diff before committing.
   Build artifacts, local config, editor files, and unrelated edits stay out.
   A correct ignore file prevents most accidents.
8. **Respect provenance.** Keep license and attribution notices intact. Follow the
   project's signing, Developer Certificate of Origin, contributor agreement, and
   AI-attribution policy where they exist. Never claim authorship, review, or approval
   that did not happen, and never fabricate a sign-off.

## 2. Branching and workflow

- Name branches for the work: type, ticket, and short description, following local
  convention. A branch name should tell a reviewer what to expect.
- Keep branches focused on one outcome. If the scope grows, split the branch or
  merge the finished slice and start a new one.
- Sync with main frequently on longer work. Small conflicts resolved often beat
  one enormous conflict resolved under deadline.
- Use feature flags, not long branches, to hide incomplete work that must integrate.
  Every flag gets an owner and a removal date.
- Delete merged branches. Stale branches are confusion with a name.
- Keep large binaries out of ordinary history. Use the project's large-file mechanism
  where one exists, and set line-ending and binary attributes deliberately so diffs
  stay readable across operating systems.
- Run secret scanning and the project's pre-commit checks before pushing. A scanner
  finding is a stop sign, not a prompt to silence the scanner.
- Tag releases immutably. A moved tag destroys trust in every deployment record.
- Protect release and main branches with required checks and reviews. Emergency
  bypasses exist for incidents and are reviewed after the fact, every time.

## 3. Commit messages

A commit message explains what changed and, more importantly, why. The diff already
shows how.

- Subject line: short, imperative mood, specific. "Fix duplicate charge on retry"
  beats "fix bug" and "updates". Aim for roughly 50 characters, hard limit near 72.
- Separate subject from body with a blank line. Wrap body text for terminal reading.
- Body: the problem, the reason for this approach, trade-offs, and anything a future
  reader needs to avoid undoing the change by accident.
- Reference tickets, incidents, and related commits. Link context, do not paste
  entire tickets.
- Note breaking changes, migrations, and required follow-ups explicitly, in the
  footer convention your team uses.
- Conventional Commits format, where adopted, encodes type and scope in the subject
  and enables automated changelogs and versioning. Follow it exactly when the repo
  uses it; do not half-adopt it.
- Never write messages such as "wip", "stuff", "asdf", "final final", or "fix tests"
  as the permanent record of merged work. Squash or rewrite before merge.
- If a commit needs a long explanation of unrelated changes, it is several commits.

## 4. Preparing a pull request as author

The author owns reviewability. Reviewers should spend their effort on design and
correctness, not on deciphering your intent.

- Keep the change small and self-contained: one conceptual change, including tests,
  leaving the system working. Large changes get shallow reviews and late surprises.
  Split by layer, by refactor versus behavior, or by vertical slice.
- Separate refactoring, formatting, renames, and generated code from behavior
  changes. Mixed diffs hide defects and make rollback dangerous.
- Self-review the full diff first, line by line, as if a stranger wrote it.
  Remove debug code, commented-out code, stray logs, and accidental files.
- Write a description that stands alone: what, why, how it was verified, risks,
  screenshots or recordings for UI, migration and rollback notes where relevant.
  Link the ticket and any design doc or ADR.
- Call out the parts you are unsure about and the specific feedback you want.
  Honest uncertainty focuses review where it helps most.
- Ensure CI is green before requesting review, or explain precisely which failures
  are pre-existing and prove it.
- Choose reviewers for expertise and ownership, not convenience. Add specialists
  for security, privacy, accessibility, data, or performance when the change
  touches those areas.
- Respond to every comment: fix it, or explain with evidence why not. Resolve
  threads only when the concern is actually addressed.
- Do not take review personally and do not make it personal. The code is being
  reviewed, not your worth. Assume good intent; ask clarifying questions.
- After merging, delete the branch, watch deployment and dashboards for your
  change, and own the follow-up if it misbehaves. Merged is not done; working in
  production is done.

## 5. Reviewing code

The standard: approve when the change definitely improves overall code health and
meets team standards, even if it is not perfect and not how you would have written it.
Perfection is not the bar. Progress with quality is.

### 5.1 What to examine, in order

1. **Design:** Does this change belong here? Do the pieces interact sensibly?
   Is the boundary right? Is now the right time, or is this speculative?
2. **Functionality:** Does it do what the author intends, and is that good for users?
   Think about edge cases, concurrency, failure modes, and abuse cases.
3. **Complexity:** Could this be simpler? Is anything built for imagined futures?
   Over-engineering is a defect, not a virtue.
4. **Tests:** Are there appropriate tests, in the same change, that would actually
   fail if the code broke? Are the tests themselves clear and maintainable?
5. **Naming and clarity:** Do names communicate intent? Would a new team member
   understand this without the author present?
6. **Comments and documentation:** Do comments explain why? Are docs, READMEs, and
   API references updated where behavior changed?
7. **Style:** Does it follow the style guide and local conventions? Style disputes
   are settled by the guide or by consistency, not by reviewer taste.
8. **Security and privacy:** Authorization per resource, input validation, output
   encoding, secrets, data exposure, logging of sensitive data, dependency risk.
9. **Performance and scale:** Complexity, N+1 queries, unbounded work, caching
   correctness, payload sizes, at realistic data volumes.
10. **Operability:** Logging, metrics, tracing, alerts, feature flags, migration
    safety, rollback path, and runbook updates.

Read every line you are assigned, in context. If a change is too large to review
properly, say so and ask for it to be split. Approving what you did not read is
signing a document you did not open.

### 5.2 How to comment

- Be specific and actionable: point at the line, state the concern, explain why it
  matters, and suggest a direction. Vague unease helps nobody.
- Label severity honestly: blocking correctness issue, non-blocking suggestion,
  nitpick, question, or praise. Authors must know what actually blocks merging.
- Ask questions when you might be missing context. State facts when you have evidence.
  Prefer technical argument over preference, and concede when the author is right.
- Comment on the code, never the person. No sarcasm, no rhetorical questions,
  no "obviously" or "simply" aimed at the author.
- Praise good work specifically. Review that only finds fault trains people to
  hide uncertainty instead of surfacing it.
- If discussion stalls, move to a synchronous conversation, then record the
  decision in the thread. Do not let a change rot in comment ping-pong.
- Review promptly. Review latency is delivery latency. A fast first response,
  even partial, keeps authors unblocked. Batch your comments into one pass where
  possible instead of drip-feeding over days.
- Re-review the fix, not the whole change, unless the fix changed the design.
- Never approve to be agreeable, and never block to display rigor. Both corrupt
  the signal review exists to provide.

### 5.3 Review anti-patterns

- Rubber-stamping large changes, especially generated code, without reading them.
- Nitpicking style the formatter or guide already settles, while missing the
  authorization bug three lines below.
- Demanding a rewrite to your preferred architecture when the submitted design
  meets requirements and standards.
- Holding a change hostage for unrelated cleanup. File a follow-up instead.
- Reviewing only the happy path and trusting the description over the diff.
- Letting AI-generated review comments substitute for your own reading. Verify
  every automated finding before repeating it; false positives waste author time
  and erode trust in review.

## 6. Merging and release hygiene

- Merge only with green required checks, required approvals, and resolved blocking
  threads. Know your team's strategy: squash, merge commit, or rebase, and keep
  history consistent with it.
- Squash when branch history is noisy and the pull request is the unit of record.
  Preserve commits when each is a clean, meaningful, revertible step.
- Write the final merge or squash message as carefully as a commit message.
  It becomes the permanent record.
- Changelog entries describe user-visible change in user language, grouped by
  added, changed, fixed, deprecated, removed, and security where that format is used.
  Internal refactors usually do not belong in user-facing notes.
- Version according to the contract you actually keep. Semantic versioning means
  breaking changes bump major, features bump minor, fixes bump patch. Do not claim
  the scheme and ignore it.
- Release notes state upgrade steps, breaking changes, migrations, and known issues
  before the marketing summary. Operators read releases under pressure.

## 7. Documentation principles

- Documentation is part of the product. Undocumented behavior is unfinished behavior.
- Write for a named reader with a named task. "Everyone" is not a reader.
- Keep docs near the code they describe, in version control, reviewed like code.
  Docs in a separate system nobody updates become confident lies.
- Update docs in the same change as the behavior. A follow-up ticket to document
  later is where accuracy goes to die.
- Prefer examples that actually run. Test code samples in CI where practical.
  A broken example destroys trust in the whole page.
- Say less, precisely. Short, current, correct beats comprehensive and stale.
  Delete documentation that no longer helps instead of letting it mislead.
- Use plain language, active voice, consistent terms from the domain vocabulary,
  and headings that state what the section answers.
- Date or version anything that can go stale, and name an owner for living documents.

## 8. The four kinds of documentation

Do not mix these kinds in one page. Mixing is the most common documentation failure.

- **Tutorials** teach by doing: a guided, safe, end-to-end first success for a
  newcomer. Minimal explanation, no branching choices, guaranteed to work if
  followed exactly.
- **How-to guides** solve a specific real problem for a competent reader:
  goal-oriented steps, assuming knowledge, focused on the task, not the theory.
- **Reference** describes the machinery completely and accurately: APIs, options,
  schemas, errors, limits. Structured like the product, dry, exhaustive, no tutorial
  narrative and no opinions.
- **Explanation** builds understanding: why it works this way, trade-offs, history,
  alternatives, and concepts. Discursive, no step-by-step instructions.

When writing, decide which kind you are producing before the first sentence, and
link to the other kinds instead of absorbing them.

## 9. READMEs and project entry points

A README answers, in order, within the first screen where possible:

- What this is and who it is for, in two or three sentences.
- How to install, run, and test it, with exact copy-pasteable commands.
- A minimal working example.
- Project layout and where the important code lives.
- Configuration that matters, with defaults and required secrets named, never valued.
- How to contribute: setup, checks, review expectations, and where decisions live.
- License, support route, and status if the project is experimental or deprecated.

Keep the README true. Every command in it should work on a clean checkout.
Move deep material into linked docs instead of growing the README into a manual.

## 10. API and interface documentation

- Document every public endpoint, function, event, and schema: purpose, inputs,
  outputs, errors, limits, authentication, idempotency, and versioning behavior.
- Show realistic request and response examples, including error responses.
- State what is stable, what is experimental, and what is deprecated, with dates
  and migration paths for deprecations.
- Generate reference from source schemas where possible, then review the generated
  output. Generated and wrong is still wrong.
- Document breaking-change policy and compatibility promises. Consumers plan around
  your honesty here.

## 11. Architecture decision records and design docs

- Record significant, hard-to-reverse decisions as ADRs in the repository: context,
  drivers, options considered, decision, consequences, and status. Supersede, never
  rewrite history.
- Design docs for large work cover problem, goals and non-goals, proposal,
  alternatives, data and API changes, security and privacy, rollout and rollback,
  observability, risks, and open questions. Keep them proportional to risk.
- Link design docs and ADRs from the code and pull requests they govern, and link
  back. Discoverability is the difference between a record and a rumor.

## 12. Runbooks and operational documentation

Every production system needs runbooks a tired on-call engineer can execute.

- One runbook per alert or failure mode, linked directly from the alert itself.
- Structure: symptom, impact, likely causes, diagnostic steps with exact commands
  and queries, mitigation steps in order, escalation path, and verification that
  recovery worked.
- Include dashboards, log queries, feature flags, rollback commands, and the
  owners to page. No step should require knowledge only one person holds.
- Test runbooks in game days and update them after every incident that used them.
  An untested runbook is a hypothesis.
- Post-incident reviews are blameless and factual: timeline, contributing factors,
  what helped, what hindered, and owned action items with dates. The goal is a
  system that fails less, not a person to blame.

## 13. Onboarding and internal knowledge

- Maintain a getting-started path that takes a new engineer from zero to a merged
  small change, and keep it tested by actually walking new joiners through it.
- Record tribal knowledge where it will be searched: setup traps, environment
  quirks, vendor gotchas, and the reasons behind strange-looking code.
- Glossaries earn their keep in domains with overloaded words. Define terms once,
  use them consistently everywhere.
- Meeting decisions that affect code belong in ADRs, tickets, or docs, not only in
  chat or memory.

## 14. Documentation anti-patterns

- The wiki graveyard: pages nobody owns, dates nobody checks, truth nobody trusts.
- Documentation that restates code line by line and rots immediately.
- Screenshots of text, diagrams with no source, and examples that never ran.
- Writing for the author instead of the reader: internal codenames, unexplained
  acronyms, and assumed context.
- "Simply" and "just" before steps that are neither.
- Copying vendor or book text into internal docs. Summarize in your own words and
  link the source. Respect licenses.
- AI-generated documentation that sounds fluent and describes behavior the system
  does not have. Verify every claim against the code before publishing.

## 15. Checklists

### Before committing

- [ ] Staged diff reviewed. Only intended files included. No secrets, no debug code.
- [ ] One logical change, tests included, system left working.
- [ ] Message explains what and why. Ticket referenced where applicable.

### Before requesting review

- [ ] Change is small, focused, and self-reviewed line by line.
- [ ] Description states what, why, verification evidence, risks, and rollback.
- [ ] CI green, or pre-existing failures proven and explained.
- [ ] Docs, changelog, and runbooks updated with the behavior change.
- [ ] Right reviewers chosen, including specialists where needed.

### Before approving

- [ ] Every assigned line read in context. Design and functionality sound.
- [ ] Tests exist and would fail if the code broke.
- [ ] Security, privacy, performance, and operability examined.
- [ ] Comments are specific, severity-labeled, and about the code.
- [ ] Approval means definite improvement to code health, not perfection.

### Before publishing documentation

- [ ] Reader and task named. Kind chosen: tutorial, how-to, reference, or explanation.
- [ ] Every command and example verified to work as written.
- [ ] Terms match the domain vocabulary. No stale dates, owners, or links.
- [ ] The page says less than everything and all of it is true.
