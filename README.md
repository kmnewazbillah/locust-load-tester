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

## Deployment

### Vercel (Serverless)

You can deploy this app to Vercel, but with significant **limitations**:

1. **Serverless Limits**: Vercel functions have a maximum execution time (e.g., 10s on Hobby, 60s on Pro).
2. **Background Tasks**: Locust relies on background threads/greenlets to generate load. These will be frozen/killed when the HTTP request completes in a serverless environment.
3. **Usage**: The Web UI will load, but running a sustained load test is **not recommended** or feasible on Vercel. It is best used here for viewing artifacts or very short sanity checks.

**To Deploy**:
1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in the project root.

### Docker (Recommended)

For full load testing capabilities, deploy using Docker on a platform that supports long-running containers (e.g., Fly.io, Railway, AWS ECS, DigitalOcean).

**Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8089

CMD ["locust", "-f", "locustfile.py"]
```
