# pypebbles: notes for Claude

Architecture: see [ARCHITECTURE.md](docs/ARCHITECTURE.md).

Small shared Python library used by services: an HTTP client abstraction (`http/` with an httpx driver, hooks, echo and pre-set drivers), JWT and password-hashing helpers (`security/`), sync stages (`sync/`: selectors, committers, observers), the `Environment` runtime used for env injection, and an `Amount` money type.

See `TODO.md` for the open audit findings and `../PROJECTS.md` for how this repo fits the rest.

## Layout
- `pypebbles/http/`: request/response builders, hooks, httpx and echo drivers
- `pypebbles/security/`: JWT, hashing
- `pypebbles/sync/`: stage-based sync (selectors, observers, committers)
- `pypebbles/runtime.py`: environment-variable injection
- `pypebbles/amount.py`, `fluent.py`: value helpers

## Commands (Windows, venv at `.venv`)
```
python -m pytest tests -q      # 120 tests, ~3s
python -m ruff check .
python -m mypy .
```

## Conventions and gotchas
- Imports `jwt` and `dotenv` without declaring them correctly; `pyproject.toml` lists `pyjwt` and `python-dotenv` but deptry flags them.
- Used by delivery and others as the sync/env layer.
- Built on `apexdevkit` (and `pypebbles` where used); tests use pytest with approvaltests (`approve` flow) for snapshots.
- CI workflows here are hand-written.
- Lint and typing are strict (ruff + mypy); run both before finishing a change.

## Rules for this repo
- Do not push, open PRs or merge unless the user asks in that message; merging to `main` may auto-deploy.
- Never print or commit `.env`, `*_token.txt`, `*.sqlite` or `app.log` files; they are local and gitignored.
- Keep changes minimal and surgical; do not rename modules without checking imports across `tests/`.

## Audit snapshot (2026-12-18)
- ~1383 source lines; 23 test files; baseline: 120 passed in 3.39s.
- Open findings are listed in `TODO.md`.
