from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class NodeHealth:
    node_id: str
    online: bool
    temp_c: Optional[float] = None
    ram_used_mb: Optional[int] = None
    ram_total_mb: Optional[int] = None
    in_progress_count: int = 0
    thermal_status: str = "UNKNOWN"

@dataclass
class ClusterSummary:
    online_count: int
    total_count: int
    task_counts: Dict[str, int] = field(default_factory=dict)
    max_temp_c: Optional[float] = None
    over_soft_limit: List[str] = field(default_factory=list)
    over_hard_limit: List[str] = field(default_factory=list)
    recent_lessons: List[Dict[str, Any]] = field(default_factory=list)
    nodes: List[NodeHealth] = field(default_factory=list)
