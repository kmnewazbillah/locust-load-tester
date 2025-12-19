# Tasks

## Phase 1 (MVP)
- Build minimal UI on top of Locust Web UI
- Accept Host, Users, Spawn rate, Duration inputs
- Implement multi-path + headers + wait range in locustfile
- Persist run config and summary JSON to artifacts
- Save run records to Supabase (API stub)

## Phase 2 (Scenario Builder)
- UI to compose tasks, weights, sequential flows, tags
- Data feeders (CSV/JSON/Supabase) configuration
- CSV/JSON export endpoints and downloads

## Phase 3 (Advanced Modeling & Ops)
- Custom load shapes; combine user types per tick
- Distributed master/worker setup and health monitoring
- Web UI authentication and role-based features
- Run comparison views and baselines

## Phase 4 (Protocols & Observability)
- Add gRPC/MQTT/SocketIO/DB users and examples
- OpenTelemetry traces; exporter configuration
- Kubernetes operator deployment docs

## Phase 5 (Automation)
- Run scheduling and CI headless runs
- SLA thresholds and pass/fail gating
- Docker packaging and environment configs
