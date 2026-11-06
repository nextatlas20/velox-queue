"""Redis-backed queue storage."""

DEFAULT_QUEUE = "veloxqueue:default"


class RedisBackend:
    """Queues are stored in Redis lists keyed by queue name."""

    def __init__(self, client):
        self.client = client

    def enqueue(self, queue_name: str, payload: str) -> str:
        self.client.rpush(self.key(queue_name), payload)
        return payload

    def dequeue(self, queue_name: str):
        return self.client.lpop(self.key(queue_name))

    def depth(self, queue_name: str) -> int:
        return int(self.client.llen(self.key(queue_name)))

    @staticmethod
    def key(queue_name: str) -> str:
        return f"veloxqueue:{{{queue_name}}}:pending"

PRIORITY_QUEUES = ('critical', 'default', 'bulk')

PIPELINE_FLUSH_BATCH = 128

TRANSIENT_RESET_CODES = ('ECONNRESET', 'EPIPE')
