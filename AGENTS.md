# Repository Guidelines for AI Agents

## Project
`square_sri_invoice_bridge` — Modular monolith in Python (FastAPI, SQLAlchemy 2.0, PostgreSQL, RabbitMQ) bridging Square POS webhooks to Ecuador SRI electronic invoicing for multiple tenants (e.g., 2 family RUCs).

## Non-Negotiable Rules
- Language: ALL code, identifiers, docstrings, comments, commit messages, and test names MUST be in English.
- Architecture: Keep a modular monolith. Do NOT split into microservices or add autonomous agent loop scripts.
- Human-in-the-Loop: Deliver one focused change per turn; wait for explicit review and test confirmation before proceeding.
- Database & ORM: Use PostgreSQL with SQLAlchemy 2.0 typed mappings (`Mapped`, `mapped_column`, `JSONB`), Pydantic v2 schemas, and explicit return types. Prefer `AsyncSession` in API routes and sync `Session` in workers/CLI/tests when appropriate.
- Financial Precision: Use `Decimal` for monetary amounts and tax calculations; never use `float`. Use `America/Guayaquil` for SRI emission timestamps.
- Concurrency & Sequences: Sequence allocation MUST happen inside a DB transaction using row-level locking (`SELECT ... FOR UPDATE`) keyed by `(tenant_id, branch_code, emission_point_code)`.
- Idempotency: Deduplicate Square events using a unique constraint on `event_id` (plus order-level tracking) before enqueueing.
- Async Flow: Webhook handlers must verify signatures when configured, persist/enqueue quickly, and return HTTP 200. XAdES-BES signing, SRI SOAP calls, retries, and RIDE generation belong in workers.
- Reconciliation: Support a batch reconciliation/retry CLI/CronJob and a daily closing WhatsApp summary for `FAILED` invoices (no interactive bot logic).