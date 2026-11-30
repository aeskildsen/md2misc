# AGENTS.md

Rules for coding agents. [DEVELOPING.md](DEVELOPING.md) has the toolchain, the commands, the tests and the release steps. Read [docs/design.md](docs/design.md) before you change the converters or a backend.

- Before you finish a change, run `just lint` and `just test`. Report the tests that were skipped.
- `tests/fixtures/*.tex` is the output of md2tex f90f23b. It is the reference. Change a `.tex` file only if the TeX output is meant to change.
- Never run `tests/battery.py build` against changed converter code.
- The TeX fixtures test article-numbered TeX and the heading variants only. After a change in the converters, also compare the output and the errors with the old code on edge cases.
- A Markdown construct without a schelp form goes in three places (see [docs/design.md](docs/design.md#constructs-without-a-schelp-form)).
- After a schelp change, make the fixtures again and read the diff (see [DEVELOPING.md](DEVELOPING.md#fixture-tools)).
- A change in behaviour adds its line under `## [Unreleased]` in [CHANGELOG.md](CHANGELOG.md).
- Do not put details of your computer in committed files, commit messages or pull requests: no home paths, host names or user names. Use placeholders such as `<repository folder>`.
