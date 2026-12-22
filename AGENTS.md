# AGENTS.md

Instructions for AI agents working in this repository.

**Before opening a pull request**, read [`CONTRIBUTING.md`](CONTRIBUTING.md)
and check the change against it. In short:

- A bug fix must concern a bug that a user can hit through the documented API
  with realistic inputs; say in the PR how it is reached.
  If you cannot name such a path, do not open the PR.
- A new feature must not be one that `CLAUDE.md` records as tried and rejected;
  propose anything beyond a few lines in an issue first.
- Do not open PRs for hardening against inputs nobody passes, for options nobody sets,
  for refactors or style or typing, or for the modules that `CONTRIBUTING.md` lists
  as due for a rewrite. Open an issue instead, if at all.
- Check the open PRs first. Do not open a PR while another of yours is open,
  nor one that builds on or neighbours someone else's open PR.
- Disclose AI authorship in the PR description.
- Keep the change as small as the fix allows, in the style of the code around it;
  extend existing tests or doctests rather than adding test files.
- Run `uv run pytest` (which includes the doctests) and `uv run ruff check`.

**For conventions and design history**, read [`CLAUDE.md`](CLAUDE.md).
It records what has been tried and rejected, so check it before proposing an alternative.
