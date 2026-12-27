# Research Notes — System Design, Algorithms, and Data Structures

Purpose: source trail and synthesis notes for `skills/system-design/SKILL.md` and `skills/algorithms-and-data-structures/SKILL.md`. Content in the skills is original synthesis. No copyrighted text is copied. URLs below were returned by web search during authoring and are cited verbatim.

## Method

- Searched for primary or authoritative material first: distributed systems papers, Google SRE material, university algorithms courses, textbook pages, and established open references.
- Cross-checked concepts across at least two source types where practical: paper plus course/book summary, or documentation plus paper.
- Converted research into decision rules, formulas, failure modes, checklists, and worked examples rather than summaries of any single source.
- Treated vendor and blog material as secondary. Core rules rely on widely established theory and production practice: CAP/PACELC, consensus, quorum replication, queueing, SLO/error budgets, complexity analysis, graph/DP/greedy correctness conditions, streaming sketches, and external-memory cost models.

## System design sources

### CAP, PACELC, consistency tradeoffs

- Gilbert and Lynch formalized Brewer's CAP conjecture for atomic/linearizable registers in an asynchronous network with message loss. Practical lesson used in the skill: CAP is about behavior during partition, not a generic pick-two slogan.
- Abadi's PACELC adds the normal-operation tradeoff: else, latency versus consistency. The skill applies consistency choice per operation and includes latency cost of synchronous coordination.
- Sources consulted:
  - https://bitsandtheory.com/lessons/distributed-systems/consistency-and-scale/cap-and-pacelc
  - https://lab.kindlingstudio.ca/en/distributed/cap/
  - https://ronutz.com/en/glossary/pacelc/

### Consensus and replicated logs

- Raft separates leader election, log replication, and safety, with terms, log matching, election restriction, membership change, snapshots, and client deduplication concerns. The skill uses consensus for metadata/coordination/strongly consistent replicated state, warns against casual implementation, and adds fencing/lease cautions.
- Sources consulted:
  - https://raft.github.io/raft.pdf
  - https://ec528.github.io/papers/atc14-paper-ongaro.pdf

### Dynamo-style availability, partitioning, quorums

- Dynamo combines consistent hashing with virtual nodes, successor-list replication, vector clocks, sloppy quorums, hinted handoff, read repair, and anti-entropy to keep writes available and reconcile divergence later. The skill generalizes this into partition-key choice, hot-key handling, quorum limits, conflict resolution, and the warning that `R + W > N` overlap alone is not linearizability.
- Sources consulted:
  - https://semicolony.dev/papers/dynamo
  - https://blog.scottlogic.com/2020/09/08/deconstructing-dynamo.html
  - https://www.cse.iitb.ac.in/~cs695/slides_pdf/13-dynamo.pdf

### Spanner, external consistency, clock uncertainty

- Spanner shows globally distributed, synchronously replicated transactions with external consistency, enabled by exposing clock uncertainty through TrueTime and waiting out uncertainty at commit. The skill uses this to teach clock skepticism, commit latency cost, and why strong global consistency is possible but never free.
- Sources consulted:
  - https://research.google.com/pubs/archive/39966.pdf
  - https://semicolony.dev/papers/spanner

### Data-intensive systems: replication, partitioning, transactions, derived data

- Designing Data-Intensive Applications organizes the field around reliability/scalability/maintainability, storage engines, replication topologies, partitioning and rebalancing, transaction isolation anomalies, consistency/consensus, batch and stream processing, and derived data. The skill turns this into source-of-truth discipline, isolation anomaly awareness, outbox/inbox patterns, rebuildable derived views, and expand-and-contract evolution.
- Sources consulted:
  - https://blog.warteamx.com/blog/books/designing-data-intensive-applications-review/
  - http://dev.to/mseada/designing-data-intensive-applications-replication-partitioning-quorums-10kk

### Queues, logs, streams, delivery semantics

- Kafka's log model gives partitioned append-only records, offsets, replay, consumer groups, and ordering per partition. Exactly-once processing is bounded to atomic read-process-write inside Kafka; external side effects still need idempotency. The skill generalizes delivery semantics, backpressure, schema evolution, watermarks/late data, dead-letter handling, and replay safety.
- Sources consulted:
  - https://dl.acm.org/doi/10.1145/3448016.3457556
  - https://www.confluent.io/resources/white-paper/distributed-stream-processing-in-kafka/
  - https://docs.confluent.io/platform/7.5/streams/concepts.html

### SRE, SLOs, error budgets, capacity, overload

- Google SRE material frames reliability through SLIs, SLOs, error budgets, monitoring golden signals, capacity planning, overload handling, release safety, incident response, and postmortems. The skill includes availability math, burn-rate thinking, load shedding, metastable failure prevention, progressive rollout, backup-restore testing, and operability requirements.
- Sources consulted:
  - https://sre.google/sre-book/part-I-introduction/
  - https://sre.google/workbook/implementing-slos/
  - https://sre.google/workbook/index/
  - https://sre.google/resources/book-update/slos/

### Queueing, Little's Law, latency/throughput/concurrency

- Little's Law `L = lambda * W` links concurrency, throughput, and latency in stable systems. Queueing intuition shows latency exploding as utilization approaches saturation. The skill uses this for pool sizing, concurrency limits, headroom, bounded queues, and retry-storm prevention.
- Sources consulted:
  - https://nitinkc.github.io/GatlingLearning/theory/02b-performance-laws-queuing/
  - https://prism.nicofortuin.com/systems/littles-law/
  - https://backendroadmap.com/system-design/01-core-fundamentals/09-throughput-and-littles-law/

### API security and abuse

- OWASP API Security risks informed the design-level controls: object-level authorization, authentication, property-level authorization, unrestricted resource consumption, function-level authorization, sensitive business flows, SSRF, misconfiguration, inventory, and unsafe third-party consumption. The skill translates these into rate limits, quotas, schema validation, tenant isolation, and cost caps.
- Sources consulted:
  - https://archive.owasp.org/index.php/OWASP_API_Security_Project
  - https://apisecurity.io/encyclopedia/content/owasp-api-security-top-10-cheat-sheet-us-letter.pdf

## Algorithms and data structures sources

### University algorithms curriculum

- MIT algorithms material covers asymptotic analysis, interfaces versus data structures, sorting, hashing, graph search, shortest paths, dynamic programming, and NP-completeness. Advanced MIT material extends to randomized algorithms, network flow, linear programming, approximation, streaming, online algorithms, parallel algorithms, computational geometry, and external-memory/cache-oblivious algorithms. The skill mirrors this breadth while emphasizing production selection and testing.
- Sources consulted:
  - https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/pages/syllabus/
  - https://courses.csail.mit.edu/6.854/20/info.html

### Erickson Algorithms textbook

- Jeff Erickson's open textbook is proof-oriented: recursion, backtracking, dynamic programming, greedy algorithms with exchange arguments, graph algorithms, MST, shortest paths, flows/cuts, and NP-hardness. The skill adopts the proof discipline: state invariants, prove greedy choice safety, define DP state precisely, and recognize NP-hardness early.
- Sources consulted:
  - https://gwern.net/doc/www/jeffe.cs.illinois.edu/474512b3ca7dcd6b26f1eff56b913fccb63d6c0c.html
  - https://everything.study/carleton/comp/3804

### CP-Algorithms open reference

- CP-Algorithms is a broad open reference for competitive-programming algorithms and data structures: algebra, data structures, DP, geometry, graphs, strings, numerical methods, combinatorics, and linear algebra. The skill uses it as a coverage check for families such as segment/Fenwick trees, suffix structures, FFT, DSU, matching, and geometry, while explicitly rejecting competitive-programming code style for production.
- Sources consulted:
  - https://raw.githubusercontent.com/cp-algorithms/cp-algorithms/master/README.md
  - https://github.com/CP-Algorithms

### Streaming algorithms and sketches

- Count-Min Sketch estimates frequencies with one-sided error for nonnegative updates, sized by epsilon and delta, useful for heavy hitters and weak for rare items. HyperLogLog estimates cardinality with relative standard error about `1.04 / sqrt(m)` and merges by register-wise maximum. The skill includes sizing intuition, error semantics, mergeability, and the rule never to use sketches for exact billing/security/audit counts.
- Sources consulted:
  - https://bitsandtheory.com/lessons/data-structures-and-algorithms/randomized-algorithms-and-sketches/count-min-sketch-and-hyperloglog
  - https://university.kurz.fyi/computer-science/specialization/track-c-theory/streaming-algorithms-and-sketches
  - https://notes.elimelt.com/algorithms/probabilistic/hyperloglog-count-min

### External-memory and cache-oblivious algorithms

- External-memory research models cost as block transfers between memory levels and emphasizes locality, sorting/merging/distribution paradigms, B-trees, extendible hashing, filtering, and bootstrapping. Cache-oblivious algorithms aim for near-optimal transfers across hierarchy levels without tuning to cache size/block size. The skill applies this to B-trees, LSM trees, sequential scans, batching, CSR graphs, buffer reuse, and avoiding pointer chasing.
- Sources consulted:
  - https://dl.acm.org/doi/10.1145/384192.384193
  - https://www.khoury.northeastern.edu/home/pandey/courses/cs6530/fall22/papers/storage/Vit.IO_survey.pdf
  - https://www.researchgate.net/publication/221209256_Cache-Oblivious_Algorithms_and_Data_Structures

## Synthesis decisions

- System design skill is organized as an engineering workflow: clarify, estimate, model data/API, choose architecture, specify guarantees, analyze failure, secure, operate, cost, migrate, review. This prevents component-name answers.
- Algorithms skill is organized as selection by constraints: model problem, analyze complexity, choose structure, apply family, prove invariant, implement safely, test differentially, benchmark realistically.
- Both skills include worked examples and anti-patterns because senior judgment is mostly recognizing when a fashionable solution is wrong for the constraints.
- Both skills distinguish interview performance from production responsibility. Interviews reward structured tradeoff narration; production additionally requires ownership, migration, security, cost, on-call, rollback, and deletion.

## Gaps and limits

- No paywalled book text was reproduced or directly quoted. Book influence is through public summaries, tables of contents, papers, course pages, and established concepts.
- Product-specific limits and pricing change frequently and were intentionally kept generic. A production design must verify current cloud/database/broker limits, quotas, and prices at decision time.
- Formal verification, advanced consensus variants, CRDT theory, distributed transaction protocols, and complexity theory are covered at decision-rule depth, not textbook proof depth.
- Benchmark numbers are rules of thumb for estimation. Real capacity and algorithm performance require measurement on target hardware, data distribution, and workload.
- Security content is design-level. Regulated systems still need dedicated threat modeling, compliance review, cryptography review, and penetration testing.

## Verification

- Each cited URL above was returned verbatim by browser search during authoring.
- Skill files start with YAML frontmatter containing `name` and `description`.
- Word counts and file paths are reported in the handoff after writing and counting the files.
