# Changelog

All important changes to md2misc are in this file. The format is from [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). md2misc uses [Semantic Versioning](https://semver.org/). Before version 1.0, a change to the minor version (0.1 to 0.2) can change the arguments or the output. A change to the patch version (0.1.0 to 0.1.1) only fixes problems.

## [Unreleased]

## [0.5.0] - 2026-11-30

### Changed

- md2misc needs Python 3.12 or later.
- The build backend is `uv_build` in place of setuptools. A build from source needs it.
- TeX: a badly formed citation, such as `[@doe1999 p. 3]`, stops the conversion with `ParsingException`. Before, `md2misc` dropped the rest of the citation or wrote it as a key.

### Fixed

- TeX: a citation no longer loses its locator without a message, for example `p.106`, `p. 121-122`, a range with an en dash, `chap. 2` or text after the page number.
- TeX: in a citation of more than one source, each locator goes with its source (`\parencites[p. 3]{a}{b}`). A `-` before a key gives a warning and is ignored there.
- TeX: `[@ doe]` and `[@,]` stop with a message in place of a `TypeError`.
- TeX: a citation key with `_`, `&` or `$` is written as it is. Before, it had a TeX escape, and `biblatex` did not find it.
- TeX: a `$` that is not part of math is written as `\$`. Before, it gave a line break and an `&`.
- TeX and schelp: in a text with no final newline, an unordered list at the end kept only a part of its lines.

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

[Unreleased]: https://github.com/aeskildsen/md2misc/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/aeskildsen/md2misc/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/aeskildsen/md2misc/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/aeskildsen/md2misc/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/aeskildsen/md2misc/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/aeskildsen/md2misc/releases/tag/v0.1.0
