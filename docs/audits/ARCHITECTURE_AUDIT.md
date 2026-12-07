# Architecture

The API entrypoint depends on security, data services and telemetry, each without a reverse dependency. React uses the API through Vite or the optional gateway. Alembic owns schema migration. Dependency locks separate Python runtime and development dependencies and npm locks the frontend. No worker, model, legal pipeline or research placeholder is presented as working code. ADR 0002 reconciles RQ/Temporal and native/edge paths. Core services scale separately in the design, with no horizontal scale claim.
