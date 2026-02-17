from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Dict

import yaml
from dotenv import load_dotenv


@dataclass(frozen=True)
class AppConfig:
    raw: Dict[str, Any]


def load_config() -> AppConfig:
    load_dotenv()
    path = os.getenv("JOBSVC_CONFIG", "../config/config.yaml")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return AppConfig(raw=data)
