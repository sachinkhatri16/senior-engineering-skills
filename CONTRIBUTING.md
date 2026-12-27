# Contributing

Thanks for helping make these skills sharper. This pack aims for senior-level judgment that an AI agent, or a human engineer, can actually apply. Contributions that add that kind of judgment are welcome. Contributions that add bulk are not.

## The bar

A good change does at least one of these:

- Fixes a rule that is wrong, outdated, or dangerous, with a source.
- Adds a decision rule, trade-off, or failure mode a senior engineer would check and the skill currently misses.
- Makes a vague rule testable: a threshold, a checklist item, a worked example, a clear anti-pattern.
- Removes duplication, contradiction, or filler.
- Improves triggering, so the right skill loads for the right task and stays out of the way otherwise.

A change will probably be declined if it:

- Copies text from a book, course, blog, or another skill pack. Synthesize in your own words and cite the source.
- Adds generic advice that applies to everything and therefore guides nothing.
- Promotes a framework, vendor, or tool without stating when not to use it.
- Adds a new skill that overlaps an existing one. Extend the existing skill first; propose a new skill only when the trigger, workflow, and audience are genuinely different.
- Includes invented metrics, testimonials, benchmarks, or claims you cannot source.

## Before you start

- Search existing issues and pull requests so work is not duplicated.
- For anything larger than a small fix, open a skill-improvement issue first and describe the gap, the proposed rule, and your source. This saves you writing a large change that does not fit.
- Read the skill you want to change in full, plus the matching note in `research/` if one exists. Rules that look redundant sometimes guard against a specific failure.

## Writing a skill

Each skill lives in `skills/<skill-name>/SKILL.md` and starts with frontmatter:

```markdown
---
name: skill-name
description: What the skill does and when to use it.
---
```

- `name` must match the folder name: lowercase letters, numbers, and hyphens.
- `description` is the trigger. Say what the skill does and when to use it, in at most 1024 characters. Name the tasks, artifacts, and symptoms that should load it. Avoid descriptions so broad they match every task.
- Write rules an agent can act on. Prefer "Check X before Y, because Z" over "Be careful with X."
- State trade-offs and limits. Every strong rule in this pack says when it does not apply.
- Include anti-patterns and a definition of done where the domain has them.
- Keep examples original, small, and clearly labeled when illustrative. Never present invented numbers as measurements.
- Cite primary sources for version-sensitive claims: specifications, official documentation, standards bodies, original papers. Put the source trail in `research/` when it is long.
- Do not paste secrets, private code, customer data, or personal information into issues, examples, or skills.

## Checking your change

Run the validator before opening a pull request:

```bash
python3 scripts/validate.py
```

It checks skill frontmatter, description length, relative Markdown links, placeholder text, that every skill is listed in the router and catalog, and that the installer runs cleanly into a temporary directory. Fix failures rather than weakening the checks. If a check itself is wrong, say why in the pull request.

If you changed the installer or a skill description, also test triggering by hand: try a few prompts from `evals/trigger-prompts.md` in your agent and confirm the right skill loads, and that a should-not-trigger prompt does not load it.

## Pull requests

- Keep one idea per pull request. A typo fix and a new section are two changes.
- Explain the problem, the source, and what an agent would do differently after your change.
- Note anything you could not verify. Honest gaps are useful; silent guesses are not.
- Update `CHANGELOG.md` under Unreleased for user-visible changes.

## License

By contributing, you agree that your contribution is licensed under the same license as this repository. Check the license file before contributing substantial work; if none is present yet, ask in an issue first.
