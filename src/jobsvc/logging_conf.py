from __future__ import annotations

from .config import AppConfig


def setup_logging(cfg: AppConfig) -> None:
    # stub: branchement central logging pour scheduler/worker/jobs
    # (structlog / logging.yaml / handlers, etc.)
    return
