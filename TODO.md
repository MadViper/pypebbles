# TODO: pypebbles

Open maintenance items. Verify before acting.

## Dependencies
- [ ] Other outdated top-level packages: bcrypt 5.0.0->5.1.0, httpx2 2.16.2->2.18.1, pytest-apex 0.2.3->0.4.2.
- [ ] 5 outdated top-level packages in total (`poetry show --outdated --top-level`).

## Quality
- [ ] vulture (80% confidence) reports 2 possibly unused definitions.
- [x] Baseline 2026-12-18: lint and unit tests pass (re-run after the apexcodexpy 0.11.2 upgrade). Counts are not recorded here; run `codex test unit --ai`.
- [ ] Size: ~1383 source lines.

## Repo-specific
- [ ] Pin `pytest-apex` (currently `*`).
- [ ] Fix dependency declarations flagged by deptry (`jwt`/`pyjwt`, `dotenv`/`python-dotenv`).
- [ ] No CLAUDE.md or documentation beyond one line; document the sync stage model and `Environment().inject`.
