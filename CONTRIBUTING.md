# Contributing

To get the examples and tests too, clone, and install with [uv](https://docs.astral.sh/uv/)
in editable mode:

```sh
git clone https://github.com/patnr/MiniRes.git
cd MiniRes
uv sync  # or: pip install -e .
uv run pytest
uv run ruff check
```

Bug reports are welcome, as [issues](https://github.com/patnr/MiniRes/issues).

Pull requests are welcome for bug fixes and new features
(and for adding your work to the README's "Used by" list):

- a bug fix, for a bug that a user can hit through the documented API
  with realistic inputs; state in the PR how it is reached;
- a new feature: check `CLAUDE.md` first, since much has been tried and rejected,
  and propose anything beyond a few lines in an issue first.

AI-generated pull requests are welcome too, AI (in particular Claude Code) having
played a major role in developing the recent features here,
provided that this is disclosed and the submitter has checked the change.
But there is a strong focus on minimising *slop*, meaning that the changes should be
as small as the job allows, and written in the style of what surrounds them:
e.g. extend the existing tests or doctests rather than adding a test file for a one-line fix.
`CLAUDE.md` carries conventions and a good deal of what has already been tried and rejected.

Not accepted, unless agreed in an issue first:

- hardening against inputs nobody passes (other dtypes, mismatched shapes)
  or for options nobody sets;
- refactors, renames, and changes of style or typing;
- incremental changes to the modules due for a rewrite: `minires/plotting.py`.
  Report their bugs as issues instead.

One open PR per author at a time.
A fix may be applied as a separate commit, crediting its author, instead of being merged.
