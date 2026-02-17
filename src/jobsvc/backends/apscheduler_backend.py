from __future__ import annotations

from ..config import AppConfig


class APSchedulerBackend:
    def start(self, cfg: AppConfig, jobs) -> None:
        return


class CronLikeBackend:
    def start(self, cfg: AppConfig, jobs) -> None:
        return


class NoopWorkerBackend:
    def start(self, cfg: AppConfig) -> None:
        return
