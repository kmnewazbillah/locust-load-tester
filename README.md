# Locust Load Testing App

A continuous, visible load-testing application powered by Locust.

## Features

- **Web UI**: Interactive dashboard at `http://localhost:8089/`.
- **Configurable Targets**: Set multiple target paths and custom headers.
- **Real-time Metrics**: Live charts for latency, RPS, and failures.
- **Artifacts**: Automatically saves run configurations and summaries to `artifacts/`.

## Prerequisites

- Python 3.7+
- Locust

## Installation

```bash
pip install locust
```

## Usage

1. **Start the App**

   ```bash
   locust -f locustfile.py
   ```

   Or via Python:

   ```bash
   python -m locust -f locustfile.py
   ```

2. **Open the Dashboard**
   Go to [http://localhost:8089/](http://localhost:8089/).

3. **Configure & Run**
   - Enter the **Host** (e.g., `https://example.com`).
   - Set **Number of users** and **Spawn rate**.
   - Click **Start swarming**.

## Configuration (Environment Variables)

You can customize behavior using environment variables before starting Locust:

- `TARGET_PATHS`: Comma-separated list of paths to hit (default: `/`).
  - Example: `/,/api/status,/login`
- `TARGET_HEADERS`: JSON string of headers to inject.
  - Example: `'{"Authorization": "Bearer token", "Accept": "application/json"}'`
- `MIN_WAIT` / `MAX_WAIT`: Wait time range in seconds (default: 0.1 - 1.0).

## Project Structure

- `locustfile.py`: Main test definition and logic.
- `plan.md`: Development roadmap and features.
- `task.md`: Task tracking.
- `artifacts/`: Generated run reports (ignored by git).
