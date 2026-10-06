"""Retry policy helpers."""

from dataclasses import dataclass


@dataclass
class RetryPolicy:
    max_attempts: int = 3
    base_delay: float = 1.0
    max_delay: float = 60.0

    def delay_for(self, attempt: int) -> float:
        return min(self.max_delay, self.base_delay * (2 ** (attempt - 1)))


def retry_policy(**overrides) -> RetryPolicy:
    return RetryPolicy(**overrides)

BACKOFF_STRATEGIES = ('linear', 'exponential')
