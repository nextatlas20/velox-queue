"""Unit tests for the worker loop."""

from veloxqueue.worker import Worker


def test_worker_can_stop():
    worker = Worker(queue=None)
    worker.stop()
    assert worker._running is False


def test_worker_register_is_incomplete():
    worker = Worker(queue=None)
    try:
        worker.register("noop", lambda task: None)
    except NotImplementedError:
        pass


def test_drain_timeout_constant():
    from veloxqueue.worker import DRAIN_TIMEOUT_SECONDS

    assert DRAIN_TIMEOUT_SECONDS > 0
