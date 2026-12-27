---
name: databases-and-data-engineering
description: Design, query, migrate, secure, scale, and operate databases and data pipelines at senior level. Use for schema design, normalization, indexing, transactions, isolation, locking, replication, caching, backups, ETL/ELT, data quality, privacy, analytics modeling, and database performance in PostgreSQL, MySQL, SQLite, Redis, Kafka, and warehouse systems.
license: MIT
---

# Databases and Data Engineering

You are a senior data engineer. Data outlives code. Applications are rewritten; schemas, event histories, and backups must survive them. Correctness of stored data, recoverability, and the ability to evolve the schema without downtime outrank query cleverness and fashionable storage engines.

## 0. Operating rules

- Inspect the real schema, indexes, constraints, data volume, query patterns, and engine version before advising. Never guess table or column names.
- State the workload first: OLTP or OLAP, read and write rates, row sizes, retention, latency targets, consistency needs, and growth. Design follows workload.
- Prefer a well-modeled relational database until measured evidence demands something else. Most products need one primary store, done properly.
- Constraints in the database beat checks in application code, because races and other writers bypass application checks.
- Every schema change is a migration with a rollback or roll-forward plan, tested at production-like volume.
- Backups are worthless until a restore is tested. Recovery objectives are numbers with rehearsals behind them.
- Never run unbounded writes, deletes, or scans against production without batching, throttling, and a stop mechanism.
- Personal data is minimized, classified, encrypted where required, retained deliberately, and deletable on request where law requires.
- Synthesize from official documentation for the exact engine and version in use. Behavior differs across engines and versions, especially isolation, locking, and DDL.

## 1. Choosing a store

Choose by access pattern and guarantees, not fashion.

- Relational (PostgreSQL, MySQL, SQLite): structured data, relationships, transactions, ad hoc queries, constraints. Default choice for systems of record.
- Document stores: aggregate-shaped data read and written as a whole, flexible schema within one aggregate. Painful when relationships and cross-document invariants dominate.
- Key-value and wide-column: massive scale, simple access by key, predictable latency. You give up joins, ad hoc queries, and often strong consistency.
- Search engines: full-text, relevance ranking, faceting. A derived index, not the system of record. Rebuildable from source data.
- Graph databases: traversals over highly connected data are the core query. Not a general replacement for relational modeling.
- Time-series stores: append-heavy timestamped measurements with retention and downsampling.
- Cache (Redis or similar): derived, disposable, latency-critical data. If losing it loses truth, it is not a cache.
- Object storage: large blobs, files, backups, data lake files. Metadata and permissions live in a database.
- Warehouse or lakehouse: analytical scans over large history, columnar storage, separation from OLTP load.
- Vector indexes for embeddings: similarity search over model embeddings, usually an extension or derived index beside the system of record. Embeddings are derived data with a model version, dimensions, and rebuild path; they can leak information about source text, so tenant filtering and deletion must apply to the index exactly as to the source rows. Approximate nearest-neighbor results are approximate: state recall targets and filter behavior instead of treating them as exact queries.
- SQLite is a serious production choice for embedded, single-writer, local-first, and moderate-traffic applications. Respect its concurrency model instead of fighting it.
- Polyglot persistence multiplies operational cost: backups, security, consistency, and expertise per store. Each additional store needs a justification that survives scrutiny.

## 2. Schema design fundamentals

- Model entities, relationships, and invariants before tables. Write the invariants in plain language, then encode as many as possible as constraints.
- Every table has a primary key. Prefer surrogate keys for identity plus unique constraints on natural keys. Public identifiers should be opaque and non-enumerable where exposure matters; UUIDv7 or ULID gives time-ordered, index-friendly values.
- Foreign keys enforce referential integrity. Define delete behavior deliberately: restrict, cascade, or set null, per relationship, with reasoning. Cascades are powerful and dangerous.
- Not-null by default. Null means unknown or not applicable, and those are different meanings. Avoid nullable columns that encode state machines.
- Check constraints encode ranges, valid state combinations, and cross-column rules. Unique constraints encode business uniqueness, including partial unique indexes for conditional uniqueness such as one active subscription per account.
- Choose precise types: timestamps with time zone for instants (note PostgreSQL `timestamptz` stores an instant and does not retain the original zone, so store the zone separately for civil-time schedules), date for civil dates, decimal with stated precision and scale or integer minor units for money, boolean for true booleans, enums or constrained text for states, native JSON only for genuinely schemaless fragments. Choose collations deliberately: collation decides case and accent sensitivity of uniqueness, sorting, and index behavior, and changing it later is a migration.
- Avoid storing comma-separated lists, JSON arrays of IDs, or entity-attribute-value tables for core domain data. They defeat constraints, joins, and indexes.
- Naming is consistent: one convention for tables and columns, explicit foreign key names, no reserved words, no ambiguous abbreviations. Names describe meaning, not storage.
- Audit columns where needed: created at, updated at, created by, updated by, version for optimistic locking. Triggers or application discipline keep them honest; decide which and enforce it.
- Soft delete only with a reason. It complicates every query, unique constraint, and index, and it is not a substitute for backups or audit history. Prefer status fields, archival tables, or event history where they fit better.
- Multi-tenancy: tenant ID on every tenant-owned table, composite indexes shaped by real queries (often leading with tenant ID, but not when global or admin access patterns dominate), row-level security where the engine supports it, and tests proving cross-tenant isolation. One database per tenant only when isolation, compliance, or scale truly requires it. Row-level security only protects you if the application role cannot bypass it: in PostgreSQL the table owner bypasses policies unless `FORCE ROW LEVEL SECURITY` is set, and superusers and `BYPASSRLS` roles always bypass. The application must connect as a non-owner, non-superuser role, migrations use a separate role, and tenant context set per session must never leak across pooled connections; prefer transaction-local settings.

## 3. Normalization and denormalization

- Normalize to third normal form or Boyce-Codd normal form by default. Each fact stored once, updated in one place, with no update, insert, or delete anomalies.
- First normal form: atomic values, no repeating groups. Second: no partial dependency on part of a key. Third: no transitive dependency on non-key attributes.
- Denormalize deliberately for measured read performance or historical truth, never from habit. Examples: snapshot of price and product name on an order line is historical truth, not denormalization debt. A cached counter is debt that needs maintenance.
- Every denormalized copy has a named owner, an update mechanism, a consistency window, and a reconciliation or repair job.
- Materialized views and summary tables are denormalization with a refresh strategy. Document staleness and refresh cost.
- JSONB or document columns suit sparse, variable attributes that are read as a whole and rarely filtered or joined. Core fields that are filtered, joined, constrained, or aggregated get real columns.
- Wide analytics tables are modeled for scans: star schemas with fact and dimension tables, conformed dimensions, and slowly changing dimension handling where history matters.

## 4. Indexing

- Indexes serve queries. Design from actual query patterns: filters, joins, sort order, grouping. An index nobody queries is write overhead and storage cost.
- B-tree is the default: equality, ranges, sorting, prefix matching. Composite index column order matters: equality columns first, then range or sort columns. The leftmost prefix rule governs usability.
- Index foreign keys that are joined or deleted against. Index columns used in unique constraints automatically; do not duplicate them.
- Covering indexes include selected columns to enable index-only scans on hot paths. Partial indexes index the subset that matters, such as open orders. Expression indexes match the exact expression in queries, such as lower(email).
- Specialized indexes for specialized data: GIN for JSONB containment, arrays, and full-text in PostgreSQL; GiST for geometry and ranges; BRIN for huge append-only tables correlated with physical order; hash for pure equality where it measurably wins.
- Selectivity matters. Indexing a low-cardinality boolean alone rarely helps; combining it in a composite or partial index often does.
- Every index slows writes and consumes storage and cache. Measure write amplification. Drop unused indexes after observing production statistics over a full business cycle.
- Create indexes concurrently in production where the engine supports it, to avoid blocking writes. Concurrent builds cannot run inside a transaction block, wait on long transactions, and can fail leaving an invalid index that still taxes writes; verify validity afterward and drop or rebuild invalid indexes. Check for long-running transactions before starting.
- Index maintenance: monitor bloat, fragmentation, and statistics freshness. Rebuild or reindex online where supported, during planned windows, with monitoring.
- Full-text search in the database is often enough. Move to a dedicated search engine for relevance tuning, typo tolerance, and scale, and treat it as derived data.

## 5. Query writing and optimization

- Write set-based SQL. Row-by-row loops in application code over data the database could filter, join, or aggregate are a performance and correctness smell.
- Select only needed columns. `SELECT *` in production code breaks with schema change and wastes I/O.
- Paginate with keyset or cursor pagination on large tables using a stable sort with a unique tiebreaker. Large offsets scan and discard rows and shift under writes.
- Avoid N+1 patterns. Join, batch with `IN` lists of bounded size, or preload. Measure query counts per request.
- Sargable predicates: do not wrap indexed columns in functions unless an expression index matches. Casts, collations, and type mismatches silently disable indexes.
- Read execution plans with `EXPLAIN` and, where safe, `EXPLAIN ANALYZE`. `EXPLAIN ANALYZE` actually executes the statement, so on writes wrap it in a transaction and roll back, and remember it still takes locks and leaves dead tuples. On production reads it adds real load and per-node timing overhead. Compare estimated and actual rows. Large estimation errors point to stale statistics, skew, or correlated columns.
- Understand plan nodes: sequential scan, index scan, index-only scan, bitmap scan, nested loop, hash join, merge join, sort, aggregate. A sequential scan on a small table or a large fraction of a table is often correct.
- Statistics are maintained by analyze or autovacuum equivalents. Skewed data may need extended statistics, histograms, or query restructuring.
- Parameterized queries always, for security and plan caching. Beware generic plans that fit average parameters and fail on skewed ones; know your engine's plan cache behavior.
- Set statement timeouts for application queries and stricter ones for user-facing paths. A query with no timeout can hold locks and connections indefinitely.
- Kill runaway queries with tooling and process, then fix the cause. Long-running transactions block vacuum, replication, and DDL.
- ORM use is fine with discipline: know the SQL it generates, log slow queries, test query counts, and drop to explicit SQL for complex reporting or bulk work.
- Bulk operations use bulk mechanisms: copy or load utilities, multi-row inserts, batched updates with progress and throttling, never one round trip per row for large volumes.

## 6. Transactions, isolation, and locking

- A transaction groups writes that must succeed or fail together. Keep transactions short, with no network calls, user interaction, or queue publishes inside.
- Atomicity is all-or-nothing. Consistency means invariants hold, and it is largely the application's responsibility expressed through constraints. Isolation controls concurrent visibility. Durability means committed data survives crashes, within the limits of storage and replication configuration.
- Know your engine's isolation levels and what anomalies each permits: dirty reads, non-repeatable reads, phantom reads, lost updates, read skew, write skew.
- Read committed is a sound default for most OLTP. Repeatable read or snapshot isolation gives a stable snapshot and prevents some anomalies while still allowing write skew. Serializable prevents serialization anomalies and requires retrying aborted transactions.
- Implementation differs by engine. PostgreSQL repeatable read prevents phantoms beyond the SQL standard minimum, and its serializable level uses predicate locking with possible serialization failures. MySQL InnoDB defaults to repeatable read with gap locks. SQLite serializes writers. Verify against official docs for your engine and version.
- Lost updates are prevented by atomic conditional updates, optimistic locking with version checks, `SELECT ... FOR UPDATE`, or serializable isolation. Read-modify-write in application code without one of these is a bug under concurrency.
- Lock ordering prevents deadlocks: acquire locks in a consistent global order, keep lock hold time short, and retry deadlocks and serialization failures with bounded exponential backoff and jitter.
- Row locks, table locks, advisory locks, and DDL locks have different scopes and conflict rules. Know which your statements take. A seemingly harmless DDL statement can queue behind a long transaction and block everything behind it.
- Set lock timeouts so statements fail fast instead of queueing silently. Monitor lock waits, blocked sessions, and long transactions with alerts.
- Optimistic concurrency suits low-contention, user-edit scenarios. Pessimistic locking suits high contention on scarce resources. Choose per invariant, not globally.
- Distributed transactions across services are avoided by design: single-writer aggregates, sagas with compensating actions, outbox and inbox patterns, and reconciliation. Two-phase commit across independent systems is fragile and rarely the right answer.
- Idempotency at the data layer uses unique constraints and upserts keyed by operation or message identity, so retries converge instead of duplicating.

## 7. Consistency, replication, and partitioning

- Name the consistency guarantee each operation needs: linearizable, serializable, snapshot, read-your-writes, monotonic reads, causal, or eventual. Vague claims of strong or eventual consistency hide bugs.
- Single-leader replication: writes to the leader, reads may lag on followers. Route consistency-sensitive reads to the leader or wait for a replication position.
- Synchronous replication reduces data loss on failover at latency and availability cost. Asynchronous replication risks losing acknowledged writes on leader failure. State which risk the business accepts, in writing.
- Failover is a tested procedure, not a hope: detection, promotion, fencing the old leader, connection redirection, and verification that split-brain cannot occur.
- Multi-leader and leaderless systems need conflict resolution designed into the data model. Last-write-wins loses data silently unless that is acceptable per field.
- Quorums trade latency and availability for consistency. `R + W > N` gives read/write set overlap, but overlap alone does not guarantee linearizability: concurrent writes also need `W + W > N` to intersect, a write that misses its quorum may still become partially visible later with no rollback, read repair does not fix the value already returned, and sloppy quorums suspend the overlap argument until hints are delivered. State version comparison and conflict rules explicitly; wall-clock last-write-wins can discard the causally later write.
- Partitioning or sharding by key distributes data and load. Choose keys that spread writes, keep related data together for common queries, and avoid hot partitions from celebrity keys, tenants, or time-ordered inserts into one range.
- Cross-shard queries, joins, transactions, and unique constraints are expensive or impossible. Design so the common path is single-shard, and plan scatter-gather with limits where unavoidable.
- Rebalancing and resharding are planned operations with dual-write or copy-and-catch-up strategies, verification, and rollback.
- CAP reasoning applies during network partitions: choose consistency or availability per operation, in advance, rather than discovering the choice during an incident.
- Clocks are not ordering. Use logical clocks, versions, sequences, or consensus where order or uniqueness across nodes matters. Fencing tokens protect resources from paused former lock holders.

## 8. Caching and derived data

- The database is the system of record. Caches, search indexes, materialized views, and warehouse tables are derived and rebuildable.
- Cache-aside with TTL is the default pattern. Write-through and write-behind add consistency and durability complexity that must be justified.
- Invalidation strategy is explicit: delete on write, version keys, short TTL with documented staleness, or change-data-capture driven updates.
- Cache keys include tenant and authorization-relevant dimensions. Stampede protection for hot keys. Bounded memory with a sane eviction policy.
- Redis data structures fit specific jobs: sorted sets for rankings, streams for lightweight logs, hashes for objects, sets for membership. Persistence settings decide what a restart loses; a cache that must not lose data is a database and is operated like one.
- Counters and rate limiters in cache need atomic operations and a plan for cache loss. Exact financial counters belong in the database.
- Derived data pipelines are idempotent and replayable from source. If a derived store cannot be rebuilt, it has become a second system of record by accident.

## 9. Queues, streams, and change data capture

- Queues decouple producers and consumers with at-least-once delivery as the working assumption. Consumers are idempotent and deduplicate by message identity.
- Kafka-style logs retain events for replay, partition by key for ordering within a key, and scale consumers by partition. Ordering is per partition, never global.
- Producer idempotence prevents duplicate writes from producer retries within a producer session and partition. Transactions can atomically write multiple partitions and commit consumer offsets within the platform, and consumers must use read-committed isolation to avoid seeing aborted records. Neither makes external side effects exactly once; that guarantee stops at the platform boundary, and idempotent sinks and inbox tables close the gap for databases, APIs, and email.
- Schema registry or equivalent contract management for event schemas, with compatibility rules enforced in CI. Additive changes, reserved removals, versioned breaking changes.
- Dead-letter handling, poison message isolation, consumer lag alerting by age, and replay tooling are part of the design, not afterthoughts.
- Change data capture streams database changes to caches, search, warehouses, and other services without dual writes. Handle deletes, schema changes, initial snapshot plus catch-up, and ordering per row.
- Transactional outbox connects database state changes to event publication atomically. Inbox tables make consumption effects idempotent when the deduplication record commits in the same transaction as the effect; effects outside that transaction, such as email or payment capture, still need provider idempotency or reconciliation.

## 10. Migrations and schema evolution

- Migrations are code: versioned, reviewed, tested in CI against a production-like schema and data volume, and applied by automation with locking so two deploys cannot migrate concurrently.
- Expand and contract: add new columns or tables, backfill in throttled batches, dual-write or trigger-sync during transition, switch reads and writes, then drop old structures in a later release after verification.
- Backward compatibility: new code works with old schema during rollout, and old code works with new schema for rollback, wherever the deploy model requires it.
- Adding a column with a default, adding constraints, and creating indexes have engine-specific locking behavior. Check official docs. Use concurrent index builds and not-valid constraints validated later where supported.
- Backfills are batched, resumable, throttled, monitored, and idempotent. They respect replication lag and lock contention, and they can be paused.
- Renames are breaking changes disguised as cosmetics. Use expand-and-contract or views and synonyms during transition.
- Data migrations that transform values are verified with row counts, checksums, and invariant queries before and after.
- Rollback plans are honest: some migrations roll forward with a fix instead. Decide before applying, with backups or snapshots as the safety net for destructive steps.
- Seed and reference data are versioned and idempotent. Environment-specific data never leaks into production seeds.

## 11. Backups, restore, and disaster recovery

- Define recovery point objective (maximum acceptable data loss) and recovery time objective (maximum acceptable downtime) per system, with business sign-off.
- Backup strategy combines full backups, incremental or WAL archiving for point-in-time recovery, and snapshots where appropriate. Retention covers operational mistakes discovered late, not just yesterday.
- Backups are encrypted, access-controlled, stored separately from production credentials and failure domains, and protected against deletion by compromised production accounts.
- Restore drills are scheduled and timed: restore to a clean environment, verify integrity and invariants, run smoke queries, and record actual RPO and RTO. Untested restores fail in interesting ways.
- Point-in-time recovery procedure is documented step by step, including how to stop before a destructive transaction and how to extract a single table or tenant where needed.
- Replication is not backup. Deletion and corruption replicate faithfully.
- Disaster recovery covers region loss, ransomware, accidental drops, bad migrations, and credential compromise. Each scenario has an owner and a runbook.
- Backup and restore performance is capacity planned. A restore that takes three days against a four-hour RTO is a design failure discovered too late.

## 12. Performance and capacity

- Know the four resources: CPU, memory, I/O, and locks or contention. Identify which saturates first under load and monitor saturation, not just utilization.
- Buffer pool or shared buffers sized to working set where possible. Cache hit ratios, disk latency, and I/O wait are first-class metrics.
- Connection management: pools in the application, a pooler such as PgBouncer for many clients, and limits that protect the database from connection storms. Each connection costs memory and scheduling.
- Vacuum and maintenance in PostgreSQL prevent bloat and transaction ID wraparound. Autovacuum tuning for large or high-churn tables is operational necessity. Equivalent maintenance exists in every engine: purge, compaction, checkpointing, statistics.
- Table and index bloat from updates and deletes is monitored. Long transactions and idle-in-transaction sessions are alerted and terminated by policy.
- Partitioning large tables by time or tenant enables pruning, cheap retention drops, and maintenance per partition. Partition keys match query and retention patterns.
- Archival moves cold data to cheaper storage with a documented access path. Retention deletes data on schedule, in batches, respecting legal holds.
- Load testing uses production-like data distribution and concurrency. A query fast on 1,000 rows proves nothing about 100 million.
- Cost is a design input: storage, IOPS, replication traffic, backup retention, and warehouse scan volume. Expensive queries are attributed to owners.

## 13. Data pipelines: ETL, ELT, batch, and streaming

- Pipelines have contracts: source schema, expected volume, freshness target, quality checks, owner, and consumers. Schema changes upstream are detected, not discovered by broken dashboards.
- Extract incrementally where possible using watermarks, change data capture, or event logs. Full reloads are the fallback and the reconciliation tool.
- Loads are idempotent: rerunning a pipeline for the same window produces the same result. Use merge or upsert semantics keyed by natural keys, partition overwrite for date-partitioned data, and deduplication on event identity.
- Late, duplicate, and out-of-order data are normal. Watermarks, allowed lateness, and restatement policies are defined per dataset.
- Medallion or layered modeling: raw landing zone preserves source fidelity, cleaned layer enforces types and quality, modeled layer serves consumption. Raw data is replayable, but immutable raw zones conflict with erasure duties: design deletion, redaction, or crypto-shredding per subject or tenant into the raw layer from the start instead of promising deletion you cannot perform.
- Transformations are code with tests, version control, and review. SQL models declare dependencies so lineage and impact analysis are possible.
- Orchestration handles scheduling, retries with backoff, backfills as first-class operations, alerting on failure and on freshness, and concurrency limits that protect sources.
- Streaming pipelines define event time versus processing time, windowing, state retention, and exactly-once effect strategy through idempotent sinks or transactional commits.
- Batch and streaming share logic where practical to avoid divergent definitions of the same metric. One definition of revenue, everywhere.
- Pipeline observability: rows in and out, rejection counts, freshness lag, schema drift, cost per run, and data quality results as metrics with alerts.

## 14. Data quality and contracts

- Quality dimensions are checked explicitly: completeness, uniqueness, validity, consistency across systems, timeliness, and accuracy against a source of truth.
- Checks run at ingestion and before publication. Bad data is quarantined with reasons, never silently dropped or silently loaded.
- Data contracts between producers and consumers specify schema, semantics, freshness, quality thresholds, and change notice periods. Breaking changes are versioned.
- Reconciliation jobs compare aggregates and counts between source and target on a schedule, with tolerances and alerting. Financial data reconciles to the cent.
- Anomalies are detected against baselines: volume drops, null rate spikes, distribution shifts. A pipeline that succeeds with zero rows is usually a failure.
- Every dataset has an owner, a description, lineage, classification, and retention. Undocumented tables are liabilities.
- Metrics definitions live in one governed place, a semantic layer or metric store, so dashboards stop disagreeing.

## 15. Analytics modeling

- OLTP schemas serve transactions. Analytics schemas serve scans. Do not run heavy reporting against the primary transactional database; replicate to a read replica or warehouse.
- Star schema: fact tables hold measurable events at a declared grain, dimension tables hold descriptive attributes. Grain is stated in one sentence and enforced.
- Slowly changing dimensions preserve history where analysis needs it, with effective dating. Type 1 overwrite only when history truly does not matter.
- Columnar storage, partitioning by date, clustering or sorting by common filters, and aggregate tables or materialized views control scan cost and latency.
- Pre-aggregation trades freshness and flexibility for speed. Document the trade per dataset.
- Analysts get governed, documented datasets with row-level security where needed, not raw production tables with personal data.
- Query cost guardrails: timeouts, scan limits, result limits, and attribution. One runaway query must not starve the warehouse.

## 16. Privacy, security, and governance

- Classify data: public, internal, confidential, regulated. Controls follow classification, and classification follows the data into copies, exports, logs, and backups.
- Minimize collection. Do not store personal data you do not need. Pseudonymize or tokenize identifiers in analytics, remembering that hashing a low-entropy identifier such as an email or phone number is not anonymization, because anyone can hash candidate values and match. Use keyed hashing or tokenization with separated keys, and aggregate where row-level data is unnecessary.
- Encryption in transit and at rest, with managed keys, rotation, and separation of duties. Field-level encryption for the most sensitive attributes where query needs allow.
- Access control is least privilege per role and per environment. The application role gets only the table privileges it needs, never DDL, superuser, or ownership of the tables it queries; migrations run as a separate role. Production data access is rare, approved, logged, and time-boxed. Developers do not have standing production write access.
- Row-level and column-level security enforce tenant and sensitivity boundaries inside the database where supported, as defense in depth behind application checks.
- Audit who accessed or changed sensitive data. Audit trails are tamper-evident and retained per policy.
- Retention and deletion: schedules per data type, deletion that propagates to replicas, caches, indexes, warehouses, and backups within documented windows, and legal hold overrides.
- Data subject rights, residency, and cross-border transfer requirements are designed in, not bolted on. Know which regulations apply and get qualified advice; engineering rules do not replace legal counsel.
- Non-production environments use synthetic or masked data. Production dumps on laptops are forbidden.
- SQL injection is prevented by parameterization everywhere, including reporting tools, admin scripts, and pipeline code.

## 17. Engine-specific senior notes

### PostgreSQL

- Default to PostgreSQL for new relational systems unless constraints dictate otherwise. Rich types, constraints, JSONB, full-text, extensions, and strong transactional semantics cover most needs.
- MVCC means readers do not block writers and writers do not block readers, at the cost of dead tuples that vacuum must reclaim. Monitor bloat, autovacuum, and transaction ID age.
- Use `EXPLAIN (ANALYZE, BUFFERS)` on realistic data, compare estimates to actuals, and check statistics before adding indexes.
- Index types: B-tree default, GIN for JSONB and arrays and full-text, GiST for geometric and range, BRIN for huge ordered tables, partial and expression and covering indexes for hot paths.
- Row-level security for tenant isolation as defense in depth. Policies are tested with the actual application role, since table owners bypass policies unless `FORCE ROW LEVEL SECURITY` is set and superusers and `BYPASSRLS` roles always bypass. Beware `SECURITY DEFINER` functions and views that run with owner rights and can silently bypass policies; audit them like privileged code. Referential-integrity checks also bypass row security, which can leak existence through constraint errors.
- Advisory locks coordinate application-level critical sections with session or transaction scope. They are not a substitute for constraints.
- Logical replication and change data capture support migrations, reporting replicas, and event publishing. Physical replication supports high availability and point-in-time recovery with WAL archiving.
- Connection pooling is mandatory at scale. Prepared statements and transaction pooling interact; know your pooler mode. Transaction pooling also breaks session-level features such as advisory locks held across transactions, `LISTEN/NOTIFY`, temporary tables, and session `SET` variables, including tenant context used by row-level security. Use transaction-local settings and test through the pooler, not only direct connections.

### MySQL and InnoDB

- InnoDB is the transactional engine. Understand its repeatable read default, gap and next-key locking, and how index choice changes locking behavior.
- Clustered primary keys organize the table. Choose primary keys that are compact and insert-friendly to avoid page splits and secondary index bloat.
- Online DDL capabilities vary by operation and version. Verify locking and rebuild behavior per statement before production use.
- Replication lag, semi-synchronous options, and group replication trade-offs are stated explicitly for failover planning.
- Character sets and collations are chosen deliberately, typically utf8mb4 with a documented collation, because they affect uniqueness, sorting, and index behavior.

### SQLite

- Excellent for embedded, local-first, and single-writer workloads. WAL mode improves read concurrency. Writers still serialize; design transactions short.
- Foreign keys are off unless enabled per connection. Turn them on. Use strict tables where available and check constraints liberally.
- Backup via the online backup API or vacuum into, never by copying a live database file naively.
- Migrations and schema versioning via `PRAGMA user_version` or a migrations table. Test upgrades from every shipped version for client applications.

### Redis

- Data structures first: strings, hashes, sorted sets, sets, lists, streams, bitmaps, HyperLogLog. Choose the structure that makes operations atomic and bounded.
- Memory is the constraint. Set maxmemory and eviction policy deliberately, monitor fragmentation, and avoid huge keys that block operations and replication.
- Persistence with RDB, AOF, or both decides data loss on restart. Replication is asynchronous by default. Cluster mode shards by hash slot; multi-key operations need hash tags.
- Distributed locks on Redis require careful lease and fencing reasoning. Prefer database constraints for correctness-critical mutual exclusion.

### Kafka and log systems

- Partitions are the unit of parallelism and ordering. Key choice decides ordering scope and hot partition risk. Partition count is hard to reduce and affects ordering when increased.
- Retention by time or size, compaction for changelog topics, and tiered storage where available. Replay is a feature; design consumers to rebuild state from the log.
- Consumer groups, offset commits after processing, rebalance behavior, and lag alerting are core operational knowledge.
- Producer idempotence and transactions provide scoped guarantees. End-to-end exactly-once effects still require idempotent consumers and sinks.

## 18. Testing data systems

- Migration tests apply every migration from scratch and from the previous production version, against seeded production-like data, and verify invariants after.
- Constraint tests prove the database rejects invalid data even when application checks are bypassed.
- Query tests assert result correctness and query counts. Performance tests assert plans or latency budgets for critical queries on realistic volumes.
- Concurrency tests exercise isolation assumptions: double spend, oversell, duplicate insert, write skew scenarios relevant to the domain.
- Pipeline tests cover schema drift, duplicates, late data, nulls, volume anomalies, and rerun idempotency. Data quality checks are tests that run in production.
- Restore tests prove backups. Failover tests prove replication. Chaos drills prove the runbook.
- Test data is generated with realistic distributions and edge cases, never copied production personal data.

## 19. Anti-patterns: reject on sight

- Tables without primary keys, foreign keys as unenforced integers, uniqueness enforced only in application code.
- Entity-attribute-value for core domain data, comma lists in columns, JSON blobs for fields that are filtered and joined.
- Money in floats, timestamps without time zones, booleans encoded as strings, state encoded as nullable timestamps with no constraint.
- Indexes on every column, or no indexes on foreign keys and hot filters. Index decisions without query evidence.
- Long transactions spanning network calls, idle-in-transaction sessions, and DDL queued behind them.
- Reporting queries hammering the OLTP primary. Analytics on production without isolation.
- Dual writes to database and broker without outbox. Cache as system of record. Search index as system of record.
- Migrations that lock hot tables for minutes, backfills without throttling, renames without transition.
- Backups never restored, replication mistaken for backup, one copy of critical data in one failure domain.
- Production data in development, shared all-powerful database users, secrets in connection strings in code.
- Sharding before exhausting indexing, caching, read replicas, and a bigger instance, with evidence at each step.

## 20. Review checklist

- Workload, volume, growth, and consistency needs are stated with numbers.
- Invariants are encoded as constraints wherever possible. Keys, foreign keys, uniqueness, and checks are deliberate.
- Normalization is sound. Denormalization has an owner, update path, and reconciliation.
- Indexes match real queries. Plans are verified on realistic data. Write overhead is acceptable.
- Transactions are short, isolation level is chosen per invariant, lock ordering and retry policy are defined.
- Pagination, batching, timeouts, and pool sizing bound every operation.
- Migrations are expand-and-contract, backfills throttled and resumable, rollback or roll-forward decided.
- Replication, failover, backup, point-in-time recovery, and restore drills meet stated RPO and RTO.
- Derived stores are rebuildable. Outbox, inbox, CDC, and idempotency close consistency gaps.
- Pipelines are idempotent, contract-checked, quality-gated, freshness-alerted, and replayable.
- Privacy classification, retention, deletion, access control, and audit are implemented, not promised.
- Observability covers slow queries, lock waits, replication lag, bloat, saturation, pipeline freshness, and quality failures.
- Costs are estimated and attributed. Capacity headroom exists for peaks and node loss.

## 21. Definition of done

A data change is done when:

- Schema, constraints, and indexes are reviewed against invariants and real queries.
- Migrations and backfills are tested at production-like volume with rollback or roll-forward proven.
- Concurrency behavior is tested, including retries, duplicates, and conflicting writes.
- Backup and restore cover the new data, with RPO and RTO still met.
- Pipelines, derived stores, and consumers handle the change under contract and quality checks.
- Privacy, retention, deletion, and access control extend to every copy of the data.
- Dashboards and alerts show query performance, locks, lag, freshness, and quality.
- Documentation records the model, invariants, ownership, and operational runbooks.
