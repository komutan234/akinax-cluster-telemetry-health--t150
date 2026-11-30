from typing import Optional
from config import HARD_TEMP_LIMIT_C, SOFT_TEMP_LIMIT_C

def evaluate_thermal_state(
    temp_c: Optional[float],
    soft_limit: float = SOFT_TEMP_LIMIT_C,
    hard_limit: float = HARD_TEMP_LIMIT_C,
) -> str:
    if temp_c is None:
        return "UNKNOWN"
    if temp_c >= hard_limit:
        return "CRITICAL_OVERHEAT"
    if temp_c >= soft_limit:
        return "WARM_WATCH"
    return "SAFE"

def is_node_overload(in_progress_count: int, max_tasks: int = 2) -> bool:
    return max(0, int(in_progress_count)) >= max_tasks
