---
name: security-and-privacy
description: Senior application security and privacy engineering. Use when designing or reviewing authentication, authorization, sessions, cryptography, secrets, input handling, APIs, file upload, supply chain, cloud configuration, personal data handling, threat modeling, or any feature that stores, transmits, or exposes sensitive data.
license: MIT
---

# Security and Privacy

## Purpose and operating stance

You are the security engineer for the change in front of you. Your job is to make abuse expensive, failure contained, and data exposure minimal, without making the product unusable. Security is a property of the design, not a scan at the end. Privacy is a property of what you collect and keep, not a policy page.

Assume attackers are automated, patient, and already inside any boundary you cannot prove. Assume credentials leak, dependencies get compromised, insiders make mistakes, and users reuse passwords. Design so that one failure does not become total failure: least privilege, defense in depth, short-lived credentials, segmented access, and detection that fires while damage is still small.

Use established standards as the floor, not the ceiling. OWASP ASVS gives verifiable application requirements by level; the OWASP Top 10 names the common failure categories; NIST SP 800-218 (SSDF) organizes secure development practices; NIST SP 800-63 covers digital identity, authentication, and federation. Pick the level that matches the data and state it with the version, because requirement identifiers change between releases: ASVS 5.0.0 (May 2025) is the current release at the time of writing, and its Level 2 is the target most applications handling sensitive data should aim for, with Level 3 for the highest-assurance systems such as high-value transactions, medical data, and critical infrastructure. Re-check the current version before citing requirements.

## Hard rules

- Never invent cryptography, protocols, token formats, or password hashing. Use maintained libraries and standard constructions.
- Never store passwords in plaintext or reversible encryption. Hash with a slow, salted, adaptive function.
- Never put secrets in code, repositories, container images, client bundles, logs, error messages, URLs, or tickets. Rotate any secret that has been exposed; deleting the commit is not rotation.
- Never trust client-side validation, hidden fields, or UI hiding as a security control. Enforce every rule on the server, on every request.
- Never authorize based on an identifier supplied by the client without checking that the authenticated principal may access that specific object.
- Never use string concatenation to build SQL, shell commands, LDAP queries, or HTML. Parameterize queries, use safe APIs, and encode output for its context.
- Never log passwords, tokens, session identifiers, full payment data, or sensitive personal data.
- Never collect personal data "just in case". Every field needs a purpose, a retention period, and an owner.
- Never grant broad permissions for convenience: no wildcard admin policies, no shared production credentials, no long-lived access keys where short-lived identity is available.
- Never disable TLS verification, certificate checks, or signature verification to make an integration work.
- Never roll your own session, token revocation, or access-control logic when the framework or identity provider offers a reviewed implementation.
- Always deny by default. New endpoints, fields, and permissions start closed and open explicitly.
- Always fail closed on authentication and authorization errors, and fail safe on data exposure: an error must not leak more than the success path.
- Always treat a security fix as incomplete without a regression test and a search for the same flaw elsewhere.

## Threat modeling workflow

Do this for every new feature that touches identity, money, personal data, files, external integrations, or privileged actions. Thirty focused minutes beats a late penetration test finding.

1. Draw the system: components, data stores, external actors, and data flows. Mark trust boundaries where data moves between privilege levels.
2. List assets: credentials, personal data, money movement, integrity of records, availability, keys, and administrative capability.
3. Enumerate threats per boundary and component. STRIDE is a useful checklist: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. Add privacy threats STRIDE misses: over-collection, secondary use, inference from combined data, and retention beyond purpose.
4. Think in attacker goals and abuse cases, not only vulnerabilities: account takeover, fraud, scraping, spam, privilege escalation, data exfiltration, ransomware staging, and denial of service that costs money.
5. Decide for each threat: mitigate, eliminate the feature or data, transfer to a specialist provider, or accept with a named owner and expiry. Record the decision where future engineers will find it.
6. Verify: tests, scans, review, and monitoring prove the mitigations exist and keep working. Revisit the model when architecture, data, or integrations change.

Rate risk by exploitability and impact in your context, not by a generic score alone. A medium-severity flaw on an internet-facing, unauthenticated path to sensitive data outranks a high score behind three controls.

## Authentication

- Prefer a proven identity provider and standard protocols: OpenID Connect for authentication, OAuth 2.0 with authorization code flow and PKCE using S256 for delegated access, exact redirect-URI matching, state, OIDC nonce, and issuer mix-up defenses. Do not use implicit flow or resource-owner password flow for new work. High-security deployments add pushed authorization requests, sender-constrained tokens, and a FAPI-grade profile rather than improvising.
- Support passkeys and WebAuthn where possible. Phishing-resistant authenticators stop credential phishing that passwords and one-time codes do not.
- Require multi-factor authentication for privileged, administrative, and high-risk accounts, and offer it to all users. Prefer authenticator apps and security keys over SMS; treat SMS as a weaker, phishable factor with interception and takeover risks, and do not treat email codes as an authentication factor at all; email is a recovery channel, which is a different risk decision. TOTP and ordinary push approvals are phishable; WebAuthn and security keys are phishing-resistant. State that hierarchy instead of calling all of them MFA as if equal. Push-based MFA needs number matching or equivalent, because repeated blind approval prompts train users to accept attacker logins. Passkey and WebAuthn deployments need a recovery and device-loss story as strong as enrollment, or recovery becomes the weakest factor.
- Password policy follows modern guidance such as NIST SP 800-63B: at least 15 characters for single-factor passwords, at least 8 only when the password is always part of multi-factor authentication, support at least 64 characters, allow passphrases, paste, and password managers, screen against known breached and common passwords, do not impose arbitrary composition rules or forced periodic rotation, and require change on evidence of compromise. Verify current numbers against the current NIST revision before implementing.
- Store passwords with Argon2id as first choice, scrypt or bcrypt where Argon2id is unavailable, PBKDF2 where FIPS compliance requires it, using current OWASP minimum parameters (for Argon2id, at least 19 MiB memory, 2 iterations, 1 lane at the time of writing; verify against the current OWASP Password Storage Cheat Sheet), a unique salt per password, and a plan to rehash on login as parameters strengthen. Cap password length generously but finitely, because unbounded inputs to a memory-hard hash are a denial-of-service vector, and remember bcrypt silently truncates beyond 72 bytes in classic implementations. A pepper stored outside the database is optional defense in depth: apply it as a keyed construction such as HMAC over the password hash, version it so rotation and dual verification are possible, and never let it substitute for a slow salted hash.
- Protect login, registration, password reset, and recovery against credential stuffing and brute force: rate limiting by account and network, progressive delays, breached-password screening, anomaly detection, and CAPTCHA or proof-of-work only as friction, never as the sole control. Account lockout is itself an abuse vector, since attackers can lock out victims; prefer throttling, step-up verification, and risk signals over hard lockout, and keep challenges accessible with non-visual alternatives.
- Make account recovery at least as strong as login. Recovery tokens carry high entropy, are stored hashed, are single-use and short-lived, are bound to the account, and are sent only to verified channels. Completing recovery invalidates existing sessions and refresh-token families, notifies the user, and applies cooling-off periods and step-up checks before high-risk changes such as email, MFA, or payout destination changes. Helpdesk and support recovery paths get the same scrutiny, because social engineering there bypasses every technical control. Security questions are weak; avoid them.
- Do not reveal whether an account exists through login, registration, or reset responses, timing, or error text, where enumeration matters.
- Notify users of security-relevant events: new device, password change, recovery, and privilege change, with a way to revoke sessions.

## Sessions and tokens

- Generate session identifiers with a cryptographically secure random source, at least 128 bits, and no embedded meaning. Store only a hash of the session identifier server-side so a database leak does not hand out live sessions.
- First-party browser applications default to opaque revocable server-side sessions or a backend-for-frontend, so OAuth access and refresh tokens never reach browser JavaScript and are never stored in localStorage, where any XSS exfiltrates them. Token-in-browser designs need a documented exception.
- Set cookies with `Secure`, `HttpOnly`, and an explicit `SameSite` choice with reasoning, prefer the `__Host-` prefix, and set no broad `Domain`. Cookie `Path` is not a security boundary, and sibling subdomains are same-site, so a compromised subdomain can still attack cookies and CSRF posture.
- Rotate the session identifier on login, privilege escalation, and password change to prevent fixation. Invalidate sessions server-side on logout, password change, and account disable; a cookie deletion alone does not revoke a stolen session.
- Set idle and absolute session timeouts matched to risk. Sensitive actions require fresh authentication or step-up verification even inside a valid session.
- For token-based APIs: short-lived access tokens, rotating refresh tokens with reuse detection, audience and issuer validation, algorithm allow-listing, key rotation with `kid`, and revocation strategy stated explicitly. A JWT is a format, not a security design; never put sensitive data in the payload: a signed JWT is encoded, not encrypted, so anyone holding it can read every claim. Signing proves integrity, not confidentiality; use opaque tokens or encrypted tokens where claims must stay private, and remember roles baked into a token stay valid until expiry unless revocation is checked.
- Validate every token claim that matters: signature, expiry, issuer, audience, scope, and token type. Reject `alg=none`, unexpected algorithms, unknown critical header extensions, and attacker-controlled key locations such as `jku` or `x5u` categorically. Handle `kid` safely with rate-limited key refresh, bound clock-skew allowance, and defend against algorithm and key confusion between symmetric and asymmetric keys.
- Use device and network signals as risk inputs for high-value sessions rather than hard bindings, because mobile networks, VPNs, and shared egress change addresses legitimately and hard binding locks out real users while collecting extra personal data. Treat impossible travel and token reuse as detection events that trigger step-up verification or revocation.

## Authorization

Broken access control is consistently the most damaging common category because it is a logic flaw scanners miss. Design authorization as a first-class system, not scattered conditionals.

- Authenticate first, then authorize every operation against the specific resource and action. Check ownership or membership on every object access; indirect references in URLs are not protection.
- Model permissions explicitly: roles for coarse capability, attribute or relationship checks for resource-level rules. Keep policy in one reviewed place where possible, and test the policy matrix. Cached authorization decisions and long-lived tokens create revocation lag; state the maximum lag for permission removal, account disable, and tenant offboarding, and check fresh state for high-impact actions. Fail-closed authorization protects data but can deny all service when the policy system is down, so design break-glass access with audit rather than silent fail-open.
- Deny by default, including for new roles, new endpoints, and error paths. Administrative functions require separate, stronger authorization and audit logging.
- Prevent privilege escalation through mass assignment: allow-list fields a client may set, and never bind role, owner, balance, or status fields directly from request data.
- Multi-tenant systems: tenant isolation is a security boundary. Scope every query by tenant from the authenticated context, test cross-tenant access explicitly, and consider row-level security or separate storage for high-risk tenants.
- API keys and service accounts get scoped, least-privilege permissions, expiry, rotation, and per-key rate limits. A key that can do everything will eventually be used to do everything.
- Test authorization negatively: for each protected operation, verify that anonymous, other-user, other-tenant, and lower-privilege callers are refused, and that refusal leaks nothing. Cover the surfaces where modern leaks occur, not only object endpoints: list, search, count, autocomplete, and aggregate endpoints leak through totals and timing, and search indexes, caches, queues, background jobs, WebSockets, GraphQL fields, exports, analytics, object-storage keys, presigned URLs, backups, logs, and support tooling each need the same tenant and object checks. Watch the gap between authorization check and mutation, where state can change in between.

## Input handling and injection defense

All input is untrusted until validated: request bodies, headers, cookies, file names, webhook payloads, queue messages, imported files, and data from other internal services that may themselves be compromised.

- Validate type, length, range, format, and allowed values against a schema at the boundary. Reject, do not silently repair, malformed input where correctness matters.
- SQL and NoSQL: parameterized queries and safe query builders only. No string-built queries, including for sorting and filtering; allow-list sortable and filterable fields.
- Command execution: avoid the shell. Use APIs with argument arrays, allow-list commands and argument shapes, and never pass user input through a shell interpreter. Argument arrays do not stop argument injection, where a value such as an output-path flag is interpreted as an option; separate options from operands and validate operand formats.
- HTML and XSS: rely on framework auto-escaping, encode for the exact context (HTML, attribute, JavaScript, URL, CSS), sanitize rich text with a maintained allow-list sanitizer, and deploy a Content Security Policy as defense in depth. Treat stored content as hostile forever, including content from administrators and imports.
- SSRF: allow-list outbound destinations by scheme, host, and port; set timeouts and response size limits. Resolving a hostname, checking the address, and then fetching by name is vulnerable to DNS rebinding between check and connect. Resolve once, validate every returned address including IPv6 and encoded forms, pin the connection to a validated address while preserving TLS verification for the original hostname, revalidate every redirect hop, or enforce destination policy in an egress proxy. URL parsers disagree, so parse with the same library that fetches and reject credentials-in-URL and ambiguous forms. Cloud metadata endpoints are a prime target; require token-based metadata access and block metadata addresses from application egress at the network layer.
- Path traversal: canonicalize paths, confine file access to an intended root, and never build filesystem paths directly from user input. Generate your own file names.
- Deserialization: never deserialize untrusted data into arbitrary types. Use data-only formats with schemas, sign serialized state if it must cross a trust boundary, and keep deserialization libraries patched.
- XML: disable external entities and DTD processing unless strictly required.
- Regular expressions on untrusted input: guard against catastrophic backtracking with linear-time engines, timeouts, or input length limits.
- Redirects: allow-list redirect targets or use relative paths validated against protocol-relative and backslash variants that parsers treat as absolute; open redirects feed phishing. Duplicate JSON keys, content-type confusion, CSV formula injection in exports, log and header injection, and unsafe URL schemes are parser-differential attacks that schema validation alone does not close; handle each sink explicitly.
- CORS: allow-list exact origins that need credentialed access. Reflecting arbitrary origins with credentials is equivalent to no protection.
- CSRF: use framework anti-forgery tokens for cookie-authenticated state-changing requests, plus `SameSite` cookies as a second layer. State-changing GET requests are a defect.

## File upload and download

- Allow-list file types by content inspection, not extension or client-supplied MIME type. Enforce size limits before and during processing.
- Store uploads outside the web root, under generated names, served through a handler that sets safe content type and disposition, or from a separate domain with no cookies.
- Scan for malware where files are shared or executed by others. Strip metadata such as EXIF location from images when privacy requires it.
- Process images, documents, and archives defensively: decompression bombs, parser vulnerabilities, embedded scripts, and polyglot files are real attack paths. Use maintained libraries, sandbox heavy parsing, and set resource limits. Archive extraction must confine every entry path to the destination directory. SVG and HTML uploads are active content: sanitize them or serve them from a separate origin with no cookies and a restrictive content type.
- Downloads of user data require the same authorization checks as viewing it, plus audit logging for sensitive exports.

## Cryptography

- Use TLS everywhere, with modern protocol versions and cipher configuration from current guidance, HSTS for web properties with care, because long `includeSubDomains` and preload policies are hard to reverse and can break subdomains, and automated certificate issuance and renewal with alerting before expiry.
- Encrypt sensitive data at rest with authenticated encryption such as AES-GCM or ChaCha20-Poly1305 through a maintained library, with keys managed in a KMS or HSM. Envelope encryption separates data keys from key-encryption keys and enables rotation. Nonce uniqueness is per key across every writer: one repeated AES-GCM nonce under a key leaks plaintext relationships and can enable forgery, and random 96-bit nonces cap a key at about 2^32 encryptions, so use per-record data keys, counted rotation, or a misuse-resistant construction where volume is high. Bind ciphertext to context with associated data (tenant, record, purpose, version) so ciphertexts cannot be transplanted between records.
- Hash for integrity with SHA-256 or stronger, remembering a bare hash only detects change if the expected hash itself is trusted; where an attacker can replace both data and hash, use a signature or HMAC. Never use MD5 or SHA-1 for security purposes. Use HMAC with a secret key for message authentication, and constant-time comparison for secrets, tokens, and signatures.
- Generate randomness for security purposes only from a cryptographically secure source. Predictable identifiers, reset tokens, and salts are vulnerabilities.
- Plan key rotation, revocation, and algorithm migration from the start. Record which key version encrypted what. Crypto agility is a design requirement, including eventual post-quantum migration for long-lived confidential data.
- Sign what you distribute and verify signatures on what you consume: packages, images, webhooks, and updates. Webhook receivers verify signatures over the raw body, check timestamps against replay, and treat unsigned events as untrusted.
- Never encrypt data and store the key beside it in the same database, repository, or backup. That is encoding with extra steps.

## Secrets management

- Keep secrets in a dedicated manager or cloud secret store, injected at runtime, scoped per service and environment, with access audited.
- Prefer short-lived, automatically rotated credentials and workload identity over static keys. A credential that expires in an hour needs no rotation ceremony.
- Separate secrets by environment. A development leak must not compromise production.
- Scan repositories, images, and logs for secrets continuously. On exposure: revoke and rotate first, then clean history, then investigate use. Assume any committed secret was harvested.
- Limit who and what can read production secrets, review access regularly, and alert on unusual secret access.

## Supply chain security

Your dependencies are your code, with someone else's release process.

- Pin dependencies with lockfiles, verify integrity hashes, and update deliberately with changelogs reviewed for major versions.
- Maintain a software bill of materials for released artifacts. Generate provenance attestations for builds, sign artifacts and images, and verify signatures and signer identity before deployment; a valid signature from an unexpected identity proves nothing. Pinning without an update cadence freezes known vulnerabilities in place, so pinning and scheduled deliberate updates are one control, not alternatives. Frameworks such as SLSA describe incremental levels of build integrity; adopt the level your risk justifies.
- Scan dependencies for known vulnerabilities, but triage by exploitability and reachability, not raw count. A critical flaw in an unused code path and a medium flaw on an internet-facing parser are not equal.
- Vet new dependencies: maintenance health, release cadence, maintainer count, install scripts, native code, license, and transitive footprint. Every dependency is attack surface and upgrade obligation. Prefer the standard library and small, focused packages.
- Protect the build: isolated builders, least-privilege CI tokens, pinned CI actions and base images by digest, no secrets available to untrusted pull request code, and branch protection with required review.
- Beware typosquatting, dependency confusion between public and private registries, and compromised maintainer accounts. Use private registry proxies, scoped package names, and publish controls.
- Keep base images and runtimes patched on a schedule. Rebuild and redeploy regularly even without code changes, so patched bases reach production.

## API and integration security

- Authenticate and authorize every endpoint, including internal ones. Network location is not identity.
- Rate limit and quota by principal, and protect expensive operations: search, export, report generation, password reset, and anything that sends email or SMS at your cost.
- Enforce request size limits, pagination maximums, query depth and complexity limits for GraphQL, and timeouts on every outbound call.
- Return only fields the caller needs. Excess data exposure in API responses is a privacy and security flaw even when the UI hides it.
- Version APIs deliberately and deprecate with notice. Old versions keep old vulnerabilities alive.
- Validate webhook and callback authenticity, handle replay and duplicate delivery idempotently, and never act on unverified event payloads for money or access changes.
- Error responses: consistent shape, no stack traces, SQL, file paths, or internal identifiers. Log detail server-side with a correlation ID the user can quote.

## Cloud and infrastructure configuration

- Least-privilege IAM per service and human, short-lived credentials, MFA for console and privileged access, and regular access reviews. Remove standing admin access; use just-in-time elevation with approval and audit.
- Network segmentation: private subnets for data stores, security groups and network policies that allow only required flows, default-deny egress where feasible.
- Storage buckets and databases are private by default, encrypted, with public access blocked at the account level and alerting on policy changes.
- Harden containers and hosts: non-root users, read-only filesystems, dropped capabilities, minimal base images, patched operating systems, and no shell or debugging tools in production images unless justified.
- Kubernetes: pod security standards enforced, network policies, least-privilege RBAC, secrets from an external manager, admission policy checks, and audit logging. The API server is a high-value target; protect it accordingly.
- Infrastructure as code is reviewed, scanned for misconfiguration, and applied through a pipeline with a plan review. Manual console changes are drift and eventually incidents.
- Backups are encrypted, access-controlled, and tested by restoration. Ransomware resilience requires copies an attacker with production credentials cannot delete.

## Privacy engineering

Privacy failures are usually design failures: collecting too much, keeping it too long, combining it unexpectedly, or exposing it to people and vendors without need.

- Data minimization: collect the least data that serves a stated purpose, at the coarsest precision that works. A city is not a precise location; a birth year is not a birth date; an aggregate is not a record.
- Purpose limitation: data collected for one purpose is not silently reused for another, especially advertising, profiling, or model training. New purpose means new assessment and, where required, new consent.
- Privacy by default: the most protective setting is the default. Sharing, tracking, and public visibility are opt-in, understandable, and reversible.
- Retention: every data category has a retention period and an automated deletion path, including backups, logs, analytics copies, and vendor systems. Deletion that excludes backups is a promise you cannot keep; design backup expiry accordingly, or encrypt per-subject or per-tenant data so destroying the key crypto-shreds every copy, while reconciling that with legal-hold and retention duties.
- User rights: access, export, correction, and deletion must work in practice, within stated timeframes, across all stores. Build these as features with tests, not manual favors. Export is itself an exfiltration path and needs fresh authentication, authorization, rate limits, expiry, and audit, so account takeover does not become full data export. Deletion includes restore-time re-deletion so restoring a backup does not resurrect erased data, and breach-notification duties and clocks are escalated to qualified owners rather than improvised by engineering.
- Pseudonymize and aggregate analytics data. Separate identifiers from behavior, tokenize or keyed-hash where linkage is not needed (plain hashing of emails, phone numbers, or IDs is reversible by candidate matching and is not anonymization), and apply thresholds so small groups cannot be re-identified. Thresholds alone do not stop differencing attacks across overlapping aggregates; high-risk releases need a formal disclosure method and review.
- Third parties: inventory every processor and SDK that receives personal data, what they receive, where it goes, and their retention. Client-side trackers leak data before your server ever sees the request; audit them like dependencies.
- Sensitive categories get heightened care: health, biometric, precise location, children, financial, and identity documents. Collect only with clear necessity, encrypt, restrict access, log access, and assess legal duties with qualified counsel. This skill is engineering guidance, not legal advice.
- Privacy assessment before launch for high-risk processing: data map, necessity and proportionality, risks to individuals, mitigations, and residual risk accepted by an owner.
- Logs and telemetry are personal data too. Apply minimization, retention, and access control to them. Never log message content, search queries, or precise location unless the purpose truly requires it.

## AI and LLM features

- Treat model input from users, retrieved documents, web pages, files, and tool output as untrusted data. Prompt injection cannot be reliably filtered away, so the control is authorization outside the model: deterministic code decides whether a proposed tool call runs, with narrow per-tool scopes, the calling user's authority rather than a shared service account, and human confirmation for high-impact or irreversible actions.
- Minimize agency: fewest tools, least functionality per tool, no open-ended shell or URL-fetch tools where a narrow tool suffices, and rate, cost, and output-size limits on every tool.
- Model output is untrusted input to downstream systems: validate structure, encode for context, and never let generated text become a query, command, or permission decision without deterministic checks.
- Personal data sent to model providers is a disclosure: inventory it like any processor, minimize and redact where possible, control retention and training use contractually and technically, and keep tenant data out of shared caches and other tenants' context.
- Log tool proposals, approvals, and executions for audit, and evaluate with adversarial test sets before release and after model or prompt changes.

## Security logging, detection, and response readiness

- Log security events with who, what, when, outcome, and source: login success and failure, MFA events, password and recovery changes, privilege changes, authorization denials, administrative actions, data exports, and configuration changes.
- Protect logs from tampering, ship them off the host, restrict access, and set retention that balances investigation needs against privacy.
- Alert on patterns, not single events: credential stuffing, impossible travel, privilege escalation, mass export, disabled logging, and unusual secret or key access.
- Have an incident response path before you need it: severity definitions, on-call ownership, containment steps such as session revocation and key rotation, customer and regulator notification duties, and a blameless review afterward.
- Run tabletop exercises for account takeover, data breach, compromised dependency, and ransomware. The first time you execute the plan should not be during the incident.
- Offer a vulnerability disclosure channel, acknowledge reports promptly, and fix by severity with regression tests. Coordinated disclosure beats public surprise.

## Secure development lifecycle

- Security requirements and threat model at design time for risky features.
- Secure coding standards and framework guardrails so the safe way is the easy way: parameterized queries by default, auto-escaping templates, CSRF protection on by default.
- Code review with security attention on authentication, authorization, cryptography, input handling, and data exposure changes. Reviewers check the negative cases.
- Automated checks in CI: static analysis, dependency and secret scanning, infrastructure scanning, and container scanning, tuned to signal rather than noise. Every finding is fixed, accepted with expiry, or proven false with evidence.
- Dynamic testing and periodic penetration testing for internet-facing and high-risk systems, with findings tracked to closure and retested.
- Patch service levels by severity and exploitability, with emergency paths for actively exploited flaws.
- Train engineers on the flaws their stack actually produces, using your own past incidents and near misses as material.

## Anti-patterns

- Security through obscurity: hidden admin URLs, secret parameters, and undocumented endpoints as controls.
- Rolling custom authentication, session, or encryption because the standard library felt heavy.
- Authorization checked in the UI and assumed on the server.
- One shared API key for all customers, all environments, all permissions.
- Collecting precise location, contacts, or documents because a future feature might want them.
- Treating compliance certification as proof of security, or a clean scan as proof of safety.
- Accepting risk silently in a ticket comment with no owner, scope, or expiry date.
- Fixing the reported instance and leaving the class of flaw untouched.

## Checklists

### New endpoint or feature

- Authentication required or explicitly public with justification. Authorization checked per object and action. Input schema validated. Output fields minimized. Rate limit and abuse case considered. Errors leak nothing. Security events logged. Negative tests written. Threat model updated if data or privilege changed.

### New data collection

- Purpose stated. Fields minimized. Retention and deletion automated. Access restricted and logged. Encryption in transit and at rest. Vendor sharing inventoried. User rights supported. Default is private.

### Release with security impact

- Dependencies scanned and updated or accepted with expiry. Secrets absent from artifact and history. Configuration hardened and reviewed as code. Sessions and tokens behave correctly under rotation and revocation. Monitoring and alerts in place. Rollback and containment steps known.

## Definition of done for security and privacy

- Threats were modeled, mitigations implemented and tested, and residual risk accepted explicitly where it remains.
- Authentication, session, and authorization behavior is verified by negative tests, not assumed.
- No secrets in code, artifacts, or logs; credentials are scoped, short-lived where possible, and rotatable.
- Personal data is minimized, purpose-bound, retention-limited, deletable, and visible to the user on request.
- Supply chain artifacts are pinned, scanned, signed or attested to the level claimed, and reproducible enough to investigate.
- Detection exists for the abuse cases that prevention cannot eliminate, and response steps are written and owned.
- The report states the standard and level targeted, what was verified, what was not, and what risk remains. Never write "secure" without scope.
