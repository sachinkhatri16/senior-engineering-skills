# Security Policy

## What counts as a security issue here

This repository is mostly Markdown skills, plus a small installer and validator written in Python using only the standard library. Security issues include:

- A way for the installer or validator to write outside the chosen target directory, follow a symbolic link into a sensitive location, or overwrite files it should refuse to touch.
- Instructions in a skill that, if followed, would lead an agent to expose secrets, weaken authentication, skip authorization checks, or run untrusted code.
- A malicious or compromised link, dependency, or example that could harm someone who follows it.
- Accidental inclusion of a real secret, token, or personal data anywhere in the repository.

Ordinary wrong advice, typos, and style disagreements are not security issues. Please open a normal issue for those so the fix and its reasoning stay public.

## How to report

Do not open a public issue for a security problem, and do not include a live secret in any report.

Use GitHub's private vulnerability reporting for this repository if it is enabled: go to the repository's Security tab and choose "Report a vulnerability". If that option is not available, contact the repository owner privately through their GitHub profile and say only that you have a security report for this project, without technical details, until a private channel is agreed.

Include, as far as you can:

- What the issue is and where it lives (file and line, or the skill and section).
- How it could be triggered, with the smallest reproduction you have.
- What an attacker or a misled agent could achieve.
- Any suggested fix.

If you found a real credential in this repository, treat it as compromised: say where it is, do not copy its value into your message, and do not test whether it still works.

## What to expect

Maintainers will acknowledge a report when they can, investigate, and fix confirmed issues before discussing them publicly. There is no bug bounty and no guaranteed response time; this is a small open-source project. Credit is given in the changelog unless you prefer to stay anonymous.

## Using these skills safely

Skills are instructions to an AI agent, which makes them part of your attack surface:

- Read a skill before installing it, including any scripts it bundles. This applies to this pack and to every other pack.
- Prefer installing only the skills a task needs. Smaller context is also a smaller surface for bad instructions.
- Treat skill text from forks, gists, and chat messages as untrusted until you have read it.
- Keep the final say on destructive, irreversible, or outward-facing actions with a human.
