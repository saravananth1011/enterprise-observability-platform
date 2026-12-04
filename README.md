# Enterprise Centralized Observability Platform

## Overview

A Kubernetes-based centralized observability platform designed to collect,
process, store, visualize and correlate metrics, logs and distributed traces.

This project demonstrates practical DevOps, SRE and Observability Engineering
skills using open-source technologies.

## Architecture Components

| Component | Purpose |
|---|---|
| Kubernetes (kind) | Container orchestration |
| Docker | Container runtime |
| Prometheus | Metrics collection |
| Grafana | Visualization and dashboards |
| OpenTelemetry SDK | Application instrumentation |
| OpenTelemetry Collector | Telemetry ingestion and processing |
| Loki | Centralized log storage |
| Tempo | Distributed tracing |
| Mimir | Scalable metrics storage |
| Alertmanager | Alert routing and grouping |
| Node Exporter | Host-level metrics |
| kube-state-metrics | Kubernetes resource metrics |
| Zabbix | Infrastructure monitoring |
| Terraform | Infrastructure as Code |

## Project Objectives

1. Centralized metrics, logs and traces.
2. Application instrumentation using OpenTelemetry.
3. Kubernetes infrastructure monitoring.
4. Distributed tracing across microservices.
5. Log parsing, enrichment and correlation.
6. Alert grouping, deduplication and routing.
7. Dashboard customization and access control.
8. Telemetry retention and cardinality management.
9. High availability and scalability design.

## Development Environment

- Ubuntu 26.04.1 LTS
- Windows 11 with WSL2
- Docker Engine
- kind Kubernetes
- kubectl
- Helm
- Terraform
- Git

## Project Structure

- applications/: Demo microservices
- dashboards/: Grafana dashboards
- docs/: Architecture and technical documentation
- kubernetes/: Kubernetes manifests
- observability/: Observability configurations
- scripts/: Deployment and verification scripts
- terraform/: Infrastructure configuration
- zabbix/: Zabbix configuration

## Deployment Status

Under development.

## License

MIT
