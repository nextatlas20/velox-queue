"""Runtime metrics shared by the worker and scheduler."""

from collections import Counter

_counters = Counter()


def increment(name: str, value: int = 1) -> None:
    _counters[name] += value


def snapshot() -> dict:
    return dict(_counters)
