import argparse
import sys
from config import ClusterConfig, DEFAULT_STATE_URL
from core_engine import build_summary, format_summary_text
from service_api import TelemetryFetchError, fetch_cluster_state

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="AKINAX Cluster Telemetry & Health CLI")
    parser.add_argument("--url", default=DEFAULT_STATE_URL, help="Master /state endpoint URL")
    parser.add_argument("--timeout", type=float, default=5.0, help="HTTP timeout in seconds")
    args = parser.parse_args(argv)

    cfg = ClusterConfig(state_url=args.url, timeout_sec=args.timeout)
    try:
        state = fetch_cluster_state(cfg.state_url, cfg.timeout_sec)
    except TelemetryFetchError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    summary = build_summary(state, cfg)
    print(format_summary_text(summary))
    return 1 if summary.over_hard_limit else 0

if __name__ == "__main__":
    raise SystemExit(main())
