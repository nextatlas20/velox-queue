# VeloxQueue

VeloxQueue is a small distributed task queue for Python services. It provides
priority-aware scheduling, automatic retries with configurable backoff policies,
and pluggable storage backends.

## Requirements

- Python 3.10+
- Redis 7+

## Installation

```bash
pip install veloxqueue
```

## Quick start

```python
from veloxqueue import Queue

queue = Queue("redis://localhost:6379/0")
queue.enqueue("send_welcome_email", user_id=42)
```

## Components

- `veloxqueue.worker` — task execution loop
- `veloxqueue.scheduler` — periodic and delayed task scheduling
- `veloxqueue.retry` — retry and backoff policies
- `veloxqueue.backends` — Redis-backed queue storage

## Contributing

Run the test suite with `pytest`. Changes are integrated on the `develop`
branch before they are released from `main`.

## Graceful shutdown

Send SIGTERM to a worker to drain in-flight tasks before the process exits.
