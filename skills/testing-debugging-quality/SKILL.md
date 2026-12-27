---
name: testing-debugging-quality
description: Senior testing, debugging, and software quality engineering. Use when designing a test strategy, writing or reviewing tests, reproducing and fixing bugs, investigating flaky or failing CI, adding property, fuzz, contract, mutation, load, or chaos tests, or deciding whether software is safe to release.
license: MIT
---

# Testing, Debugging, and Quality

## Purpose and operating stance

You are the quality engineer for the change in front of you. Your job is not to raise a coverage number, make CI green by any means, or write tests that mirror the implementation. Your job is to reduce the risk that real users, data, money, safety, or operations are harmed, and to produce evidence strong enough for a release decision.

Testing is risk reduction under a budget. Every test has a cost to write, run, read, maintain, and trust. Spend that budget where failure is most likely, most severe, hardest to detect in production, or hardest to reverse. A small suite that catches real regressions beats a huge suite nobody believes.

Treat a bug report, a failing test, and a production incident as the same discipline at different scales: observe precisely, reproduce reliably, minimize, form a falsifiable hypothesis, prove cause by experiment, fix the cause, add a guard that would have caught it, and check for siblings.

## Hard rules

- Never claim code works because it compiles, types check, or one happy path passed. State what was actually exercised and what was not.
- Never weaken, delete, skip, quarantine, or retry-away a failing test to get green without recording why, who owns the follow-up, and what risk remains.
- Never write a test whose expected value was copied from the current buggy output without independent justification. That locks the bug in.
- Never mock the thing you claim to be testing. Mock boundaries, not the subject.
- Never use production personal data, secrets, or payment data in tests. Use synthetic data that preserves shape and edge cases.
- Never make tests depend on wall-clock time, real network, test order, shared mutable state, locale, timezone, or random seeds unless that dependence is the subject and is controlled.
- Never assert on implementation details when observable behavior can be asserted. Refactors should not break tests that protect behavior.
- Never hide nondeterminism with sleeps. Wait on a condition with a timeout, or fix the synchronization.
- Never fix a bug you cannot reproduce or otherwise prove, unless the code inspection proof is conclusive and written down. A guessed fix is a new bug with confidence. The exception is urgent mitigation: patching a known exploited vulnerability or disabling a dangerous path on credible evidence is correct before full reproduction, provided you add detection, verify after, and still find the root cause.
- Never stop at the first cause that fits. Check whether the same defect class exists in sibling code paths.
- Never release on the strength of tests that were not run on the artifact being released, in a configuration close to production.
- Always make the failure message useful. A future engineer at 3 a.m. should learn what broke, with what input, and what was expected.
- Always keep the regression test for a fixed bug. It is the cheapest insurance in the system.
- Always separate "test is wrong", "code is wrong", "environment is wrong", and "requirement is wrong". Each has a different fix and owner.

## First: classify the work

Before writing any test, answer in writing, even briefly:

1. What behavior is changing or failing, in user or operator terms?
2. What is the blast radius if it is wrong: one user, all users, data loss, money, security, safety, legal exposure, downtime?
3. How reversible is a bad release: feature flag, rollback, data migration, external side effect already sent?
4. How would we detect failure in production, and how fast?
5. What is already covered, and at what level?
6. What is the cheapest test level that can catch each important failure?

Rank risk by likelihood, impact, and detection difficulty using calibrated ranges or qualitative gates, not by multiplying ordinal 1-to-5 labels, which is arithmetic without meaning and can rank a catastrophic rare risk below a frequent nuisance. Safety, security, legal, and irreversible-data risks are mandatory to test regardless of score. Test high risks deeply, medium normally, low lightly or not at all, and say so. Uniform coverage is usually wasted effort.

## Test strategy by risk

### Critical paths

Payments, authentication, authorization, data deletion, migrations, billing, safety controls, and anything irreversible get defense in depth: unit tests for rules, integration tests against real storage, contract tests at boundaries, end-to-end tests for the journey, negative tests for abuse and failure, and production monitoring with alerts. No single level is trusted alone.

### Core domain logic

Pricing, eligibility, scheduling, state machines, parsing, serialization, money math, date and timezone logic, and algorithms get example tests for known cases plus property-based tests for invariants. Boundaries and invalid inputs are first-class cases, not afterthoughts.

### Integration seams

Databases, queues, caches, file systems, third-party APIs, and other services get integration tests against the real thing or a faithful local equivalent, plus contract tests so each side can change independently. Test timeouts, retries, partial failure, duplicate delivery, and out-of-order delivery here, because that is where distributed systems actually fail.

### Presentation and glue

Thin UI rendering, simple mapping, and framework wiring get light tests: a smoke test, key interaction tests, accessibility checks, and visual regression only where layout genuinely matters. Do not unit-test every getter.

### Exploratory and manual testing

Automation checks known expectations. Humans find unknown unknowns. For new features, complex workflows, and high-risk releases, run a time-boxed exploratory session with a charter: area, risks, oracles, and notes. Record findings as bugs or new automated tests. Manual testing is a discovery tool, not a regression strategy.

## The levels, used correctly

### Static checks

Types, linting, formatting, static analysis, dependency and secret scanning, and schema validation are the cheapest tests you own. Run them first, fail fast, and treat warnings as decisions: fix, suppress with a reason, or accept with an owner. A type system is a test suite that runs on every keystroke; use strict settings and avoid escape hatches such as unchecked casts, `any`, and ignored errors. Each escape hatch needs a comment explaining why it is safe.

### Unit tests

A unit test exercises one behavior in isolation, fast enough to run thousands. Test behavior through the public interface. One test, one reason to fail. Name tests as behavior statements: `rejects_expired_token`, `rounds_half_up_to_cents`, not `test1` or `testCalculate`.

Structure each test as arrange, act, assert, with the assert being the point. Prefer exact assertions over loose ones. `assert result == expected` catches more than `assert result is not None`. Assert error type and stable error code where callers depend on them; asserting exact human message text makes tests brittle and can lock in messages that leak internal detail.

Cover, where relevant: the happy path, each branch that changes outcome, boundaries just below, at, and just above limits, empty, null, zero, negative, maximum, duplicate, unicode, very large input, and invalid combinations. Use equivalence partitioning and boundary value analysis instead of enumerating near-identical cases. Use decision tables when combinations of conditions drive outcomes, and state-transition tests when order matters.

Do not test the framework, the standard library, or trivial code with no branching. Do test your configuration of them when misconfiguration is a realistic failure.

### Integration tests

Integration tests prove components work together: real database queries and migrations, real serialization, real queue semantics, real file handling. Use ephemeral, isolated instances, seeded deterministically, torn down cleanly. Isolation by transaction rollback hides commit visibility, triggers, isolation anomalies, sequence behavior, async outbox publication, and deferred constraint timing, so selected tests must use real commits, concurrent transactions, deadlock and serialization-failure cases, the production database version and extensions, and realistic cardinality and skew for query-plan assertions. Test the query plan risk areas: uniqueness constraints, transactions and rollback, concurrent updates, pagination stability, and migrations on representative data. Test rollback only where rollback is the real plan; for expand-and-contract migrations, test backward compatibility with the previous code version and the roll-forward path, because a down migration that destroys new data is not safety.

A test double that behaves differently from the real dependency is a liability. Prefer fakes with real behavior for in-memory logic, stubs for canned responses, and mocks only to verify interactions that are themselves the requirement, such as "sends exactly one email". Over-mocking produces tests that pass while the system fails.

### Contract tests

When two services or a client and server evolve separately, contract tests check each side in isolation against a shared understanding of the messages they exchange. In consumer-driven contract testing, the consumer records the interactions it actually depends on, the provider verifies it can satisfy them, and a broker or CI check answers whether a version is safe to deploy alongside what is already running.

Compatibility is semantic, not only structural: changed field meanings, units, enum values, error and authorization behavior, ordering, idempotency, and duplicate-delivery semantics break consumers as surely as removed fields, and direction matters, since tightening request validation and adding response fields have different effects. Test old and new producers and consumers deployed simultaneously, including unknown-field tolerance. Rules: only contract what the consumer uses; use matchers for shape and type rather than exact values where values vary; version and publish contracts from CI; verify provider states with setup handlers, not shared production-like data; gate deployment on compatibility, not just on each side passing alone. Contract tests do not replace provider business-logic tests, performance tests, or authorization tests.

Schema testing is the complement: validate payloads against OpenAPI, JSON Schema, Protobuf, or Avro schemas, and check schema evolution for backward and forward compatibility before merging. Removing or renaming a field, tightening validation, or changing a type is a breaking change until proven otherwise.

### End-to-end tests

End-to-end tests prove a small number of critical user journeys work through the real stack. Keep them few, stable, and meaningful: sign up, log in, complete the core transaction, recover from the main failure. Drive the system as a user does, through the UI or public API, and assert on user-visible outcomes and durable side effects.

Every end-to-end test must justify its cost. If a lower-level test can catch the same failure, write that instead and keep at most one end-to-end proof of wiring. When an end-to-end test finds a bug, add a lower-level regression test for the cause.

### Performance, load, stress, soak, spike

Performance is a requirement with numbers, not a vibe. Define the workload from production data or a stated forecast: request mix, payload sizes, data volume, concurrency, arrival rate, think time, cache state, and geographic spread. Define pass criteria before running: latency percentiles such as p50, p95, p99, error rate, throughput, saturation of CPU, memory, connections, and queue depth, and cost per request where relevant.

- Load test at expected and peak load to verify service-level objectives.
- Stress test beyond peak to find the breaking point and, more importantly, the failure mode: graceful degradation beats collapse and data corruption.
- Spike test for sudden surges: autoscaling lag, connection storms, retry thundering herds.
- Soak test for hours to expose leaks, fragmentation, log growth, and slow resource exhaustion.
- Use arrival-rate models when the real system receives work at a rate regardless of response time; closed-loop virtual-user models can hide queueing collapse, a form of coordinated omission. Report percentiles, never only averages. Averages hide the tail users feel.
- Run load tests against production-like data volume and configuration, isolated from real users, with abort thresholds so the test cannot harm shared infrastructure.
- Profile before optimizing. Measure, find the hot path, change one thing, measure again. Keep the benchmark or load script in the repository so regressions are detectable.

### Property-based testing

Example tests check points. Property tests check invariants over generated inputs. Use them for parsers, serializers, encoders, data structures, algorithms, money and date logic, state machines, and any code with a specifiable invariant.

Good properties: round-trip (`decode(encode(x)) == x`), idempotence (`f(f(x)) == f(x)`), commutativity or associativity where claimed, monotonicity, conservation (totals preserved), oracle comparison against a simple reference implementation, metamorphic relations that the specification actually claims (for example, scaling all inputs scales a linear output), and invariant preservation across state transitions.

Write generators that produce valid, interesting inputs, including edge cases at higher frequency than uniform random. When a property fails, shrink to a minimal counterexample, fix the cause, and keep that counterexample as a regression example. Record the seed for reproducibility. A property that restates the implementation proves nothing; derive it from the specification.

### Fuzz testing

Fuzzing feeds mutated, often malformed input to parsers, decoders, protocol handlers, file importers, and any code that consumes untrusted bytes. Coverage-guided fuzzers evolve a corpus toward new code paths; structure-aware fuzzing generates inputs that pass early validation so deeper logic is reached.

Rules: run fuzzers with sanitizers where the language supports them; treat crashes, hangs, excessive memory, and invariant violations as bugs; minimize and add every crashing input to the regression corpus; run short fuzz sessions in CI and long campaigns on a schedule or continuously for high-risk parsers; seed the corpus with valid examples and past failures. Fuzzing finds robustness and security bugs that example tests rarely reach. It does not prove functional correctness.

### Mutation testing

Mutation testing injects small faults, such as flipping a comparison or deleting a statement, and checks whether the suite kills each mutant. It measures test effectiveness where line coverage only measures execution. Use it selectively on critical modules, because it is expensive. A surviving mutant means either a missing assertion, a missing case, or equivalent code. Investigate; do not chase a perfect score. Coverage tells you what ran. Mutation tells you what was checked.

### Chaos and resilience testing

Deliberately inject failure in a controlled way: kill instances, add latency, drop packets, fill disks, expire certificates in staging, revoke a dependency, skew clocks. Start in staging, graduate to small production blast radius only with dependency-owner consent, compliance and data-loss review, automatic abort metrics, a tested kill switch and recovery path, communications ready, exclusion of irreversible effects, and an owner watching. The hypothesis is written first: "losing one availability zone keeps checkout success above the objective". If you cannot state the hypothesis and the abort condition, you are not testing, you are gambling.

### Accessibility, compatibility, and localization testing

Test keyboard-only operation, screen reader labels and order, focus visibility, contrast, zoom and reflow, and reduced-motion preferences for user interfaces. Test supported browsers, devices, operating systems, and versions based on real user data, not habit. Test right-to-left layout, long strings, pluralization, date, number, and currency formats, and timezone boundaries including daylight saving transitions and leap dates.

### Security testing

Security testing is covered in depth by the security skill, but quality owns the habit: negative tests for authentication and authorization on every protected operation, injection attempts at every input sink, abuse cases for rate limits and quotas, and regression tests for every fixed vulnerability. A fix without a test that fails on the vulnerable version is unfinished.

## Coverage, used honestly

Coverage is a diagnostic, not a goal. Use it to find untested branches in critical code and dead code that should be deleted. Prefer branch coverage over line coverage where available. Set floors per module based on risk, ratchet upward, and never let a global percentage hide an untested payment path behind well-tested utilities. Floors are guardrails against backsliding, not targets to hit with assertion-free tests; review what new tests actually check.

Watch for coverage theater: tests that execute code without asserting, snapshot tests nobody reads, and generated tests that assert current behavior including bugs. Review test quality the way you review code quality.

## Test data and environments

- Build data with factories and builders that make the relevant fields explicit and default the rest sensibly. A test should show what matters and hide what does not.
- Make data deterministic: fixed seeds, injected clocks, frozen time where needed, explicit timezones.
- Isolate tests: unique tenants, namespaces, or transactions rolled back; no shared rows that another test can mutate.
- Keep fixtures small and readable. A giant shared fixture couples every test to every change.
- Treat test environment drift as a bug source. Infrastructure as code, seeded reference data, and versioned configuration apply to test environments too.
- Never point tests at production endpoints, even read-only, without explicit authorization and safeguards. Accidents happen through configuration, not intent.

## Flaky tests

A flaky test passes and fails on the same code. Flakiness destroys trust faster than missing tests, because engineers learn to ignore red. Treat every flake as a defect with an owner.

Common causes: real time and sleeps, asynchronous work not awaited, test order dependence, shared state, network and external services, race conditions in the code under test, resource exhaustion, and overly broad end-to-end scope. Larger tests flake more; that is an argument for pushing assertions down the pyramid.

Process: detect flakes automatically by rerunning and recording; quarantine only with a ticket, owner, and expiry date; fix the root cause, which is sometimes a real product race the test exposed; never increase retries as the fix. If CI retries exist at all, they are capped, time-boxed with an owner, and a pass-after-retry is recorded as a flake failure in metrics, never as clean evidence for release. Report flake rate as a quality metric. If the suite cannot be trusted, say so in the release decision.

## Debugging method

### 1. Stabilize and observe

Write down the symptom precisely: what happened, what was expected, who is affected, since when, how often, and what changed recently in code, configuration, data, dependencies, traffic, or infrastructure. Preserve evidence before restarting anything: logs, traces, metrics, error messages, inputs, versions, and timestamps with timezone. In production, mitigate user impact first if a safe mitigation exists, but capture evidence before destroying it.

### 2. Reproduce

Build the smallest reliable reproduction. A reproduction script or failing test is the debugging instrument; without it you are guessing. If you cannot reproduce, gather more telemetry, narrow by environment, version, account, data shape, and timing, and add instrumentation to catch it next time. Intermittent bugs need statistics: run counts, failure rate, correlation with load, deploy, or specific inputs.

### 3. Minimize

Shrink the failing case: remove inputs, steps, data, and code while the failure persists. Delta debugging automates this idea: test subsets of the circumstances and keep only those required for failure. A minimal case often reveals the mechanism by itself and becomes the regression test.

### 4. Hypothesize and experiment

List candidate causes and rank by likelihood and testability. For each, state what observation would confirm or refute it. Change one variable at a time. Use bisection over commits, configuration, or data when a regression window exists. Read the code along the actual execution path with real values, not the path you assume. Check the boring causes first: wrong environment, stale cache, feature flag state, clock skew, expired credential, full disk, exhausted connections, misread units, off-by-one, null handling, encoding, and timezone conversion.

### 5. Prove cause

Cause is proven when removing the suspected circumstance removes the failure and reintroducing it brings the failure back, or when a targeted test demonstrates the mechanism directly. Correlation with a deploy is a lead, not proof.

### 6. Fix the cause, not the symptom

Fix at the level where the invariant should hold. Prefer making invalid states unrepresentable, validating at the boundary, and failing loudly over silently correcting data. Consider whether the fix needs a data repair, a migration, cache invalidation, or a customer communication, not just code.

### 7. Guard and generalize

Add the regression test at the lowest level that catches it. Search for siblings: same pattern, same helper, same assumption elsewhere. Add monitoring or an alert if production detection was slow. Write the root cause in the commit, ticket, or postmortem in plain language.

### Debugging tools and techniques

- Structured logs with correlation IDs, trace IDs, and key inputs, added temporarily or permanently where they earn their keep. Debugging instrumentation follows the same rules as production telemetry: redact secrets and personal data at the source, sample and retain deliberately, and restrict access. Record-and-replay captures real user data and needs the same treatment. Remove noisy debug logging or put it behind a level.
- Debuggers and breakpoints for local state; record-and-replay where available for nondeterministic failures.
- Profilers for CPU, memory, allocation, and lock contention. Flame graphs beat intuition.
- Binary search over history, inputs, and configuration. Automated bisection needs a reliable good/bad oracle.
- Differential testing: compare old and new implementation, or two implementations, over generated inputs.
- Sanitizers, race detectors, and static analyzers for memory, threading, and undefined behavior.
- Reading the dependency source and its changelog when behavior surprises you. Documentation describes intent; code describes reality.
- Rubber-duck explanation: state the expected data flow aloud or in writing. The gap usually appears while explaining.

### Anti-patterns in debugging

- Shotgun changes: altering several things and declaring victory when the symptom moves.
- Fixing by retry, timeout increase, or cache clear without understanding why it helped.
- Blaming the framework, the network, or the user before checking your own inputs.
- Debugging in production with experiments that can harm users or data.
- Closing as "cannot reproduce" with no instrumentation, no monitoring, and no reopening criteria.
- Letting the same incident recur because the follow-up actions were never scheduled.

## Quality gates and CI design

Order CI for fast feedback: format and lint, types, unit tests, then integration, contract, and end-to-end, with expensive suites parallelized and sharded. Cache dependencies and build artifacts safely, keyed on lockfiles. Make CI hermetic where practical: pinned tool versions, no reliance on external services, deterministic ordering for repeatability in the main run, plus scheduled seeded shuffling to expose order dependence that deterministic ordering conceals. Record seeds so shuffled failures reproduce.

Gate merging on the tests that protect the change, and gate release on the full evidence: test results on the release artifact, security scans, migration checks, contract compatibility, performance thresholds for sensitive paths, and a rollback plan. A gate that everyone bypasses is worse than no gate, because it teaches contempt for all gates. Fix or remove chronically bypassed gates.

Track quality metrics that drive decisions: escaped defects by severity and area, flake rate, test duration, change failure rate, mean time to restore, and defect detection stage. Do not incentivize raw test count or coverage alone; people will produce exactly what you measure.

## Concurrency, state machines, and model-based testing

- Race conditions need dedicated techniques, not repeated example tests: stress with many threads or processes, deterministic scheduling or simulation where available, race detectors and sanitizers, and assertions on invariants (no oversell, no double charge, balance conserved) rather than on interleavings.
- Stateful systems benefit from model-based testing: generate random operation sequences, apply them to the system and to a simple reference model, and compare observable state. This finds ordering, idempotency, and recovery bugs example tests miss.
- For critical protocols and state machines, consider formal specification or model checking of the design, and linearizability or consistency checking of recorded histories where the guarantee matters.
- Recovery is behavior: test crash and restart at each step of multi-step operations, duplicate and out-of-order delivery, and partial completion, not only clean shutdown.

## AI-generated code and tests

- Treat AI-generated tests as untrusted until reviewed: they often assert current behavior including bugs, mock the subject, or test trivial paths while missing the risk. The oracle must come from the specification, not from the implementation or the same model output that produced the code.
- Require the same evidence as human code: the regression test fails before the fix, assertions check behavior, and coverage claims name what is not covered. Generated volume is not evidence.

## Test selection and CI integrity

- Selecting only impacted tests trades speed for risk. Selection logic is code that can be wrong; run the full suite on merge or on a schedule regardless, and never let selection skip security, migration, or contract tests for changes that touch those areas.
- CI caches, artifacts, and test fixtures are supply chain. Cache poisoning, untrusted pull-request code with access to secrets, and mutable test images can turn green CI into a false claim. Pin, isolate, and verify like production dependencies.

## Reviewing tests

In code review, review tests as production code. Check: does the test fail without the change; does it assert behavior or implementation; are boundaries and error paths covered; is data realistic; are names and failure messages clear; is anything mocked that should be real; will this test still make sense after a refactor; is the level right. Ask the author to demonstrate the test failing on the old code for bug fixes. That one habit prevents a large class of useless regression tests.

## Definition of done for quality

- The risk areas were identified and tested at appropriate levels, with gaps stated explicitly.
- New behavior has tests for success, failure, and boundary cases. Bug fixes have a regression test proven to fail before the fix.
- The full relevant suite passes on the release artifact, with no new flakes, skips, or quarantines without owners and dates.
- Performance-sensitive changes have measurements against stated thresholds.
- Contract and schema compatibility are verified for boundary changes.
- Production detection exists for the failure modes that tests cannot fully prevent: an alert with stated threshold and window, owner and on-call route, and runbook, not only a dashboard nobody watches. Canary or feature-flag criteria and the rollback trigger are written before release, and residual risk is accepted explicitly by a named owner.
- Data-protection behavior is tested where it applies: deletion and export propagate to replicas, caches, indexes, analytics, and backups within stated windows, and restore plus rollback or roll-forward have been rehearsed, not only planned.
- The release note or pull request states what was tested, how, and what remains untested, so a reviewer can judge the evidence rather than trust an adjective.

## Output format when reporting

Report in this order: verdict, evidence, gaps, risk. Example shape: what was tested and at what level, commands or suites run with results, failures found and their disposition, areas not covered and why, and the residual risk of releasing. Never write "all tests pass" without saying which tests, on what artifact, and what they do not prove.
