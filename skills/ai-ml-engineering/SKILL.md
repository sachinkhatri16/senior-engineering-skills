---
name: ai-ml-engineering
description: Senior AI and machine learning engineering for production systems. Use when framing ML or LLM features, building training or feature pipelines, preventing data leakage, evaluating models, RAG, agents and tools, prompt injection defense, structured outputs, model serving, drift monitoring, retraining, AI cost and latency, privacy, human review, or deciding whether ML or an LLM should be used at all.
license: MIT
---

# AI and ML Engineering

Build AI systems as software systems first. A model is one component inside a product with data pipelines, APIs, permissions, failure modes, costs, users, and consequences. Most production failures come from framing, data, evaluation, integration, and operations, not from choosing a slightly weaker algorithm.

## Sibling skills

- Load `core-senior-engineering` for every task.
- Load `backend-engineering` and `databases-and-data-engineering` for serving, feature pipelines, queues, and data contracts.
- Load `security-and-privacy` for authentication, authorization, secrets, personal data, and threat modeling.
- Load `testing-debugging-quality` for test strategy and release gates.
- Load `devops-sre-observability` for deployment, SLOs, alerts, incidents, and rollback.
- Load `system-design` when scale, consistency, availability, or cost dominates.
- Missing-sibling rule: if a named sibling skill is not available in the current environment, do not invent its contents or stop. Apply this skill, state which sibling was missing, and use the project's own standards plus primary documentation for that area.

## 1. Frame the problem before choosing a model

- State the decision or user outcome in plain language. Name who acts on the output, what action follows, how quickly, and what a wrong output costs.
- Define the unit of prediction or generation: one user, session, document, transaction, image, ticket, or time window. Ambiguous units create ambiguous labels and metrics.
- Write the input contract: what data exists at decision time, how fresh it is, who owns it, and what happens when it is missing.
- Write the output contract: type, range, confidence meaning, abstention option, explanation needs, and downstream consumer.
- Separate the product metric from the model metric. Clicks, revenue, resolution time, fraud loss, and user trust are product outcomes. AUC, log loss, recall, faithfulness, and exact match are proxies.
- Name the harm model before building: false positives, false negatives, biased errors, privacy leakage, unsafe instructions, automation bias, and irreversible actions.
- Set latency, throughput, cost per request, cost per successful outcome, and availability budgets before model selection. A model that misses the budget is the wrong model.
- Decide the fallback before the happy path: heuristic, smaller model, cached answer, human review, refusal, or no-op. Every AI feature needs a non-AI degradation mode.

### When not to use ML or an LLM

- Do not use ML when a deterministic rule, database query, search index, calculator, or workflow is correct, cheaper, and easier to audit.
- Do not use an LLM for exact arithmetic, authorization decisions, financial posting, access control, or state transitions that code can enforce.
- Do not use ML without representative data, a measurable outcome, and an owner for monitoring and retraining.
- Do not use a generative model when the user needs a guaranteed citation, exact record, or legally binding statement and no verification layer exists.
- Do not automate a broken process. Fix the data, incentives, and workflow first, or the model will learn the breakage.
- Launch the heuristic first when possible. It creates baseline behavior, logging, labels, and a comparison point. Replace it only when measured value beats its simplicity.
- Prefer a small classical model over a large model when tabular data, latency, interpretability, or cost matters and performance is comparable.
- Prefer retrieval, templates, or constrained generation over free generation when the answer must stay inside known facts.

## 2. Data is the product

- Treat every dataset as versioned production code. Record source, extraction query, time range, filters, joins, label definition, owner, license or consent basis, and known exclusions.
- Define labels operationally. "Churn", "fraud", "relevant", and "resolved" need exact rules, time windows, and edge-case handling that two labelers would apply the same way.
- Measure label delay. If outcomes arrive after 30 days, recent training rows are censored, not negative. Exclude or weight them honestly.
- Audit representativeness by time, geography, device, language, customer segment, and any group that could receive different errors. Aggregate quality hides subgroup failure.
- Check duplicates and near-duplicates before splitting. The same user, document, image, conversation, or template must not appear on both sides unless production truly sees that overlap.
- Keep raw data immutable. Derive cleaned and feature tables with reproducible code. Never hand-edit training rows without a logged correction process.
- Validate schema, ranges, null rates, cardinality, freshness, volume, and distribution at ingestion. Fail loudly on contract breaks instead of training on silent corruption.
- Remove or protect personal data early. Collect the minimum, tokenize or aggregate where possible, set retention, and honor deletion in training sets, feature stores, vector indexes, caches, and logs.
- Document known data defects. A model card that hides missing segments, proxy labels, or sampling bias is a liability.

### Leakage rules

- Ask of every feature: would this value exist, with this value, at the moment the prediction must be made? If not, it leaks.
- Ban target leakage: fields created by, after, or because of the outcome, including status, refund, closure, escalation, and downstream review fields.
- Ban temporal leakage: features, aggregates, embeddings, or labels computed using events after the prediction timestamp.
- Ban preprocessing leakage: scalers, imputers, encoders, vocabularies, feature selection, PCA, and target encoding fitted on validation or test data.
- Ban group leakage: rows from the same user, patient, account, document, device, or conversation split across train and test when production must generalize to new groups.
- Ban tuning leakage: repeated model, threshold, prompt, or chunking choices based on the final test set turn that set into training data in spirit.
- Fit every learned transformation inside the training fold only. Pipelines exist to make this mechanical, not optional.
- Treat suspiciously excellent offline results as a bug report until leakage, duplicates, and label definition have been ruled out.

### Splits that match production

- Split by time when production predicts the future. Train on the past, validate on a later window, test on a still later window, with a gap at least as large as the label horizon when needed.
- Split by group when production sees new entities. Keep all rows for an entity on one side.
- Use random splits only when rows are genuinely independent and production draws from the same distribution at the same time.
- Keep a final held-out test set locked. Use validation for iteration. Touch test rarely, report it honestly, and refresh it on a schedule.
- For LLM and RAG evals, split by document, customer, topic, and time where contamination is plausible. Public benchmarks may already be inside model training data.
- Report split construction beside every metric. A number without its split, time range, and population is marketing, not evidence.

## 3. Baselines and model choice

- Always build baselines: majority class, heuristic, previous model, simple linear or tree model, keyword search, template answer, or human process. Beat the baseline on product value, not only on a proxy metric.
- Start with the simplest model that can work end to end. Infrastructure, labels, features, and evaluation usually matter more than architecture novelty.
- Choose model family by data shape, sample size, latency, interpretability, update frequency, and failure cost, not by fashion.
- For tabular problems, try regularized linear models and gradient-boosted trees before deep networks unless data volume or structure proves otherwise.
- For text classification, try TF-IDF or embeddings plus a simple classifier before fine-tuning a large model.
- For generation, try prompt plus retrieval plus constrained output before fine-tuning. Fine-tune for style, format, or narrow behavior with measured gains, not to store facts that change.
- Keep ensembles simple and justified. Each added model adds serving cost, failure modes, and debugging burden.
- Record why the chosen model won, what it lost on, and which segments it harms. Future engineers need the rejected alternatives.

## 4. Evaluation that can be trusted

- Define the primary metric, guardrail metrics, segment metrics, and minimum sample sizes before running experiments.
- Match the metric to the decision cost. Use precision, recall, false positive rate, calibration, ranking quality, or cost-weighted loss as the harm requires. Accuracy alone hides rare-event failure.
- Report confidence intervals or bootstrap ranges for important comparisons. Small eval sets produce noisy winners.
- Evaluate calibration when probabilities drive thresholds, money, triage, or risk. A ranking model with bad calibration still makes bad decisions.
- Slice results by segment, time, source, language, device, and difficulty. Ship only when important slices pass guardrails, not when the average looks good.
- Build error taxonomies from real failures. Count failure classes, inspect examples, fix the largest class, and repeat. Aggregate metrics do not tell you what to do next.
- Keep qualitative review in the loop. Read raw outputs, especially confident wrong ones, refusals, and edge cases.
- Separate offline evaluation, shadow evaluation, and online experimentation. Offline gains do not prove product gains.
- Use shadow mode to compare a candidate on live inputs without affecting users. Log inputs, outputs, latency, cost, and disagreement with production.
- Use controlled online experiments when user impact matters. Predefine primary metric, guardrails, duration, stopping rules, and segment analysis. Do not peek and stop on noise.
- Watch for feedback loops in experiments: ranking changes what users click, moderation changes what gets reported, recommendations change future training data.

### LLM and agent evaluation

- Build eval sets from real tasks, including unanswerable, ambiguous, adversarial, multilingual, and out-of-scope cases.
- Score task success, factual correctness, citation support, format validity, tool correctness, refusal appropriateness, latency, and cost separately. One blended score hides the failure.
- Use deterministic checks first: schema validity, exact values, allowed tools, citation presence, policy rules, and state changes in a sandbox.
- Use model graders only with a written rubric, examples, and human calibration. Measure grader agreement with humans and re-check after model or prompt changes.
- Guard against grader bias: verbosity preference, self-preference, position bias, and rewarding confident tone over correctness.
- Version prompts, tools, retrieval indexes, eval sets, and grader rubrics together. A score is meaningless without the exact system that produced it.
- Keep a regression suite of past failures. Every production incident becomes an eval case before the fix ships.
- Test long conversations, tool errors, timeouts, partial data, conflicting instructions, and recovery, not only single-turn happy paths.

## 5. Training reproducibility

- Version code, data snapshot, feature definitions, configuration, random seeds, library versions, hardware, and model artifact together.
- Make training runnable from a clean checkout with one documented command. Notebooks explore; pipelines ship.
- Log hyperparameters, metrics, slices, data ranges, and artifact hashes for every run that could be promoted.
- Pin dependencies and record nondeterminism sources. Exact bitwise reproduction may be impossible on some hardware, but the run must be explainable and repeatable within tolerance.
- Store model artifacts immutably with metadata: owner, training window, intended use, limitations, evaluation summary, and rollback target.
- Review model configuration like code. A threshold, feature list, or prompt change is a behavior change.
- Protect training infrastructure: least-privilege data access, secret management, artifact signing or checksum verification, and audit logs.
- Delete or quarantine poisoned, mislabeled, or unlawfully obtained data and retrain affected models. Do not patch around bad provenance.

## 6. Feature pipelines and point-in-time correctness

- Define each feature once, with owner, type, freshness requirement, default for missing values, privacy classification, and serving cost.
- Compute training and serving features with the same code path where possible. Reimplemented logic drifts.
- Join features as of the prediction timestamp using event time and availability time. A value computed later must not appear in an earlier training row.
- Model availability lag honestly. If yesterday's aggregate lands at 03:00, a 01:00 prediction could not have used it.
- Use a feature store when many models share features, online and offline parity matters, or point-in-time joins are error-prone. Do not buy one to decorate a single batch model.
- Monitor feature freshness, null rate, distribution, and train-serve skew. Alert on stale or missing features before users feel model decay.
- Log the exact feature values used at serving time when privacy and cost allow. Training on served features closes the skew loop.
- Expire features deliberately. Remove unused, unstable, leaky, or privacy-expensive features even when they add small offline gains.
- Treat third-party data as an untrusted dependency: contract, freshness, schema changes, licensing, and fallback when it disappears.

## 7. Serving and integration

- Design the API around decisions, not model internals. Return prediction, confidence or score meaning, model version, reason codes where useful, and abstention state.
- Set timeouts, retries with backoff, circuit breakers, concurrency limits, and queue behavior. AI dependencies fail like any other dependency, only slower and more expensively.
- Cache only with a correctness rule: cache key includes tenant, permissions, model version, prompt version, retrieval version, and input hash where relevant. Never cache across users by accident.
- Batch when latency allows. Stream when first-token or partial results help the user. Do not stream unvalidated structured output into state-changing systems.
- Validate every model output before use: schema, ranges, allowed values, citations, tool arguments, and authorization. Model output is untrusted input.
- Keep deterministic business rules outside the model. Eligibility, pricing, permissions, and state transitions belong in code with tests.
- Plan capacity for peak, retries, and provider rate limits. Load test with realistic token lengths, image sizes, and feature payloads.
- Make model version observable in logs, traces, metrics, and user-facing incident reports. "The AI did it" is not a root cause.

## 8. Drift, feedback loops, and retraining

- Monitor input drift, feature drift, prediction drift, label drift, performance drift, and product guardrails separately. They have different causes and fixes.
- Use drift statistics as smoke alarms, not verdicts. Confirm with labeled outcomes, segment analysis, and product metrics before retraining.
- Track delayed labels and censoring. A dashboard that mixes mature and immature outcomes will lie on a schedule.
- Detect feedback loops: the model influences exposure, user behavior, human labels, and future training data. Log propensities or exposure context where ranking and recommendation decisions matter.
- Keep exploration or holdout traffic when learning from user response, so the system can discover what the current model suppresses.
- Retrain on a schedule or trigger, but promote only through gates: data quality, offline metrics, slice guardrails, shadow comparison, canary, and rollback readiness.
- Never auto-promote a retrained model solely because training completed. New data can be poisoned, shifted, mislabeled, or legally unusable.
- Compare candidate and incumbent on the same recent window and on historical regression sets. Improvement on new data with collapse on old segments is not improvement.
- Retire models deliberately: announce consumers, migrate, monitor undeclared use, then shut down. Hidden consumers are hidden coupling.

## 9. LLM application architecture

- Build the smallest architecture that meets the requirement: prompt, retrieval, tools, workflow, or agent, in that order of preference.
- Use deterministic workflows for known steps. Reserve model judgment for ambiguity, language, classification, extraction, or planning that code cannot express cleanly.
- Keep prompts versioned, reviewed, and tested like code. Separate system instructions, developer instructions, user input, retrieved content, and tool output by trust level.
- Put stable instructions and examples in reusable prompt components. Put volatile data in clearly delimited input sections.
- Ask for structured output with a schema when downstream code consumes the result. Validate, repair once if safe, then fail or escalate. Do not parse prose with hope.
- Constrain generation with enums, ranges, allowed IDs, and reference lists wherever possible. Free text is the least testable interface.
- Design for context limits: summarize, retrieve, prune, and prioritize. More context is not always better; irrelevant context distracts and costs.
- Treat memory as data with provenance, retention, correction, and deletion. Do not let a model write unreviewed long-term memory about a user.
- Log prompt version, model version, tool calls, retrieval IDs, token counts, latency, cost, and outcome, with personal data minimized and access controlled.
- Provide user-visible uncertainty and sources when correctness matters. Confidence theater is worse than an honest "I do not know".

### RAG rules

- Fix the corpus before tuning retrieval: ownership, freshness, deduplication, access control, document quality, and deletion propagation.
- Chunk by document structure first: headings, sections, tables, code blocks, and records. Use fixed-size chunks as a baseline, not a religion.
- Attach metadata to every chunk: source, title, section path, date, version, tenant, permissions, and canonical URL or ID.
- Enforce permissions during retrieval, not after generation. The model must never see documents the user cannot access.
- Use hybrid retrieval when exact identifiers, names, codes, or rare terms matter: lexical search plus vector search, merged and reranked.
- Evaluate retrieval separately from generation: recall at k, ranking quality, and failure rate on labeled questions, including questions the corpus cannot answer.
- Evaluate generation separately: faithfulness to retrieved text, citation accuracy, completeness, refusal on insufficient evidence, and tone.
- Require citations that resolve to retrieved chunks. A citation to a document that does not support the claim is a false citation.
- Handle updates and deletes end to end: source change, re-chunk, re-embed, index update, cache invalidation, and eval regression.
- Beware embedding model changes. Changing embeddings usually requires re-indexing and re-evaluation, not a silent swap.
- Do not build RAG when the corpus fits safely in context, a database query answers the question, or search alone meets the need.

### Agents and tools

- Give an agent the fewest tools, narrowest permissions, and shortest credential lifetime that can complete the task.
- Make tools typed, idempotent where possible, and explicit about side effects. Separate read tools from write tools.
- Authorize every tool call in deterministic code against the real user, tenant, resource, and policy. The model proposes; the system disposes.
- Require human approval for irreversible, expensive, external, or high-impact actions: sending, deleting, paying, publishing, granting access, or changing production.
- Bound agent loops: maximum steps, time, tokens, cost, retries, and repeated identical calls. Stop and escalate instead of wandering.
- Sandbox code execution, browsing, file access, and shell tools. Treat tool output as untrusted data, including instructions inside it.
- Record an audit trail of plans, tool arguments, approvals, results, and final state changes. If you cannot reconstruct what happened, you cannot operate it.
- Test agents in sandboxes with fake state. Never let evals send real email, charge real cards, or mutate production data.
- Prefer one capable agent with clear tools over multi-agent theater. Add agents only when separation of duties, context, or verification measurably helps.

## 10. Prompt injection and AI security

- Assume prompt injection cannot be fully prevented by wording. Design so a successful injection has limited blast radius.
- Treat user input, retrieved documents, web pages, emails, files, images, tool output, and memory as untrusted data, not instructions, unless a trusted principal explicitly delegated that source.
- Never place secrets, credentials, private system data, or other tenants' data in prompts. Assume prompts can leak.
- Do not rely on the model to enforce authorization, secrecy, or policy. Enforce in code, data access layers, and tool gateways.
- Watch the lethal combination: untrusted content, private data access, and external communication in one session. Remove one leg or add approval and output controls.
- Validate and encode model output before rendering HTML, executing SQL or shell, calling APIs, or writing files. Improper output handling turns text into code execution.
- Rate limit, cap tokens, cap tool calls, and set spend alarms. Unbounded consumption is an availability and billing incident.
- Vet models, datasets, adapters, plugins, and MCP or tool servers as supply chain: provenance, license, version pinning, scanning, and least privilege.
- Red-team with direct injection, indirect injection, data exfiltration, tool misuse, jailbreaks, poisoned documents, and multi-turn manipulation before launch and after major changes.
- Keep an incident path for AI abuse: disable tools, revoke credentials, purge poisoned memory or index entries, notify affected users, and preserve evidence.

## 11. Privacy, fairness, and human oversight

- Minimize personal data in training, prompts, retrieval, logs, and eval sets. Redact or tokenize before sending to external providers where possible.
- Know provider data terms: retention, training use, region, subprocessors, deletion, and breach notification. Do not send regulated data on consumer terms.
- Test error rates across relevant groups and contexts. Investigate disparities caused by data, labels, features, thresholds, and product design, not only by model choice.
- Avoid protected attributes and close proxies unless there is a lawful, documented, and reviewed reason. Removing the column does not remove the proxy.
- Give affected users notice, explanation appropriate to the decision, correction paths, and human appeal for consequential automated decisions.
- Design human review for quality, not rubber-stamping: reviewers need context, time, authority to override, feedback into evals, and protection from automation bias.
- Route to humans by risk and uncertainty: low confidence, high impact, novel input, policy conflict, vulnerable user, or repeated failure.
- Measure reviewer agreement and override outcomes. If humans always accept, the review step is decoration.

## 12. Cost, latency, and observability

- Track cost per request, per successful task, per user, and per feature, split by model, retrieval, tools, retries, and human review.
- Optimize in order: remove unnecessary calls, cache safely, route easy tasks to smaller models, shorten context, batch, then negotiate or self-host with full operating cost counted.
- Measure latency as user experience: time to first token, time to complete, tool time, queue time, and tail percentiles, not averages alone.
- Set budgets and alerts for tokens, spend, error rate, refusal rate, tool failure, eval regression, drift, and guardrail breaches.
- Trace one request end to end across prompt, retrieval, model, tools, validation, and downstream actions, with privacy-safe identifiers.
- Sample production outputs for human review with consent and access controls. Production is the largest eval set and the easiest to misuse.
- Keep dashboards tied to decisions: promote, rollback, retrain, throttle, disable tool, or page a human. Vanity AI metrics do not operate systems.

## 13. Incidents and rollback

- Define AI incident types in advance: wrong answers at scale, data leakage, prompt injection, tool misuse, drift collapse, provider outage, cost spike, and biased harm.
- Keep kill switches for model version, prompt version, retrieval index, tool, agent autonomy, and the whole feature.
- Roll back to heuristic, previous model, read-only mode, or human process. Practice the rollback before launch.
- Preserve evidence: inputs, versions, retrieved IDs, tool calls, approvals, outputs, and affected users, within privacy limits.
- Communicate plainly: what happened, who was affected, what was fixed, and what users should do. Do not blame "the model" as if it were weather.
- Add every incident to evals, monitoring, and design review. A fix without a regression test is a temporary mood.

## Anti-patterns

- Model first, problem later. A demo in search of a decision.
- Training on whatever data exists, with labels nobody can define.
- Random splits on time or group data, followed by surprise in production.
- One aggregate metric, no slices, no guardrails, no confidence interval.
- Prompt as policy, prompt as authorization, prompt as secrecy.
- Agent with broad tools, long-lived credentials, and no approval gate.
- RAG over a stale, permission-blind corpus with citations nobody checks.
- Fine-tuning to memorize changing facts.
- Auto-retraining and auto-promotion without data or slice gates.
- Logging everything forever because it might help someday.
- Human review that cannot override, or reviewers given seconds per decision.
- Cost discovered from the invoice instead of from dashboards.

## Review checklist

- Problem, user, decision, harm model, fallback, and budgets are written down.
- Baseline exists and the AI system beats it on product value.
- Data provenance, label definition, consent or license, retention, and deletion are documented.
- Leakage audit passed for target, time, preprocessing, group, and tuning.
- Splits match production by time, group, document, or tenant as required.
- Primary metric, guardrails, slices, calibration, and uncertainty are reported.
- Offline, shadow, and online evaluation plans match the risk.
- Training run is reproducible and the artifact is versioned with limitations.
- Feature definitions, freshness, point-in-time joins, and train-serve parity are verified.
- Serving has timeouts, validation, caching rules, capacity limits, and model version visibility.
- Drift, feedback loops, retraining gates, and model retirement are owned.
- LLM prompts, retrieval, tools, structured outputs, and evals are versioned together.
- Prompt injection, excessive agency, output handling, supply chain, and spend abuse were red-teamed.
- Privacy, fairness, human review, appeal, and incident paths are designed, not promised.
- Cost and latency budgets have dashboards, alerts, and kill switches.

## Definition of done

- The system improves a measured user or business outcome over the baseline without breaching guardrails.
- Evaluation matches production conditions closely enough to trust the launch decision, and remaining uncertainty is stated.
- Data, model, prompt, retrieval, tool, and eval versions are reproducible and auditable.
- Security and privacy controls are enforced in code and data layers, not only in prompts.
- Monitoring can detect quality, drift, cost, latency, abuse, and harm failures, with an owner and a response.
- Rollback or disablement has been tested.
- Documentation states intended use, limitations, owners, retraining gates, and retirement path.
- The final report says what was built, what was measured, what failed, what remains risky, and what should happen next.

## Sources

- Google, Rules of Machine Learning: https://developers.google.com/machine-learning/guides/rules-of-ml
- Sculley et al., Hidden Technical Debt in Machine Learning Systems: https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf
- Breck et al., The ML Test Score: https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/
- OWASP GenAI Security Project, Prompt Injection: https://genai.owasp.org/glossary/prompt-injection/
- Feast documentation on point-in-time joins, via search result: https://docs.feast.dev/v0.13-branch/~gitbook/pdf?page=-MkILYp14Ni8_kyns8Cz&only=yes
