# TODO: pypebbles

Open maintenance items. Verify before acting.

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
