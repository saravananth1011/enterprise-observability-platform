
# Deployment Guide

## 1. Overview

This guide describes the local Kubernetes observability environment.

The platform includes Prometheus, Grafana, Loki, Grafana Alloy, Tempo and two instrumented FastAPI microservices.

## 2. Prerequisites

- Windows 11 with WSL2
- Ubuntu 26.04.1 LTS
- Docker Engine
- kind
- kubectl
- Helm
- Git
- Python 3
- curl

Terraform is installed in the development environment but is not currently required for the deployed Kubernetes observability stack.

## 3. Verify the Kubernetes Cluster

```bash
docker info
kind get clusters
kubectl get nodes
```

The expected local cluster name is:

```text
dev-cluster
```

Confirm that the Kubernetes node is Ready.

## 4. Verify Helm Releases

```bash
helm list -A
```

The monitoring, logging and tracing releases should be installed in the observability namespace.

## 5. Verify Observability Workloads

```bash
kubectl get pods -n observability
kubectl get services -n observability
kubectl get pvc -n observability
```

Confirm that the Prometheus, Grafana, Loki, Alloy and Tempo workloads are healthy.

## 6. Verify Demo Applications

```bash
kubectl get pods -n demo
kubectl get services -n demo
```

Both demo application deployments should have one ready replica.

## 7. Access Grafana

If the Grafana port-forward systemd service is active, open:

```text
http://localhost:3000
```

Other configured local endpoints:

| Component | URL |
|---|---|
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |
| Loki readiness | http://localhost:3100/ready |
| Alloy | http://localhost:12345 |
| Tempo readiness | http://localhost:3200/ready |

The local port-forward services are configured separately from the Kubernetes Helm releases.

## 8. Verify the Applications

If required, start the Service A port-forward:

```bash
kubectl port-forward --address 127.0.0.1 \
  -n demo svc/service-a 8000:8000
```

Keep this command running in its terminal.

Send a request using the endpoint and payload supported by the application.

Inspect logs:

```bash
kubectl logs deployment/service-a -n demo --since=10m
kubectl logs deployment/service-b -n demo --since=10m
```

## 9. Verify Metrics, Logs and Traces

### Metrics

Open Prometheus or Grafana and inspect Kubernetes metrics and dashboards.

### Logs

Open Grafana Explore and select Loki.

Example:

```logql
{namespace="demo"}
```

### Traces

Open Grafana Explore and select Tempo.

Search for the operation:

```text
GET /checkout
```

Open a trace to inspect the Service A and Service B spans.

For trace-to-logs investigation, use the trace ID in a Loki query.

See [Tracing and Log Correlation](tracing.md) for the detailed procedure.

## 10. Verify Alerting

Inspect the configured Prometheus rules:

```bash
kubectl get prometheusrules -n observability
```

The implemented observability workload alerts should be visible in Prometheus.

Alertmanager can be accessed at:

```text
http://localhost:9093
```

External notification integrations are not configured.

## 11. Deployment Scope

This guide describes the currently implemented local lab.

Mimir, Zabbix, an OpenTelemetry Collector, multi-node high availability and Terraform-based provisioning remain future enhancements.