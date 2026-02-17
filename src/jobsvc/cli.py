from __future__ import annotations

import argparse

from .config import load_config
from .logging_conf import setup_logging
from .scheduler import run_scheduler
from .worker import run_worker


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="jobsvc")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("scheduler", help="Run scheduler service")
    sub.add_parser("worker", help="Run worker service")

    rj = sub.add_parser("run-job", help="Run one job (cron-friendly)")
    rj.add_argument("job_name", type=str)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    cfg = load_config()
    setup_logging(cfg)

    if args.cmd == "scheduler":
        run_scheduler(cfg)
        return 0

    if args.cmd == "worker":
        run_worker(cfg)
        return 0

    if args.cmd == "run-job":
        # wiring cron -> registry -> backend executor
        from .jobs.registry import get_job
        job = get_job(args.job_name)
        job(cfg)  # stub call
        return 0

    return 2
