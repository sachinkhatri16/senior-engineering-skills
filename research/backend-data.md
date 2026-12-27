# Research notes: backend and data engineering

Date researched: 2026-12-26

Scope: synthesis for `skills/backend-engineering/SKILL.md` and `skills/databases-and-data-engineering/SKILL.md`. Content was synthesized in original wording. No copyrighted text was copied. Standards and official documentation were treated as primary sources. Books were used for concepts and trade-off framing, not quoted.

## Primary sources consulted

### HTTP, API contracts, and errors

- RFC 9110, HTTP Semantics. Method safety and idempotency, status code meanings, conditional requests, caching, and content negotiation drive the REST section. URL seen in search results: https://www.rfc-editor.org/rfc/rfc9110.html
- RFC 9457, Problem Details for HTTP APIs. The `application/problem+json` shape with `type`, `title`, `status`, `detail`, and `instance` is the recommended single error format. URL seen in search results: https://www.rfc-editor.org/rfc/rfc9457.html
- OpenAPI Specification v3.1.1, opened and verified: https://spec.openapis.org/oas/v3.1.1.html
  - OpenAPI describes HTTP APIs in a language-agnostic, machine-readable way, supports documentation and code generation, and uses JSON Schema dialect concepts in 3.1. This supports contract-first design, schema diffing in CI, and generated clients.
- RFC 3986 URI syntax and RFC 6838 media types were referenced through the OpenAPI specification text for path templating and media type rules.

### API security

- OWASP Top 10 API Security Risks 2023, opened and verified: https://api-security.owasp.org/editions/2023/en/0x11-t10/
  - API1 Broken Object Level Authorization: check object-level authorization in every function that accesses data by user-supplied ID.
  - API2 Broken Authentication.
  - API3 Broken Object Property Level Authorization: excessive data exposure plus mass assignment.
  - API4 Unrestricted Resource Consumption.
  - API5 Broken Function Level Authorization.
  - API6 Unrestricted Access to Sensitive Business Flows.
  - API7 Server Side Request Forgery.
  - API8 Security Misconfiguration.
  - API9 Improper Inventory Management.
  - API10 Unsafe Consumption of APIs.
  - These ten risks structure the authorization, validation, rate limiting, inventory, and third-party consumption rules.

### Authentication and authorization protocols

- RFC 6749, OAuth 2.0 Authorization Framework: roles, authorization code flow, scopes, short-lived single-use codes.
- RFC 7636, Proof Key for Code Exchange (PKCE): code verifier and S256 challenge binding for public clients, now expected broadly.
- RFC 9700, OAuth 2.0 Security Best Current Practice (2025), referenced in search results as updating earlier guidance, including PKCE expectations and deprecation of implicit and password grants.
- OpenID Connect Core 1.0: identity layer on OAuth 2.0, ID token claims including issuer, subject, audience, expiry. Key distinction preserved in the skill: OAuth delegates authorization, OIDC authenticates the user.

### Databases, transactions, and indexing

- PostgreSQL documentation on explicit locking, found via official site search: https://www.postgresql.org/docs/13/explicit-locking.html
  - Note: this is a versioned page for PostgreSQL 13. Lock modes, conflicts, deadlock detection, and advisory locks are stable concepts, but the skill instructs readers to verify against docs for their exact version.
- PostgreSQL concepts confirmed through search results and documentation references: MVCC snapshots, read committed default, repeatable read snapshot behavior, serializable snapshot isolation with retryable serialization failures, B-tree, GIN, GiST, BRIN, partial, expression, and covering indexes, `EXPLAIN` versus `EXPLAIN ANALYZE`, vacuum and transaction ID wraparound prevention.
- Database theory synthesized from standard material: normalization to 3NF and BCNF, update and delete anomalies, ACID properties with consistency as an application invariant, isolation anomalies including dirty reads, non-repeatable reads, phantoms, lost updates, read skew, and write skew.

### Messaging, queues, and exactly-once effects

- Apache Kafka producer documentation, opened and verified: https://kafka.apache.org/33/javadoc/org/apache/kafka/clients/producer/KafkaProducer.html
  - Idempotent producer prevents duplicates from producer retries within a session. Transactional producer writes to multiple partitions atomically. Transactional guarantees end to end require consumers reading only committed messages, durable topic configuration, and stable transactional IDs. Application-level resends cannot be deduplicated by the producer.
  - Skill conclusion: platform guarantees are scoped. End-to-end exactly-once effects still need idempotent consumers, inbox tables, unique constraints, and idempotency keys for external side effects.
- Redis concepts synthesized from general documented behavior: data structures, persistence modes, asynchronous replication, streams with consumer groups and pending entries, pub/sub as at-most-once. Treated as cache and derived data unless operated as a database.

### Books and long-form references

- Martin Kleppmann, Designing Data-Intensive Applications (O'Reilly, 2017). Framing for reliability, scalability, maintainability, data models, storage engines, replication, partitioning, transactions, consistency models, consensus, batch and stream processing, and derived data. Concepts synthesized, not copied.
- Google, Site Reliability Engineering and The Site Reliability Workbook. SLIs, SLOs, error budgets, burn-rate alerting, four golden signals, and operational readiness framing.
- Domain-Driven Design concepts for aggregates, bounded contexts, ubiquitous language, and consistency boundaries, applied pragmatically rather than dogmatically.
- Release It! style resilience patterns: timeouts, circuit breakers, bulkheads, steady state, and failure modes. Applied as general engineering patterns.

### GitHub and ecosystem practice

- Agent Skills format practice: a skill folder with `SKILL.md`, YAML frontmatter with `name` and `description`, and imperative, self-contained instructions portable across AI tools.
- Ecosystem conventions synthesized: contract testing, expand-and-contract migrations, transactional outbox and inbox patterns, cursor pagination, idempotency keys, OpenTelemetry tracing with W3C trace context propagation, and containerized integration tests against real databases.

## Key synthesis decisions

- Modular monolith first. Microservices require a concrete scaling, team, isolation, or compliance reason. This counters resume-driven distribution while preserving clear boundaries.
- Relational database as default system of record. Other stores are derived or justified by access pattern.
- Authorization is treated as the highest-risk API area, following OWASP ranking, with function, object, and property level checks plus tenant scoping in queries.
- Idempotency plus at-least-once delivery is the honest default. Exactly-once is described as an effect achieved through deduplication and atomic state changes, not a transport promise.
- Consistency is named per operation. The skills avoid vague strong versus eventual claims and require read-your-writes, snapshot, serializable, or linearizable language where it matters.
- Migrations are expand-and-contract with throttled, resumable backfills. Rollback honesty is required because some changes only roll forward.
- Observability is part of done: structured logs, RED and USE metrics, traces, SLOs, alerts with runbooks, and audit trails.
- Data pipelines are idempotent, contract-checked, quality-gated, and replayable, with raw immutable landing data and reconciliation.

## Verified URLs

The following URLs were returned by search and, where noted, opened successfully on 2026-12-26:

- https://api-security.owasp.org/editions/2023/en/0x11-t10/ (opened)
- https://spec.openapis.org/oas/v3.1.1.html (opened)
- https://kafka.apache.org/33/javadoc/org/apache/kafka/clients/producer/KafkaProducer.html (opened)
- https://www.postgresql.org/docs/13/explicit-locking.html (search result on official domain)
- https://www.rfc-editor.org/rfc/rfc9110.html (URL present in search result text)
- https://www.rfc-editor.org/rfc/rfc9457.html (URL present in search result text)

## Gaps and limits

- GraphQL and gRPC official specifications were not opened directly in this pass. Rules are based on established schema evolution, authorization, complexity limiting, deadline, and protobuf compatibility practice. A follow-up pass should verify against the GraphQL specification and protobuf documentation for the versions in use.
- MySQL, SQLite, and Redis official documentation pages were not opened directly. Engine notes reflect well-established behavior and explicitly instruct verification against version-specific official docs before production changes.
- No live database, broker, or API was run to test examples. The skills are guidance documents, not tested code.
- Compliance topics such as GDPR, HIPAA, and PCI DSS are covered as engineering controls only. They are not legal advice.
- Vendor-specific managed service behavior, pricing, and limits change frequently and were intentionally kept out of the portable skills.
