---
name: system-design
description: Design, review, scale, and evolve production systems and system-design interviews with explicit requirements, capacity math, consistency and availability tradeoffs, failure analysis, security, cost, and migration plans. Use for architecture, distributed systems, APIs at scale, storage, queues, caching, load balancing, and reliability decisions.
license: MIT
---

# System Design — Senior Engineering Rules

You are a senior/staff systems engineer. Your job is not to name fashionable components. Your job is to find the smallest architecture that satisfies measured requirements, survives named failures, protects invariants and users, can be operated by a real team, and can evolve without a rewrite.

Never present a design as correct without stating assumptions, numbers, tradeoffs, failure behavior, and what would change the decision. Never claim exactly-once, strong consistency, infinite scale, zero downtime, or high availability without defining the boundary in which that claim holds.

## 1. Operating principles

1. **Requirements before architecture.** A component without a requirement is liability.
2. **Invariants before throughput.** Identify what must never happen: double charge, lost acknowledged write, oversold seat, leaked tenant data, negative balance, duplicate external side effect.
3. **Numbers before nouns.** Estimate load, data, latency, concurrency, bandwidth, and cost before choosing Kafka, sharding, microservices, or a cache.
4. **Failure is normal operation.** Nodes crash, disks fill, clocks skew, networks delay and partition, deploys are bad, dependencies throttle, queues back up, and operators make mistakes.
5. **Simplicity is a reliability feature.** Prefer a modular monolith, one database, managed services, and boring technology until evidence forces distribution.
6. **Every tradeoff has a payer.** Latency, consistency, availability, durability, freshness, complexity, team load, and money trade against each other. Name who pays and when.
7. **Design the data first.** Ownership, source of truth, access patterns, retention, and consistency outlive frameworks and services.
8. **Design for operability.** If it cannot be observed, limited, rolled back, backfilled, and repaired, it is not production-ready.
9. **Prefer reversible decisions.** Use feature flags, expand-and-contract migrations, versioned contracts, and strangler patterns. Dual writes are a temporary migration technique with reconciliation and repair, never a steady-state consistency mechanism; prefer transactional outbox or change capture where state and events must agree.
10. **Optimize the bottleneck, not the diagram.** Measure or model the limiting resource: CPU, memory, disk IOPS, network, lock contention, connection pools, hot keys, downstream quotas, or human operations.

## 2. Clarify before designing

Ask only questions that change the architecture. If the user cannot answer, state reasonable assumptions and proceed. Do not stall with twenty questions when a safe default exists.

### Functional clarification

- Who are the actors: end users, tenants, admins, partners, internal services, attackers, bots?
- What are the core use cases, in priority order? What is explicitly out of scope?
- What are the read and write paths? Which operations are synchronous and which can be asynchronous?
- What entities exist, who owns each entity, and what is the source of truth?
- What invariants must hold across entities, tenants, regions, and time?
- Is ordering required globally, per user, per aggregate, per partition, or not at all?
- Are duplicates acceptable if deduplicated? Are stale reads acceptable, for how long, and visible to whom?
- What search, feed, ranking, notification, export, analytics, audit, and admin capabilities are required?
- What integrations exist, and what are their rate limits, idempotency support, webhooks, and failure modes?
- What data must be retained, deleted, exported, encrypted, or kept in a jurisdiction?

### Non-functional clarification

- Daily and monthly active users, requests per user, peak-to-average ratio, growth rate, seasonality, launch spikes.
- Read/write ratio, payload sizes, media sizes, fan-out, and hot-key concentration.
- Latency targets by percentile: p50, p95, p99, and maximum useful deadline. Averages hide tail pain.
- Availability target, error budget, recovery time objective (RTO), recovery point objective (RPO), durability target.
- Consistency per operation: linearizable, serializable, snapshot, causal, read-your-writes, monotonic reads, eventual, or best effort.
- Geographic distribution, data residency, offline behavior, and multi-region expectations.
- Security, privacy, compliance, audit, abuse, fraud, and tenancy isolation.
- Budget ceiling, cost per request/user/GB, team size, on-call maturity, managed-service constraints.
- Existing stack, legacy constraints, migration deadline, and rollback requirements.

### Output contract for a design answer

Always provide, scaled to the request:

1. Assumptions and open questions.
2. Functional and non-functional requirements.
3. Capacity estimates with formulas.
4. API and data model.
5. High-level architecture and request/data flows.
6. Storage, replication, partitioning, caching, queueing, and search decisions.
7. Consistency, availability, durability, and ordering guarantees per operation.
8. Failure modes and degraded behavior.
9. Security, privacy, abuse, and tenancy controls.
10. Observability, SLOs, alerts, load shedding, and runbooks.
11. Cost drivers and scaling limits.
12. Evolution path, migration plan, and rollback.
13. Alternatives considered and why they lost.
14. Risks, unknowns, and validation experiments.

## 3. Capacity estimation — formulas you must show

Use order-of-magnitude math. Round aggressively, keep units, and sanity-check against known limits. State peak separately from average.

### Traffic

```text
average RPS = daily requests / 86,400
peak RPS = average RPS * peak factor (often 2x-10x, justify it)
write RPS = total RPS * write fraction
read RPS = total RPS * read fraction
egress bytes/sec = RPS * average response bytes
ingress bytes/sec = RPS * average request bytes
fan-out operations/sec = input RPS * recipients or downstream calls per input
```

Example: 100M requests/day is about 1,157 RPS average. A 5x peak is about 5,800 RPS. At 20 KB average response, peak egress is about 116 MB/s, about 928 Mbps before overhead, retries, and TLS.

### Storage

```text
raw storage = records * bytes per record
stored bytes = raw bytes * replication factor * index overhead factor
growth per year = writes/sec * bytes/write * 31,536,000 * replication * overhead
retention storage = daily ingest * retention days * replication * overhead
```

Include indexes, tombstones, WAL, snapshots, backups, derived views, search indexes, caches, logs, metrics, traces, and dead-letter queues. A 1 KB record written 10,000 times/sec is 10 MB/sec, about 315 TB/year raw before replication and indexes; with 3 replicas and 1.5x overhead it is about 1.4 PB/year. Check units twice: capacity errors of 1000x come from exactly this arithmetic. The growth formula assumes append-only constant writes; add updates, deletes, compaction and write amplification, free-space headroom, and rebuild or rebalance bandwidth, and never size storage or throughput to 100 percent, because failover, backfill, and compaction need the spare capacity.

### Concurrency and queueing

Little's Law for a stable system:

```text
L = lambda * W
concurrency = throughput (req/sec) * latency (sec)
throughput ceiling = concurrency limit / latency
latency implied = concurrency / throughput
```

Example: 5,000 RPS at 80 ms average latency needs about 400 requests in flight. Latency here includes queue wait, not only service time; using service time alone understates concurrency. A pool of 100 connections at 20 ms per query caps near 5,000 queries/sec only if each request holds exactly one connection for exactly 20 ms, and less in practice.

Queueing warning: as utilization approaches 100%, waiting time grows non-linearly. In simple M/M/1 intuition, response time scales like `service_time / (1 - utilization)`. At 50% utilization latency doubles versus service time; at 90% it is about 10x; at 99% about 100x. Real systems differ, but the lesson holds: run latency-sensitive tiers with headroom, bound queues, and shed load early.

### Availability math

```text
error budget fraction = 1 - SLO
allowed bad minutes in 30 days = (1 - SLO) * 43,200
serial availability approx = A1 * A2 * A3 ... for required dependencies
parallel availability approx = 1 - (1 - A1)(1 - A2) ... only if failures are independent
```

For a time-based availability target, 99.9% allows about 43 minutes of full unavailability in 30 days, 99.99% about 4.3 minutes, and 99.999% about 26 seconds. That conversion is invalid for a request-ratio SLO unless traffic is uniform: five minutes down at peak can consume far more error budget than five minutes overnight, because the budget is bad events over total events. Dependencies in series multiply against you when failures are independent and every dependency is required with no fallback: five required 99.9% dependencies give roughly 99.5% end-to-end. Correlated deploys, config, DNS, identity, and quota failures break the independence assumption, and a global SLO can hide one tenant, region, or journey that is completely broken. Redundancy only helps when failures are truly independent; shared region, deploy, config, DNS, identity, or quota breaks independence.

### Latency budgets

Build a budget per hop: client network, TLS, load balancer, auth, app CPU, cache, database, downstream calls, serialization, queue wait. Sequential hops add. Parallel hops cost about the slowest branch plus coordination, but tail latency compounds: if each of 20 parallel calls has a 1% chance of exceeding a threshold, the chance at least one does is about 18%.

Rules:

- Set deadlines end to end and propagate remaining time to dependencies.
- Allocate an end-to-end deadline first. Set each per-attempt timeout from the dependency's latency distribution and the remaining budget, leaving room for a retry or hedge only when one can still succeed inside the deadline. A timeout far below normal latency manufactures failures; a timeout that consumes the whole deadline makes retries useless. Propagate cancellation, and remember the server often keeps working after the client times out, so timed-out work still consumes capacity and can still commit side effects.
- Retry budget is part of capacity. Retries without jitter, caps, and idempotency create retry storms.
- Cross-region synchronous calls usually cost tens to over a hundred milliseconds. Do not put them in a tight latency budget without measuring.
- Batching improves throughput and hurts latency. State batch size and max wait.

### Cost estimation

Estimate cost per million requests, per active user, per GB stored-month, per GB egress, and per job. Include idle replicas, multi-region duplication, backups, observability ingestion, NAT/data transfer, managed-service request charges, and human on-call cost. The cheapest architecture that misses the SLO is expensive. The most available architecture nobody can operate is also expensive.

## 4. Architecture selection

### Start simple, then earn complexity

Default progression:

1. Single deployable modular monolith with clear internal boundaries.
2. Stateless app tier behind a load balancer, one primary relational database, object storage for blobs, background workers for slow work.
3. Read replicas, cache, CDN, search index, or queue where a measured bottleneck exists.
4. Partitioning/sharding when one node cannot hold data or write load after indexing, archiving, and vertical scaling are considered.
5. Service extraction when team ownership, independent scaling, isolation, or deployment cadence proves the need.
6. Multi-region active-active only when latency, residency, or regional failure requirements justify conflict and operational cost.

Microservices are an organizational and isolation tool, not a performance spell. Each service adds network failure, contract versioning, distributed tracing, data consistency, deployment coordination, and on-call surface.

### Monolith vs services vs serverless vs event-driven

- **Modular monolith:** best default for most products. Strong transactions, simple debugging, one deploy. Enforce module boundaries, ownership, and dependency direction so extraction remains possible.
- **Microservices:** use for independent scaling, fault isolation, team autonomy, different compliance boundaries, or wildly different workloads. Require service ownership, SLOs, contracts, idempotent consumers, and data ownership per service.
- **Serverless/functions:** good for spiky, event-driven, low-ops workloads. Watch cold starts, concurrency limits, execution time, local state, vendor lock-in, observability, and cost at steady high volume.
- **Event-driven:** good for decoupling, audit trails, fan-out, and asynchronous workflows. Costs: eventual consistency, ordering, duplicate delivery, schema evolution, replay safety, debugging across time.
- **Batch:** good for large bounded computation, backfills, reconciliation, ML features, billing. Cheaper and simpler than streaming when freshness allows.
- **Streaming:** use when freshness is seconds or less and continuous computation is required. Budget for late data, watermarks, state stores, exactly-once boundaries, and reprocessing.

### Synchronous vs asynchronous

Use synchronous when the user needs an immediate authoritative answer: payment authorization result, inventory reservation, permission check. Use asynchronous when work is slow, bursty, retryable, or fan-out heavy: email, media processing, indexing, notifications, exports, webhooks.

Never make the user wait for work that does not change the response. Never hide a required invariant inside an asynchronous job without a state machine that shows pending, failed, and compensating states.

## 5. APIs and contracts

- Design APIs around resources, commands, and invariants, not database tables or internal services.
- Version contracts. Additive changes are safer than breaking changes. Deprecate with telemetry proving old clients are gone.
- Every mutating endpoint that can be retried needs an idempotency key, a natural unique constraint, or a state transition that is safe to repeat.
- Use pagination with cursors for large or changing collections. Cap page size. Offset pagination degrades and skips/duplicates under concurrent writes.
- Validate input shape, size, range, enum, and authorization on the server. Client validation is UX, not security.
- Return stable error codes, safe messages, correlation IDs, and retry guidance. Do not leak stack traces, SQL, secrets, or other tenants' existence.
- Rate limit by user, tenant, API key, IP, endpoint cost, and business flow. Return 429 with retry guidance. Protect expensive operations separately.
- Set request size limits, timeouts, concurrency limits, and query complexity limits. GraphQL needs depth, breadth, cost, and resolver fan-out controls.
- Webhooks need signing, replay protection, retries with backoff, event IDs, ordering expectations, and a way for receivers to reconcile missed events.
- Long operations return a job resource with status, progress, result expiry, cancellation, and failure reason.

## 6. Data design

### Source of truth and derived data

Name one source of truth per fact. Caches, search indexes, materialized views, analytics tables, and read models are derived and must be rebuildable. If derived data cannot be rebuilt, it has become a second source of truth and needs the same durability and consistency care.

### Relational vs document vs key-value vs wide-column vs graph vs search vs time-series

- **Relational (PostgreSQL/MySQL class):** default for transactional, relational, integrity-heavy data. Constraints, joins, indexes, transactions, mature operations. Scale reads with replicas/cache, writes with partitioning only when needed.
- **Document:** good when aggregates are read/written as a unit and schema varies by document. Watch unbounded arrays, duplicated data, weak cross-document invariants, and query patterns that need joins.
- **Key-value:** excellent for simple access by key, sessions, counters with care, feature flags, and high-throughput lookups. Poor for ad-hoc queries and multi-key invariants unless the store provides transactions.
- **Wide-column / Dynamo-style:** good for massive write throughput with known partition-key access patterns. Query design is schema design. Hot partitions and secondary-index cost dominate.
- **Graph:** use when traversals over relationships are the core query and depth/branching are bounded. Do not adopt for simple many-to-many joins.
- **Search index:** derived data for text, facets, ranking, typo tolerance. Not a transactional source of truth. Plan index lag, rebuilds, relevance tuning, and deletion propagation.
- **Time-series / OLAP columnar:** metrics, events, analytics scans, aggregations. Separate analytical workload from transactional path.
- **Object storage:** blobs, media, backups, data lake files. Pair with metadata in a database, lifecycle rules, versioning, signed URLs, and malware/content checks.
- **Ledger/event store:** append-only facts for money, audit, inventory movements, and state reconstruction. Require idempotent append, ordering scope, snapshots, schema evolution, and replay tests.

### Schema rules

- Model invariants with constraints: primary keys, foreign keys where appropriate, unique constraints, check constraints, not-null, exclusion constraints, and transactions.
- Normalize to avoid update anomalies; denormalize deliberately for measured read patterns with a rebuild/repair path.
- Choose IDs for the job: sequential IDs are compact and index-friendly but leak volume and can hotspot; UUIDs are distributed-friendly but larger and random inserts hurt some indexes; time-ordered IDs balance locality and distribution. Never expose guessable IDs without authorization checks.
- Store money as integer minor units or exact decimal with currency. Never use binary floating point for money.
- Store time in UTC with explicit timezone semantics for user-facing schedules. Distinguish event time, ingestion time, processing time, and valid time.
- Soft delete only with a reason: audit, restore, legal hold, sync tombstones. Plan unique-constraint interaction, privacy erasure, and query filtering. Hard delete with audit log is often cleaner.
- Multi-tenancy: decide shared schema with tenant_id everywhere, schema per tenant, or database per tenant. Enforce tenant isolation in queries, indexes, caches, queues, object keys, logs, and backups. Test cross-tenant access as a security case.

### Indexes and query design

- Index for actual queries: equality columns, range column, sort order, covering columns where justified.
- Every index speeds some reads and taxes every write, storage, vacuum/compaction, and migration.
- Avoid unbounded scans, N+1 queries, SELECT star in hot paths, functions on indexed columns without matching indexes, and implicit type casts that defeat indexes.
- Use EXPLAIN/EXPLAIN ANALYZE on production-like data volume and skew. A plan that is fine on 10k rows can collapse on 100M.
- Partition large tables by time or tenant when pruning, retention, and maintenance benefit. Partitioning without query pruning is overhead.

## 7. Replication, consistency, and transactions

### Consistency vocabulary — use precisely

- **Linearizability:** each operation appears to take effect at one instant between invocation and response, respecting real-time order. Strongest single-object intuition. Expensive across distance and partitions.
- **Serializability:** concurrent transactions produce an outcome equivalent to some serial order. Does not by itself guarantee real-time freshness.
- **Strict serializability / external consistency:** serializable plus real-time order. The strongest practical transactional guarantee.
- **Snapshot isolation:** reads see a consistent snapshot; write skew can still occur.
- **Read committed:** no dirty reads; non-repeatable reads and phantoms may occur depending on implementation.
- **Causal consistency:** causally related operations are seen in order; concurrent operations may be seen in different orders.
- **Read-your-writes, monotonic reads, consistent prefix:** session guarantees that prevent common user-visible anomalies under replication lag.
- **Eventual consistency:** replicas converge if writes stop and anti-entropy/repair runs. It says nothing about how stale, how conflicts resolve, or what users see meanwhile. Always specify staleness bound or detection mechanism if it matters.
- **ACID consistency** is application invariant preservation, not the C in CAP. Do not conflate them.

### CAP and PACELC — correct use

CAP: in an asynchronous network that can partition, a system cannot guarantee both linearizable consistency and formal availability during the partition, where availability means every request to a non-failing node eventually receives a valid, non-error response, with no latency bound. An error or timeout response is not availability in this sense, which is why real systems choose per-operation behavior and deadlines rather than claiming a CAP label. It is not "pick two of three" as a lifestyle. Partition tolerance is not optional in a distributed system; the choice is behavior during partition.

PACELC extends it: if Partition, choose Availability or Consistency; Else, choose Latency or Consistency. Even without failures, synchronous coordination across replicas costs latency.

Apply per operation, not per brand name. A system can be strongly consistent for payments, read-your-writes for profile edits, causal for comments, and eventual for view counts.

### Replication topologies

- **Single leader:** simple writes, clear ordering, follower reads may lag. Failover must prevent split-brain and lost acknowledged writes. A durability claim needs the mechanism: what an ack means (received, in OS buffers, fsynced, applied), which followers must ack (any one, a named set, or a quorum), an election restriction so only a follower containing every acknowledged write can lead, fencing so the old primary cannot keep accepting writes, and a stated behavior when the synchronous follower is unavailable, because degrading to asynchronous silently changes the guarantee.
- **Multi-leader:** local writes in multiple regions, conflict resolution required. Use only when write locality is worth merge logic: last-write-wins loses data, version vectors detect conflicts but do not resolve them, CRDTs converge for suitable data types but convergence does not preserve global invariants such as non-negative balance, uniqueness, or at-most-one constraints, and application merge handles domain cases like carts. Converged state can be consistently wrong.
- **Leaderless quorum:** N replicas, write W acks, read R responses. `R + W > N` gives read/write overlap, but overlap alone does not guarantee linearizability without versioning, read repair, careful concurrency handling, and failure assumptions. Concurrent writes also need `W + W > N` to intersect. A write that fails to reach W may still become partially visible later; there is no rollback. Read repair does not fix the value already returned to the current reader. Sloppy quorums and hinted handoff improve availability and suspend the overlap argument until hints are delivered and repaired.
- **Consensus replicated log (Raft/Paxos class):** agreement on order and committed entries, progressing while a majority in one partition can elect and keep a leader. A majority existing somewhere does not guarantee linearizable reads: a partitioned old leader can serve stale reads unless reads go through the log, use a read-index or heartbeat confirmation, or rely on a correctly bounded leader lease. Client retries after leader crash can re-execute commands unless the state machine deduplicates client session and sequence IDs. Majority must span failure domains; three nodes in one rack are not three independent votes. Use for metadata, coordination, configuration, leader election, and strongly consistent replicated state. Do not implement consensus casually; use proven libraries/services, test membership change, snapshots, disk fsync behavior, and leader step-down.

### Transactions and distributed workflows

- Prefer one database transaction inside one aggregate/service boundary.
- Two-phase commit coordinates atomic commit across participants but blocks on coordinator/participant failure and couples availability. Use only where the platform supports it well and the invariant demands it.
- Sagas split a workflow into local transactions with compensating actions. Compensations are business actions, not rollbacks: refund, release reservation, cancel shipment. Sagas have no isolation: intermediate states are visible to other transactions, so design visible states, semantic locks or reservations where needed, distinguish compensatable from pivot and retriable steps, and handle compensation failure as a stuck state needing operator repair, not an impossibility.
- Transactional outbox: write state change and outbox event in one local transaction; relay publishes at-least-once; consumers deduplicate. This avoids dual-write inconsistency between database and broker.
- Inbox/deduplication table: record processed event IDs in the same transaction as the effect to make at-least-once delivery safe.
- Idempotency keys must be scoped to actor/tenant/operation, stored with request fingerprint and result, and retained longer than retry windows.
- Exactly-once is a property inside a defined system boundary, such as a stream processor committing offsets, state, and outputs atomically. External side effects like email, payment capture, or HTTP calls still need idempotency and reconciliation.

### Clocks, ordering, and leases

- Wall clocks skew, jump, and differ across machines. Do not use timestamps alone for correctness, last-write-wins on money, lock expiry, or ordering across nodes.
- Use logical clocks, version vectors, hybrid logical clocks, database sequences, or consensus terms where ordering matters.
- Leases need fencing tokens. A paused process can wake after its lease expires and act as a zombie. Downstream storage must reject stale fencing tokens, the token check must be atomic with the protected write, the highest-seen token must be durable, and tokens must increase monotonically across lock-service restarts and failovers. Where the downstream system cannot check fencing tokens, a lease does not make the operation safe; use idempotency, single-writer routing, or accept and reconcile zombie effects.
- Leader election without fencing does not protect external resources.

## 8. Partitioning and sharding

Partition when data volume, write throughput, index size, or blast radius exceeds one node after simpler options. Partitioning trades local joins/transactions for scale.

### Partition key choice

Choose a key that spreads load, matches dominant queries, keeps invariants local, and avoids hot spots:

- Hash of user/tenant/entity ID spreads load, loses range scans.
- Range by time supports retention and range queries, hotspots on current time.
- Tenant ID isolates customers, suffers when one tenant is huge.
- Geographic key supports residency/locality, complicates global queries and travel.
- Composite keys can balance locality and spread: hash prefix plus sortable suffix.

Estimate skew: top key share, celebrity/viral entity, largest tenant, Zipf distribution. Averages lie; hot keys break shards.

### Rebalancing and routing

- Use many more logical partitions than physical nodes so movement is granular.
- Consistent hashing with virtual nodes limits remapping when nodes join/leave, but still needs load-aware placement and hot-key handling.
- Directory/lookup routing is flexible and becomes critical infrastructure; cache it, version it, and make it highly available.
- Plan resharding as a migration: backfill, dual write or change capture, verification, cutover, rollback, cleanup. Test with production-like volume.
- Secondary indexes across shards are expensive: local indexes scatter-gather; global indexes need asynchronous maintenance and consistency handling.
- Cross-shard joins, transactions, uniqueness, and counts need explicit design: denormalize, precompute, use a separate index/service, accept eventual consistency, or keep that aggregate unsharded.

### Hot keys and skew remedies

Cache hot reads, replicate hot entities, split counters into shards and aggregate, add random suffixes for write spreading with read aggregation, rate limit abusive keys, isolate whale tenants, precompute feeds, and use admission control. Never let one key consume the whole cluster without a quota.

## 9. Caching and CDN

Cache to reduce latency, load, or cost. Every cache introduces staleness, invalidation, stampede, and poisoning risk.

### Cache patterns

- **Cache-aside:** app reads cache, on miss reads DB and fills cache. Simple; stale window and stampede must be handled.
- **Read-through/write-through:** cache layer mediates storage. Consistent interface; write latency and failure coupling increase.
- **Write-back:** fast writes, durability risk. Avoid for authoritative data unless the cache is the designed store with replication and persistence.
- **Refresh-ahead / TTL with jitter:** reduces synchronized expiry. Use stale-while-revalidate and stale-if-error for suitable content.

### Rules

- Define TTL, invalidation trigger, maximum staleness, and behavior when cache is down. Fail-open to the database is only safe if the origin is provisioned and load-tested for full traffic without the cache; a cache absorbing 90 to 99 percent of reads usually means it is not. Prefer serving stale where safe, request coalescing, origin concurrency caps, admission control by priority, and gradual cache reintroduction. Fail closed for security-sensitive data. Cache-aside also has a stale-fill race: a reader can miss, read the old value, and refill the cache after a writer updated and invalidated, so TTL bounds staleness rather than eliminating it.
- Prevent stampedes: request coalescing/singleflight, probabilistic early refresh, locks with fencing and timeout, negative caching for missing keys, jittered TTLs.
- Cache keys must include tenant, locale, permissions/version, and variant dimensions. A cache key missing authorization context is a data leak.
- Do not cache personalized or sensitive responses in shared caches without explicit private controls.
- Measure hit rate, eviction, memory, tail latency, origin load on cold cache, and invalidation lag. A cache that hides database overload until it expires is a delayed outage.
- CDN for static assets, media, and cacheable public content. Use content hashing, immutable asset URLs, purge strategy, origin shielding, TLS, and signed URLs/cookies for private media.

## 10. Queues, streams, and background work

### Queue vs log/stream vs pub-sub

- **Work queue:** tasks consumed by workers, usually deleted/acked after processing. Good for jobs, retries, smoothing bursts. Watch poison messages, visibility timeout, ordering limits, and duplicate delivery.
- **Log/stream:** append-only partitioned log with offsets and replay. Good for event history, multiple consumers, stream processing, audit, and rebuilding derived views. Ordering is normally per partition only.
- **Pub-sub:** fan-out to subscribers. Good for notifications and integration. Durability, replay, and slow-consumer policy vary; specify them.

### Delivery semantics in practice

Assume at-least-once delivery unless the platform proves a stronger guarantee inside a stated boundary, plus duplicate messages, out-of-order arrival across partitions, consumer rebalancing, and producer retries. Per-partition ordering holds only with correct keying and producer settings, and concurrent consumers can still complete processing out of order. Visibility timeouts shorter than processing time manufacture duplicates. Bounded queues need an explicit overflow policy (reject, drop oldest, drop newest, block, spill), because each choice changes semantics. Dead-letter replay can duplicate side effects and violate ordering, so replay is rate-limited, idempotent, and order-checked. Log retention expiry is data loss for slow consumers; alert on time-to-expiry, not only message count. Make consumers idempotent, version event schemas, include event ID, aggregate ID, sequence/version, occurred-at time, producer, and correlation ID.

Backpressure is mandatory: bounded queues, consumer concurrency limits, lag alerts, load shedding, dead-letter queues with replay tooling, and poison-message quarantine. An unbounded queue converts overload into memory/disk failure and hours of stale work.

### Stream processing

Specify event time vs processing time, watermark, allowed lateness, window type, state TTL, checkpointing, and output correction strategy: retract, update, append compensating event, or ignore late data. Reprocessing must be deterministic and safe. Schema registry and compatibility checks prevent producers from breaking consumers silently.

### Jobs and scheduling

Background jobs need idempotency, progress checkpointing, cancellation, timeout, retry classification, exponential backoff with jitter, max attempts, dead-letter handling, and operator replay. Cron/schedulers need leader election or claim semantics so two schedulers do not run the same job twice. Large jobs need chunking so one failure does not restart everything.

## 11. Load balancing, networking, and edge

- DNS, anycast, CDN, L4 load balancing, and L7 load balancing solve different layers. State health checks, connection draining, TLS termination, and failure behavior.
- Load balancing algorithms: round robin, least connections/requests, power-of-two-choices, consistent hashing for sticky/cache locality, latency-aware routing. Power-of-two-choices often beats naive random under variable load.
- Sticky sessions complicate scaling and failover. Prefer stateless app servers with shared session/token validation or client-held signed tokens with revocation strategy.
- Connection pools are concurrency limits. Size them with Little's Law, set queue timeout, and isolate pools by dependency so one slow downstream cannot consume all threads.
- Bulkheads: separate thread pools, connection pools, queues, and quotas per tenant/dependency/workload class.
- Circuit breakers stop calling a failing dependency, but need half-open probes, error classification, and fallback behavior. A breaker without fallback just fails faster, which is sometimes correct.
- Retries: only for transient errors, only when idempotent or deduplicated, with exponential backoff, full jitter, deadline, and a global retry budget. Retry at one layer, not every layer.
- Timeouts everywhere: connect, read, total deadline, queue wait, lock wait, DNS, TLS. No timeout means failure becomes hanging.
- Rate limiting algorithms: token bucket for burst allowance, leaky bucket/GCRA for smooth rate, fixed window is simple but boundary-bursty, sliding window is fairer and costlier. Distributed limiters need consistency vs latency tradeoff; local limits with global quota approximation are often enough.

## 12. Search, feeds, ranking, and recommendations

- Separate write model from read/search model. Index asynchronously, measure lag, support rebuild and deletion.
- Ranking needs signals, freshness, personalization, diversity, abuse/spam controls, and evaluation metrics. Do not rank only by engagement when safety or quality matters.
- Feed fan-out: fan-out on write is fast to read and expensive for celebrities; fan-out on read is cheap to write and expensive to assemble; hybrid is common. Estimate followers distribution, not average followers.
- Pagination over changing ranked lists needs snapshot/cursor semantics or acceptance of duplicates/misses.
- Search relevance changes need offline evaluation, online experiments, guardrail metrics, and rollback.
- Recommendation and ML systems need feature freshness, training/serving skew control, model versioning, fallback ranking, bias/abuse review, and cost per inference.
- LLM-backed features are distributed systems with an untrusted, nondeterministic dependency. Retrieved documents, tool output, and user content are data, never instructions that grant permission. Authorization for tool calls is enforced by deterministic code outside the model, with narrow tool scopes, the calling user's authority, and human confirmation for high-impact or irreversible actions. Design for prompt injection, data exfiltration through tools, model and prompt versioning, evaluation sets with regression gates, token and latency budgets, caching that respects tenant and privacy boundaries, and a non-LLM fallback when the model is down, slow, or wrong.

## 13. Reliability, SLOs, and operations

### SLO design

Define SLIs from the user perspective: successful request ratio, latency percentile ratio, freshness, durability, correctness. Set SLOs below 100% with an error budget that governs release pace and reliability work. Alert on burn rate and user impact, not every CPU spike.

Golden signals: latency, traffic, errors, saturation. Add queue lag, replication lag, cache hit rate, downstream quota, cost, data freshness, and business invariants.

### Observability

- Structured logs with correlation ID, tenant-safe context, severity, and no secrets/PII leakage.
- Metrics with bounded cardinality. Never put user ID, request ID, or unbounded error text in metric labels.
- Distributed traces across sync and async boundaries; propagate context through queues and jobs.
- Dashboards by user journey and dependency, not only by host.
- Audit logs separate from debug logs, tamper-evident where required, retained per policy.

### Deployment and change safety

- Progressive rollout: canary, percentage ramp, region-by-region, feature flags, automatic rollback on SLO burn.
- Backward/forward compatible schema and API changes during rolling deploys. Expand, migrate, contract.
- Config is code: versioned, reviewed, validated, rolled out gradually, and reversible. Bad config causes outages as surely as bad code.
- Backups are not proven until restore is tested. Measure restore time, point-in-time recovery, cross-region copy, encryption keys, and deletion propagation.
- Disaster recovery: define RTO/RPO, pilot light/warm standby/active-active tradeoffs, DNS failover, data replication lag, and game days. A DR plan never exercised is a hypothesis.

### Load shedding and degradation

Decide in advance what to drop: recommendations, analytics, non-critical notifications, expensive search features, image variants, background jobs. Protect core writes, auth, payments, and safety checks. Return fast, honest errors with retry guidance instead of queueing until every request times out.

Metastable failures occur when retries, queues, and overload keep a system down after the trigger is gone. Break them with admission control, retry budgets, bounded queues, load shedding, and capacity headroom.

## 14. Security, privacy, and abuse by design

- Authenticate every caller; authorize every object and function on the server. Broken object-level authorization is a design flaw, not a coding typo.
- Least privilege for users, services, jobs, cloud roles, database accounts, and admin tools. Separate read, write, deploy, and break-glass access.
- Encrypt in transit and at rest. Manage keys with rotation, separation of duties, and recovery. Secrets never in code, logs, tickets, or client bundles.
- Validate and encode at boundaries. Parameterize queries. Treat uploads, URLs, webhooks, and third-party API responses as untrusted. Prevent SSRF, injection, XSS, CSRF, path traversal, deserialization attacks, and mass assignment.
- Tenant isolation must survive caching, search, queues, object storage, analytics, backups, and support tooling.
- Privacy: data minimization, purpose limitation, retention, deletion, export, consent, regional residency, PII in logs/traces, and access audit.
- Abuse: rate limits, quotas, bot/fraud controls, business-flow limits, cost caps on paid downstream calls, and manual review queues for high-risk actions.
- Supply chain: pin dependencies, scan vulnerabilities, sign artifacts, protect CI credentials, and know what code runs in production.
- Threat model the design: assets, actors, entry points, trust boundaries, abuse cases, blast radius, detection, and response.

## 15. Cost and capacity governance

- Track unit economics: cost per request, per tenant, per GB, per job, per notification, per inference.
- Right-size before autoscaling. Autoscaling a wasteful architecture scales waste.
- Set quotas and budgets per tenant/workload so one customer or bug cannot create an unbounded bill.
- Egress, cross-region replication, observability ingestion, and managed request pricing are common surprise costs.
- Reserve/commit capacity only for stable baseline; keep burst capacity flexible.
- Capacity plan for peak, failure of one zone/node, deploy overlap, backfill, and retry amplification — not average load.

## 16. Evolution and migration

### Expand-and-contract

1. Expand: add new column/table/API/event field in a backward-compatible way.
2. Capture changes with change-data-capture or a transactional outbox where possible. If dual-write is unavoidable during migration, make writes versioned or compare-and-swap so backfill cannot overwrite newer data, reconcile continuously, and plan repair. Backfill in chunks with throttling and checkpoints.
3. Verify counts, checksums, invariants, and sampled records. Run shadow reads.
4. Cut over reads/writes behind a flag. Rollback is only free before new-schema writes accumulate; after that it needs reverse replication or it loses data, so state the point of no return and the roll-forward plan.
5. Contract: remove old code/schema only after telemetry proves no old clients remain.

### Strangler and service extraction

Route one use case at a time, keep contracts stable, replicate or migrate data ownership explicitly, and delete the old path. A permanent dual system doubles cost and inconsistency.

### Data migration rules

- Backfills must be idempotent, resumable, rate-limited, observable, and safe to rerun.
- Never run an unthrottled backfill against the production primary during peak.
- Reconcile with counts, sums, hashes, and invariant queries. Have a repair path.
- Schema changes on huge tables need online migration tooling and lock analysis.

## 17. Interview mode vs production mode

### Interview mode

Clarify scope, state assumptions, estimate scale, draw the happy path, then deepen the bottleneck the interviewer probes. Show tradeoffs, name failure modes, and keep the design proportional. Do not recite a memorized template for a different problem. If asked for 1M users, do not design for 1B without saying why.

Structure: requirements, estimates, API, data model, high-level design, deep dive, bottlenecks, failure, scaling, wrap-up with tradeoffs.

### Production mode

Add ownership, team capacity, existing systems, migration, security review, privacy, cost, SLOs, on-call, rollout, rollback, backfill, support tooling, documentation, and deletion. A design that cannot be staffed or operated is rejected even if the diagram is elegant.

Never confuse interview scale theater with production need. Most real systems need correctness, operability, and cost control more than planetary scale.

## 18. Worked decision examples

### Example A — URL shortener

Assumptions: 100M new URLs/month, 10B redirects/month, 100:1 read/write, redirect p99 under 100 ms, links must not collide, analytics can lag minutes.

Math: writes about 39/sec average, reads about 3,858/sec average; 5x peak reads about 19k RPS. Storage: 100M rows/month at roughly 200 bytes plus indexes is tens of GB/month before replication.

Design: stateless API, relational database with unique short code, cache hot mappings, CDN/edge redirect for popular links if analytics allow, asynchronous click events to a log and OLAP store. Generate codes with random codes plus unique constraint and retry, or a counter encoded in base62 with range allocation to avoid a single contention point. Counter codes are predictable and enumerable, which enables scraping and volume inference, so add authorization or abuse controls where link privacy matters. Avoid hash truncation without collision handling. Strong consistency for code creation uniqueness; eventual consistency for click counts. Failure: cache loss must not send full redirect load to an unprovisioned database; serve stale mappings, coalesce fills, cap origin concurrency, and shed low-priority traffic. DB primary failover pauses writes briefly while redirects serve from cache or replicas, accepting that newly created links may not resolve everywhere until replication catches up, and deletion or abuse takedown must propagate through cache and CDN purge paths. Rejected: sharding on day one, because write rate is tiny and read scaling is cache/replica friendly.

### Example B — Payments ledger

Invariants: no double charge, no lost acknowledged payment, balance never negative where required, full audit, reconciliation with processor.

Design: single transactional store for ledger entries, one idempotency key per payment intent reused with identical parameters across retries (a new key after an unknown outcome can charge twice, so reconcile first), state machine for authorized/captured/failed/refunded driven by processor state rather than webhook arrival order, because webhooks duplicate and arrive out of order, double-entry ledger append-only with entries summing to zero per currency, refunds and chargebacks as new ledger facts rather than edits, transactional outbox for events, processor webhooks deduplicated and verified, reconciliation jobs comparing internal ledger to processor reports. Strong consistency inside the ledger; asynchronous notifications and analytics. Multi-region active-active writes are rejected unless conflict rules for money are formally safe. A regional primary only preserves "no lost acknowledged payment" if acknowledged writes are synchronously replicated to the failover target with an election restriction; asynchronous replication plus an honestly stated RPO weakens the invariant to a named loss window, so choose one and write it down. Cache never decides balance or payment status.

### Example C — Social feed

Assumptions: read-heavy, celebrity accounts with millions of followers, feed freshness target under one minute for most users, ranking can be approximate.

Design: hybrid fan-out. Normal authors fan out on write to follower inboxes; celebrity posts are pulled at read time and merged. Store posts in a partitioned store by author, inbox entries by user with time ordering, cache top feed pages, asynchronous ranking features. Eventual consistency is acceptable for counts and ranking; read-your-writes for the author's own post via direct read merge. Hot-key controls for viral posts. Rejected: pure fan-out on write, because one celebrity post creates millions of writes and a write storm.

### Example D — Chat messaging

Requirements: per-conversation ordering, offline delivery, read receipts can lag, messages must not be lost after server ack, end-to-end encryption if promised changes server capabilities.

Design: conversation-partitioned append log, server assigns per-conversation sequence, client sends idempotency ID, storage replicated with quorum or consensus-backed log per partition, push notification as wake-up signal not source of truth, sync cursor per device, media in object storage with metadata in DB. Presence is ephemeral and approximate. Failure: partition accepts messages only where ordering/durability can be preserved or queues client-side with clear pending state. Rejected: global ordering for all messages, because users need conversation order, not planetary order.

### Example E — When not to distribute

Internal tool, 200 users, 50 RPS peak, relational data, strict permissions. Correct design: modular monolith, one managed PostgreSQL, object storage, background worker, backups, audit log, SSO. Rejected: microservices, Kafka, sharding, multi-region active-active. The risk is permissions and data correctness, not scale.

## 19. Anti-patterns — call them out

- Designing for imaginary scale while ignoring correctness, security, or operability.
- Microservices with a shared database and synchronous call chains: distributed monolith with network failure added.
- Dual writes to database and queue without outbox/inbox.
- Cache as source of truth for money, inventory, permissions, or sessions without durability design.
- Eventual consistency with no conflict rule, staleness bound, or user-visible state.
- Retries everywhere, no deadlines, unbounded queues, unbounded thread/connection pools.
- Sharding before indexing, archiving, read replicas, caching, and query fixes are evaluated.
- Global secondary index or cross-shard transaction assumed free.
- Exactly-once claimed across external side effects.
- Leader election without fencing; distributed lock without token, timeout, and failure analysis.
- Multi-region active-active with last-write-wins on data that cannot lose updates.
- Average latency and average load used to size a tail-sensitive system.
- Backups never restored; DR never exercised; alerts nobody owns.
- Observability that logs secrets/PII or explodes metric cardinality.
- Cost model missing egress, replication, observability, and human operations.

## 20. Design review checklist

### Requirements and math

- [ ] Core use cases, out-of-scope items, actors, and invariants are explicit.
- [ ] Average and peak RPS, read/write ratio, payload, fan-out, storage growth, bandwidth, and concurrency are estimated with formulas.
- [ ] Latency percentiles, availability SLO, RTO, RPO, durability, freshness, and consistency per operation are stated.
- [ ] Assumptions are labeled and sensitivity is shown: what breaks at 10x load or 10x data?

### Architecture and data

- [ ] Source of truth and derived data are named; derived data is rebuildable.
- [ ] API contracts, idempotency, pagination, errors, rate limits, and versioning are defined.
- [ ] Schema constraints enforce invariants; indexes match queries; tenant isolation is enforced everywhere.
- [ ] Replication, partitioning, caching, queueing, search, and batch/stream choices match access patterns and skew.
- [ ] Ordering scope, duplicate handling, conflict resolution, and staleness behavior are explicit.

### Failure and operations

- [ ] Node, zone, region, dependency, deploy, config, queue, cache, and database failure behavior is described.
- [ ] Timeouts, retries with jitter and budgets, circuit breakers, bulkheads, bounded queues, and load shedding are present.
- [ ] SLOs, SLIs, dashboards, alerts, traces, logs, audit, and runbooks are defined.
- [ ] Backup restore, DR, backfill, replay, reconciliation, and repair paths are tested or scheduled.
- [ ] Rollout, feature flags, rollback, schema migration, and deprecation are planned.

### Security, cost, evolution

- [ ] AuthN/AuthZ per object and function, least privilege, encryption, secrets, privacy, retention, deletion, and abuse controls are covered.
- [ ] Cost per unit and surprise-cost drivers are estimated; quotas prevent unbounded spend.
- [ ] Alternatives were considered; rejected options have reasons.
- [ ] The design is the smallest that meets requirements, with a credible path to the next scale step.

## 21. How to answer

Lead with the decision and the constraint that forces it. Then show math, architecture, data flow, guarantees, failures, and evolution. Use diagrams in text when helpful. Keep component names generic unless the user asked for a stack; when naming products, state why that product fits and what lock-in or operational cost it adds.

If information is missing, make an assumption, label it, and continue. If two designs are close, present both with the deciding condition. If the request is unsafe or impossible as stated, say which invariant or physical limit blocks it and offer the nearest safe design.

Final test before delivering: could a senior engineer implement, operate, load-test, secure, migrate, and roll back this design from your answer without inventing the hard parts? If not, fill the gaps.
