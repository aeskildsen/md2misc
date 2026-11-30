# Design

## Modules

- `converters.py` finds the Markdown. `backends/` writes the output. A new TeX or schelp string goes in a backend, not in `converters.py`. One exception exists: `MDMethods.convert()` writes the method tags of schelp.
- `syntax.py` holds the regular expressions of the Markdown constructs. The converters and `SchelpBackend.check_source()` use them, so that both find the same constructs. A backend selects the strict CommonMark/Pandoc form of headings and inline math, and whether quote marks are removed from code in a block quote. `TeXBackend` keeps the md2tex forms.

## Behaviour kept from md2tex

The TeX output stays the same as the output of md2tex. Thus `TeXBackend.remove_quote_marks()` turns every `>` into a space, so a `<br>` tag is never found. The known differences are:

- A `#` followed at once by an escaped character (`#_x`) is a heading in md2misc, and text in md2tex.
- Citations: md2tex drops the parts of a citation that it does not read, and writes a locator in a citation of more than one source as a key. md2misc writes these parts, or stops the conversion (see [tex.md](tex.md#citations)).
- md2tex writes a `$` that is not part of math as `\\\&`, writes a citation key with `_`, `&` or `$` with a TeX escape, and needs a final newline to find the last lines of an unordered list.

## Constructs without a schelp form

A Markdown construct without a schelp form goes in three places:

1. the writer in `SchelpBackend`
2. `SchelpBackend.check_source()`, which gives the line (the converters cannot)
3. `tests/schelp_cases.py` (`UNSUPPORTED`)

If the converters take the construct for text (for example `*` lists and HTML), it goes in `check_source()` and `SOURCE_ONLY` only.

## Tables

`tables.py` has the GFM rules for rows: the cells, the delimiter row and the end of the table. `SchelpBackend.check_source()`, `MDMethods` and `MDTable` use it. Only the schelp backend writes tables. Where Markdown renderers do not agree (pipes in code spans, `\\|`, a line without a pipe after a table), the check stops the conversion.

To compare an expected value with the parser of GitHub, run `cmark-gfm -e table`.

## SCDoc markup

These facts are for SCDoc 3.14.1.

- In prose, `::`, `##` and `||` need a backslash. In a header line only `::` does, and `##` or `||` cannot be written.
- Modal tags (`strong::`, `emphasis::`, inline `code::`, `link::`) cannot hold other tags.
- The name of a section is plain text.
- In the inline form of a tag, a `:` or `\` at the end of the text joins the end-tag. A space before `::` keeps them apart (`\::` there is a syntax error).
- A link splits at each `#` (page, anchor, label), and a `#` in the label cannot be escaped.
- A backslash before other characters, `$` too, is text.
