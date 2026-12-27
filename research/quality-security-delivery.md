# Research Notes: Quality, Security, and Delivery

These notes record the sources behind three skills in this repository:

- `skills/testing-debugging-quality/SKILL.md`
- `skills/security-and-privacy/SKILL.md`
- `skills/devops-sre-observability/SKILL.md`

The skills synthesize these sources into original rules and workflows. No source text is copied. URLs below were checked on 2026-12-26 through web search and, for the core sources, by opening the pages directly. Standards and guidance change; re-verify version-specific claims before relying on them in a compliance context.

## Testing, debugging, and quality

### Test levels, size, and flakiness

- Google Testing Blog, "Where do our flaky tests come from?" Reports population-scale data showing larger tests flake far more than small tests, which supports pushing assertions to the lowest level that can catch the failure and treating flake rate as a quality metric.
  https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html
- The test pyramid tradition, popularized by Mike Cohn and summarized by Martin Fowler, and Google's small, medium, large test-size model in *Software Engineering at Google* (Winters, Manshreck, and Wright, O'Reilly, 2020), inform the level guidance. The skill deliberately avoids prescribing a fixed ratio, because the right mix depends on risk and architecture.

### Property-based testing and fuzzing

- Lampropoulos, Hicks, and Pierce, "Coverage Guided, Property Based Testing," *Proceedings of the ACM on Programming Languages* 3, OOPSLA, 2019. Combines property-based generation with coverage-guided mutation, showing why generated inputs plus explicit properties find bugs example tests miss.
  https://mhicks.me/papers/fuzzchick.pdf
- Lemieux, "Expanding the Reach of Fuzz Testing," UC Berkeley dissertation and technical report UCB/EECS-2021-43, 2021. Covers feedback-directed fuzzing, structure-aware mutation, and generator-based approaches, informing the fuzzing and corpus guidance.
  https://www2.eecs.berkeley.edu/Pubs/TechRpts/2021/EECS-2021-43.pdf
- QuickCheck (Claessen and Hughes, 2000) originated property-based testing; Hypothesis and similar libraries popularized shrinking and stateful testing. The skill's property catalog (round-trip, idempotence, oracle, metamorphic) is standard practice synthesized from this literature.

### Mutation testing

- Vikram et al., "Guiding Greybox Fuzzing with Mutation Testing," ISSTA 2023. Mutation testing assesses whether tests detect injected faults, a stronger signal than execution coverage, at significant computational cost. This supports the skill's selective use on critical modules.
  https://rohan.padhye.org/files/mu2-issta23.pdf

### Contract testing

- Pact documentation, "Introduction." Defines contract testing as checking each application in isolation against a documented shared understanding, and consumer-driven contracts as recording only the interactions consumers actually use. Basis for the contract testing rules and the deployment compatibility gate.
  https://docs.pact.io/

### Load and performance testing

- Grafana k6 documentation, "Thresholds." Thresholds are pass and fail criteria over metrics such as error rate and latency percentiles, which is the model the skill requires: performance criteria defined before the run and enforced in automation.
  https://grafana.com/docs/k6/next/using-k6/thresholds/
- Percentile reporting and coordinated omission are standard performance engineering concerns; the skill mandates percentile reporting and arrival-rate models where the real system is open-loop.

### Debugging method

- Cleve and Zeller, "Finding Failure Causes through Automated Testing," AADEBUG 2000, and Zeller's delta debugging work and book *Why Programs Fail* (Morgan Kaufmann, 2009). Delta debugging isolates failure-inducing circumstances by systematically testing subsets, which grounds the reproduce, minimize, hypothesize, prove-cause workflow.
  https://arxiv.org/html/cs/0012009v1

## Security and privacy

### Application security standards

- OWASP Application Security Verification Standard (ASVS) 5.0.0, published 30 May 2025. A framework of testable security requirements for designing, developing, and testing web applications and services, organized in levels of increasing rigor. The skill recommends Level 2 for most sensitive-data applications and Level 3 for high-assurance systems, and uses versioned requirement references.
  https://asvs.owasp.org/
- OWASP Top 10:2021. The awareness list of critical web application risk categories: broken access control, cryptographic failures, injection, insecure design, security misconfiguration, vulnerable and outdated components, identification and authentication failures, software and data integrity failures, security logging and monitoring failures, and server-side request forgery. The skill's structure maps closely to these categories while going deeper than an awareness list.
  https://top10.owasp.org/2021/
- OWASP Cheat Sheet Series, "Password Storage." Current guidance: Argon2id first choice with stated minimum parameters, then scrypt, bcrypt for legacy, PBKDF2 where FIPS compliance requires it, unique salts, and optional pepper stored outside the database.
  https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- OWASP Cheat Sheet Series, "Cryptographic Storage." Minimize stored sensitive data, use authenticated encryption, manage keys in dedicated systems separate from the data, and never store passwords with reversible encryption.
  https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html

### Secure development and identity

- NIST SP 800-218, Secure Software Development Framework (SSDF) Version 1.1. Outcome-based practices in four groups: Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities. Grounds the secure development lifecycle section.
  https://csrc.nist.gov/projects/ssdf
- NIST SP 800-63, Digital Identity Guidelines, Revision 4 (final July 2025). Risk-based identity proofing, authentication, and federation assurance levels, including phishing-resistant authenticators and syncable passkeys. Grounds the authentication and session guidance.
  https://pages.nist.gov/800-63-4/

### Threat modeling

- Shostack, *Threat Modeling: Designing for Security* (Wiley, 2014), and the Threat Modeling Manifesto's four questions: what are we working on, what can go wrong, what are we going to do about it, and did we do a good job. STRIDE originated at Microsoft (Kohnfelder and Garg, 1999) as a threat category checklist. The skill adds privacy threats that STRIDE does not cover.

### Supply chain

- SLSA (Supply-chain Levels for Software Artifacts) specification. Incremental levels describing supply chain security guarantees, provenance attestations, and build integrity, with explicit non-goals such as code quality and developer trust. Grounds the provenance, signing, and verification guidance.
  https://slsa.dev/spec/v1.2/about

### Privacy

- Cavoukian, Privacy by Design foundational principles (2009, revised 2011): proactive not reactive, privacy as the default, embedded into design, positive-sum functionality, end-to-end lifecycle protection, visibility and transparency, and respect for user privacy. Reflected in GDPR Article 25, data protection by design and by default, and related regulator guidance such as the UK ICO. The skill translates these into engineering rules on minimization, purpose limitation, retention, deletion, and defaults, and notes it is not legal advice.
  https://en.wikipedia.org/wiki/Privacy_by_design

## DevOps, SRE, and observability

### Continuous delivery research

- DORA, "Capabilities: Continuous delivery." Continuous delivery is the ability to release changes of all kinds on demand, quickly, safely, and sustainably, driven by test automation, deployment automation, and loosely coupled architecture and teams. DORA research associates these practices with higher delivery performance and reliability, refuting a speed-versus-stability trade-off.
  https://dora.dev/capabilities/continuous-delivery/
- DORA State of DevOps reports and the book *Accelerate* (Forsgren, Humble, and Kim, IT Revolution, 2018) ground the four delivery metrics: deployment frequency, lead time for changes, change failure rate, and time to restore service.

### SRE practice

- Google, *Site Reliability Engineering* and *The Site Reliability Workbook* (O'Reilly; free at sre.google). Core concepts used: SLIs as ratios of good to total events, SLOs, error budgets as a decision policy, golden signals, alerting on symptoms, toil limits, and blameless postmortems.
- SRE Workbook, "Implementing SLOs." SLOs specify target reliability, guide prioritization through error-budget impact, and require an error budget policy agreed in advance.
  https://sre.google/workbook/implementing-slos/
- SRE Workbook, "Alerting on SLOs." Evaluates alerting strategies by precision, recall, detection time, and reset time, and recommends multi-window, multi-burn-rate alerts: page on fast budget consumption, ticket on slow burn. The skill adopts this model with the workbook's starting thresholds as defaults to tune.
  https://sre.google/workbook/alerting-on-slos/
- SRE Book, "Postmortem Culture: Learning from Failure." Postmortems document impact, mitigation, root causes, and preventive actions, and are blameless: focused on systemic causes rather than individual fault.
  https://sre.google/sre-book/postmortem-culture/
- Google SRE incident management guidance, based on the Incident Command System, with incident commander, operations lead, and communications lead roles.
  https://sre.google/resources/practices-and-processes/incident-management-guide/

### Observability standards

- OpenTelemetry documentation, "Signals." OpenTelemetry collects, processes, and exports traces, metrics, and logs, with baggage and profiles in development, sharing context propagation and semantic conventions. Grounds the signal model and correlation guidance.
  https://opentelemetry.io/pl/docs/concepts/signals/
- Majors, Fong-Jones, and Miranda, *Observability Engineering* (O'Reilly, 2022), informs the emphasis on high-cardinality, event-based debugging and asking new questions without new code, balanced in the skill against telemetry cost and cardinality discipline in metrics.

### Containers, Kubernetes, and infrastructure as code

- Docker documentation, "Building best practices." Multi-stage builds, minimal trusted base images, ephemeral containers, one concern per container, and excluding irrelevant files from the build context.
  https://docs.docker.com/build/building/best-practices
- Kubernetes production guidance synthesized from the project's documented practices: resource requests and limits, probes, replicas with disruption budgets, pod security standards, network policies, least-privilege RBAC, GitOps-managed manifests, and tested backups. Specific manifest syntax should always be checked against the current Kubernetes documentation for the target version.
- Infrastructure as code practice synthesized from HashiCorp Terraform recommended practices and general platform engineering: version control, remote locked state, small versioned modules, plan review, policy as code, drift detection, and secrets kept out of code and state.

## Books referenced

- Winters, Manshreck, and Wright, *Software Engineering at Google*, O'Reilly, 2020.
- Zeller, *Why Programs Fail*, Morgan Kaufmann, 2009.
- Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.
- Forsgren, Humble, and Kim, *Accelerate*, IT Revolution, 2018.
- Beyer, Jones, Petoff, and Murphy, eds., *Site Reliability Engineering*, O'Reilly, 2016.
- Beyer et al., *The Site Reliability Workbook*, O'Reilly, 2018.
- Majors, Fong-Jones, and Miranda, *Observability Engineering*, O'Reilly, 2022.
- Humble and Farley, *Continuous Delivery*, Addison-Wesley, 2010.

## Known gaps and limits

- Version-sensitive details, such as OWASP password hashing parameters, ASVS requirement numbering, NIST guidance revisions, and SLSA levels, must be re-verified against the current editions before compliance use.
- Legal privacy duties vary by jurisdiction and sector. The security skill gives engineering rules, not legal advice; regulated systems need qualified counsel and a formal assessment.
- Kubernetes, cloud provider, and tool-specific syntax is intentionally kept at the practice level. Always check current vendor documentation for the exact version in use.
- Performance, chaos, and load guidance assumes authorization and isolation. Testing against systems you do not own or lack permission to test is out of scope.
- These skills cover quality, security, privacy, delivery, and operations. They do not replace domain-specific standards for safety-critical, medical, financial, or industrial control systems.
