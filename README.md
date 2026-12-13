# AISX DepotIQ
## Enterprise Agentic AI Industrial Modernization & Predictive Logistics Platform

Production-oriented synthetic-data portfolio application, adapted from the UtilityIQ foundation. Not a production-authorized deployment, not connected to Army VANTAGE, real depots, Foundry, or operational equipment. The API refuses non-demo mode. All recommendations are advisory and approved work orders are simulated records only.

## Windows Docker quick start
1. Install Docker Desktop with Compose. Extract the archive and open PowerShell in the repository.
2. Run `Copy-Item .env.example .env`. Set DEPOT_PASSWORD to a unique password (12+ characters) and DEPOT_SECRET to a random 32+ character secret (generate with `python -c "import secrets; print(secrets.token_hex(32))"`).
3. Run `docker compose up --build`. Open http://127.0.0.1:8000 and sign in as operator, approver, auditor, or south-operator with the configured demo password. Shared demo credentials are not appropriate for public deployment.
4. Inspect `/docs` for API documentation; `/health` for status. Stop with `docker compose down`. Add `-v` only to deliberately erase demo data.

## Native Python
Python 3.11 recommended. Create a virtual environment with `python -m venv .venv` and activate with `.\.venv\Scripts\Activate.ps1` (PowerShell) or `source .venv/bin/activate` (bash). Install `pip install -r requirements-dev.txt`. In PowerShell set `$env:DEPOT_DEMO='1'`, `$env:DEPOT_PASSWORD='your-unique-password'`, `$env:DEPOT_SECRET='your-random-64-character-secret'` (replace placeholders). Run `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000`. Run `python -m pytest -q` for isolated API tests.

## Local capabilities
- Asset risk: XGBoost classifier with synthetic holdout ROC-AUC and Brier score.
- Logistics workload: calendar/ambient-temperature regression, chronological holdout and seasonal naive baseline.
- Spare parts: daily demand regression, supplier lead-time forecast and illustrative 20% buffer; no purchasing or inventory mutations.
- Incident intelligence: simulated maintenance interruptions and affected units.
- Knowledge: extractive TF-IDF retrieval of seven synthetic manuals, citations and abstention.
- Natural language analytics: allowlisted deterministic intent matching; no arbitrary SQL or LLM.
- Ontology: tenant-scoped local asset/part/order/incident relationships, not Foundry.
- Workflows: maintenance recommendations and independent approval with audit trail; no physical execution.
- MLOps: immutable model version, metric registry and feature mean-shift screening, no promotion/rollback.
- Governance: JWT authentication, role checks, parameterized SQL and tenant-scoped queries.
- Dashboard: plain HTML/CSS/JS, no frontend build needed; API tested, browser UI not independently exercised.

## External integrations
See integrations/README.md for exact scope. Optional Databricks and LangGraph examples and Foundry mapping are included but untested. Actual LLM inference, model fine-tuning, production MLflow, React, PostgreSQL/pgvector and cloud integration remain future work.

## Production gates
Replace shared credentials with individual OIDC identities and MFA; migrate to a hardened database, enforce row-level security; add TLS, distributed throttling, centralized tamper-resistant logs, secrets management, model artifact versioning and rollback; perform load, recovery and security tests; validate models on authorized independent data with domain experts; obtain formal authorization before any external operational integration. Never expose the local demo on a public endpoint.
