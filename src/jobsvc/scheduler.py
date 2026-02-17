from __future__ import annotations

from .config import AppConfig
from .jobs.registry import list_jobs
from .backends import get_scheduler_backend


def run_scheduler(cfg: AppConfig) -> None:
    backend = get_scheduler_backend(cfg)
    jobs = list_jobs()  # wiring vers la registry
    backend.start(cfg, jobs)
    print("scheduler: started")

