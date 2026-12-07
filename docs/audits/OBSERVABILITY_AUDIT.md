# Observability

API duration metric uses bounded route template, method and status. The in-memory SDK test checks that no path parameters, query contents or credentials become metric attributes. Application request IDs and response status are present. OTLP is opt-in; collector, Grafana, Prometheus, Loki, Tempo and Alertmanager pipelines are not deployed. Toward billing, tenant attribution belongs in a durable ledger, which is planned. No model or worker statistics are fabricated.
