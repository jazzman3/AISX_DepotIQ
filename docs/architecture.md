# Architecture
Browser dashboard -> FastAPI -> signed JWT and role checks -> tenant-scoped SQLite queries and deterministic advisory workflows. XGBoost risk model and scikit-learn regression models are trained at startup from seeded synthetic data. Knowledge retrieval uses a static manual corpus; query telemetry and work order decisions are recorded in SQLite. External integration examples are not wired into the service.

Trust boundary: client input is untrusted, user identity derives from verified JWT, tenant derives from server-side account mapping, approval role is independent, no external side effects. Shared demo password, process-local throttling, SQLite and local audit logs are limitations; do not expose publicly.
