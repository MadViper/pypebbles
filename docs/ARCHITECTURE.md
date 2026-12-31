# pypebbles: architecture

Small shared Python library used by services: an HTTP client abstraction (`http/` with an httpx driver, hooks, echo and pre-set drivers), JWT and password-hashing helpers (`security/`), sync stages (`sync/`: selectors, committers, observers), the `Environment` runtime used for env injection, and an `Amount` money type.

_Derived from the code structure on 2026-12-18; check details against the source before relying on them._

## Shape

- `pypebbles/http/`: request/response builders, hooks, httpx and echo drivers
- `pypebbles/security/`: JWT, hashing
- `pypebbles/sync/`: stage-based sync (selectors, observers, committers)
- `pypebbles/runtime.py`: environment-variable injection
- `pypebbles/amount.py`, `fluent.py`: value helpers

## External dependencies

- No external service. Packages: `bcrypt`, `httpx2`, `pyjwt` and `python-dotenv`.

## Persistence

- No Alembic migrations in this repo.
- Local development databases (`*.sqlite`, `web.db`) are gitignored except where noted in `TODO.md`.

## Testing

- Unit tests in `tests/`, run with `codex test unit --ai`; HTTP calls are replayed from recordings (`pytest-recording`).

## Deployment

- Published as a package; consumers pin it in `pyproject.toml`.

## See also

- [CLAUDE.md](../CLAUDE.md) for working rules, [TODO.md](../TODO.md) for open findings, and `../../PROJECTS.md` for the system map.
