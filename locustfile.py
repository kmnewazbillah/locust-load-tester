from locust import HttpUser, task, between, events
import os
import json
import random
from urllib.parse import urlparse
from datetime import datetime
from pathlib import Path


def _default_path_from_env() -> str:
    raw = os.getenv("TARGET_PATH", "/")
    if not raw:
        return "/"
    parsed = urlparse(raw)
    if parsed.scheme and parsed.netloc:
        path = parsed.path or "/"
        if parsed.query:
            path = f"{path}?{parsed.query}"
        return path
    return raw if raw.startswith("/") else f"/{raw}"

def _paths_from_env() -> list[str]:
    raw = os.getenv("TARGET_PATHS")
    if not raw:
        return [_default_path_from_env()]
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    return [p if p.startswith("/") else f"/{p}" for p in parts]

def _weights_from_env(count: int) -> list[int]:
    raw = os.getenv("TARGET_WEIGHTS")
    if not raw:
        return [1] * count
    nums = [int(x.strip()) if x.strip().isdigit() else 1 for x in raw.split(",")]
    if len(nums) < count:
        nums += [1] * (count - len(nums))
    return nums[:count]

def _headers_from_env() -> dict:
    raw = os.getenv("TARGET_HEADERS", "")
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except Exception:
        return {}

def _wait_range_from_env() -> tuple[float, float]:
    try:
        mn = float(os.getenv("MIN_WAIT", "0.2"))
        mx = float(os.getenv("MAX_WAIT", "1.2"))
        if mx < mn:
            mx = mn
        return (mn, mx)
    except Exception:
        return (0.2, 1.2)

def _artifact_dir() -> Path:
    d = Path(os.getenv("ARTIFACT_DIR", "artifacts"))
    d.mkdir(parents=True, exist_ok=True)
    return d

def _stats_snapshot(environment) -> dict:
    total = environment.stats.total
    entries = []
    for (name, method), entry in environment.stats.entries.items():
        entries.append({
            "name": name,
            "method": method,
            "num_requests": entry.num_requests,
            "num_failures": entry.num_failures,
            "fail_ratio": entry.fail_ratio,
            "avg_response_time": entry.avg_response_time,
            "median_response_time": entry.median_response_time,
            "min_response_time": entry.min_response_time,
            "max_response_time": entry.max_response_time,
            "current_rps": entry.current_rps,
            "avg_content_length": entry.avg_content_length,
        })
    return {
        "total": {
            "num_requests": total.num_requests,
            "num_failures": total.num_failures,
            "fail_ratio": total.fail_ratio,
            "avg_response_time": total.avg_response_time,
            "median_response_time": total.median_response_time,
            "min_response_time": total.min_response_time,
            "max_response_time": total.max_response_time,
            "current_rps": total.current_rps,
            "avg_content_length": total.avg_content_length,
        },
        "entries": entries,
    }


class WebsiteUser(HttpUser):
    _mn, _mx = _wait_range_from_env()
    wait_time = between(_mn, _mx)
    target_paths = _paths_from_env()
    weights = _weights_from_env(len(target_paths))
    headers = _headers_from_env()

    @task
    def hit_target(self):
        path = random.choices(self.target_paths, weights=self.weights, k=1)[0]
        self.client.get(path, name=path, headers=self.headers)


@events.test_start.add_listener
def _on_test_start(environment, **kwargs):
    ts = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    d = _artifact_dir()
    cfg = {
        "host": getattr(environment, "host", None),
        "target_user_count": getattr(environment.runner, "target_user_count", None) if environment.runner else None,
        "spawn_rate": getattr(environment.runner, "spawn_rate", None) if environment.runner else None,
        "users": [u.__name__ for u in environment.user_classes],
    }
    (d / f"{ts}-run_config.json").write_text(json.dumps(cfg, ensure_ascii=False))

@events.test_stop.add_listener
def _on_test_stop(environment, **kwargs):
    ts = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    d = _artifact_dir()
    snap = _stats_snapshot(environment)
    (d / f"{ts}-summary.json").write_text(json.dumps(snap, ensure_ascii=False))

