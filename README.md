
# Enterprise Centralized Observability Platform

A Kubernetes-based observability engineering project demonstrating centralized metrics, logs, distributed traces, alerting and cross-service telemetry correlation using open-source technologies.

The platform runs locally on a Kubernetes cluster created with kind and integrates Prometheus, Grafana, Loki, Grafana Alloy, Tempo and OpenTelemetry.

## Project Overview

The objective is to build and operate a centralized observability platform that helps engineers understand infrastructure health, investigate application issues and follow requests across distributed services.

The project includes two instrumented FastAPI microservices that generate application logs and distributed traces. Trace IDs and span IDs are included in application logs to support correlation between Grafana Tempo and Loki.

## Implemented Architecture

| Component | Purpose | Status |
|---|---|---|
| Kubernetes (kind) | Container orchestration | Implemented |
| Docker | Container image building | Implemented |
| Prometheus | Metrics collection | Implemented |
| Grafana | Dashboards and telemetry visualization | Implemented |
| kube-state-metrics | Kubernetes resource metrics | Implemented |
| Node Exporter | Node-level metrics | Implemented |
| Alertmanager | Alert grouping and management | Implemented |
| Loki | Centralized log storage | Implemented |
| Grafana Alloy | Kubernetes log collection and forwarding | Implemented |
| Tempo | Distributed trace storage and querying | Implemented |
| OpenTelemetry SDK | Application trace instrumentation | Implemented |
| FastAPI Service A | Checkout API and outbound service calls | Implemented |
| FastAPI Service B | Payment processing API | Implemented |

## Planned Enhancements

The following technologies and capabilities are part of the broader project roadmap but are not currently deployed as part of the working lab:

- Grafana Mimir for scalable long-term metrics storage.
- OpenTelemetry Collector for centralized telemetry ingestion and processing.
- Zabbix for additional infrastructure monitoring.
- Terraform-based infrastructure provisioning.
- High availability and multi-node deployment.
- External Alertmanager notification integrations.
- Advanced RBAC and production-grade access controls.

## Architecture

```text
                         Kubernetes (kind)
                                |
             +------------------+------------------+
             |                  |                  |
        Prometheus          Demo Apps          Grafana Alloy
             |                  |                  |
       Metrics Scraping    Service A                |
             |             /checkout                |
             |                 |                    |
             |             Service B                |
             |             /process                 |
             |                 |                    |
             |          OpenTelemetry SDK           |
             |                 |                    |
             |             OTLP HTTP                 |
             |                 |                    |
             |               Tempo                  |
             |                                      |
             |                              Kubernetes Pod Logs
             |                                      |
             |                                     Loki
             |                                      |
             +------------------+-------------------+
                                |
                              Grafana
                                |
                  Metrics, Logs and Traces
```

## Distributed Tracing and Log Correlation

The demo applications use OpenTelemetry instrumentation.

- Service A exposes a checkout endpoint.
- Service A calls Service B to process a payment.
- Trace context propagates across the HTTP request.
- Service B creates a custom `payment.validate` span.
- Both applications include trace IDs and span IDs in their logs.
- Grafana Tempo stores and displays distributed traces.
- Grafana Alloy collects Kubernetes container logs and forwards them to Loki.
- Grafana supports trace-to-logs investigation using the shared trace ID.

The integration has been validated using a trace containing both services, nine spans and corresponding log entries from both applications.

## Project Structure

```text
enterprise-observability-platform/
├── applications/
│   └── demo-microservices/
│       ├── service-a/
│       └── service-b/
├── dashboards/
├── docs/
├── kubernetes/
│   ├── applications/
│   └── monitoring/
├── observability/
│   ├── alloy/
│   ├── loki/
│   ├── prometheus/
│   └── tempo/
├── scripts/
├── terraform/
└── zabbix/
```

## Development Environment

- Windows 11 with WSL2
- Ubuntu 26.04.1 LTS
- Docker Engine
- kind Kubernetes
- kubectl
- Helm
- Terraform
- Git and GitHub
- Python and FastAPI

## Validation Highlights

The following capabilities have been tested in the local environment:

- Kubernetes workloads and observability components running in the cluster.
- Prometheus scrape targets and Kubernetes metrics.
- Grafana dashboards and Loki log queries.
- Centralized Kubernetes log collection using Alloy.
- Custom Prometheus alert rules discovered by Prometheus.
- Alert visibility in Prometheus and Alertmanager.
- Distributed tracing across Service A and Service B.
- Trace-context propagation between microservices.
- Custom application spans.
- Trace ID and span ID in application logs.
- Loki queries returning logs from both services for the same trace.
- Grafana Tempo trace-to-logs navigation.

## Important Lab Limitations

This is a local portfolio and learning environment, not a production-ready high-availability platform.

- The Kubernetes environment uses a local kind cluster.
- Observability components use a limited local storage configuration.
- Tempo and Loki are deployed as single-instance local components.
- Metrics retention is intentionally limited.
- Alertmanager notification delivery to external systems is not configured.
- Mimir, Zabbix and Terraform-based provisioning remain planned enhancements.
- The applications currently export traces directly to Tempo rather than through an OpenTelemetry Collector.

## Documentation

- [Architecture](docs/architecture.md)
- [Deployment Guide](docs/deployment-guide.md)
- [Tracing and Log Correlation](docs/tracing.md)
- [Alerting](docs/alerting.md)
- [Retention Strategy](docs/retention-strategy.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Interview Notes](docs/interview-notes.md)

## License

MIT