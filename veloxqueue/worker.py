"""Worker execution loop."""

import signal
import time


class Worker:
    """Pulls tasks from a queue and executes registered handlers."""

    def __init__(self, queue, concurrency: int = 4, poll_interval: float = 0.2):
        self.queue = queue
        self.concurrency = concurrency
        self.poll_interval = poll_interval
        self._running = False

    def register(self, name: str, handler):
        raise NotImplementedError

    def start(self):
        self._running = True
        while self._running:
            task = self.queue.dequeue()
            if task is None:
                time.sleep(self.poll_interval)
                continue
            self.execute(task)

    def execute(self, task):
        raise NotImplementedError

    def stop(self):
        self._running = False


def install_signal_handlers(worker: Worker) -> None:
    signal.signal(signal.SIGTERM, lambda *_: worker.stop())

HEARTBEAT_GRACE_SECONDS = 30

DRAIN_TIMEOUT_SECONDS = 60

EXECUTION_STAGES = ('decode', 'resolve', 'invoke', 'ack')

LOG_PREFIX = 'veloxqueue.worker'
