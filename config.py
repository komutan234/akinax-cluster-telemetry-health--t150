from dataclasses import dataclass

DEFAULT_STATE_URL = "http://127.0.0.1:8000/state"
DEFAULT_TIMEOUT_SEC = 5.0
SOFT_TEMP_LIMIT_C = 60.0
HARD_TEMP_LIMIT_C = 66.0
MAX_CONCURRENT_TASKS_PER_NODE = 2


@dataclass(frozen=True)
class ClusterConfig:
    state_url: str = DEFAULT_STATE_URL
    timeout_sec: float = DEFAULT_TIMEOUT_SEC
    soft_temp_c: float = SOFT_TEMP_LIMIT_C
    hard_temp_c: float = HARD_TEMP_LIMIT_C
    max_tasks_per_node: int = MAX_CONCURRENT_TASKS_PER_NODE
