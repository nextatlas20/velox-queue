"""VeloxQueue public package."""

from .worker import Worker
from .scheduler import Scheduler
from .retry import retry_policy

__all__ = ["Worker", "Scheduler", "retry_policy"]
__version__ = "2.6.0"


class Queue:
    """Minimal queue facade delegating to the configured backend."""

    def __init__(self, dsn: str):
        self.dsn = dsn

    def enqueue(self, task_name: str, **kwargs) -> str:
        raise NotImplementedError("wired up by the backend in application code")
