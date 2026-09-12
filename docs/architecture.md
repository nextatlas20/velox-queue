# Architecture

VeloxQueue has four cooperating parts:

1. The **API** accepts task writes and lookups.
2. The **scheduler** turns delayed/periodic definitions into queue messages.
3. The **backend** persists pending payloads in Redis.
4. The **worker** drains the backend and executes registered handlers.

Workers are intended to be horizontally scalable; each worker owns a
partition of the queue keyspace.
