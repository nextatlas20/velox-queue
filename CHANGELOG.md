# Changelog

All notable changes to VeloxQueue are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [2.7.0] - 2026-11-20

### Added

- **backend**: implement priority queue ordering (#421)
- **metrics**: export Prometheus histograms (#445)
- **scheduler**: add cron expression support (#412)
- **worker**: add graceful drain on SIGTERM (#427)

### Changed

- **backend**: batch pipeline flush operations (#430)
- **retry**: consolidate backoff strategy configuration (#424)
- **worker**: split task execution pipeline (#447)

### Fixed

- **backend**: retry transient connection resets (#441)
- **scheduler**: handle daylight-saving transitions (#433)
- **worker**: prevent heartbeat timeout during long tasks (#418)

## [2.6.0] - 2026-09-12

### Added

- **api**: expose task cancellation endpoint (#388)
- **backend**: support TLS connections to Redis (#402)

### Changed

- **scheduler**: replace polling loop with event-driven timer (#396)

### Fixed

- **worker**: release locks on failed task deserialization (#407)

## [2.5.1] - 2026-07-30

### Added

- **cli**: add `veloxqueue doctor` diagnostics command (#361)

### Changed

- **backend**: migrate from `hiredis` to the `redis-py` native parser (#355)

### Fixed

- **worker**: avoid duplicate retries after broker reconnect (#372)

## [2.5.0] - 2026-06-18

### Added

- **api**: add `/v1/tasks/{id}` lookup endpoint (#319)
- **scheduler**: support timezone-aware periodic tasks (#327)

### Changed

- **retry**: expose retry policy through environment variables (#334)

### Fixed

- **backend**: correct off-by-one error in queue trim logic (#341)
