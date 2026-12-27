# AI and ML Engineering Research Notes

Date: 2026-12-26. Purpose: source trail for `skills/ai-ml-engineering/SKILL.md`. Rules were synthesized in original wording. No copyrighted text was copied beyond short titles and standard terminology.

## Method

- Searched for authoritative ML engineering guidance, ML systems papers, data leakage and point-in-time correctness, OWASP LLM security, RAG retrieval evaluation, NIST AI risk guidance, Google ML production readiness, Anthropic contextual retrieval, and Feast feature store documentation.
- Opened primary pages for Google Rules of Machine Learning, OWASP prompt injection glossary, and Google Research ML Test Score abstract.
- Used search-result URLs verbatim for cited sources. Vendor and framework claims were converted into durable engineering rules rather than product instructions.

## Sources and what each contributed

### Google Rules of Machine Learning

- URL: https://developers.google.com/machine-learning/guides/rules-of-ml
- Verified by opening the page.
- Contributed: launch without ML when data is missing, design metrics first, choose ML over complex heuristics only after data exists, keep first model simple, test infrastructure independently from learning, turn heuristics into features or handle externally, freshness, objective choice, training-serving skew, and plateau strategy.
- Skill use: problem framing, baselines, first pipeline discipline, feature and skew rules.

### Hidden Technical Debt in Machine Learning Systems

- URL: https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf
- Authors: Sculley et al., NeurIPS 2015.
- Contributed: boundary erosion, entanglement and changing-anything-changes-everything, undeclared consumers, data dependencies costing more than code dependencies, hidden feedback loops, configuration debt, glue code, pipeline jungles, correction cascades, and external world changes.
- Skill use: architecture caution, consumer registry, feedback loops, configuration review, retirement, and why model code is the small part of the system.

### The ML Test Score

- URL: https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/
- Verified by opening the Google Research page.
- Contributed: production readiness across data, model development, infrastructure, and monitoring; the idea that readiness is limited by the weakest area; tests and monitoring as debt reduction.
- Skill use: definition of done, monitoring, reproducibility, and launch gates. The skill does not reproduce the 28-test rubric.

### OWASP GenAI Security Project

- Prompt injection glossary URL: https://genai.owasp.org/glossary/prompt-injection/
- Verified by opening the page.
- Contributed: direct versus indirect prompt injection, instructions and data sharing one token stream, impact scaling with connected tools, privilege minimization, input and output validation, human approval for high-consequence actions, and limits of prompt hardening.
- Related search findings covered excessive agency, sensitive information disclosure, supply chain, data and model poisoning, unbounded consumption, vector and embedding weaknesses, and improper output handling across OWASP LLM guidance editions.
- Skill use: prompt injection section, agent tool authorization, output validation, spend caps, red-teaming, and incident response.
- Caution: OWASP edition numbering and rankings change. The skill teaches durable controls and avoids depending on a specific rank order.

### Data leakage and point-in-time correctness

- Search synthesis covered target leakage, temporal leakage, preprocessing leakage, group leakage, tuning leakage, duplicate contamination, as-of joins, availability lag, and train-serve skew.
- Feast search result URL: https://docs.feast.dev/v0.13-branch/~gitbook/pdf?page=-MkILYp14Ni8_kyns8Cz&only=yes
- Contributed: feature values as time-series records, entity timestamps as cutoffs, point-in-time joins reproducing feature state at prediction time, and TTL-bounded historical lookup.
- Skill use: leakage taxonomy, split rules, feature pipeline rules, and availability-time honesty.
- Caution: the Feast URL returned by search is a versioned PDF export, not the current docs home. Treat product syntax as version-specific and verify before implementation.

### RAG and contextual retrieval

- Search synthesis covered structure-aware chunking, hybrid lexical plus vector retrieval, reranking, recall at k, ranking metrics, faithfulness, citation support, unanswerable questions, metadata, permissions during retrieval, and update or delete propagation.
- Anthropic contextual retrieval findings were used cautiously: situating chunks with document context can reduce failed retrievals in Anthropic's reported tests, especially with hybrid retrieval and reranking. The skill does not promise those percentages for other corpora.
- Skill use: corpus quality first, chunk by structure, metadata and permissions, hybrid retrieval where exact terms matter, separate retrieval and generation evals, citation verification.
- Caution: chunk size, overlap, embedding model, and reranker choices are corpus-specific. The skill requires local evals instead of universal constants.

### NIST AI risk guidance

- Search synthesis covered the AI Risk Management Framework functions Govern, Map, Measure, Manage and the Generative AI Profile risk areas such as confabulation, data privacy, harmful bias, human-AI configuration, information integrity, information security, intellectual property, and value-chain integration.
- Skill use: harm model, governance ownership, measurement, human oversight, privacy, and incident management.
- Caution: NIST guidance is voluntary risk management, not a substitute for sector regulation or legal advice. Search results included secondary explainers, so the skill avoids citing specific action IDs.

## Synthesis decisions

- The skill is deliberately anti-hype. It starts with when not to use ML or an LLM, deterministic alternatives, baselines, and fallback modes.
- Classical ML and LLM engineering share one skill because the production disciplines overlap: framing, data, evaluation, serving, monitoring, security, cost, and rollback. Separate skills would duplicate those rules.
- Agent guidance emphasizes deterministic authorization outside the model. This follows OWASP's privilege minimization logic and standard backend security practice.
- RAG guidance treats retrieval as a search and permissions problem before a generation problem.
- Evaluation guidance separates offline, shadow, and online evidence, and separates retrieval, generation, tool, and task-success scores.
- No model leaderboard, vendor pricing, token limit, or framework API is hard-coded. Those change too quickly for a durable skill.

## Gaps and re-verification list

- No live ML pipeline, feature store, RAG index, or agent sandbox was executed. This is guidance, not tested code.
- Foundation model training, distributed training optimization, GPU kernel work, and research experimentation are out of scope. This skill covers product ML and LLM application engineering.
- Regulated domains such as medicine, credit, employment, insurance, and law enforcement need domain-specific validation, documentation, and legal review beyond this skill.
- OWASP LLM and agentic rankings, NIST revisions, provider data terms, and embedding or reranker performance must be re-verified at implementation time.
- Fairness metrics and thresholds are context-specific. The skill requires slice analysis and documented trade-offs rather than prescribing one fairness definition.
- Books such as Designing Machine Learning Systems and AI Engineering informed the topic map at a general level, but rules were grounded in the primary and public sources above rather than reproduced from book text.
