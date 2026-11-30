# Developing md2misc

[docs/design.md](docs/design.md) describes the structure of the code. Changes to `main` go through a pull request.

## Toolchain

md2misc uses the tools of Python. It has no Nix setup.

| Tool | Version | For |
|---|---|---|
| Python | 3.12 or later | the package and the tests |
| [`just`](https://just.systems) | 1.23.0 or later | the recipes |
| [`actionlint`](https://github.com/rhysd/actionlint) | | `just lint` |
| [`uv`](https://docs.astral.sh/uv/) | | `just build`, and the virtual environment if you want |
| SuperCollider (`sclang`) | 3.14 or later | the SCDoc tests (optional) |
| [`pandoc`](https://pandoc.org) | | the citation tests (optional) |

Make a virtual environment in `.venv`, in the repository folder. The recipes use it if it exists, else the `python3` on `PATH`. With `venv`:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[test]"
```

Or with `uv`:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[test]"
```

The `test` extra of `pyproject.toml` has pytest, `ruff` and `basedpyright`.

## Recipes

| Recipe | What it runs |
|---|---|
| `just setup` | nothing: make the virtual environment as shown above |
| `just check` | `just test` |
| `just test` | all tests (`pytest`) |
| `just lint` | `actionlint`, `ruff check`, `ruff format --check` and `basedpyright` |
| `just lint correct` | the same, after `ruff` fixes and formats the code |
| `just build` | `uv build`: the wheel and the sdist, in `dist/` |
| `just release X.Y.Z` | checks, then the release tag (see [Releases](#releases)) |

## Build

The build backend is `uv_build`; its settings and its version range are in `pyproject.toml`. The sdist has the complete test setup: the tests, their helper modules and the fixtures.

## Tests

The tests use pytest.

```bash
just test                               # all tests
.venv/bin/python -m pytest -k schelp    # the schelp tests
```

The tests of the SCDoc output run headless `sclang` (SuperCollider). They are skipped if `sclang` is not on `PATH` or in the `SCLANG` environment variable, so a contributor to another backend does not need SuperCollider. With `MD2MISC_REQUIRE_SCLANG=1`, a missing `sclang` is an error and not a skip.

Each version of `sclang` from 3.14 must parse the schelp output with no error and give the expected parts of the pages. The `.html` files hold whole pages of the SuperCollider version in `tests/schelp/SCLANG_VERSION`. The tests compare whole pages only with that version.

The tests of the citations run `pandoc`. They are skipped if `pandoc` is not on `PATH` or in the `PANDOC` environment variable. With `MD2MISC_REQUIRE_PANDOC=1`, a missing `pandoc` is an error. The text of a citation can change between versions of Pandoc: the tests compare the files of the fixtures with a bibliography only with the version in `tests/schelp/PANDOC_VERSION`.

### Test files

- `tests/test_tex_battery.py`: the TeX output is the same as the output of `md2tex`, for the fixtures in `tests/fixtures` (pages of a book and the `md2tex` README, with a coverage table in `tests/COVERAGE.md`).
- `tests/test_schelp_golden.py`: the schelp output is the same as the `.schelp` files in `tests/schelp`.
- `tests/test_schelp_render.py`: SCDoc renders the schelp output to the HTML in the `.html` files in `tests/schelp`, with the sections in order. SCDoc also renders the cases in `tests/schelp_cases.py` (`RENDERS` and `SUPPORTED`) with no error, and the pages hold the expected HTML.
- `tests/test_schelp_errors.py`: the constructs without a schelp form stop the conversion with the file, line and construct, and look-alikes in code are accepted.
- `tests/test_schelp_writer.py`: the writers of the schelp backend stop at the constructs too, when the check of the source does not find them.
- `tests/test_schelp_behavior.py`: the output of single cases.
- `tests/test_schelp_methods.py`: the methods sections: method headings, the forms of the argument table, the cells, the return value and the discussion.
- `tests/test_schelp_tables.py`: the tables outside the methods sections.
- `tests/test_schelp_citations.py`: the citations, with the bibliography `tests/schelp/citations.bib`.
- `tests/test_tables.py`: the rows of a pipe table (`md2misc/tables.py`): which lines are a table, the cells and the end of the table. The expected values are those of cmark-gfm, the GFM parser of GitHub, where a comment does not say otherwise.
- `tests/test_tex_citations.py`: the citations in the TeX output: the locators, more than one source, the keys and the badly formed citations.
- `tests/test_tex_escapes.py`: the characters of the text that have a special meaning in TeX.
- `tests/test_lists.py`: the lists at the end of a text, in both outputs.
- `tests/test_tex_library.py`: the arguments of `convert`, the default template, the warnings and the errors of the TeX backend, and that the package needs only the standard library.

### Fixture tools

- `python3 tests/battery.py build` makes the TeX fixtures. It needs `pip install -e ".[battery]"` and private checkouts of the book that the fixtures come from, so contributors do not run it. The `.tex` files are the frozen reference (the output of `md2tex`).
- `python3 tests/schelp_fixtures.py update` makes the `.schelp` and `.html` files, `SCLANG_VERSION` and `PANDOC_VERSION`. It needs `sclang` and `pandoc`. Read the diff afterwards. After an update of SuperCollider or Pandoc, the output can change: make the files again and read the diff. The files in `tests/schelp/images` are next to the schelp files when SCDoc renders them.

## CI

`.github/workflows/tests.yml` runs on each pull request and on each push to `main`:

| Job | What it runs |
|---|---|
| `lint` | `just/project/lint.sh` (`ruff` and `basedpyright`) with Python 3.12 |
| `python` | all tests against the installed package, with Python 3.12 and 3.14 and the `pandoc` of Ubuntu |
| `scdoc` | the schelp tests in a `debian:forky` container, with its SuperCollider and `pandoc`; no test is skipped for a missing program |

Ubuntu 24.04 has SuperCollider 3.13, which cannot read the schelp output. The CodeQL checks come from the default setup of GitHub code scanning.

## Releases

A release is an annotated git tag `vX.Y.Z` on `main`. Other projects pin md2misc to a tag (for example as a git submodule), so do not move or delete a tag after it is pushed.

1. In a pull request, set `version` in `pyproject.toml` to the new version. In [CHANGELOG.md](CHANGELOG.md), move the lines under `## [Unreleased]` to a new section `## [X.Y.Z] - YYYY-MM-DD`, and update the links at the end of the file.
2. Merge the pull request. Make sure that GitHub Actions passes on that commit of `main`. GitHub Actions runs the SCDoc tests too, so SuperCollider is not necessary on your computer.
3. Check out `main` at that commit and run `just release X.Y.Z`. It stops if the working tree is not clean, the branch is not `main`, the version in `pyproject.toml` is different, `CHANGELOG.md` has no section for the version, or the tag exists.
4. Push the tag: `git push origin vX.Y.Z`. A GitHub release for the tag is optional.
