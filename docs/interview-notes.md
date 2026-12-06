
# Observability Engineering Interview Notes

## 1. Project Summary

I built a centralized Kubernetes observability platform using Prometheus, Grafana, Loki, Grafana Alloy, Tempo and OpenTelemetry.

The platform collects Kubernetes metrics, centralizes application logs, stores distributed traces and supports correlation between logs and traces.

I deployed two instrumented FastAPI microservices to demonstrate distributed tracing and cross-service observability.

The environment runs locally on Kubernetes using kind.

## 2. Explain the Architecture

### Metrics

Prometheus collects Kubernetes and infrastructure metrics.

Grafana provides dashboards for monitoring resource usage and workload health.

### Logs

Grafana Alloy runs as a DaemonSet and collects Kubernetes container logs.

It enriches logs with Kubernetes metadata and forwards them to Loki.

Grafana uses LogQL to query the centralized logs.

### Traces

OpenTelemetry instruments the two FastAPI services.

The applications export traces directly to Tempo using OTLP HTTP.

Grafana provides trace search and waterfall visualization.

### Correlation

The applications include trace IDs and span IDs in their log messages.

This allows engineers to search Loki using a trace ID obtained from Tempo.

## 3. Explain the Distributed Request Flow

1. A client sends GET /checkout to Service A.
2. OpenTelemetry creates a trace and root span.
3. Service A sends an HTTP request to Service B.
4. Trace context is propagated through the HTTP request.
5. Service B creates its own server span.
6. Service B creates a custom payment.validate span.
7. Both services export their spans to Tempo.
8. Both services include trace and span identifiers in application logs.
9. Alloy collects the container logs and forwards them to Loki.
10. Grafana allows engineers to investigate the trace and associated logs.

## 4. Why Use OpenTelemetry?

OpenTelemetry provides vendor-neutral APIs, SDKs and instrumentation for generating and exporting telemetry.

It helps standardize telemetry collection across different applications and supports multiple observability backends.

In this implementation, the OpenTelemetry SDK exports traces to Tempo.

## 5. Why Use Tempo?

Tempo is a distributed tracing backend designed to store and query traces.

It integrates with Grafana and supports investigation through trace waterfalls and TraceQL.

## 6. Why Use Loki?

Loki is a log aggregation system designed around indexed metadata labels.

It integrates with Grafana and supports LogQL queries.

In this project, Loki stores logs collected from Kubernetes workloads.

## 7. How Does Trace Context Propagation Work?

A distributed trace has a trace ID shared by related spans.

Each span has its own span ID.

The HTTP instrumentation propagates trace context between Service A and Service B so that the downstream operation becomes part of the same distributed trace.

This makes it possible to understand the full request path.

## 8. How Are Logs Correlated with Traces?

The application logging filter reads the active OpenTelemetry span context.

It adds the trace ID and span ID to each log record.

The logs are collected by Alloy and stored in Loki.

An engineer can then search Loki using the trace ID obtained from Tempo.

## 9. How Did You Validate the Implementation?

I sent checkout requests to Service A and inspected the resulting trace in Grafana Tempo.

The validated trace contained two services and nine spans.

I verified that Service B was a child service within the same trace.

I then queried Loki using the trace ID and confirmed that logs from both Service A and Service B were returned.

## 10. Why Use Grafana Alloy Instead of Promtail?

Grafana Alloy is used for collecting and forwarding Kubernetes logs.

It provides a unified telemetry collection agent and is suitable for integrating with the Grafana observability ecosystem.

## 11. How Is Alerting Implemented?

Prometheus evaluates custom alert rules for unavailable observability Deployments, StatefulSets and DaemonSets.

Alertmanager receives and manages the alerts.

External notification integrations are not currently configured.

## 12. What Are the Current Limitations?

This is a local single-node Kubernetes lab.

The platform does not currently provide production-grade high availability.

The OpenTelemetry Collector, Grafana Mimir and Zabbix are planned enhancements rather than deployed components.

Alertmanager external notifications are also not configured.

## 13. What Would You Improve for Production?

- Deploy a multi-node Kubernetes cluster.
- Introduce an OpenTelemetry Collector.
- Configure highly available metrics, logs and traces backends.
- Add scalable object storage.
- Configure retention and sampling policies.
- Implement RBAC and secure secret management.
- Configure external alert notification channels.
- Add service-level dashboards and SLO-based alerts.
- Automate deployments and configuration using CI/CD and Infrastructure as Code.