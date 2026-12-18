# TODO: pypebbles

Generated from the 2026-12-18 audit (pytest, ruff, mypy, pip-audit, bandit, vulture, deptry, extended ruff, workflow/Dockerfile checks). Verify before acting; nothing here was changed in the code.

## Security
- [ ] Pattern scan flagged possible secret-like strings at: tests/http/conftest.py:66 (likely test fixtures; confirm).

## Dependencies
- [ ] Other outdated top-level packages: apexcodexpy 0.8.6->0.9.2, bcrypt 5.0.0->5.1.0, httpx2 2.16.2->2.18.1, pytest-apex 0.2.3->0.4.2.
- [ ] 6 outdated top-level packages in total (`poetry show --outdated --top-level`).

## Quality
- [ ] vulture (80% confidence) reports 2 possibly unused definitions.
- [ ] Baseline 2026-12-18: tests pass (120 passed in 3.39s); ruff and mypy clean.
- [ ] Size: ~1383 source lines, 23 test files (tracked).

## Repo-specific
- [ ] Pin `pytest-apex` (currently `*`).
- [ ] Fix dependency declarations flagged by deptry (`jwt`/`pyjwt`, `dotenv`/`python-dotenv`).
- [ ] No CLAUDE.md or documentation beyond one line; document the sync stage model and `Environment().inject`.
- [ ] No Dockerfile or release workflow; confirm how it is published/consumed.
