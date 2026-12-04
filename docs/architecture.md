# Observability Platform Architecture

## Objective

Build a centralized observability platform for monitoring applications,
containers and Kubernetes infrastructure.

## Three Pillars of Observability

### Metrics
Prometheus collects infrastructure and application metrics.
Grafana Mimir provides scalable long-term metrics storage.

### Logs
Loki stores centralized application and infrastructure logs.

### Traces
OpenTelemetry instruments applications and sends distributed traces
through the OpenTelemetry Collector to Tempo.

## Visualization

Grafana provides centralized dashboards for metrics, logs and traces.

## Alerting

Prometheus alert rules evaluate metric conditions.
Alertmanager handles grouping, deduplication and notification routing.

## Infrastructure Monitoring

Node Exporter, kube-state-metrics and Zabbix provide infrastructure
and Kubernetes monitoring capabilities.

## Deployment Environment

Local Kubernetes cluster using kind on Ubuntu WSL2.
