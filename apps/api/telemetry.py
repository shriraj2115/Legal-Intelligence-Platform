import os
from uuid import uuid4

from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.sdk.resources import Resource


def create_meter_provider() -> MeterProvider:
    endpoint = os.getenv("LITIGATION_OTLP_METRICS_ENDPOINT")
    readers = []
    if endpoint:
        exporter = OTLPMetricExporter(endpoint=endpoint, timeout=5)
        readers.append(PeriodicExportingMetricReader(exporter, export_interval_millis=30_000))
    return MeterProvider(
        metric_readers=readers,
        resource=Resource(
            {
                "service.name": "litigation-api",
                "service.instance.id": str(uuid4()),
            }
        ),
    )


class RequestMetrics:
    def __init__(self, provider: MeterProvider):
        meter = provider.get_meter("litigation.api")
        self.duration = meter.create_histogram("http.server.request.duration", unit="s")

    def record(self, route: str, method: str, status: int, elapsed: float) -> None:
        methods = {"GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "CONNECT", "TRACE"}
        self.duration.record(
            elapsed,
            {
                "http.route": route,
                "http.request.method": method if method in methods else "_OTHER",
                "http.response.status_code": status,
            },
        )
