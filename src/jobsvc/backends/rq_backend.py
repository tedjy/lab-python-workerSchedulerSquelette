from __future__ import annotations

from ..config import AppConfig
from . import JobMap


class RQSchedulerBackend:
    def start(self, cfg: AppConfig, jobs: JobMap) -> None:
        # stub: enqueue périodique (ou rq-scheduler) + jobs registry
        return


class RQWorkerBackend:
    def start(self, cfg: AppConfig) -> None:
        # stub: lancer rq worker via cli en prod (hors python)
        return
