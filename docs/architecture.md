
# Observability Platform Architecture

## 1. Objective

Build a centralized observability platform for monitoring Kubernetes infrastructure and investigating application behavior across distributed microservices.

The platform demonstrates the three pillars of observability:

- Metrics
- Logs
- Distributed traces

Grafana provides a centralized interface for exploring and correlating these telemetry signals.

## 2. Deployment Environment

The platform runs on a local Kubernetes cluster created using kind.

The environment includes:

- Windows 11 with WSL2
- Ubuntu 26.04.1 LTS
- Docker Engine
- Kubernetes through kind
- Helm for application deployment
- kubectl for cluster administration

This is a single-node local lab environment.

## 3. Metrics Architecture

Prometheus collects metrics from Kubernetes infrastructure and monitoring components.

The deployed monitoring stack includes:

- Prometheus
- Prometheus Operator
- kube-state-metrics
- Node Exporter
- Alertmanager
- Grafana

Grafana provides dashboards for infrastructure and Kubernetes monitoring.

Prometheus uses local persistent storage with a deliberately limited retention configuration suitable for the lab environment.

Grafana Mimir is a planned enhancement for scalable long-term metrics storage. It is not currently deployed.

## 4. Logging Architecture

The centralized logging pipeline is:

```text
Kubernetes Workloads
        |
        v
Container Log Files
        |
        v
Grafana Alloy DaemonSet
        |
        v
Loki Gateway
        |
        v
Loki Storage
        |
        v
Grafana LogQL
```

Grafana Alloy runs as a DaemonSet and collects Kubernetes container logs.

The pipeline includes:

- Kubernetes pod discovery.
- Container log collection.
- Kubernetes metadata enrichment.
- Container log parsing.
- Forwarding to Loki.

Loki stores and indexes log streams using labels such as namespace, pod, container and application.

Grafana provides centralized log exploration through LogQL.

## 5. Distributed Tracing Architecture

The demo environment contains two FastAPI microservices.

```text
Client
  |
  v
Service A - GET /checkout
  |
  | HTTP request with propagated trace context
  v
Service B - POST /process
  |
  v
payment.validate
```

Both services are instrumented with OpenTelemetry.

Service A uses FastAPI and Requests instrumentation.

Service B uses FastAPI instrumentation and creates a custom payment validation span.

The applications export traces directly to the Tempo OTLP HTTP receiver.

```text
Service A ----+
              |
              +---- OTLP HTTP ----> Tempo
              |
Service B ----+
```

Tempo stores traces and makes them available for querying through Grafana.

The OpenTelemetry Collector is not currently deployed. It is a planned enhancement for centralized telemetry processing and routing.

## 6. Trace and Log Correlation

Both applications include the following fields in their application logs:

- trace_id
- span_id

The trace ID is propagated across the HTTP request from Service A to Service B.

This allows engineers to search Loki for logs associated with a specific distributed trace.

The correlation workflow is:

1. Search for a request in Grafana Tempo.
2. Open the distributed trace.
3. Inspect the individual service spans.
4. Navigate to the associated logs in Loki.
5. Filter logs using the trace ID.
6. Compare logs from Service A and Service B.

The trace-to-logs integration uses the Loki datasource configured in the Tempo datasource settings.

## 7. Alerting Architecture

Prometheus evaluates custom alert rules for observability workloads.

Implemented rules include:

- ObservabilityDeploymentUnavailable
- ObservabilityStatefulSetUnavailable
- ObservabilityDaemonSetUnavailable

Prometheus sends firing alerts to Alertmanager.

Alertmanager provides alert grouping and management.

Alerts have been validated in the Prometheus and Alertmanager interfaces.

External notification delivery such as email, Slack or PagerDuty is not currently configured.

## 8. Visualization Layer

Grafana is the centralized visualization and investigation interface.

Configured data sources include:

- Prometheus
- Loki
- Tempo

Grafana supports:

- Kubernetes monitoring dashboards.
- Centralized log exploration.
- Distributed trace search.
- Trace waterfall visualization.
- Trace-to-logs navigation.

## 9. Storage and Retention

Storage is configured with local persistent volumes and limited retention appropriate for the development environment.

The implementation prioritizes reproducibility and resource efficiency rather than production-scale retention or high availability.

See the retention strategy documentation for the configured policies.

## 10. Architecture Limitations and Future Enhancements

The current implementation is a local single-node observability lab.

Future enhancements include:

- OpenTelemetry Collector deployment.
- Grafana Mimir integration.
- Zabbix infrastructure monitoring.
- Terraform-based infrastructure provisioning.
- Multi-node Kubernetes deployment.
- High availability for observability services.
- External alert notification integrations.
- Advanced access control and RBAC.
- Long-term metrics, logs and traces storage.