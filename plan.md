# Locust-Powered Load Testing App – Full Feature Plan

## Goals
- Continuous, visible load-testing app with full Locust feature coverage
- Inputs for host, users, spawn rate, duration; live charts and per-endpoint stats
- Advanced scenarios: multi-user types, protocols, distributed workers, custom load shapes
- Persist runs, scenarios, artifacts to Supabase; re-runs and comparisons

## Architecture
- Python web service using Locust as a library and extending its Web UI
- Locust Environment/Runner per test; optional master/worker for distributed runs
- Protocol adapters: HTTP, gRPC, MQTT, SocketIO, Postgres, MongoDB, Milvus, DNS
- Supabase for runs/configs/metrics/artifacts; headless API for CI

## Core Features (UI)
- Start/Stop/Pause/Resume; live charts (latency, RPS, failures, percentiles)
- Inputs: Host, Users, Spawn rate, Duration, Ramp profile, Paths, Headers/Auth, Think time
- Scenario builder: tasks, weights, sequential flows, tags; save and re-run
- Data feeders (CSV/JSON/Supabase); error insights; export CSV/JSON and compare runs

## Load Modeling
- Built-in and custom wait_time
- Custom load shapes; combine users with different profiles; per-tick user type restriction
- Load-balancer tests: multi-host, weighted distribution, health checks

## Scenarios & Users
- Multiple User classes (HttpUser/FastHttpUser/SequentialTaskSet/TaskSet)
- Tags, weights; auth flows and token refresh; CSRF/session handling
- Data-driven tests and parametrized locustfiles

## Distributed & Ops
- Master/worker; Docker images; Kubernetes Operator with Helm/CRDs
- Run scheduling API; CI headless runs; resource caps and isolation

## Performance & Clients
- FastHttpUser, connection pools, keepalive, TLS
- Concurrency, timeout, retries, backoff; HTTP/2 where available

## Extensibility
- Event hooks; custom web routes and UI authentication; background greenlets

## Reporting & Observability
- Live stats, percentiles, SLA thresholds; CSV exports; run summaries and diffs
- OpenTelemetry integration and exporters; structured run metadata

## Data Model (Supabase)
- runs, scenarios, metrics, artifacts, hosts tables

## API
- POST /runs, GET /runs/:id, control endpoints, artifact downloads
- Scenario CRUD

## Implementation Plan
- Phase 1: MVP UI and Supabase run records
- Phase 2: Scenario builder, feeders, exports
- Phase 3: Load shapes, distributed, auth, comparisons
- Phase 4: Protocol adapters, OTEL, K8s operator
- Phase 5: Scheduling/CI, baselines/SLA gates, Docker packaging
