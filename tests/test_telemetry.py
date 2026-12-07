from fastapi.testclient import TestClient
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader

from apps.api import main


def test_request_metrics_only_include_bounded_route_method_and_status(monkeypatch):
    reader = InMemoryMetricReader()
    provider = MeterProvider(metric_readers=[reader])
    monkeypatch.setattr(main, "create_meter_provider", lambda: provider)
    org = "00000000-0000-4000-9000-000000000001"
    with TestClient(main.app) as client:
        response = client.get(f"/api/v1/organizations/{org}/matters?secret=synthetic")
        assert response.status_code == 401
        assert client.request("UNUSUAL", "/synthetic-secret").status_code == 404
        data = reader.get_metrics_data()

    assert data is not None
    points = [
        point.attributes
        for resource in data.resource_metrics
        for scope in resource.scope_metrics
        for metric in scope.metrics
        if metric.name == "http.server.request.duration"
        for point in metric.data.data_points
    ]
    assert points == [
        {
            "http.route": "/api/v1/organizations/{org}/matters",
            "http.request.method": "GET",
            "http.response.status_code": 401,
        },
        {
            "http.route": "_unmatched",
            "http.request.method": "_OTHER",
            "http.response.status_code": 404,
        },
    ]
