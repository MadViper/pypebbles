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
- Used by services as the sync/env layer.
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

<!-- apex-standards:start (managed by codex sync, do not edit) -->
## Shared rules
- Use `codex` for checks, not raw tools: `codex lint --ai`, `codex test unit --ai`, `codex fix`. Set `PYTHONUTF8=1` on Windows. Lint and tests must pass before you finish; report the real output.
- `.github/workflows/*` are generated ("Do not edit manually"). Change the generator in apexcodexpy, then run `codex sync`. Try `[tool.ruff]`/`[tool.mypy]` changes with `codex fix` on a copy of `pyproject.toml` first.
- Work on a branch, open a PR, squash-merge with the PR number in the subject. Push, open PRs or merge only when the user asks in that message. Update `main` with `git pull --ff-only`.
- Never print or commit `.env` files, tokens, local databases or logs. No machine-specific paths in committed files.
- Add a test with every fix and make sure it can fail. Approval tests end in `.verify()`; approve once, never loop.
- `core` must not import `infra`. Prefer fakes (`tests/doubles.py`, `tests/fake.py`) over mocks. SQL uses parameters, never string-built queries.
- If `.github/workflows/package.yml` publishes on every push to `main`, never bump the version yourself and merge non-releasing PRs with `[skip ci]`. Publishing to a package index is permanent: ask first.
- Details: apexcodexpy `docs/standards/` (`STANDARDS.md`, `AGENT-GUIDE.md`).
<!-- apex-standards:end -->
