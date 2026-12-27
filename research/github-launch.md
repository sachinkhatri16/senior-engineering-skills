# GitHub Launch Research

Research date: 2026-12-26

Goal: present this pack so developers understand it in seconds, try it in under a minute, and star it because it is useful. No fake stars, star exchanges, spam, misleading claims, or keyword stuffing.

## What highly starred skills and rules repos do well

Star counts below were read on 2026-12-26 and will change. They show attention, not quality or trust.

### Clear category plus a sharp promise

- [obra/superpowers](https://github.com/obra/superpowers) had about 344k stars. Its name is memorable, while its description names the category plainly: an agentic skills framework and software development methodology. The README starts by explaining the behavior change, then gives installation by harness, then the workflow.
- [anthropics/skills](https://github.com/anthropics/skills) had about 212k stars. The name is only `skills`, which works because the owner is Anthropic. A new individual account cannot rely on owner recognition, so the repo name and description must carry the category and audience.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) had about 127k stars. The repo name is the exact search category. The first README lines state the audience and outcome, show the lifecycle, list commands, and put a one-command quick start before the full catalog.
- [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) had about 41k stars. It wins on browseability: a contents list, rules grouped by stack, copy instructions, and a low-friction contribution path. It is also CC0, so reuse friction is near zero.

### Patterns to copy in spirit, not text

1. **Name the category in searchable words.** People search for `agent-skills`, `cursor rules`, `claude code skills`, and `software engineering`, not an invented brand alone.
2. **Sell the behavior change, not the file count.** "Your agent plans, tests, reviews, and ships like a senior engineer" is stronger than "65,000 words of Markdown." Word count is supporting proof, not the headline.
3. **One command before the catalog.** Every strong example puts installation near the top, with per-harness paths after the fastest path.
4. **Show the workflow visually.** A small diagram or table beats three paragraphs. The visitor should see where each skill fits.
5. **Make browsing effortless.** Group skills by job, link each name to its file, and say when to use it in one line.
6. **Prove it with examples.** Before-and-after output, a demo project, or an eval prompt set is more convincing than adjectives.
7. **Lower reuse friction.** A permissive license, plain Markdown, and copyable folders help forks, mirrors, directories, and awesome-list inclusion.
8. **Ship releases and stay active.** Frequent, meaningful releases give people a reason to watch, return, and share. Empty commits do not.
9. **Be honest about limits.** Anthropic's repo warns users to test skills before relying on them. That honesty builds trust in a category full of prompt packs.

## Recommended repository name

Check availability and collisions on GitHub before creating. Ranked:

1. **`senior-engineering-skills`** — Best balance. Short, memorable, searchable, and broad enough for frontend, backend, systems, and delivery. Pair it with a description containing `software engineering` and `AI coding agents`.
2. **`senior-software-engineering-skills`** — Clearest and most exact. Slightly long to type and share, but nobody wonders what it is. This is the safe choice if the shorter name is taken or feels too broad.
3. **`swe-agent-skills`** — Short and category-rich. `SWE` is insider shorthand, so it is weaker for beginners and searchers who type the full phrase.
4. **`no-ai-slop-skills`** — Memorable hook and very shareable. Too narrow as the main name because the pack is much more than design, and it may age badly if the phrase fades. Use it as a README section, demo title, or launch headline instead.
5. **`senior-dev-skills`** — Friendly and short. `Dev` is less precise than `engineering` and may attract a more junior audience than intended.
6. **`agent-skills-for-engineers`** — Descriptive, but generic and easy to confuse with existing `agent-skills` repos.

Avoid `awesome-` in the name unless the repo becomes a curated list of other people's work. This pack is original skills, not an awesome list, and mislabeling it would hurt trust and awesome-list submissions.

## Repository description options

GitHub repository search reads the name, description, and topics by default. The README is searched only when the searcher adds `in:readme`, according to GitHub's search documentation: https://github.com/github/docs/blob/main/content/search-github/searching-on-github/searching-for-repositories.md

So the description must contain the words a stranger would type. Options, each under 160 characters:

1. **Recommended:** `14 senior software engineering skills for AI coding agents. Frontend, backend, system design, security, testing and DevOps. No AI slop.`
2. `Portable Agent Skills that make AI coding agents plan, build, test, review and ship like senior software engineers.`
3. `Senior engineering rules for Claude Code, Codex, Cursor and Copilot: frontend, backend, systems, algorithms, security and DevOps.`
4. `No-AI-slop frontend design plus backend, system design, algorithms, testing, security and DevOps skills for AI coding agents.`
5. `A research-backed skill pack for AI coding agents: beautiful frontend, solid backend, system design, security and senior code.`

Use option 1 if the skill count stays 14. If the count changes, update the description the same day. A wrong count in the About box is a small lie that visitors notice.

## Topics

GitHub allows up to 20 topics. Use relevant ones only. Recommended set:

```text
agent-skills
ai-agents
coding-agents
claude-code
codex
cursor
github-copilot
agents-md
software-engineering
senior-engineering
frontend
backend
system-design
algorithms
security
testing
devops
accessibility
web-animation
threejs
```

Notes:

- Keep `agent-skills`, `claude-code`, `codex`, `cursor`, and `software-engineering` even if you trim others. They match how people browse this category.
- Add `awesome-list` only if the repo later becomes a curated list. It is not one now.
- Do not add topics for tools the installer does not actually support. Test each claimed harness before naming it in topics or the README.

## README hero structure

The first screen must answer four questions: what is this, who is it for, why is it different, and how do I try it now?

### Exact proposed hero

```markdown
# Senior Engineering Skills

**Make your AI coding agent work like a senior software engineer.**

14 portable skills for frontend design with no AI slop, frontend and backend
engineering, system design, algorithms, testing, security, DevOps, and code
review. Works with Claude Code, Codex, Cursor, Copilot, and any agent that
reads Markdown instructions.

## Quick start

Clone the pack and install the adapters into your project:

    git clone https://github.com/sachinkhatri16/senior-engineering-skills.git
    python3 senior-engineering-skills/scripts/install.py --target /path/to/your-project --format all

Then ask your agent to build, review, or debug something. The router in
AGENTS.md loads the core skill plus only the domain skill the task needs.
```

Replace the owner and repo name with the real ones. Only claim a harness works after testing the install path in that harness. If a one-command skills CLI install is verified for this repo, put it first and keep the clone path as the fallback. Do not publish an install command that has not been run against the public repo.

### Full README order

1. Title, one-line promise, audience line.
2. Honest badges, maximum four.
3. Quick start with one primary command and one fallback.
4. Visual proof: skill map diagram or before-and-after example.
5. "Why this exists" in three short bullets naming real agent failures: generic purple-gradient UI, untested code, insecure auth, no rollback plan.
6. Skill catalog grouped by job, each row linked, one line on when to use it.
7. Recommended combinations for common tasks.
8. How it works: router, load only what the task needs, canonical `SKILL.md` files, generated adapters.
9. Examples and demos with links.
10. Compatibility table that distinguishes tested, expected to work, and plain-Markdown fallback.
11. Research and sources summary with a link to `research/`.
12. Updating instructions.
13. Contributing summary with a link to `CONTRIBUTING.md`.
14. License.
15. A short, honest star ask at the end only: "If this saves you a review cycle, a star helps other engineers find it." One line, no begging, no popups, no star gate.

### What to remove or demote

- Long methodology text before the quick start.
- Word-count bragging in the hero. Put size in a proof section with the research trail.
- Claims like "works with any AI" without the plain-Markdown caveat.
- Sponsor logos before there are real sponsors.
- A wall of badges. Badges are trust signals only when they report something real.

## Honest badges

Use at most four, each backed by a real file, workflow, or release:

- License badge, only after `LICENSE` exists and GitHub detects it.
- Latest release badge, only after the first tagged release.
- CI badge, only if a workflow actually validates frontmatter, links, and the installer on every push.
- Skills count as plain text, not a fake dynamic badge, unless a script generates it from the repo.

Skip star-count badges at launch. They advertise that the repo is new and small. Add social proof later when it is real, such as a directory listing or a named user quote with permission.

## Visual assets to create

Design these with the pack's own no-AI-slop rules: plain background, strong type, one accent color with a job, no gradient blobs, no glass cards, no stock illustration.

1. **Social preview image, 1280 x 640.** Repo name, the one-line promise, and three or four skill areas as plain text. This is the image people see when the link is shared. GitHub's repository settings docs cover social preview customization: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features
2. **README banner, wide and short.** Same identity as the social preview so shares and the repo page match.
3. **Skill map diagram.** Core in the center, domain skills grouped around it, router on top. SVG preferred so text stays sharp and the file stays small.
4. **Before-and-after frontend example.** Same brief, generic AI output on the left, output with the design skill on the right. Label the model, prompt, and date. Do not cherry-pick silently; say it is one example.
5. **Terminal GIF or short video.** Clone, install, ask the agent one task, show the skill loading. Keep it under 30 seconds, captioned, no voiceover needed.
6. **Backend review example screenshot or transcript.** Show the agent catching a real class of bug, such as missing authorization on an object endpoint, with the fix.

Every visual needs alt text that carries the information, not "banner image."

## Examples and demo ideas

Examples convert better than claims. Ship at least two at launch, add more with releases.

1. **`examples/no-ai-slop-landing-page/`** — One brief, two outputs, the prompt used, and a short critique naming what changed: copy, color, type, layout, states.
2. **`examples/api-review/`** — A small intentionally flawed API and the review the backend plus security skills produce, with fixes applied in a second commit.
3. **`examples/system-design/`** — A worked design with capacity math, trade-offs, failure modes, and a migration plan.
4. **`examples/animation/`** — A small 2D and 3D demo page built under the animation skill, with reduced-motion support and a performance budget note.
5. **Eval prompts.** A set of should-trigger and should-not-trigger prompts per skill, with expected behavior. This proves the descriptions work and helps contributors avoid breaking triggers.
6. **A five-minute trial task.** One copyable prompt a visitor can run in their own project to feel the difference, such as reviewing a diff or redesigning one screen.

## Community files

GitHub surfaces community health files and a community standards checklist. The default community health file docs list the supported set: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file

Create before launch:

- `LICENSE` — see license section below.
- `CONTRIBUTING.md` — how to propose a skill change, the bar for evidence, how to run validation, how to add an example, and a note that drive-by prompt dumps will be closed politely. State response-time expectations honestly.
- `CODE_OF_CONDUCT.md` — adopt a standard text and fill in a real contact method. An unfilled template looks abandoned.
- `SECURITY.md` — private reporting route for installer or script issues, supported versions, and a note never to paste secrets into issues.
- `SUPPORT.md` — where questions go, what to include: harness, model, skill name, prompt, expected vs actual behavior.
- `CHANGELOG.md` — human-readable, newest first, grouped by Added, Changed, Fixed, Security.
- `.github/ISSUE_TEMPLATE/bug-report.yml` — harness, model, skill, prompt, expected, actual, repo version.
- `.github/ISSUE_TEMPLATE/skill-request.yml` — problem, current agent failure, proposed rule, evidence or source.
- `.github/ISSUE_TEMPLATE/config.yml` — route questions to Discussions if enabled, keep blank issues off if templates cover the real cases.
- `.github/pull_request_template.md` — what changed, why, source or evidence, validation run, trigger prompts checked, docs updated.
- `.github/CODEOWNERS` — only if more maintainers join. A single-owner file adds ceremony without value at launch.
- `FUNDING.yml` — only when there is a real funding link. Do not add placeholder sponsor buttons.

Labels worth creating: `bug`, `skill-request`, `documentation`, `good first issue`, `help wanted`, `needs-evidence`, `harness-compat`. Seed three to five genuine good-first-issues before launch, such as adding an example, checking a harness install path, or fixing a research link. Fake starter issues waste contributor goodwill.

Enable Discussions only if the maintainer will actually answer there. An empty, ignored Discussions tab is worse than none.

## License recommendation

**Recommendation: MIT for the whole repo.**

Why MIT fits this pack:

- The strongest comparable packs use permissive licenses, and MIT is the most familiar to developers and companies.
- Skills spread by copying. MIT lets people copy, adapt, and use them commercially with attribution, which maximizes forks, directory listings, and awesome-list acceptance.
- One license for Markdown and the installer script keeps GitHub license detection clean and avoids per-folder confusion.

Trade-offs:

- **Apache-2.0** — Also permissive, adds an explicit patent grant and trademark limits, and asks users to mark changed files. Better if corporate adoption and patent clarity matter more than brevity. Anthropic's example skills largely use Apache-2.0. Slightly more paperwork for casual copying.
- **CC0-1.0** — Maximum spread, no attribution required, as in awesome-cursorrules. You give up credit as a legal requirement, though most people still credit. Good if reach matters more than attribution.
- **CC BY 4.0** — Fits documentation and creative work, requires credit, allows commercial use. Creative Commons licenses are not written for software, so a mixed repo would need split licensing for the script, which adds friction and detection problems.
- **GPL or AGPL** — Keeps derivatives open, but many companies and directory curators avoid copyleft prompt packs. It would reduce adoption for a project whose value grows by being copied.
- **No license** — Public does not mean reusable. Without a license, default copyright applies and others have no clear right to copy or adapt the skills. GitHub's licensing guidance makes this explicit: https://docs.github.com/api/article?pathname=/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

This is launch guidance, not legal advice. Pick MIT unless patent protection is a real concern, then pick Apache-2.0. Decide before the first public push, because relicensing later requires contributor agreement.

## Release practice

- Tag `v0.1.0` at launch if the pack is usable but still settling. Use `v1.0.0` only when install paths are tested and the skill set is stable.
- Write release notes for humans: what is included, who should try it, known limits, upgrade notes. Do not paste the commit log.
- Attach nothing heavy. A source archive is automatic. If an adapter bundle is attached, include checksums and generate it from the tag.
- Release in small, meaningful increments: a new example, a harness compatibility fix, a skill revision with evidence. Each release is a legitimate reason to post an update.
- Keep `CHANGELOG.md` in the repo so the history survives outside GitHub Releases.

## Launch checklist

### Before making the repo public

- [ ] Final name checked for availability and confusing collisions.
- [ ] Description and topics set from the lists above.
- [ ] Social preview image uploaded and checked in a link preview.
- [ ] README hero, quick start, catalog, examples, compatibility, contributing, and license in place.
- [ ] Every install command in the README run from a clean clone.
- [ ] Each claimed harness tested, or labeled untested.
- [ ] `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`, issue forms, and PR template added.
- [ ] CI validates skill frontmatter, internal links, and the installer.
- [ ] No secrets, tokens, private paths, or personal data in history.
- [ ] Two examples shipped, with prompts and dates.
- [ ] Three to five real good-first-issues opened.
- [ ] `v0.1.0` release drafted with honest notes and known limits.
- [ ] Profile pinned repo slot ready, profile bio updated with one plain line about the project.

### Launch week

- [ ] Publish the repo and release.
- [ ] Post one honest launch note per channel, written for that channel, linking the repo and one example.
- [ ] Answer every comment and issue quickly and plainly. Fix install friction the same day.
- [ ] Submit to relevant skill directories and registries that accept new repos.
- [ ] Ask a few engineers who genuinely tried it to share their experience. Never ask for stars directly, and never offer anything in exchange for a star.
- [ ] Track where visitors come from and which example gets shared. Improve that path.

### First month

- [ ] Ship two or three small releases from real feedback.
- [ ] Add one more example in the area people ask about most.
- [ ] Submit to awesome lists that fit, after reading each list's rules and recent merged entries. Many lists require age, traction, a license, or a specific entry format, and most reject marketing copy: https://www.studio1hq.com/blog/awesome-lists
- [ ] Write one technical post teaching a single idea from the pack, with the repo as the reference, not the advertisement.
- [ ] Thank contributors publicly in release notes.

## Ethical promotion channels

- **Hacker News, Show HN** — Only when a stranger can try it immediately. Plain title, hand-written first comment explaining why it was built, what is different, and what is rough. Stay in the thread. Never ask for upvotes. Guidance summary: https://www.studio1hq.com/blog/how-to-launch-on-hacker-news-show-hn
- **Reddit** — Post in communities where self-promotion is allowed, disclose authorship, lead with a useful example or lesson, and follow each subreddit's rules. One tailored post beats the same text in ten places.
- **dev.to, Hashnode, personal blog** — Teach one concrete thing, such as how the no-AI-slop rules change a landing page, with before-and-after evidence.
- **X, LinkedIn, Mastodon, Bluesky** — Short thread or post with the visual example first, repo link last. Show the work, not the star count.
- **Awesome lists and skill directories** — One entry per list, exact format, honest one-line description, disclose authorship, wait patiently. Three to five well-chosen lists beat mass submission, which reads as spam.
- **Newsletters and podcasts** — Pitch only with a specific angle and a working demo. Accept no for an answer.
- **Communities you already belong to** — Discord servers, Slack groups, local meetups, and open-source programs where you are a real member. Share once, help others more than you promote.
- **Product Hunt** — Optional and secondary for a developer skill pack. Use it only with a clear demo and time to answer comments all day.

## Star-growth risks and anti-patterns

- **Fake or bought stars, star exchanges, and bot accounts.** They inflate a number, destroy trust when noticed, and can get the repo flagged. Stars must be a side effect of usefulness.
- **Asking for stars in issues, PRs, or comments.** One honest line in the README is enough.
- **Misleading claims.** "Works with every AI," "senior-level guaranteed," or invented benchmarks will be tested by the first skeptical visitor and quoted back forever.
- **Keyword stuffing.** Repeating `claude code cursor codex copilot agent skills` in every heading reads as spam to humans and search engines alike.
- **Copying other packs.** Borrow patterns, never text. Credit influences and link them. A copied skill discovered later ends the project's reputation.
- **Launching before install works.** The first ten visitors who hit a broken command will not come back for the fix.
- **Huge context claims without routing.** "Load all 14 skills at once" wastes context and weakens attention. The router story is a feature, say so.
- **No maintenance signal.** Unanswered issues and a stale changelog tell visitors the pack is abandoned. Small regular releases beat one giant dump.
- **Sponsor logos and funding asks before value.** Earn trust first.
- **Mass awesome-list submissions on day one.** Many lists have age and traction gates. Submitting everywhere at once marks the account as a spammer.
- **Arguing with critics.** Thank them, fix what is right, explain trade-offs plainly, move on. The thread is part of the product.
- **Optimizing for stars over users.** A smaller repo that engineers actually install, fork, and contribute to will outgrow a louder one that nobody trusts.

## Bottom line

Name it `senior-engineering-skills` if available, describe it in searchable words, license it MIT, lead the README with the behavior change and one tested install command, prove it with two honest examples, and promote it by teaching in public. That is how comparable packs earned attention, and it is the only version of star growth that compounds.
