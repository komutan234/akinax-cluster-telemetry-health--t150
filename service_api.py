import json
import urllib.error
import urllib.request
from typing import Any, Dict

class TelemetryFetchError(RuntimeError):
    pass

def fetch_cluster_state(state_url: str, timeout_sec: float = 5.0) -> Dict[str, Any]:
    try:
        with urllib.request.urlopen(state_url, timeout=timeout_sec) as resp:
            raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise TelemetryFetchError("State payload is not a JSON object")
            return data
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
        raise TelemetryFetchError(f"Failed to query {state_url}: {exc}") from exc
