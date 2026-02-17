from __future__ import annotations

from typing import Callable, Dict, Protocol

from ..config import AppConfig

JobFn = Callable[[AppConfig], None]
JobMap = Dict[str, JobFn]


class SchedulerBackend(Protocol):
    def start(self, cfg: AppConfig, jobs: JobMap) -> None: ...


class WorkerBackend(Protocol):
    def start(self, cfg: AppConfig) -> None: ...


def _backend_type(cfg: AppConfig) -> str:
    b = cfg.raw.get("backend", {}).get("type")
    if isinstance(b, str) and b:
        return b
    import os
    return os.getenv("JOBSVC_BACKEND", "apscheduler")


def get_scheduler_backend(cfg: AppConfig) -> SchedulerBackend:
    bt = _backend_type(cfg)

    if bt == "apscheduler":
        from .apscheduler_backend import APSchedulerBackend
        return APSchedulerBackend()

    if bt == "celery":
        from .celery_app import CelerySchedulerBackend
        return CelerySchedulerBackend()

    if bt == "rq":
        from .rq_backend import RQSchedulerBackend
        return RQSchedulerBackend()

    if bt == "cron":
        from .apscheduler_backend import CronLikeBackend
        return CronLikeBackend()

    raise ValueError(f"Unknown backend: {bt}")


def get_worker_backend(cfg: AppConfig) -> WorkerBackend:
    bt = _backend_type(cfg)

    if bt == "celery":
        from .celery_app import CeleryWorkerBackend
        return CeleryWorkerBackend()

    if bt == "rq":
        from .rq_backend import RQWorkerBackend
        return RQWorkerBackend()

    from .apscheduler_backend import NoopWorkerBackend
    return NoopWorkerBackend()
