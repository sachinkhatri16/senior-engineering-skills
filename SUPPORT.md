# Support

This is a community-maintained, open-source pack of skills. Support is best-effort; there is no service-level agreement and no paid support.

## Start here

- Installation and usage: see `README.md`, including the installer formats and which skills to load together.
- Which skill fits a task: see the router in `AGENTS.md`.
- A skill did not trigger, or triggered when it should not: check `evals/trigger-prompts.md` for the intended behavior, then open a skill-improvement issue with the prompt you used, the agent and version, and what loaded instead.
- The installer failed: re-run with `--dry-run` to see the plan without writing, and include the exact command, your operating system and Python version, and the full error message in a bug report. Remove anything private first.

## Where to ask

- **Bug in a skill, the installer, or the validator:** open a bug-report issue.
- **A rule is wrong, outdated, missing, or unclear:** open a skill-improvement issue and cite a source if you have one.
- **A general question or an idea:** use GitHub Discussions if enabled for this repository, otherwise open an issue and label it as a question in the title.
- **Security problem:** follow `SECURITY.md`. Never post it publicly.
- **Conduct problem:** follow `CODE_OF_CONDUCT.md`.

## What helps maintainers help you

- The exact prompt or command, not a summary of it.
- Your agent or tool and its version, since skill loading differs between tools and releases.
- Which skills were installed and where.
- What you expected, what happened, and the smallest example that shows it.

Please do not paste secrets, tokens, private code, customer data, or personal information into issues. Redact first; a smaller, safe example is more useful than a complete, sensitive one.
