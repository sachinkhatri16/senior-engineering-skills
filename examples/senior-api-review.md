# Example: Senior API review

**Illustrative example.** The API, team, and findings below are invented to
show how a senior review is structured. No real system was reviewed and no
numbers here are measurements.

Skills applied: `backend-engineering`, `databases-and-data-engineering`,
`security-and-privacy`, `testing-debugging-quality`,
`core-senior-engineering`.

## What was reviewed

A proposed REST API for a multi-tenant invoicing product. Tenants are small
businesses; their staff create customers, issue invoices, record payments,
and export data for their accountant. The design document proposed:

- `POST /invoices` to create, `GET /invoices/{id}` to read,
  `POST /invoices/{id}/pay` to record a payment.
- Authentication by a long-lived API key per tenant, sent as a query
  parameter: `GET /invoices/{id}?api_key=...`.
- Invoice totals computed by the client and stored as sent.
- `GET /invoices` returning every invoice for the tenant, unpaginated,
  "because tenants are small".
- Errors as `{"error": "something went wrong"}` with HTTP 200, "so the
  client only handles one shape".
- Deleting a customer deletes their invoices with a database cascade.
- Payment recording with no idempotency key; the client retries on timeout.

## Summary

The resource model is sound and the endpoint set is close to right. The
design is not safe to build as written: it trusts the client with money,
leaks credentials into logs, and can record a payment twice. Those three are
release blockers. The rest are the usual second-order issues that are cheap
now and expensive after clients depend on them.

## Blockers

### 1. The server must compute money, never store client totals

Accepting invoice totals from the client means a buggy or malicious client
can issue an invoice whose line items sum to one amount and whose total says
another, and every downstream report, tax export, and payment match inherits
the lie. Money is the domain where "trust the client" ends.

Fix: accept line items, quantities, and tax rates; compute subtotal, tax, and
total on the server in integer minor units; store the computed values with
the inputs they came from, so a later reader can reproduce the arithmetic.
Reject a request whose optional client-supplied total disagrees, rather than
silently choosing one. Rule: validate at trust boundaries, and derive every
value the business will be held to.

### 2. API keys in the query string end up in logs

URLs are logged by proxies, load balancers, error trackers, and browser
history. A key in a query parameter is a key copied into systems with weaker
access control than the credential store, where it stays long after rotation.

Fix: send the key in an `Authorization` header over TLS only. Make keys
scoped, rotatable, and revocable per tenant, store only a hash of each key,
and show the full key once at creation. Log a key identifier, never the key.
Rule: secrets travel in headers, are stored hashed, and are never written to
logs.

### 3. Retried payments must not double-record

The client retries on timeout, and a timeout does not mean the server failed;
it often means the server succeeded and the response was lost. Without
idempotency, a retry records the payment twice and the customer's balance is
wrong in the direction that generates support calls and refunds.

Fix: require an `Idempotency-Key` header on payment creation, store the key
with the request fingerprint and result, and return the original result for
a repeated key. Make the payment row and the idempotency record commit in
one transaction. Rule: any operation a client may retry must be safe to
retry.

## Major

### 4. Tenant isolation must be enforced on every query, not by convention

Nothing in the design says how `GET /invoices/{id}` prevents tenant A reading
tenant B's invoice by guessing or enumerating identifiers. "We filter by
tenant in the service layer" is a convention; conventions fail silently the
first time a new endpoint forgets.

Fix: derive the tenant from the authenticated credential, never from a
request parameter. Scope every query by tenant in the data layer, return 404
rather than 403 for another tenant's resource so existence is not leaked,
and add tests that attempt cross-tenant reads, writes, and exports for every
endpoint. Consider database-level row security as a second wall. Rule:
authorization is per-object and per-tenant, enforced where the data is
fetched, and proven by negative tests.

### 5. Deleting a customer must not cascade-delete financial records

Invoices and payments are accounting records. A cascade delete destroys the
audit trail, breaks tax exports for past periods, and makes "who deleted
this and why" unanswerable. It also turns one mistaken click into data loss
with no undo.

Fix: soft-delete or archive customers, refuse deletion while invoices exist
or require an explicit archival flow, and keep financial records immutable
once issued; corrections happen through credit notes or reversal entries,
not edits. Define retention and export-before-delete behavior with the
product owner, because this is a business and legal decision wearing a
database costume. Rule: deletion semantics for records of value are designed,
not inherited from a foreign-key default.

### 6. Errors need status codes and a machine-readable shape

HTTP 200 with a prose error breaks every standard client, retry policy, and
monitor. Clients cannot tell "fix your request" from "try again later", so
they retry validation errors and give up on transient ones.

Fix: use status codes honestly: 400 for malformed input, 401 and 403 for
authentication and authorization, 404 for missing or not-yours, 409 for
state conflicts such as paying a void invoice, 422 for semantically invalid
input if the team prefers it, 429 with `Retry-After` for rate limits, 5xx
only for server faults. Return a problem-details body with a stable error
code, a human message, and field-level detail for validation. Rule: the
status code is part of the contract; prose is for humans, codes are for
clients.

## Minor

### 7. Paginate list endpoints from day one

"Tenants are small" is true until one is not, and adding pagination after
clients depend on receiving everything is a breaking change. Use cursor
pagination with a bounded page size, a stable sort order, and filters for
status and date range, which the accountant export will need anyway.

### 8. Version and deprecation policy is missing

State how the API versions, how long old versions live, and how breaking
changes are announced, before the first external client integrates. Additive
changes only within a version; anything else is a new version with a
migration window.

### 9. Rate limits, request size limits, and timeouts are unspecified

Set per-tenant rate limits, a maximum request body size, and server-side
timeouts, and return 429 and 413 rather than failing obscurely under load.
Exports deserve their own asynchronous path instead of a request that runs
until it times out.

### 10. Observability is not in the design

Each request should carry a correlation identifier through logs and error
responses, with structured logs that record tenant, endpoint, status, and
duration, and never keys, payment details, or full request bodies. Define
the alerts that matter before launch: error rate, payment failures, and
export job failures.

## What was already good

- Resource-oriented endpoints with verbs only where an action is genuinely
  not a resource update, such as recording a payment.
- A small surface area. No speculative endpoints for features nobody asked
  for.
- The design was written down before code, which is why these issues are
  cheap to fix now.

## Suggested order of work

1. Server-side money computation, header authentication with hashed keys, and
   idempotent payments. Nothing ships without these.
2. Tenant scoping in the data layer plus cross-tenant negative tests.
3. Deletion and retention semantics, agreed with the product owner.
4. Error contract, pagination, limits, and the versioning policy.
5. Correlation identifiers, structured logging, and launch alerts.

## Checklist this review used

- [ ] Does the server derive every value the business is held to?
- [ ] Are secrets in headers, hashed at rest, rotatable, and absent from logs?
- [ ] Is every retryable operation idempotent?
- [ ] Is tenant and object authorization enforced at data access, with
      negative tests?
- [ ] Are deletion, retention, and audit semantics designed for records of
      value?
- [ ] Do status codes and error bodies form a contract clients can code to?
- [ ] Are lists paginated, bounded, and stably sorted?
- [ ] Are versioning, deprecation, rate limits, and size limits specified?
- [ ] Can an operator trace one request end to end without seeing secrets?
