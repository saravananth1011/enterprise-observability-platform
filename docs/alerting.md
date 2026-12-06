# Centralized Alerting

## Overview

The platform uses Prometheus for alert rule evaluation and Alertmanager
for alert grouping, routing, and alert state management.

The alerting stack is deployed through the
`kube-prometheus-stack` Helm chart in the `observability` namespace.

## Architecture

Kubernetes metrics
       |
       v
kube-state-metrics
       |
       v
Prometheus
       |
       v
PrometheusRule
       |
       v
Alertmanager
       |
       v
Alertmanager Web UI

## Components

| Component | Responsibility |
|---|---|
| Prometheus | Collects metrics and evaluates alert rules |
| kube-state-metrics | Exposes Kubernetes object state metrics |
| Prometheus Operator | Discovers and manages PrometheusRule resources |
| Alertmanager | Receives, groups, and manages alerts |

## Custom Alert Rules

Custom rules are maintained in:

`kubernetes/monitoring/observability-alerts.yaml`

The PrometheusRule resource is named:

`enterprise-observability-alerts`

It uses the label `release: kps` so that the Prometheus instance
deployed by the kube-prometheus-stack release discovers it.

### 1. ObservabilityDeploymentUnavailable

- Severity: warning
- Evaluation interval: 30 seconds
- Pending duration: 5 minutes
- Detects observability namespace deployments with fewer available
  replicas than their desired replica count.

### 2. ObservabilityStatefulSetUnavailable

- Severity: critical
- Evaluation interval: 30 seconds
- Pending duration: 5 minutes
- Detects observability namespace StatefulSets with fewer ready
  replicas than their desired replica count.

### 3. ObservabilityDaemonSetUnavailable

- Severity: warning
- Evaluation interval: 30 seconds
- Pending duration: 5 minutes
- Detects observability namespace DaemonSets where the number of
  ready pods is lower than the desired scheduled pod count.

## Alert Routing and Visibility

Alertmanager is available through its Web UI:

`http://localhost:9093`

Prometheus alert rules can be inspected at:

`http://localhost:9090/alerts`

The current lab configuration uses the chart-managed default
Alertmanager configuration and a null receiver. Alerts are visible
in the Prometheus and Alertmanager interfaces, but external
notifications such as email, Slack, or PagerDuty are not configured.

External notification integrations can be added in a future
deployment.

## Validation

The following checks were performed:

1. Confirmed the PrometheusRule resource was accepted by Kubernetes.
2. Confirmed the Prometheus Operator validated the custom rules.
3. Confirmed Prometheus discovered the custom alert rule group.
4. Verified the three custom rules were inactive while the
   observability workloads were healthy.
5. Created a temporary test alert using `vector(1)`.
6. Confirmed the test alert entered the firing state in Prometheus.
7. Confirmed Alertmanager received the test alert.
8. Deleted the temporary test rule.
9. Confirmed the test alert disappeared from Prometheus and
   Alertmanager after rule removal.

## Operational Notes

This is a local, single-node Kubernetes lab implementation.
It demonstrates alert rule management and alert propagation,
not a highly available production alerting deployment.

For production use, consider high availability, persistent
configuration management, external notification receivers,
alert ownership, escalation policies, and runbook links.
