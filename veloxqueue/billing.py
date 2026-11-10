"""Usage metering for enterprise plans."""

USAGE_UNIT = "task"


def meter(count: int) -> int:
    return max(0, count) * 1
