from __future__ import annotations

"""Optional OpenTelemetry setup.

This module must NEVER crash the app if OpenTelemetry packages are not installed.
Azure App Service may build a minimal environment; therefore we import OTEL lazily.
"""

from typing import Optional


def setup_telemetry(
    app,
    service_name: str,
    otlp_endpoint: Optional[str] = None,
    resource_attributes: Optional[str] = None,
) -> None:
    """Initialise OpenTelemetry if the SDK is available.

    If OpenTelemetry packages are missing, telemetry is silently disabled.
    """

    # Lazy import – guarantees that missing OTEL deps never break startup.
    try:
        from opentelemetry import metrics, trace
        from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
        from opentelemetry.sdk.metrics import MeterProvider
        from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
        from opentelemetry.sdk.resources import SERVICE_NAME, Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor
    except Exception:
        return

    attributes = {SERVICE_NAME: service_name}

    if resource_attributes:
        for pair in resource_attributes.split(","):
            if not pair.strip() or "=" not in pair:
                continue
            k, v = pair.split("=", 1)
            attributes[k.strip()] = v.strip()

    resource = Resource.create(attributes)

    if otlp_endpoint:
        tracer_provider = TracerProvider(resource=resource)
        span_exporter = OTLPSpanExporter(endpoint=f"{otlp_endpoint}/v1/traces")
        tracer_provider.add_span_processor(BatchSpanProcessor(span_exporter))
        trace.set_tracer_provider(tracer_provider)

        metric_reader = PeriodicExportingMetricReader(
            OTLPMetricExporter(endpoint=f"{otlp_endpoint}/v1/metrics")
        )
        meter_provider = MeterProvider(resource=resource, metric_readers=[metric_reader])
        metrics.set_meter_provider(meter_provider)

    # Auto-instrument FastAPI if available.
    try:
        FastAPIInstrumentor.instrument_app(app)
    except Exception:
        # instrumentation is optional; ignore failures
        return
