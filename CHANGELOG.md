# Changelog

All important changes to md2misc are in this file. The format is from [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). md2misc uses [Semantic Versioning](https://semver.org/). Before version 1.0, a change to the minor version (0.1 to 0.2) can change the arguments or the output. A change to the patch version (0.1.0 to 0.1.1) only fixes problems.

## [Unreleased]

### Changed

- md2misc needs Python 3.12 or later.
- The build backend is `uv_build` in place of setuptools. A build from source needs it.

## [0.4.0] - 2026-11-18

### Added

- schelp: citations. With the new `bibliography` argument of `convert_schelp`, each citation becomes a footnote that the program `pandoc` writes.
- schelp: pipe tables outside the methods sections.
- schelp: an image alone in a paragraph.
- schelp: the `## Instance methods` section, and a `#### Discussion` heading in a method.
- schelp: block quotes that are not alerts, as text in italics in quotation marks.
- schelp: footnotes with more than one line and paragraph.

### Fixed

- schelp: an inline tag or a footnote directly after a letter gave markup that SCDoc cannot read.
- The wheel and the sdist have the `NOTICE` file, and the sdist has the complete test setup.

### Changed

- The licence is stated as GPL-3.0-only.

## [0.3.0] - 2026-11-17

### Added

- schelp: the `## Class methods` section, with method headings, argument tables and return values.

## [0.2.0] - 2026-11-17

### Added

- `default_template`, the error classes (`Md2miscError` and its subclasses) and the warning class `Md2miscWarning` are in the `md2misc` package.

### Changed

- All errors are subclasses of `Md2miscError`, and no longer exceptions of `click`.
- Warnings go through the `warnings` module of Python.
- `convert` stops with `DocumentError` if the document class is not `article` or `book`.

### Removed

- The `md2misc` command and the dependency on `click`. md2misc is a library only.

## [0.1.0] - 2026-11-17

The first release of md2misc, which is derived from [md2tex](https://github.com/paulhectork/md2tex).

### Added

- A backend for SuperCollider help files (schelp), with the function `convert_schelp`.
- The `md2misc` command, with a subcommand for each output format.

### Changed

- The package and the command have the name md2misc. The function `convert` writes the same TeX as md2tex, with one difference: a `#` followed at once by an escaped character is a heading.

[Unreleased]: https://github.com/aeskildsen/md2misc/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/aeskildsen/md2misc/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/aeskildsen/md2misc/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/aeskildsen/md2misc/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/aeskildsen/md2misc/releases/tag/v0.1.0
