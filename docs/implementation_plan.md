# Implementation Plan (Step-by-Step, Human-Reviewed)

- [ ] Phase 1: Core config, PostgreSQL engine/session (`async` + `sync`), `Tenant` and `InvoiceLog` models, Alembic migrations.
- [ ] Phase 2: Square webhook receiver, HMAC signature check, `event_id` idempotency guard, RabbitMQ publisher.
- [ ] Phase 3: Transactional sequence allocator (`SELECT ... FOR UPDATE`) + sequence lifecycle policy (reservation vs. rejection handling).
- [ ] Phase 4: SRI module contracts (`xml_builder` with `Decimal` & `America/Guayaquil`, `signer` XAdES-BES interface, `soap_client` with retries/backoff).
- [ ] Phase 5: RabbitMQ worker consumer, DLQ/backoff policy, Kubernetes CronJob reconciliation command.
- [ ] Phase 6: Daily closing WhatsApp notifier (summary report only for `FAILED` records).