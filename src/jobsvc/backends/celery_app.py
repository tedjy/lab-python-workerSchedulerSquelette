from __future__ import annotations

from ..config import AppConfig
from . import JobMap


class CelerySchedulerBackend:
    def start(self, cfg: AppConfig, jobs: JobMap) -> None:
        # stub: config beat + registry -> tasks
        return


class CeleryWorkerBackend:
    def start(self, cfg: AppConfig) -> None:
        # stub: lancer worker via cli celery en prod (hors python)
        return
