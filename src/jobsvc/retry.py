from __future__ import annotations

from typing import Callable, TypeVar

T = TypeVar("T")


def with_retry(fn: Callable[..., T]) -> Callable[..., T]:
    # stub décorateur : retry/backoff, utilisé par jobs/backends
    return fn
