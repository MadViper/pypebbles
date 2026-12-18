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

- None itself; it provides the HTTP, security and sync building blocks other services use.

## Persistence

- No Alembic migrations in this repo.
- Local development databases (`*.sqlite`, `web.db`) are gitignored except where noted in `TODO.md`.

## Testing

- 23 tracked test files. Baseline 2026-12-18: 120 passed in 3.39s.
- Approval (snapshot) tests keep OpenAPI schemas and responses stable; every approval chain must end in `.verify()`.

## Deployment

- Published as a package; consumers pin it in `pyproject.toml`.

## See also

- [CLAUDE.md](../CLAUDE.md) for working rules, [TODO.md](../TODO.md) for open findings, and `../../PROJECTS.md` for the system map.
