# Evaluations

Skills only help if the right one loads at the right time. These evaluations
check triggering: that a task prompt loads the skill it needs, and that an
unrelated prompt does not load it and waste context or bias the answer.

- [Trigger prompts](trigger-prompts.md) lists should-trigger and
  should-not-trigger prompts per skill area, including areas whose skills are
  still being added. Areas are named by topic rather than by exact skill
  folder so the list stays correct as skills are added or renamed; map each
  area to the matching folder under `skills/` when you run it.

## Running a trigger check by hand

1. Install the pack into a scratch project with one format, for example:

   ```bash
   python3 scripts/install.py --target /tmp/skill-eval --format codex
   ```

2. Start a fresh agent session in that project for each prompt. Reusing a
   session contaminates the result, because earlier prompts load skills that
   stay in context.
3. Paste one prompt exactly as written. Do not name the skill; naming it
   tests obedience, not triggering.
4. Record which skills loaded, if your tool reports that, and whether the
   answer shows the skill's fingerprints: its checklists, its vocabulary, its
   refusals. A should-trigger prompt passes when the matching skill loads, or
   the answer demonstrably follows it. A should-not-trigger prompt passes
   when the skill does not load and the answer stays on its own topic.
5. Note the agent, its version, the date, and the prompt. Triggering is
   probabilistic and vendor behavior changes, so a result without that
   context cannot be compared later.

## Interpreting failures

- **Missed trigger:** the description does not name the task, artifact, or
  symptom in the prompt. Add the missing vocabulary to the description before
  adding rules to the body.
- **False trigger:** the description is too broad, or overlaps a neighboring
  skill. Narrow it, and state the boundary: what this skill is not for, and
  which skill owns that instead.
- **Right skill, wrong behavior:** triggering is fine; the body needs a
  clearer rule, a worked example, or an anti-pattern.
- **Everything loads:** the router or descriptions are encouraging bulk
  loading. The pack is designed for the core skill plus one domain skill;
  treat bulk loading as a bug.

## Adding prompts

- Write prompts the way users actually write them: incomplete, with typos of
  emphasis, naming symptoms instead of techniques.
- Pair every should-trigger prompt with a near-miss should-not-trigger prompt
  that shares vocabulary but belongs elsewhere. Near misses are where
  descriptions earn their keep.
- Cover each area with at least a build prompt, a review prompt, and a
  debugging prompt, because agents trigger differently on each.
- Keep prompts free of secrets, private code, and personal data. They are
  meant to be pasted into third-party tools.

## Honest limits

These are manual checks, not an automated harness, and they have not been run
against every agent or version. Treat a pass as evidence for that tool on
that day, not as a guarantee. An automated runner that records loaded skills
per prompt across agents is a welcome contribution; see `CONTRIBUTING.md`.
