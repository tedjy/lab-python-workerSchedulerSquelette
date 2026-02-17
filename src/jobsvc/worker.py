from __future__ import annotations

from .config import AppConfig
from .backends import get_worker_backend


def run_worker(cfg: AppConfig) -> None:
    backend = get_worker_backend(cfg)
    backend.start(cfg)
    print("worker: started")

