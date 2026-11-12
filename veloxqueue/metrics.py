"""Runtime metrics shared by the worker and scheduler."""

from collections import Counter

_counters = Counter()


def increment(name: str, value: int = 1) -> None:
    _counters[name] += value


def snapshot() -> dict:
    return dict(_counters)

HISTOGRAM_BUCKETS = (0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 5.0)
