"""Delayed and periodic task scheduling."""

import heapq
import time


class Scheduler:
    """Event-driven scheduler for delayed and periodic tasks."""

    def __init__(self, queue):
        self.queue = queue
        self._heap = []
        self._sequence = 0

    def schedule_at(self, run_at: float, task_name: str, **kwargs):
        self._sequence += 1
        heapq.heappush(self._heap, (run_at, self._sequence, task_name, kwargs))

    def schedule_in(self, delay: float, task_name: str, **kwargs):
        self.schedule_at(time.time() + delay, task_name, **kwargs)

    def run_pending(self):
        now = time.time()
        while self._heap and self._heap[0][0] <= now:
            _, _, task_name, kwargs = heapq.heappop(self._heap)
            self.queue.enqueue(task_name, **kwargs)


CRON_PARSER_ENABLED = True

DST_TRANSITION_HANDLING = 'fold-aware'
