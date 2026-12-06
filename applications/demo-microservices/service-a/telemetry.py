import logging
import os

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor


class TraceContextFilter(logging.Filter):
    def filter(self, record):
        context = trace.get_current_span().get_span_context()

        record.trace_id = (
            format(context.trace_id, "032x") if context.is_valid else "0" * 32
        )
        record.span_id = (
            format(context.span_id, "016x") if context.is_valid else "0" * 16
        )
        return True


def configure_telemetry(app):
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s %(levelname)s [%(name)s] "
            "trace_id=%(trace_id)s span_id=%(span_id)s %(message)s"
        ),
    )

    for handler in logging.getLogger().handlers:
        if not any(isinstance(f, TraceContextFilter) for f in handler.filters):
            handler.addFilter(TraceContextFilter())

    resource = Resource.create({
        "service.name": "service-a",
        "deployment.environment": "observability-lab",
    })

    provider = TracerProvider(resource=resource)
    exporter = OTLPSpanExporter(
        endpoint=os.getenv(
            "OTEL_EXPORTER_OTLP_TRACES_ENDPOINT",
            "http://tempo.observability.svc.cluster.local:4318/v1/traces",
        )
    )

    provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)

    FastAPIInstrumentor.instrument_app(app)
    RequestsInstrumentor().instrument()
