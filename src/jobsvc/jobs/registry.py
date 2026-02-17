from __future__ import annotations

from typing import Callable, Dict

from jobsvc.config import AppConfig

JobFn = Callable[[AppConfig], None]

# Import des modules jobs (wiring)
from .daily_scrape import job as daily_scrape
from .etl import job as etl
from .backup import job as backup
from .monitoring import job as monitoring

_JOBS: Dict[str, JobFn] = {
    "daily_scrape": daily_scrape,
    "etl": etl,
    "backup": backup,
    "monitoring": monitoring,
}


def list_jobs() -> Dict[str, JobFn]:
    return dict(_JOBS)


def get_job(name: str) -> JobFn:
    return _JOBS[name]
print("getjob: started")

