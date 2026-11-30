from collections import Counter
from typing import Any, Dict, List, Optional
from config import ClusterConfig
from guard_monitor import evaluate_thermal_state
from models import ClusterSummary, NodeHealth

import re

def _extract_temp(node: Dict[str, Any]) -> Optional[float]:
    for key in ("temp_c", "temperature", "temp"):
        val = node.get(key)
        if isinstance(val, (int, float)):
            return float(val)
        if isinstance(val, str):
            m = re.search(r"(-?\d+(?:\.\d+)?)", val)
            if m:
                return float(m.group(1))
    return None

def _extract_ram(node: Dict[str, Any]):
    used = node.get("ram_used_mb") if isinstance(node.get("ram_used_mb"), (int, float)) else None
    total = node.get("ram_total_mb") if isinstance(node.get("ram_total_mb"), (int, float)) else None
    if used is None or total is None:
        ram_info = node.get("ram_info")
        if isinstance(ram_info, str):
            nums = [int(x) for x in re.findall(r"(\d+)", ram_info)]
            if len(nums) >= 2:
                used = used if used is not None else nums[0]
                total = total if total is not None else nums[1]
    return (int(used) if used is not None else None), (int(total) if total is not None else None)

def build_summary(state: Dict[str, Any], cfg: ClusterConfig = ClusterConfig()) -> ClusterSummary:
    raw_nodes: List[Dict[str, Any]] = state.get("nodes") or []
    raw_tasks: List[Dict[str, Any]] = state.get("tasks") or []
    raw_lessons: List[Dict[str, Any]] = state.get("lessons") or []

    in_prog_by_node = Counter(
        t.get("assigned_node")
        for t in raw_tasks
        if t.get("status") == "IN_PROGRESS" and t.get("assigned_node")
    )
    task_counts = dict(Counter(t.get("status", "UNKNOWN") for t in raw_tasks))

    nodes: List[NodeHealth] = []
    temps: List[float] = []
    over_soft: List[str] = []
    over_hard: List[str] = []
    online_count = 0

    for n in raw_nodes:
        nid = str(n.get("node_id") or n.get("id") or "unknown")
        online = bool(n.get("online", False))
        if online:
            online_count += 1
        temp_c = _extract_temp(n)
        t_state = evaluate_thermal_state(temp_c, cfg.soft_temp_c, cfg.hard_temp_c)
        if temp_c is not None:
            temps.append(temp_c)
            if t_state == "CRITICAL_OVERHEAT":
                over_hard.append(f"{nid} ({temp_c:.1f}C)")
            elif t_state == "WARM_WATCH":
                over_soft.append(f"{nid} ({temp_c:.1f}C)")
        ram_used, ram_total = _extract_ram(n)
        nodes.append(
            NodeHealth(
                node_id=nid,
                online=online,
                temp_c=temp_c,
                ram_used_mb=ram_used,
                ram_total_mb=ram_total,
                in_progress_count=int(in_prog_by_node.get(nid, 0)),
                thermal_status=t_state,
            )
        )

    return ClusterSummary(
        online_count=online_count,
        total_count=len(raw_nodes),
        task_counts=task_counts,
        max_temp_c=max(temps) if temps else None,
        over_soft_limit=over_soft,
        over_hard_limit=over_hard,
        recent_lessons=raw_lessons[:5],
        nodes=nodes,
    )

def format_summary_text(summary: ClusterSummary) -> str:
    max_t = f"{summary.max_temp_c:.1f}C" if summary.max_temp_c is not None else "N/A"
    lines = [
        f"AKINAX Cluster Health | Online: {summary.online_count}/{summary.total_count} | Max Temp: {max_t}",
        f"Tasks: {summary.task_counts}",
        f"Thermal Warnings (>=60C): {summary.over_soft_limit or 'None'} | Critical (>=66C): {summary.over_hard_limit or 'None'}",
        f"Recent Lessons Count: {len(summary.recent_lessons)}",
    ]
    for nd in summary.nodes:
        ram_str = f"{nd.ram_used_mb}/{nd.ram_total_mb}MB" if (nd.ram_used_mb is not None and nd.ram_total_mb is not None) else "RAM:N/A"
        temp_str = f"{nd.temp_c:.1f}C" if nd.temp_c is not None else "Temp:N/A"
        lines.append(f"  - {nd.node_id}: online={nd.online} {temp_str} [{nd.thermal_status}] {ram_str} active_tasks={nd.in_progress_count}")
    return "\n".join(lines)
