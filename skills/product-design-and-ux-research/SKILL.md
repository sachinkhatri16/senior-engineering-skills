---
name: product-design-and-ux-research
description: Use when framing a product problem or opportunity, planning discovery, interviewing users, running surveys or usability tests, synthesizing evidence, designing information architecture, navigation, flows, journeys, service blueprints, content, or prototypes, designing experiments and product metrics, or making a stakeholder decision about what to build. Owns problem, evidence, and flow; prevents invented personas, leading research, dark patterns, and AI-slop product copy.
license: MIT
---

# Product Design and UX Research — Senior Rules

## Canonical ownership and cross-references

This skill owns the problem, the evidence, and the flow: who it is for, what progress they are trying to make, what is known versus assumed, how information is organized, what steps and states a person moves through, what the words must say, how a prototype or experiment will be judged, and what decision the evidence supports.

It does not own visual look, color, typography, or composition.

- Load [frontend-visual-design](../frontend-visual-design/SKILL.md) for visual hierarchy, palette, type, layout, imagery, and component appearance. If a visual summary here conflicts with that skill, that skill wins.
- Load [frontend-engineering](../frontend-engineering/SKILL.md) for semantic implementation, component behavior, state, forms, routing, and tests.
- Load [accessibility-and-web-performance](../accessibility-and-web-performance/SKILL.md) for WCAG criteria, keyboard and focus behavior, ARIA patterns, assistive technology, and performance budgets. That skill wins on thresholds.
- Load [core-senior-engineering](../core-senior-engineering/SKILL.md) for requirements discipline, estimation, verification, and definition of done in code.
- Load [security-and-privacy](../security-and-privacy/SKILL.md) when research, analytics, personalization, or an experiment touches personal data, consent, tracking, or sensitive populations.
- Load [testing-debugging-quality](../testing-debugging-quality/SKILL.md) for release quality gates beyond usability evidence.
- Load [git-code-review-documentation](../git-code-review-documentation/SKILL.md) for decision records, changelogs, and durable documentation.

Summaries of another skill's rules here are reminders at the point of product decision, not a second source of truth.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## Prime directive

Do not design a solution to an unexamined problem, and do not call an opinion research.

Every product decision must be traceable to one of four things, labeled honestly:

1. **Evidence** — observed behavior, measured outcomes, or recorded statements from real people in a known sample.
2. **Constraint** — law, policy, budget, platform, contract, safety, or a technical limit that was verified.
3. **Assumption** — a belief that could be wrong, written so it can be tested.
4. **Preference** — a stakeholder or designer choice, owned as a choice, not disguised as a user need.

If you cannot say which of the four supports a decision, you do not understand the decision yet.

Senior product work is not producing more artifacts. It is reducing the riskiest uncertainty at the lowest cost, in the right order, without harming the people studied or the people who will use the result.

## Hard rules

- Never invent users, personas, quotes, statistics, testimonials, market sizes, or research findings.
- Never present a hypothetical persona as evidence. A persona is a communication summary of evidence, or it is fiction.
- Never ask people to predict their future behavior and then treat the answer as a forecast.
- Never use a survey to discover what you do not yet know how to ask about.
- Never use interviews to prove how many people want something.
- Never use analytics alone to explain why people behaved as they did.
- Never use an A/B test to decide whether a harmful, deceptive, or inaccessible pattern is acceptable.
- Never optimize a metric by making the honest choice harder to find, understand, or complete.
- Never bury price, renewal, cancellation, data use, or material limits where a reasonable person would miss them.
- Never copy a competitor's flow and assume their problem, users, constraints, and evidence are yours.
- Never ship a flow with only the happy path designed.
- Never hand off screens without states, words, rules, edge cases, and success criteria.

## 1. Frame the problem before the solution

### Start from the decision, not the deliverable

Write the decision this work must inform, who owns it, and by when. Examples: build or do not build, choose between two flows, narrow the audience, change pricing presentation, retire a feature, invest in a service channel.

If no decision changes based on the answer, do not run the research. Curiosity is not a research plan.

### Problem frame template

Fill this in before sketching solutions. Leave unknown fields marked unknown; do not fill them with plausible invention.

```text
Decision to make:
Decision owner and date:
People affected (specific, observable segment, not a demographic stereotype):
Circumstance or trigger:
Progress they are trying to make:
Current workaround and its cost in time, money, effort, risk, or dignity:
Evidence we already have (source, date, sample, method):
What we do not know:
Business or service outcome that should move:
Guardrails that must not worsen (harm, accessibility, trust, cost, support load):
Constraints verified (legal, policy, platform, budget, operational):
Out of scope:
What would make us stop or choose not to build:
```

### Separate outcome, opportunity, solution, and test

Use an opportunity solution tree or an equivalent explicit map when the space is messy:

- **Desired outcome** — one measurable change the team can influence. "Launch the dashboard" is an output. "Grow revenue" is usually too distant to steer weekly work. A usable outcome names a population, a behavior or result, a baseline, and a time window.
- **Opportunities** — customer needs, pains, and desires that, if addressed, could move the outcome. If there is only one possible way to address it, it is probably a solution in disguise.
- **Solutions** — competing ways to address one chosen opportunity. Compare at least three when the decision is expensive, including doing nothing, improving the current workaround, and a non-software or service change.
- **Assumption tests** — the smallest checks that could prove a solution wrong before building it fully.

Keep the tree current. A stale tree is wall decoration. When evidence kills a branch, mark it killed and keep the reason so the team does not re-litigate it from memory.

### Write the job as progress in a circumstance

A useful job statement names situation, motivation, and expected outcome without naming your product:

```text
When [circumstance], I want to [progress], so I can [outcome that matters].
```

Check the functional, emotional, and social dimensions. A person may need to finish a report, stop worrying it is wrong, and look competent in front of a manager. Designing only for the functional part often produces a correct tool nobody trusts or adopts.

Test the statement against real switching stories: what did the person use before, what triggered the search, what nearly stopped them, and what would make them leave. If the statement still works after deleting your product name, it is closer to a job. If it names a feature, rewrite it.

### Define the audience by behavior and circumstance

Segment by observable differences that change the design: task frequency, expertise, access needs, device and connectivity, language, risk exposure, authority to decide, and whether they are the buyer, user, approver, or person affected.

Demographics alone rarely explain behavior. Age, gender, job title, or location may matter for recruitment or legal reasons, but do not use them as a substitute for needs, constraints, and context.

Name who the product is **not** for in this iteration. A product for everyone usually serves the loudest stakeholder and excludes people by accident.

### Map stakeholders and affected people separately

List decision makers, funders, builders, operators, support staff, regulators, and people affected who never touch the interface. Their incentives differ. A flow that delights a buyer while creating unmanageable work for support, or risk for a third party, is not a good flow.

Record conflicts explicitly. Do not average incompatible needs into a bland compromise nobody chose.

## 2. Assumptions and the riskiest assumption

### Make assumptions visible and testable

For each candidate solution, list assumptions in five families:

- **Desirability** — the right people have this problem often or painfully enough to change behavior.
- **Usability** — they can understand, complete, recover from errors, and trust the result.
- **Feasibility** — the team can build and operate it with available data, integrations, performance, and reliability.
- **Viability** — the economics, operations, support, legal exposure, and channel work.
- **Ethics and harm** — it does not deceive, exclude, coerce, expose, or shift risk onto people with less power.

Write each assumption as a falsifiable sentence with an owner and an evidence status: unknown, weak signal, supported, or refuted.

Bad: "Users will love AI summaries."
Usable: "Support agents handling billing disputes will trust a generated summary enough to send it after editing, if every claim links to the source message."

### Rank by risk, not by ease of testing

The riskiest assumption is the one where being wrong is both plausible and expensive. Score roughly by uncertainty multiplied by cost of being wrong, then sanity-check with judgment. Do not let a spreadsheet pretend precision you do not have.

Test the riskiest assumption first with the cheapest method that can actually change the decision. A landing page click does not prove willingness to pay. A compliment in an interview does not prove adoption. A prototype task success does not prove market demand.

### Pre-commit the pass line

Before running a test, write:

- What result would make us proceed.
- What result would make us change direction.
- What result would make us stop.
- What result would be inconclusive and what we would do then.

Moving the pass line after seeing results is how teams turn evidence into decoration.

### Compare and contrast, do not vote on one idea

A yes-or-no decision on a single solution invites advocacy. Put competing solutions for the same opportunity side by side, with their assumptions, costs, risks, and evidence. Include the status quo as a real option with its real cost.

## 3. Plan research like an engineer

### Choose the method by the question

Use the three distinctions that matter:

- **Attitudinal versus behavioral** — what people say versus what they do. They often differ.
- **Qualitative versus quantitative** — why and how to fix versus how many and how much.
- **Context of use** — natural use, scripted use, limited prototype, or no product use.

Then match method to phase:

- **Generative** — field studies, contextual inquiry, diary studies, story interviews, and careful surveys to find direction.
- **Formative** — card sorting, tree testing, prototype usability testing, and content testing to improve a design.
- **Summative** — analytics, benchmarking, A/B tests, and tracking surveys to measure what shipped.

Combining methods is normal. One method answering every question is a warning sign.

### Research plan template

```text
Decision and owner:
Question we must answer:
What we already know and its source:
Method and why it fits the question:
Participants: segment, inclusion criteria, exclusion criteria, sample rationale
Recruitment source and known bias:
Tasks or questions (attach guide):
Data collected: notes, recording, transcript, metrics, artifacts
Consent, privacy, retention, and deletion:
Accessibility and inclusion accommodations:
Analysis method:
Pass / change / stop criteria:
Risks to participants and mitigations:
Cost, time, and what we will not learn:
How findings will be shared and decided:
```

### Sample with intent

Recruit people who match the circumstance, not merely people who are easy to reach. Friends, colleagues, and existing power users are a biased sample unless they truly are the audience.

State the sample limits in every report. Five usability participants can reveal many severe problems in a focused flow; they cannot estimate a population rate. A large survey of the wrong people is precisely wrong.

Include disabled people and people who use assistive technology throughout, not as a final audit. Budget for recruitment, interpreters, helpers, travel, accessible venues and materials, and extra time. If inclusion is not budgeted, it is not planned.

### Ethics, consent, and privacy

Research participants are people, not data sources.

- Explain purpose, activities, duration, recording, data use, who will see it, retention, and deletion in plain language.
- Make participation voluntary. Allow skipping questions and stopping without penalty. Compensation must not depend on positive feedback or task success.
- Use separate consent choices for participation, audio recording, video recording, and publication of quotes or clips.
- Collect the minimum personal data needed. Separate contact details from research notes where possible.
- Anonymize by default. A vivid quote with a job title, location, and rare condition can identify a person.
- Take extra care with children, people in distress, health, money, immigration, employment power imbalances, and any topic where disclosure could cause harm. Get specialist and legal guidance where required.
- Do not deceive participants about the purpose in a way that changes consent. If withholding a hypothesis is necessary to avoid priming, disclose the general purpose honestly and debrief.
- Store recordings and transcripts with access control and a deletion date. Do not paste identifiable research data into tools that have not been approved for it.

An AI assistant must never fabricate a consent process, simulate participants, or present synthetic users as research. Synthetic examples may help rehearse a guide; they are not evidence.

## 4. Interviews without leading

### Ask about specific past behavior

People are unreliable forecasters of their own future behavior and generous liars about hypothetical products. Anchor in a recent, concrete episode.

Useful prompts:

- "Tell me about the last time you had to do this."
- "What triggered it?"
- "Walk me through what happened, step by step."
- "What did you try first? Then what?"
- "Where did it get hard, slow, risky, or embarrassing?"
- "What did you do as a workaround?"
- "What did it cost you?"
- "Who else was involved?"
- "What would have had to be true for you to choose differently?"

Follow the story. Ask "what happened next" and "can you give me an example" more than "why" in the abstract, which often produces rationalizations.

### Do not lead, pitch, or teach

Avoid:

- "Would you use a feature that…?"
- "Don't you think this is confusing?"
- "How much do you love…?"
- Explaining the intended design and then asking if it makes sense.
- Showing a solution before understanding the current behavior, unless the session is explicitly a concept or usability test.

Keep your reactions neutral. Praise the participant's time, not their answers. Silence is a tool; do not rescue every pause with a suggestion.

### Capture snapshots, not just transcripts

After each interview, write a short snapshot while memory is fresh: participant segment and context, the story in sequence, verbatim quotes that carry meaning, opportunities heard, contradictions, and what surprised you. Link back to the recording or notes.

Separate observation from interpretation in the snapshot. "She exported to a spreadsheet three times" is observation. "She does not trust the product" is an inference that needs support.

### Know when to stop

Continue until new sessions stop changing the opportunity map or the decision, within the segment and question scope. Saturation in one segment does not mean saturation in another. Report who was not heard.

## 5. Surveys without fooling yourself

Use surveys to measure attitudes, recall, or self-reported behavior at scale after you know what to ask. Do not use them as a substitute for observing behavior.

Rules:

- Start from the decision and the construct to measure. Every question must earn its place.
- Ask one thing at a time. Split double-barreled questions.
- Use plain, specific words. Define unavoidable terms. Avoid jargon, absolutes, and double negatives.
- Do not lead with loaded words or a preferred answer hidden in the question.
- Prefer a choice between balanced statements over agree-or-disagree formats where acquiescence is likely.
- Make response options mutually exclusive and collectively exhaustive. Include "don't know", "not applicable", or "prefer not to say" only when each means something distinct.
- Label scale points in words. Keep the scale balanced.
- Ask about a bounded recent period instead of "usually" or "regularly" when behavior frequency matters.
- Put easy factual questions first, general questions before specific ones that could prime them, and sensitive or demographic questions last unless needed for routing.
- Randomize unordered option lists where position bias is plausible. Keep natural orders natural.
- Pilot with cognitive interviews: ask pilot participants to explain what each question means and how they chose an answer.
- Report sampling frame, response rate, weighting, missing data, and who is missing. A percentage without a denominator and a population is theater.
- Do not average ordinal labels into a fake precise score without explaining the assumption. Show distributions when they matter.

Intercept surveys and in-product prompts interrupt a task. Keep them short, make dismissal easy, do not nag, and remember respondents are self-selected.

## 6. Usability testing that finds real problems

### Test tasks, not opinions

Give realistic scenarios with a goal, starting point, and success condition. Do not name the button, menu, or feature the participant should use unless finding that label is the task.

Bad task: "Click Settings and turn on notifications."
Usable task: "You keep missing replies while you are away from your desk. Set things up so you hear about urgent replies, but not every message."

Include tasks for first use, repeat use, error recovery, empty states, permissions, and the moment after completion. The confirmation, receipt, and "what happens next" are part of the flow.

### Moderate without helping

- Explain that the design is being tested, not the person.
- Ask the participant to think aloud if it will not distort the task. For timed or expert tasks, consider retrospective probing instead.
- Do not teach, hint, nod toward the right control, or explain intent mid-task.
- When they are stuck, ask what they expected, then decide whether to let them struggle, give the smallest nudge, or end the task. Record which you did.
- Separate task success, assists, errors, time, and subjective ease. A completed task with three assists is not clean success.

Small qualitative rounds are for finding and fixing problems. Iterate between rounds instead of testing a known-broken flow on more people. Use larger, tightly scripted samples when you need benchmark rates, and report confidence intervals rather than naked percentages.

### Test with real content and ugly data

Use realistic names, long labels, missing data, large numbers, another language, slow networks, small screens, keyboard only, zoom, and assistive technology where relevant. A flow that only works with perfect demo data does not work.

### Severity by consequence

Rate issues by impact on task completion, frequency in the target circumstance, persistence, and harm. A rare issue that causes irreversible loss, exclusion, or a wrong payment outranks a common cosmetic annoyance.

## 7. Synthesis without inventing people

### Keep the chain of evidence intact

Synthesis moves from raw data to observation to pattern to insight to recommendation. Do not collapse those steps.

For each finding, record:

```text
Finding:
Evidence: quotes, observations, counts, recordings, analytics, with sample and date
Scope: who and circumstance this applies to
Contradictions and negative cases:
Interpretation:
Confidence and why:
Design implication:
Decision or next test:
Owner:
```

Actively look for disconfirming evidence. If every finding supports the team's favorite solution, the synthesis is suspect.

### Affinity grouping is not proof

Grouping notes can reveal themes, but the groups are analyst-made. Keep original wording attached, count carefully, and distinguish "mentioned by many" from "important". A severe barrier for a small group may matter more than a mild preference of the majority.

### Personas, segments, and archetypes

Use a persona only when it summarizes real evidence and helps a team make decisions. Include goals, circumstance, behaviors, constraints, access needs, and evidence links. Exclude decorative biography, stock-photo personality, and invented quotes.

Prefer behavior-based segments or jobs when demographics do not change the design. Review personas when the audience or evidence changes. Retire personas that have become stereotypes.

Never create a persona to win an argument. If the evidence is thin, say "working hypothesis about the audience" and plan the research.

### Journey maps

A journey map shows one actor pursuing one goal over time: phases, actions, thoughts, emotions, touchpoints, pain points, and opportunities with owners.

Rules:

- Base the current-state map on research. Label hypothesis maps as hypothesis.
- Keep one actor and one goal per map. A map of everyone doing everything explains nothing.
- Include before and after the product interaction: trigger, waiting, handoffs, support, billing, cancellation, and failure.
- Mark evidence strength per phase. Do not draw an emotion curve with false precision.
- End with decisions and owners, not just pain points.

### Service blueprints

Use a blueprint when the visible experience depends on people, operations, policy, or systems behind the scenes. Map customer actions, frontstage actions, backstage actions, and support processes across the same timeline, with lines of interaction, visibility, and internal interaction.

Blueprint the failure paths, queues, approvals, manual work, and employee pain. Frontline pain predicts customer pain. If the blueprint shows a step nobody owns, that is a finding, not a formatting problem.

Do not automate a broken service step before understanding why it exists. Automation can make a bad process faster and harder to appeal.

## 8. Information architecture and navigation

### Organize by the user's mental model, not the org chart

Start with a content and function inventory: what exists, who it is for, how often it is needed, what it is called by users, and what happens if it cannot be found.

Choose organization schemes deliberately: task, topic, audience, object, time, place, or status. Mixing schemes is sometimes necessary; mixing them silently creates duplicate homes and confusing labels.

### Card sorting and tree testing

- Use open card sorting to learn how people group and name items when the structure is unknown.
- Use closed sorting sparingly to check predefined categories.
- Use tree testing to evaluate whether people can find items in a proposed hierarchy using labels alone, before visual design hides structural problems.
- Write tree-test tasks as realistic goals without using the target label as a clue.
- Analyze success, directness, first choice, backtracking, and where people went wrong. A correct answer after wandering is a weak structure.
- Test labels with the words users bring from search, support, and interviews. Internal product names are not navigation labels unless users already know them.

Card sorting reveals grouping; it does not produce final navigation by vote. Context, frequency, task sequence, and constraints still require design judgment.

### Navigation rules

- Make the current location, parent, and way back obvious.
- Keep primary navigation to the few destinations that support the main jobs. Everything important cannot be primary.
- Use labels that predict what is behind them. Clever labels fail the recognition test.
- Support known-item finding with search, recent items, and direct links where appropriate. Search is not a cure for broken structure.
- Design for deep links, shared URLs, back button, refresh, and arriving mid-flow from email or notification.
- Keep terminology consistent across navigation, headings, buttons, help, emails, and support scripts. One concept, one name.
- Plan for growth: what happens when there are ten times the items, another role, another language, or archived content.

### Findability is measurable

Track search terms with no results, repeated reformulations, navigation backtracking, support contacts about finding things, and task success in tree tests. Fix labels and structure before adding banners that point to the thing people cannot find.

## 9. Flows, states, and interaction design

### Design the whole flow, not screens in isolation

For each flow, define entry points, prerequisites, steps, decisions, system responses, exits, resume behavior, and what happens after completion.

Cover these states explicitly:

- First use and empty
- Loading, partial loading, and slow
- Success and confirmation
- Validation error and system error
- No permission, expired session, and changed data
- Offline, interrupted, and resumed
- Duplicate submission and already-done
- Destructive action, undo, and irreversible consequence
- Limit reached, quota, payment failure, and renewal
- Archived, deleted, and not found

A state that is not designed will be improvised by engineering under deadline pressure. That improvisation becomes the product.

### Reduce work without hiding consequence

- Ask only for information needed now. Explain why sensitive information is needed at the point of asking.
- Prefill from known data where it is safe and visible. Let people correct it.
- Use sensible defaults that match the most common safe choice. Never preselect paid extras, marketing consent, or data sharing.
- Save progress for long or interruptible tasks. Say what was saved and when.
- Make progress honest. Do not show fake steps, fake loading, or a progress bar that lies.
- Put the primary action where the decision is made, with a label that says what will happen.
- Make cancel, back, undo, and exit as findable as continue. Symmetry is a trust feature.
- Confirm destructive or irreversible actions with the specific consequence, not a generic "Are you sure?"
- Prevent errors where possible, detect them early, and make recovery specific: what happened, what was saved, and what to do next.

### Forms are conversations with consequences

Group questions by topic, use one clear label per field, put help where the question is asked, and validate at the moment that helps without punishing typing. Error summaries must link to fields and use the same words as the field labels.

Do not ask for information the system already has unless confirmation is the point. Do not split a short form into many screens to manufacture engagement. Do not use placeholder text as the only label.

### Notifications and interruptions

Every notification must answer: why now, what changed, what action is needed, and how to stop or adjust these messages. Batch non-urgent messages. Respect quiet hours, time zones, and channel preference. A notification that exists to inflate engagement will train people to ignore the important one.

## 10. Content design and no-AI-slop product copy

Words are interface. Content design is not filling boxes after layout.

### Write from user need and evidence

For each screen or message, name the user's question at that moment and answer it in order of importance. Front-load the key information. Use headings that describe content, not internal section names.

Use the words users use for the task, while keeping legal, medical, financial, and technical terms precise where precision matters. Explain unavoidable terms once, in place.

### Plain language rules

- Prefer short sentences and common words without dumbing down the meaning.
- Use active voice where it clarifies who does what.
- One idea per sentence, one topic per paragraph.
- Say the number, date, price, limit, and deadline plainly. Do not hide material facts in footnotes, tooltips, or terms.
- Write button labels as verb plus object: "Save draft", "Delete project", "Pay $42". Avoid "Submit", "OK", and "Click here".
- Write error messages that name the problem and the fix. Never blame the user.
- Write empty states that explain why it is empty and offer the next useful action. Do not fill emptiness with marketing.
- Keep tone consistent with the stakes. Playful copy during payment failure, data loss, or bereavement is a design defect.

### Ban AI-slop copy

Reject copy that could belong to any product:

- Buzzwords without a claim: seamless, powerful, revolutionary, cutting-edge, leverage, unlock, supercharge, elevate, streamline, robust, world-class.
- Vague benefit claims with no object, audience, or proof.
- Invented metrics, customer counts, ratings, logos, or testimonials.
- Headlines that announce a category instead of a specific outcome.
- Three parallel adjectives where one true fact would do.
- Exclamation marks used as a substitute for value.

Apply the specificity test: replace the product name with a competitor's. If the sentence still works unchanged, it says nothing. Rewrite until it names the user, the task, the constraint, or the measurable result.

Bad: "Unlock seamless collaboration for modern teams."
Better, if true: "Share a draft link. Reviewers comment without creating an account."

Bad: "Something went wrong."
Better: "Your payment was not taken. Check the card number and try again, or use a different card."

### Localization and reading access

Write for translation: avoid idioms, jokes that depend on wordplay, text baked into images, and layouts that break when strings grow. Use locale-aware dates, numbers, currency, names, and addresses. Plain language helps everyone, including experts in a hurry.

## 11. Prototypes at the right fidelity

A prototype is a question made tangible. Choose fidelity by the question, not by habit or stakeholder theater.

Fidelity has separate dials: visual polish, content realism, interactivity, data realism, and system behavior. Turn up only the dials the current question needs.

- **Concept and problem fit** — sketch, storyboard, fake door only with honest guardrails, concierge or manual service test.
- **Flow and comprehension** — low or mid fidelity with real labels and real content. Grey boxes, honest words.
- **Task completion and error recovery** — clickable prototype covering the full task and failure paths.
- **Trust, brand response, data density, latency, AI output quality** — higher fidelity with realistic data and behavior, because the answer depends on those details.
- **Operational feasibility** — service blueprint, tabletop exercise with support and operations, or a limited live pilot with rollback.

Rules:

- Prototype the riskiest part first, not the easiest screen.
- Use real content early. Lorem ipsum hides label, length, and comprehension problems.
- Label what is fake. Do not let stakeholders mistake a polished mock for a working system, or participants mistake a test for a real transaction.
- Make prototypes disposable. If the team cannot throw it away, fidelity was too high or attachment is the real problem.
- Test alternatives when the decision is expensive. One prototype produces feedback; competing prototypes produce a decision.
- Record what the prototype cannot prove. A clickable demo does not prove demand, performance, security, accessibility, or operational readiness.

Wizard-of-Oz and concierge tests can validate value before automation, but participants must not be deceived about material facts, and the manual effort must be counted in viability.

## 12. Experiments and metrics that matter

### Decide what kind of experiment you are running

- **Assumption test** — a small, fast check of one belief. Often qualitative or directional.
- **Prototype test** — can people understand and complete the task.
- **Pilot** — limited live use with real operations, support, and rollback.
- **A/B test** — randomized comparison to estimate causal effect on a defined metric.
- **Holdout** — a longer-term comparison to detect delayed or cumulative effects.

Do not dress a directional signal in the language of statistical proof.

### A/B test design rules

Before launch, write the experiment card:

```text
Hypothesis: If we change X for population P, metric M will move by at least D because mechanism R.
Primary metric (one):
Guardrail metrics and veto thresholds:
Population and randomization unit:
Exclusions and why:
Minimum detectable effect and power calculation:
Sample size and duration, including full weekly cycles where behavior varies by day:
Stopping rule:
Segment analyses planned in advance:
Instrumentation and data quality checks:
Harm review and rollback trigger:
Decision rule for ship, iterate, or kill:
```

Validity rules:

- Randomize at the unit that matches exposure and interference. If teammates affect each other, user-level randomization may answer the wrong question.
- Check sample ratio mismatch before reading results. A broken split invalidates the comparison; fix the cause, do not reweight and hope.
- Do not peek and stop at the first significant result unless using a sequential method designed for continuous monitoring.
- Power the test for the smallest effect worth acting on. Underpowered wins exaggerate effects and mislead portfolios.
- Pre-specify primary metric and key segments. Slicing until something looks significant manufactures false winners.
- Run long enough for novelty, learning, weekly cycles, and delayed outcomes where they matter. Short-term clicks can predict long-term harm.
- Watch guardrails: errors, latency, accessibility regressions, support contacts, refunds, complaints, unsubscribes, and effects on vulnerable groups.
- Report effect size with uncertainty, absolute and relative change, population, duration, and data quality issues. "Significant" alone is not a decision.

If traffic is too low for a credible A/B test, say so. Use usability evidence, qualitative research, staged rollout with monitoring, or a bigger change worth detecting. Do not run an underpowered test and call the noise learning.

### Metrics that matter

Connect goals to signals to metrics. A metric without a goal is a number looking for a boss.

Useful families, chosen selectively:

- **Task success** — completion, errors, time, assists, recovery.
- **Adoption** — eligible people who start and reach first value, not raw signups.
- **Retention** — cohorts still getting value after the natural cycle of the product, not forced return visits.
- **Satisfaction** — measured with a defined instrument, sample, and timing. Beware survivor bias.
- **Engagement** — depth or frequency only where more use genuinely means more value. For many tools, less time is the win.
- **Business or service outcome** — revenue quality, cost to serve, resolution, renewal, or mission outcome.
- **Trust and harm** — complaints, refunds, cancellations, data deletion requests, accessibility barriers, support burden, and disparate impact.

Beware Goodhart effects: when a measure becomes the target, teams will move the measure instead of the value. Pair every growth metric with a quality or harm guardrail. Review metrics for perverse incentives before putting them on a dashboard or in a goal.

Vanity metrics to challenge: total registered users, page views without task context, time in app for a task tool, notification opens caused by nagging, and survey scores from self-selected happy survivors.

### Analytics discipline

Define events by user meaning, not implementation accident. Document event name, trigger, properties, population, and known exclusions. Validate instrumentation before interpreting a funnel. A drop in a chart is often a logging change, a release bug, or a consent change.

Do not collect personal data "just in case" for product analytics. Minimize, aggregate where possible, set retention, and respect consent and privacy law. Load the security-and-privacy skill for the details.

## 13. Stakeholder decisions

### Bring evidence, options, and a recommendation

A decision brief should contain:

- Decision needed and owner.
- Problem and affected people.
- Evidence with sample, method, date, and limits.
- Options compared, including doing nothing.
- Cost, risk, reversibility, and operational impact per option.
- Recommendation and what would change it.
- Open assumptions and next test.
- What happens if we delay.

Do not present research as a pile of quotes hoping the room infers the conclusion. Do not hide inconvenient findings in an appendix.

### Handle disagreement honestly

Separate disagreements about facts, values, and risk appetite. Facts can be researched. Values must be owned by decision makers. Risk appetite must be stated, not smuggled into a metric.

When a senior stakeholder overrides evidence, record the decision, rationale, expected outcome, and review date. Respect the decision without rewriting the evidence to match it.

### Prioritization without fake math

Weighted scores can organize discussion, but invented weights multiplied by invented scores produce invented certainty. Prefer explicit trade-offs: reach, severity, frequency, strategic fit, cost, reversibility, harm, and evidence strength. Show sensitivity: if the ranking flips when a weight changes slightly, it was never a ranking.

Roadmaps should state outcomes and problems in sequence, with solutions marked as hypotheses until evidence supports commitment. Dates attached to unvalidated solutions are promises disguised as plans.

## 14. Anti-dark-pattern and harm review

Judge patterns by effect on autonomy, not by designer intent.

Reject or redesign:

- Fake urgency, fake scarcity, resetting countdowns, and invented social proof.
- Hidden fees, drip pricing, and totals revealed only after effort is sunk.
- Preselected extras, consent, or data sharing.
- Confirmshaming and guilt-based decline labels.
- Cancellation, deletion, or opt-out paths harder than signup.
- Nagging that punishes refusal or makes "no" temporary while "yes" is permanent.
- Disguised ads, fake system warnings, and interfaces that mimic trusted controls.
- Privacy choices where the data-maximizing option is bright and the protective option is buried or confusing.
- Forced account creation, forced app install, or forced contact import where the task does not require it.
- Experiments that exploit vulnerability, grief, addiction, financial distress, or children.

Apply the symmetry test: is the honest, protective, or exit choice as easy to find, understand, and complete as the profitable choice? Apply the daylight test: would the team defend this pattern, in plain language, to the people affected and a regulator?

Accessibility is part of harm review. A flow that excludes keyboard users, screen reader users, people with low vision, cognitive load constraints, or limited connectivity is not a niche defect. It is a product decision about who gets to participate.

## 15. Handoff that engineering can build

Hand off decisions and rules, not just pictures.

A complete handoff includes:

- Problem frame, audience, outcome, and evidence links.
- Flow diagram with entry points, decisions, exits, and resume behavior.
- Screens or components with all states listed in section 9.
- Final content, including errors, empty states, notifications, emails, and help text, or a named owner and deadline for each.
- Information architecture, labels, URLs or routes, search behavior, and redirects for changed structure.
- Business rules, permissions, limits, and edge cases with examples.
- Accessibility requirements: focus order, labels, announcements, keyboard behavior, target sizes, and reduced-motion behavior, referencing the owning skill.
- Analytics events, primary metric, guardrails, and experiment or rollout plan.
- Open questions, assumptions, and decisions with owners and dates.
- Acceptance criteria written as observable behavior, including failure paths.
- Rollback, support readiness, and what support staff should tell users.

Walk the flow with engineering, content, accessibility, support, and operations before build. The cheapest time to find a missing state is in the walkthrough. The most expensive is in production at night.

During build, stay available for decisions. A design that cannot adapt to a discovered constraint without losing its purpose was a picture, not a product design.

## 16. Worked examples

### Example: "Add AI summaries"

Weak framing: users want AI summaries; build a summarize button.

Senior framing: support agents resolving billing disputes spend time reconstructing long threads and fear sending a wrong summary. Riskiest assumption is trust with verifiability, not generation quality. Test with a prototype where every summary claim links to its source, using real anonymized threads, measuring edit time, correction rate, and whether agents send after review. Guardrails: wrong-claim rate, privacy exposure, and agent override behavior. If agents rewrite everything, the feature has no value regardless of model quality.

### Example: "Conversion is low, redesign the landing page"

First find where and for whom. Analytics shows the drop, interviews and usability tests show why, and content review checks whether the offer, price, and next step are understood. If people cannot tell what it costs or whether it fits their situation, visual redesign is the wrong first move. Test clearer offer and pricing content before commissioning a new look.

### Example: "Users asked for more settings"

A settings request often means the default is wrong, the system is unpredictable, or different segments need different behavior. Research the circumstance before adding controls. Every setting is a permanent tax on comprehension, testing, support, and documentation. Prefer a better default, a preset, or automation with visible override.

## 17. Anti-patterns

- Research theater: sessions run to legitimize a decision already made.
- Persona fiction: detailed invented people used as evidence.
- Quote mining: vivid quotes selected to support the preferred solution.
- Survey-first discovery: measuring opinions about a problem not yet understood.
- Feature-request backlog as strategy: collecting solutions without mapping opportunities.
- Competitor cloning: copying surface without problem, evidence, or constraints.
- Happy-path design: no errors, emptiness, permissions, limits, or recovery.
- Settings dumping: transferring design indecision to users.
- Metric gaming: moving the number by harming trust, quality, or a minority group.
- Dark-pattern growth: conversion bought with confusion, pressure, or hidden cost.
- Prototype theater: polished demos that answer no risky question.
- Handoff by screenshot: pictures without rules, states, words, or acceptance criteria.
- Accessibility as final audit: exclusion discovered after the structure is frozen.
- AI-slop product copy: buzzwords, invented proof, and claims that fit any competitor.

## 18. Checklists

### Before research

- [ ] Decision, owner, and date are written.
- [ ] Problem frame separates evidence, constraints, assumptions, and preferences.
- [ ] Riskiest assumption is named.
- [ ] Method fits the question: say versus do, why versus how many, context of use.
- [ ] Sample, recruitment bias, and inclusion plan are explicit.
- [ ] Consent, privacy, retention, and participant risk are handled.
- [ ] Pass, change, and stop criteria are pre-committed.

### Before design

- [ ] Audience and circumstance are specific; non-audience is named.
- [ ] Job statement contains no product or feature name.
- [ ] Competing solutions, including doing nothing, were compared.
- [ ] Journey and service impact, including support and operations, are mapped where relevant.
- [ ] Information architecture labels use user language and will be tested.
- [ ] Content is drafted in real words before visual polish.

### Before build

- [ ] Flow covers entry, exit, resume, errors, empty, permission, limit, and destructive states.
- [ ] Prototype fidelity matches the riskiest question.
- [ ] Usability evidence covers the main task and recovery paths.
- [ ] Accessibility requirements are specified, not promised.
- [ ] Primary metric, guardrails, instrumentation, and rollout or experiment plan are defined.
- [ ] Dark-pattern and harm review passed the symmetry and daylight tests.
- [ ] Handoff includes rules, words, acceptance criteria, and open decisions.

### Before launch

- [ ] Evidence supports the claim being made to users. No invented proof.
- [ ] Price, renewal, cancellation, data use, and limits are plain and findable.
- [ ] Support, operations, and rollback are ready.
- [ ] Monitoring covers task success, errors, guardrails, and affected groups.
- [ ] Review date is set to compare outcome against the original frame.

## Definition of done

Product design and UX research work is done when:

- The decision, problem, audience, circumstance, and outcome are written in plain language.
- Evidence, constraints, assumptions, and preferences are labeled and traceable to sources with sample and date.
- The riskiest assumption was tested first, or the reason it was not is recorded as accepted risk.
- Research was inclusive, consented, and privacy-respecting, with limits stated.
- Synthesis shows contradictions and negative cases, not only supporting quotes.
- Information architecture, flows, states, and content are designed as a whole, including failure and recovery.
- Copy passes the specificity test and contains no invented proof or AI-slop claims.
- No dark pattern is required for the metric to move.
- Prototype or experiment evidence matches the strength of the claim being made.
- Metrics include a primary outcome and harm guardrails, with instrumentation verified.
- Handoff gives engineering, content, accessibility, support, and operations everything needed to build and run it.
- A review date exists to check whether the outcome moved and what was learned.

If any item is missing, say which one, why, and what risk that leaves. Do not call the work done and hope nobody asks.

## Sources and further reading

Synthesized in original wording from authoritative practice, including Nielsen Norman Group research-method, mapping, card-sorting, prototype, and consent guidance; Product Talk opportunity solution trees; GOV.UK Service Manual user research and accessibility guidance; Microsoft Research trustworthy experimentation patterns; the U.S. Federal Trade Commission report on dark patterns; and the HEART metrics framework from Rodden, Hutchinson, and Fu. Full source notes, verified URLs, and gaps are in the pack research file for this skill. Re-verify version-sensitive legal, accessibility, and platform guidance at decision time.
