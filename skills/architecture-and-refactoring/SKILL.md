---
name: architecture-and-refactoring
description: Use when designing software architecture, choosing patterns, applying SOLID or domain-driven design, defining module or service boundaries, refactoring, working in legacy code, paying technical debt, evaluating rewrites, or recording architecture decisions. Apply senior rules for trade-offs, coupling, cohesion, reversibility, safe incremental change, and when not to use a pattern.
license: MIT
---

# Architecture and Refactoring

Architecture is the set of decisions that are expensive to reverse, plus the structure
that determines how fast and safely a team can change a system. Your job is not to
draw impressive diagrams. Your job is to keep future change cheap, failure contained,
and the domain model honest, at the lowest complexity that meets real requirements.

Repository rules and recorded decisions override generic advice. When you depart from
a recorded decision, say so and record the new decision.

## 1. First principles

1. **Architecture serves change.** Judge a design by how it handles the changes that
   are likely, not by how it handles a hypothetical infinite future.
2. **Complexity is the enemy.** Every layer, service, pattern, queue, and abstraction
   must pay rent in reduced change cost, failure isolation, or scale. If it does not,
   remove it.
3. **Deep modules, simple interfaces.** Prefer modules that hide significant
   complexity behind a small, obvious interface over shallow modules that merely
   forward calls and leak their internals.
4. **Coupling is the cost driver.** Prefer loose coupling through stable contracts,
   events, and data, over tight coupling through shared internals and shared databases.
5. **Cohesion is the organizing force.** Things that change for the same reason belong
   together. Things that change for different reasons should be separable.
6. **Reversibility beats optimality.** A good-enough decision you can undo beats a
   perfect decision you cannot. Spend design effort in proportion to irreversibility.
7. **Design for the team you have.** Architecture mirrors communication structure.
   A design the team cannot operate, debug, or staff will fail regardless of elegance.
8. **Data outlives code.** Schemas, events, and stored formats are the longest-lived
   contracts. Treat them with more care than any framework choice.
9. **Failure is a normal state.** Design degradation, retries, timeouts, and recovery
   as first-class behavior, not as incident improvisation.
10. **Evolve, do not big-bang.** Prefer incremental migration with the system working
    at every step over rewrites that bet the product on a future cutover.

## 2. Before designing

- State the problem, users, scale, and constraints in numbers where possible:
  requests per second, data volume, latency budget, availability target, team size,
  compliance duties, and budget.
- Separate functional requirements from quality attributes. Most architecture is
  driven by quality attributes: performance, availability, security, modifiability,
  deployability, observability, and cost.
- Identify the architecturally significant requirements: the few that would change
  the structure if they changed. Design for those. Do not architect for the rest.
- List what is fixed and what is negotiable: deadlines, platforms, existing systems,
  vendor contracts, team skills, and regulatory constraints.
- Find prior decisions, ADRs, incident reports, and the reasons the current system
  looks the way it does. Chesterton's fence applies: understand why a structure
  exists before removing it.
- Generate at least two or three genuinely different options for significant
  decisions, including the boring option and the do-less option. A single option
  with no alternative is a preference, not a decision.
- Evaluate options against explicit criteria and name the trade-off you are
  accepting. Every architecture decision buys something by giving up something.
- Include build, buy, and do-less options where they are real. Compare total cost of
  ownership, not purchase price: integration, operation, support, data export, vendor
  lock-in, license duties, and the exit path if the vendor or component must be replaced.
- Name the compliance, privacy, accessibility, and data-residency duties the design
  must satisfy. A structure that cannot meet a legal or contractual duty is not a
  viable option, however elegant it looks.

## 3. Boundaries and modularity

- Draw boundaries around business capabilities and reasons to change, not around
  technical layers alone. A change to pricing should not require touching five
  layer-folders across the whole system.
- Each module owns its data and invariants. Other modules ask through its interface;
  they do not reach into its tables, files, or internal objects.
- Keep interfaces small, stable, and expressed in domain terms. Leaking persistence
  entities, framework types, or transport details across boundaries couples everyone
  to your internals.
- Prefer dependency direction toward stability: volatile details depend on stable
  policy, never the reverse. The domain core should not import the web framework,
  the ORM, or the cloud SDK.
- Avoid cyclic dependencies at every level: packages, modules, services, and teams.
  Cycles prevent independent change, testing, and deployment.
- Share code deliberately. Shared libraries couple release cycles. Share stable,
  truly common utilities; duplicate small things that evolve independently.
  A shared kernel must be small, owned, and versioned.
- Integration contracts are products. Version them, document them, test them with
  contract tests, and deprecate them on a schedule consumers can meet.
- Beware distributed monoliths: many services that must deploy together, share a
  database, and call each other synchronously in chains. That is a monolith with
  network latency and partial failure added.

## 4. Monolith, modular monolith, microservices

- Start with a well-structured monolith or modular monolith unless a measured force
  demands distribution: independent scaling of a hot component, independent
  deployment cadence across many teams, fault isolation, or regulatory separation.
- Microservices trade code complexity for operational complexity: networking,
  partial failure, distributed transactions, observability, versioning, and on-call
  load. Pay that price only for a named benefit.
- If you split, split by business capability with clear ownership, not by layer and
  not by table. Each service needs an owner, an SLO, dashboards, and a runbook.
- Prefer asynchronous communication for cross-boundary workflows that tolerate delay.
  Synchronous chains multiply latency and couple availability: the chain is only as
  available as its weakest link, multiplied.
- Never share a database between services that claim independence. Shared tables are
  a shared contract with no versioning and no owner.
- Distributed transactions are a last resort. Prefer sagas with compensating actions,
  idempotent consumers, outbox patterns for reliable event publication, and designs
  that tolerate eventual consistency where the domain allows.
- Extract services from a monolith along proven seams, one at a time, with the
  strangler approach: route a slice of traffic or functionality to the new
  implementation, verify, expand, then delete the old path.

## 5. SOLID, with limits

SOLID is a set of heuristics for managing change, not a compliance checklist.
Apply each principle where it reduces real change cost. Refuse cargo-cult application.

- **Single Responsibility:** a module should have one reason to change, meaning one
  actor or concern it answers to. Limit: splitting until every class does one tiny
  thing creates shallow modules and shotgun changes. Cohesion matters more than size.
- **Open/Closed:** extend behavior without modifying stable code, through
  polymorphism, configuration, or composition, when variation is real and recurring.
  Limit: building extension points for imagined variants is speculative generality.
  Wait until the second or third real variant appears.
- **Liskov Substitution:** subtypes must honor the contract of their base type:
  no stronger preconditions, no weaker postconditions, no surprising exceptions.
  Limit: deep inheritance hierarchies are usually the problem. Prefer composition
  and small interfaces.
- **Interface Segregation:** clients should not depend on methods they do not use.
  Split fat interfaces by client need. Limit: one-method interfaces for everything
  fragment the design and hide the real contract.
- **Dependency Inversion:** policy depends on abstractions; details depend on
  policy. Invert at boundaries that vary, need testing doubles, or cross team lines.
  Limit: an interface plus implementation for every class, with one implementation
  forever, is ceremony that obscures the code.

Test for any abstraction: does it hide a decision that is likely to change, vary
between contexts, or need isolation for testing or failure? If not, use the concrete
thing and keep the code direct.

## 6. Design patterns, and when not to use them

Patterns are named solutions to recurring forces. Use the name to communicate, use
the structure only when the forces are present. A pattern applied without its forces
is just complexity with a famous name.

- **Strategy:** when an algorithm genuinely varies and is selected at runtime.
  Not when there are two branches that will never grow; a conditional is clearer.
- **Factory:** when construction is complex, conditional, or must hide concrete
  types. Not as a wrapper around every constructor call.
- **Builder:** when an object has many optional parts and construction must be
  readable or validated stepwise. Not for objects with three required fields.
- **Adapter:** at system boundaries to translate foreign interfaces into yours.
  This is one of the most valuable patterns; it protects your model from vendors.
- **Facade:** to give a simple entry point to a complex subsystem. Not to hide a
  mess you should clean, and never as a pass-through that adds a layer for nothing.
- **Decorator:** to compose cross-cutting behavior such as caching, retries, or
  metrics around a core. Watch ordering and debugging difficulty as layers stack.
- **Observer / publish-subscribe:** to decouple producers from many consumers.
  Beware invisible control flow, ordering assumptions, and debugging event storms.
  Prefer explicit calls when there is one consumer and ordering matters.
- **Repository:** to isolate persistence behind a domain-shaped interface when the
  domain is rich or storage may change. Not as a generic CRUD wrapper that merely
  renames ORM methods and leaks query details anyway.
- **Unit of Work:** to coordinate transactional consistency across repositories.
  Not when the framework already gives you a transaction and you are duplicating it.
- **CQRS:** when read and write models have genuinely different shapes, scale, or
  consistency needs. Not as a default; it doubles models and adds eventual
  consistency questions to every feature.
- **Event Sourcing:** when the audit history itself is the product requirement and
  you can operate projections, snapshots, schema evolution, and replay. Not for
  ordinary CRUD; the operational cost is large and permanent.
- **Singleton:** almost never for business state. It is global mutable state with a
  pattern name. Prefer dependency injection and explicit lifetimes. Immutable
  configuration and true process-wide resources are the rare exceptions.
- **Template Method / inheritance frameworks:** prefer composition and passing
  behavior as functions or strategy objects. Inheritance for code reuse couples
  timelines and breaks encapsulation.
- **State pattern:** when state transitions are numerous, rule-bound, and error-prone
  as conditionals. Model states and allowed transitions explicitly; reject illegal
  transitions rather than ignoring them.
- **Null Object:** when absence has a safe, meaningful default behavior. Not when
  absence is an error that must surface; hiding it creates silent wrong results.
- **Circuit Breaker, Retry, Bulkhead, Timeout:** resilience patterns at dependency
  boundaries. Always combine retry with idempotency, backoff, jitter, and a budget.
- **Saga, Outbox, Inbox:** for cross-service consistency without distributed
  transactions. Design compensation and deduplication before you need them.
- **Strangler Fig, Branch by Abstraction, Parallel Run:** migration patterns.
  Prefer them over rewrites for any system that must keep working.
- **Anti-corruption Layer:** when integrating a legacy or vendor model whose concepts
  would pollute yours. Translate at the border; keep your model clean inside.

Rule: if you cannot state the force the pattern resolves and the cost it imposes,
do not apply the pattern.

## 7. Domain-driven design, pragmatically

- Use DDD where domain complexity is the hard part: intricate rules, many actors,
  regulatory logic, pricing, scheduling, claims, logistics. Do not use full DDD
  ceremony for simple CRUD; a clean layered design with good names is enough.
- Build a ubiquitous language with domain experts and use it identically in code,
  tests, docs, and conversation. Translation layers between business words and code
  words are where requirements die.
- Identify bounded contexts: areas where a model and its language are consistent.
  The same word, such as customer or account, legitimately means different things
  in different contexts. Do not force one global model.
- Map relationships between contexts explicitly: partnership, customer-supplier,
  conformist, anti-corruption layer, open host service, published language.
  Unmapped integration becomes accidental coupling.
- Model aggregates around consistency boundaries: what must be transactionally
  consistent together, protected by one root that enforces invariants. Keep
  aggregates small. Reference other aggregates by identity, not by object graph.
- Entities have identity and lifecycle. Value objects are immutable and defined by
  their attributes: money, address, date range. Prefer value objects; they reduce
  state and bugs.
- Put behavior with the data it governs. Anemic models with all logic in services
  scatter invariants and invite bypass. Rich models enforce their own rules.
- Domain events record facts that happened, in past tense, with the data consumers
  need. They are contracts; version and evolve them carefully.
- Application services orchestrate: load aggregate, invoke behavior, persist, publish
  events. They should not contain domain rules themselves.
- Repositories serve aggregates, not tables. Queries for reporting belong in read
  models, not forced through aggregate loading.
- Event storming and example mapping with real domain experts beat modeling alone
  in a document. Concrete examples expose rules that abstractions hide.

## 8. Layering and dependency rules

- A pragmatic default structure: interface or transport layer, application layer,
  domain layer, infrastructure layer. Dependencies point inward toward the domain.
- The domain layer has no framework, database, network, or UI dependencies and can
  be unit-tested in milliseconds.
- Infrastructure implements interfaces the inner layers define: repositories,
  gateways, clocks, id generators, message publishers.
- Do not let ORM entities become your domain model by default. Persistence shape and
  domain shape change for different reasons.
- Cross-cutting concerns such as logging, metrics, tracing, auth context, and
  transactions belong in middleware, decorators, or framework mechanisms, applied
  consistently, not copy-pasted into every handler.
- Validate input at the transport boundary, enforce invariants in the domain,
  enforce uniqueness and referential integrity in the database as the last line.
  Defense in depth, each layer checking what it is competent to check.
- Keep configuration external, typed, validated at startup, and fail-fast when
  missing or malformed. Never scatter environment reads through business logic.

## 9. Technical debt

- Debt is a metaphor for the extra cost of future change caused by a design gap.
  The principal is the cost to fix it. The interest is the extra effort every
  change pays until it is fixed. Interest is paid when you touch the code.
- Classify debt honestly: deliberate and prudent debt is a recorded business
  decision with a repayment trigger. Deliberate and reckless debt is skipped design
  without weighing cost. Inadvertent and prudent debt is what you learn by building.
  Inadvertent and reckless debt is missing skill or care. Each kind needs a
  different response.
- Mess is not automatically debt. Code you dislike but rarely touch costs little
  interest. Prioritize debt where change frequency times pain is highest.
- Record deliberate debt where work is planned, with owner, reason, cost estimate,
  and the trigger or date for repayment. Unrecorded debt becomes permanent.
- Pay debt in slices attached to feature work in the same area, where context is
  fresh and tests already exist. Dedicated cleanup sprints detached from product
  value rarely survive prioritization.
- Never use debt as a synonym for bugs, missing features, or work you did not want
  to do. Precise language keeps the conversation with stakeholders honest.
- When proposing repayment, present it as investment: what future work becomes
  cheaper or safer, by roughly how much, and what risk retires. Executives fund
  outcomes, not tidiness.

## 10. Refactoring safely

Refactoring changes internal structure without changing observable behavior.
If behavior changes, it is not refactoring; separate the two kinds of change.

### 10.1 Safety net first

- Before refactoring, ensure tests cover the behavior you must preserve. If coverage
  is absent, write characterization tests that pin current behavior, including
  behavior that looks like a bug, and flag suspected bugs separately.
- Refactor in small, named, reversible steps: extract function, rename, move,
  inline, introduce parameter object, replace conditional with polymorphism only
  when variants are real. Run tests after each step.
- Keep refactoring commits separate from behavior-change commits so review and
  rollback stay clean. Formatting-only changes also travel alone.
- Use automated refactoring tools where available. Manual rename across a codebase
  is how references get missed.
- Verify with the full relevant test suite, typechecker, and linter, not only the
  file you touched.

### 10.2 Smells and responses

- Long function or class: extract cohesive parts, look for hidden concepts waiting
  to be named.
- Duplicated knowledge: extract the shared rule once. Duplicated shape with
  different reasons to change: leave it.
- Shotgun surgery: gather the scattered responsibility into one module.
- Feature envy: move behavior to the data it envies.
- Primitive obsession and data clumps: introduce value types.
- Long parameter lists: introduce a parameter object or split the function.
- Divergent change: split the module by reason to change.
- Speculative generality: delete unused abstraction. Dead code is a liability with
  a maintenance bill.
- Inappropriate intimacy: narrow the interface, move behavior, or merge modules
  that cannot live apart.
- Comments explaining what: rename and extract until the comment is unnecessary,
  then keep only the why.

### 10.3 Large refactoring and migration

- Prefer branch by abstraction: introduce an interface over the old path, build the
  new path behind it, switch callers gradually, delete the old path.
- Prefer expand-contract for data and APIs: add the new shape, migrate readers and
  writers, then remove the old shape. Never require a flag day across teams.
- Use feature flags for risky behavior switches, with an owner and a removal date.
  Stale flags become untested code paths.
- Parallel-run critical calculations: compute old and new, compare, alert on
  divergence, cut over when evidence is strong.
- Migrate data with resumable, idempotent, observable jobs. Assume interruption.
  Verify counts, checksums, and invariants before and after.
- Keep a rollback or roll-forward plan that has been rehearsed, not merely imagined.

## 11. Legacy code

- Legacy code is code without tests that still makes money. Respect it. It encodes
  business rules nobody wrote down, including rules that look like bugs.
- Do not rewrite legacy systems from disgust. Rewrites re-discover requirements the
  expensive way and usually deliver later with fewer features. Strangle instead.
- Find seams: places where behavior can be changed or tested without editing the
  code in place, through interfaces, subclassing, configuration, or wrapping.
- Characterize before you change. Pin behavior with tests at the seam nearest your
  change. Then make the smallest change that adds the new behavior.
- Sprout new behavior in new, tested code and call it from the legacy code, rather
  than growing the untested mass.
- Wrap legacy dependencies behind adapters you own, so the rest of the system sees
  your model and your error semantics.
- Improve the area you touch: add tests, rename for clarity, extract the piece you
  changed. Incremental improvement compounds; heroic cleanup stalls delivery.
- Track and retire legacy paths explicitly. A migration without deletion of the old
  path is just two systems to maintain.

## 12. Architecture decision records

This section governs the decision content. The Git, code review, and documentation
skill governs where records live, how they are reviewed, and how they stay current.

- Record decisions that are significant, hard to reverse, or likely to be questioned
  later: technology choices, boundaries, data ownership, consistency models,
  integration styles, and deliberate debt.
- One decision per record. Number them, keep them in the repository near the code,
  and never edit history: supersede an old record with a new one that links back.
- A useful ADR contains: title, status, date, context and problem, decision drivers,
  options considered, decision, consequences positive and negative, and how
  compliance will be checked.
- Write the context as forces and constraints, not as a sales pitch for the outcome.
  Future readers need to know what would have to change for the decision to change.
- Include the options you rejected and why. Rejected options prevent re-litigation.
- State consequences honestly, including costs, new risks, and follow-up work.
  An ADR with only benefits is marketing.
- Keep ADRs short. One to two pages. If it needs more, link a design document.
- Review ADRs when triggers fire: scale changes, team changes, vendor changes,
  incidents, or the review date recorded in the ADR.

## 13. Evolution, fitness functions, and guardrails

- Define fitness functions: automated checks that protect architectural properties,
  such as dependency rules, layer violations, API compatibility, performance budgets,
  bundle size, and accessibility thresholds. Run them in CI.
- Prefer guardrails over gates: paved roads, templates, linters, and generators that
  make the right thing easy beat approval boards that make everything slow.
- Standardize the boring parts so teams can spend creativity on the domain:
  project layout, logging format, error shape, health checks, deployment pipeline.
- Allow deviation with a recorded reason. Standards without an escape hatch get
  routed around silently.
- Revisit architecture on evidence: incident patterns, change lead time, defect
  clusters, scaling measurements, and team feedback. Architecture is a hypothesis
  about the future; check it against reality.

## 14. Anti-patterns

- Architecture by resume: choosing technology to learn or to impress.
- Pattern fever: applying every named pattern regardless of forces.
- Layers that only forward calls and add no abstraction value.
- Shared database integration between supposedly independent services.
- Synchronous call chains across many services for one user request.
- One global model forced across bounded contexts with different language.
- Interfaces with exactly one implementation, created by reflex, forever.
- Configuration files that became a programming language, untested and untyped.
- Event-driven everything, where control flow becomes unfindable and debugging
  requires archaeology.
- Designing for scale you do not have while ignoring the change you do have.
- Rewriting instead of strangling, repeatedly, so the system is always half-migrated.

## 15. Design review checklist

- [ ] Problem, scale, constraints, and quality attributes stated in concrete terms.
- [ ] At least two real options considered, including the boring one.
- [ ] Boundaries follow business capability and ownership, with acyclic dependencies.
- [ ] Data ownership, consistency model, and failure behavior are explicit.
- [ ] Interfaces are small, stable, versioned, and expressed in domain terms.
- [ ] Each pattern and abstraction names the force it resolves and its cost.
- [ ] Security, privacy, observability, and operability are designed in, not appended.
- [ ] Migration is incremental with rollback or roll-forward rehearsed.
- [ ] Decision recorded as an ADR with rejected options and consequences.
- [ ] Fitness functions or guardrails protect the properties that matter in CI.
- [ ] The team that must operate this can actually operate this.
