# pypebbles

Small shared Python library used by services: an HTTP client abstraction (`http/` with an httpx driver, hooks, echo and pre-set drivers), JWT and password-hashing helpers (`security/`), sync stages (`sync/`: selectors, committers, observers), the `Environment` runtime used for env injection, and an `Amount` money type.

## Project layout
- `pypebbles/http/`: request/response builders, hooks, httpx and echo drivers
- `pypebbles/security/`: JWT, hashing
- `pypebbles/sync/`: stage-based sync (selectors, observers, committers)
- `pypebbles/runtime.py`: environment-variable injection
- `pypebbles/amount.py`, `fluent.py`: value helpers

## What is in it

- `pypebbles.http`: request/response/URL builders, hooks and drivers (httpx, echo, pre-set) for talking to external HTTP APIs and faking them in tests.
- `pypebbles.security`: JWT and password-hashing helpers.
- `pypebbles.sync`: stage-based synchronization (selectors, committers, observers) used by sync services such as `delivery`.
- `pypebbles.runtime`: `Environment`, which injects environment variables into configuration.
- `pypebbles.amount`, `pypebbles.fluent`: small value and fluent-builder helpers.

## Development
```
python -m pytest tests -q      # 120 tests, ~3s
python -m ruff check .
python -m mypy .
```

## More
- `CLAUDE.md`: orientation for AI-assisted work in this repo.
- `TODO.md`: open audit findings (security, dependencies, quality, documentation).
