"""
Markdown cases for the tests of the schelp output.
"""

# Markdown that has no schelp form: the construct that the error names, and its line.
UNSUPPORTED = [
    ("# One\n\nText.\n\n# Two\n", "second level 1 heading", 5),
    ("# Heading with *italics*\n", "heading", 1),
    ("---\nsummary: A\nauthor: Me\n---\n", "front matter key `author`", 3),
    ("---\nsummary: [A, B]\n---\n", "front matter key `summary` with a list", 2),
    ("---\nsummary A\n---\n", "front matter line", 2),
    ("## Heading with *italics*\n", "heading", 1),
    ("Text.\n\n## Heading with `code`\n", "heading", 3),
    ("## Heading with $x$\n", "heading", 1),
    ("Text with [a page](other.md).\n", "link that is not an http URL", 1),
    ("Text.\n\nSee [@doe1999].\n", "citation", 3),
    ("![An image](https://example.com/image.png)\n", "image that is not a relative path", 1),
    ("![An image](/home/image.png)\n", "image that is not a relative path", 1),
    ("![An image]()\n", "image that is not a relative path", 1),
    ("![Figure #1](image.png)\n", "`#` in the caption or the path of an image", 1),
    ("![An image](image.png#x)\n", "`#` in the caption or the path of an image", 1),
    ("![An `image`](image.png)\n", "in the caption of an image", 1),
    ("![An *image*](image.png)\n", "in the caption of an image", 1),
    ("![An image[^1]](image.png)\n\n[^1]: A note.\n", "in the caption of an image", 1),
    ("![type:audio](sound.wav)\n", "audio file", 1),
    ("Above.\n\n---\n\nBelow.\n", "horizontal rule", 3),
    ('Text.\n\n```supercollider title="Example"\nx = 1;\n```\n', "code block title", 3),
    ('```sc hl_lines="1"\nx = 1;\n```\n', "highlighted lines", 1),
    ("Use **`code` in bold**.\n", "code inside bold or italic text", 1),
    ("A line<br>break.\n", "line break", 1),
    ("> [!FOO]\n> An alert that is not known.\n", "alert of a kind that is not known", 1),
    ("Text.\n\n> A quote with `code`.\n", "in a block quote (the quote is in italics)", 3),
    ("> A quote\n> with *italics*.\n", "in a block quote (the quote is in italics)", 2),
    ("> A quote with **bold**.\n", "in a block quote (the quote is in italics)", 1),
    ("> A quote with $x$.\n", "in a block quote (the quote is in italics)", 1),
    ("> A quote with [a link](https://a.org).\n", "in a block quote (the quote is in italics)", 1),
    ("> A quote.[^1]\n\n[^1]: A note.\n", "in a block quote (the quote is in italics)", 1),
    ("> A quote\n>\n> - with a list\n", "list in a block quote", 3),
    ("> A quote\n> ## with a heading\n", "heading in a block quote", 2),
    ("> A quote\n> > in a quote\n", "block quote in a block quote", 2),
    ("> A quote\n> ```\n> x = 1;\n> ```\n", "code block in a block quote", 2),
    ("> ```\n> x = 1;\n> ```\n", "code block in a block quote", 1),
    ("Text **see [a page](https://a.org)** here.\n", "link, footnote or citation inside bold or italic text", 1),
    ("Text *with a note[^1]* here.\n\n[^1]: The note.\n", "link, footnote or citation inside bold or italic text", 1),
    ("Text.\n\n## See [a page](https://a.org)\n", "link, footnote or citation in a heading", 3),
    ("## A heading[^1]\n\n[^1]: The note.\n", "link, footnote or citation in a heading", 1),
    ("# A title with [a link](sc:Classes/SinOsc)\n", "link, footnote or citation in a heading", 1),
    ("See [the C# guide](https://example.com).\n", "`#` in the text of a link", 1),
    ("See [a part](https://example.com/a#b#c).\n", "link with more than one `#`", 1),
    ("See [a method](sc:Classes/SinOsc#a#b).\n", "link with more than one `#`", 1),
]

# The heading of the class methods section, for the cases of the section.
M = "## Class methods\n\n"

# Markdown that has no schelp form, which the converters take for text: only the check of the source stops at it.
SOURCE_ONLY = (
    [
        ("* One\n* Two\n", "list with `*` or `+` marks", 1),
        ("Text.\n\n+ One\n", "list with `*` or `+` marks", 3),
        ("1) One\n2) Two\n", "numbered list with `)`", 1),
        ("Above.\n\n***\n\nBelow.\n", "horizontal rule", 3),
        ("Above.\n\n_ _ _\n\nBelow.\n", "horizontal rule", 3),
        ("A title\n=======\n\nText.\n", "heading underlined with `=` or `-`", 2),
        ("Text.\n\nA title\n-------\n", "heading underlined with `=` or `-`", 4),
        ("Text with ![an image](image.png) in it.\n", "image in a line of text", 1),
        ("Text.\n![An image](image.png)\n", "image in a line of text", 2),
        ("![An image](image.png)\nText.\n", "image in a line of text", 1),
        ("Text.\n\n| a | b |\n|---|\n| 1 | 2 |\n", "delimiter row has another number of cells", 4),
        ("Text.\n\n| a | b |\n|---|---|\n| 1 | 2 | 3 |\n", "more cells than the header", 5),
        ("Text.\n\n| a | b |\n|---|---|\n| 1 | `a|b` |\n", "`|` in code in a table", 5),
        ("Text.\n\n| a | b |\n|---|---|\n| 1 | a \\\\| b |\n", "`\\\\|` in a table row", 5),
        ("Text.\n\n| a | b |\n|---|---|\n| 1 | 2 |\nMore text.\n", "line without `|` after a table", 6),
        ("Text.\n\n| a | b |\n|---|---|\n", "table without rows", 3),
        ("| `a` | b |\n|---|---|\n| 1 | 2 |\n", "in the header row of a table", 1),
        ("| *a* | b |\n|---|---|\n| 1 | 2 |\n", "in the header row of a table", 1),
        ("| a | [b](https://a.org) |\n|---|---|\n| 1 | 2 |\n", "in the header row of a table", 1),
        ("| a | $x$ |\n|---|---|\n| 1 | 2 |\n", "in the header row of a table", 1),
    ]
    + [
        (M + markdown, construct, line + 2)
        for markdown, construct, line in [
            # the class methods section (M is its heading): the markdown starts at line 3
            ("| a | b |\n|---|---|\n| x | y |\n", "table outside a method", 1),
            ("Intro.\n\n| a | b |\n|---|---|\n| x | y |\n", "table outside a method", 3),
            ("### *ar\n\n| a | b |\n|---|\n| x | y |\n", "delimiter row has another number of cells", 4),
            ("### *ar\n\n| a | b |\n|---|---|---|\n| x | y |\n", "delimiter row has another number of cells", 4),
            ("### *ar\n\n| a |\n|---|\n| x |\n", "argument table with one column", 3),
            ("### *ar\n\n| a | | b |\n|---|---|---|\n| x | 1 | y |\n", "column without a heading", 3),
            ("### *ar\n\n| a | b |\n|---|---|\n", "table without rows", 3),
            ("### *ar\n\n| a | b |\n|---|---|\n\nText.\n", "table without rows", 3),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\nMore text.\n", "line without `|` after a table", 6),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y | z |\n", "more cells than the header", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n| w | v | u |\n", "more cells than the header", 6),
            ("### *ar\n\n| a | b |\n|---|---|\n| two words | y |\n", "argument name `two words`", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| *ar | y |\n", "argument name `*ar`", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| 1x | y |\n", "argument name `1x`", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| **x** | y |\n", "argument name `**x**`", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| | y |\n", "argument name ``", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| `x | y |\n", "argument name", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n| `x` | z |\n", "argument `x` twice", 6),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | |\n", "argument `x` without text", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x |\n", "argument `x` without text", 5),
            ("### *ar\n\n| a | r | b |\n|---|---|---|\n| x | 1 |\n", "argument `x` without text", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | Code `a|b`. |\n", "`|` in code in a table", 5),
            ("### *ar\n\n| `a|b` | c |\n|---|---|\n| x | y |\n", "`|` in code in a table", 3),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y \\\\| z |\n", "`\\\\|` in a table row", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n\n| a | b |\n|---|---|\n| w | v |\n", "second table", 7),
            ("### *ar\n\nReturns: x.\n\n| a | b |\n|---|---|\n| w | v |\n", "table after `Returns:`", 5),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n\nMore text.\n", "text after the argument table", 7),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n- A list.\n", "text after the argument table", 6),
            ("### *ar\n\n| a | b |\n|---|---|\n| x | y |\n\n```\nx = 1;\n```\n", "text after the argument table", 7),
            (
                "### *ar\n\n| a | b |\n|---|---|\n| x | y |\n\n> [!NOTE]\n> A note.\n",
                "text after the argument table",
                7,
            ),
            ("### *ar\n\nReturns: x.\n\nMore text.\n", "text after the `Returns:` paragraph", 5),
            (
                "### *ar\n\n| a | b |\n|---|---|\n| x | y |\n\nReturns: x.\n\nReturns: y.\n",
                "text after the `Returns:`",
                9,
            ),
            ("### Arguments\n\nText.\n", "heading in a methods section that is not a method", 1),
            ("### ar\n\nText.\n", "heading in a methods section that is not a method", 1),
            ("### *ar *kr\n\nText.\n", "heading in a methods section that is not a method", 1),
            ("### *ar\n\n#### Details\n\nText.\n", "heading in a methods section that is not a method", 3),
            ("### -ar\n\nText.\n", "heading in a methods section that is not a method", 1),
            ("#### Discussion\n\nText.\n", "heading in a methods section that is not a method", 1),
            ("### *ar\n\n#### Discussion\n\nA.\n\n#### Discussion\n\nB.\n", "heading in a methods section", 7),
            ("### *ar\n\n#### Discussion\n\n| a | b |\n|---|---|\n| x | y |\n", "table in the discussion", 5),
            ("### *ar\n\n#### Discussion\n\nA.\n\n##### More\n\nB.\n", "heading in a methods section", 7),
        ]
    ]
    + [
        # the instance methods section: the markdown starts at line 3
        ("## Instance methods\n\n" + markdown, construct, line + 2)
        for markdown, construct, line in [
            ("### *ar\n\nText.\n", "a method heading is like `### -ar`", 1),
            ("### -play\n\n| a | b |\n|---|---|\n| x | y |\n\nMore text.\n", "text after the argument table", 7),
            ("### -play\n\nReturns: x.\n\nMore text.\n", "put a `#### Discussion` heading before it", 5),
        ]
    ]
    + [
        ("See <https://example.com>.\n", "link in `<` and `>`", 1),
        ("Mail <me@example.com>.\n", "link in `<` and `>`", 1),
        ("Press <kbd>Ctrl</kbd>.\n", "HTML tag", 1),
        ("Text.\n\n<!-- A comment. -->\n", "HTML comment", 3),
        ("Text.[^1]\n\n[^1]: Paragraph one.\n\n    - A list.\n", "list, code block or other block in a footnote", 5),
        ("Text.[^1]\n\n[^1]: Paragraph one.\n    > A quote.\n", "list, code block or other block in a footnote", 4),
    ]
)

# Markdown that only the writers of the backend stop at, thus the error has no line.
WRITER_ONLY = [
    ("Text with **bold $x$ math**.\n", "math inside bold or italic text"),
    ("Text with **bold *italic* inside**.\n", "bold text and italic text inside each other"),
    ("Text with *italic **bold** inside*.\n", "bold text and italic text inside each other"),
]

# Problems with the document as a whole: Markdown, the `metadata` and `insertions` arguments, and the text that the
# error must hold.
DOCUMENT_ERRORS = [
    ("---\nsummary: A\n---\n\n## Section\n", None, None, "needs a title or a class"),
    ("## Section\n", {"colour": "red"}, None, "front matter key `colour`"),
    ("## Section\n", None, {"classmethods": "CLASSMETHODS::\n"}, "has no insertion point for: classmethods"),
    ("---\ntitle: A\nsummary: Bars || here\n---\n\n## Section\n", None, None, "`##` or `||` in the value of `summary`"),
    ("## Section\n", {"title": "A ## B"}, None, "`##` or `||` in the value of `title`"),
]

# Markdown that is fine, although it looks like an unsupported construct.
SUPPORTED = [
    "```\n# A comment in code\n> Not a quote\n---\n![x](y)\n```\n",
    "Inline code `<br>` and `[@key]` and `![x](y)`.\n",
    "---\ntitle: Front matter\n---\n\n## Section\n",
    "> [!WARNING]\n> A warning.\n",
    "A link to [a class](sc:Classes/SinOsc) and to [the web](https://example.com).\n",
    "# A title\n\nText.\n",
    "```\n<!-- md2misc: classmethods -->\n```\n",
    "#1 is not a heading, as there is no space after the `#`.\n",
    "It costs $5 and $10, and \\$x\\$ is not math.\n",
    "> [!NOTE]\n> Try this:\n> ```\n> x = 1;\n> ```\n> And then this.\n",
    "Text with a < b > c and C# and F#.\n",
    "A link to [Classes/SinOsc#*ar](sc:Classes/SinOsc#*ar), which has the address as its text.\n",
    "Text.[^1]\n\n[^1]: A note.\n[^2]: Another note.\n",
    "Text.\n\n= is a sign, after an empty line.\n",
    "A text with a | pipe, and a | b.\n",
    "Code with a pipe: `a | b`.\n",
    "```\n| a | b |\n|---|---|\n| 1 | 2 |\n```\n",
    "| a | b |\n\n|---|---|\n",
    "Returns: in a section that is not the class methods section.\n",
    "## Section\n\n### *ar\n\nA heading with a star, outside the class methods section.\n",
    "## Class methods\n\n### *ar\n\nText with a | pipe.\n\n| a | b |\n|---|---|\n| x | y |\n",
    "## Class methods\n\n### *ar\n\n| a | b |\n|---|---|\n| x | y |\n### *kr\n\nText.\n",
    "## Class methods\n\n### *ar\n\n| a | b |\n|---|---|\n| x | y |\n## Examples\n\nText.\n",
    "## Class methods\n\n### *ar\n\n| a | b |\n|---|---|\n| x | Code `a \\| b`. |\n",
    "## Class methods\n\n### *ar\n\n```\n| a | b |\n```\n\n| a | b |\n|---|---|\n| x | y |\n",
    "## Class methods\n\n### *ar\n\nText.\n\n## Examples\n\n| a | b |\n|---|---|\n| x | y |\n",
    "| a | b |\n|---|---|\n| 1 |\n",
    "---\ntitle: A\nsummary: B\n---\n\n## Section\n\n> A quote.\n",
    "> [!NOTE]\n> An alert.\n\n> A quote.\n",
    "Text.\n\n```\n# Fine in code\n> Fine in code\n```\n\n> A quote.\n",
    '> A quote with a < b, "quotation marks" and C#.\n',
]

# Markdown, and the parts of the HTML page that SCDoc must make from the schelp output. The cases of SUPPORTED are
# rendered too, and must give no error.
RENDERS = [
    ("**Note:** text.\n", ["<strong>Note:</strong> text."]),
    ("*Note:* text.\n", ["<em>Note:</em> text."]),
    ("Use `foo:`: please.\n", ["<code>foo:</code>: please."]),
    ("A path `C:\\` here.\n", ["<code>C:\\</code> here."]),
    ("[Note:](https://example.com) text.\n", ['<a href="https://example.com">Note:</a> text.']),
    ("Math $a:$ here.\n", ["<span class='math'>a:</span> here."]),
    ("Text.[^1]\n\n[^1]: A note that ends with a colon:\n", ["A note that ends with a colon:</div>"]),
    ("**Two colons::** here.\n", ["<strong>Two colons::</strong> here."]),
    (
        "Text.\n\n![A caption: with a colon](images/a.png)\n\nAfter.\n",
        ["<div class='image'><img src='images/a.png'/><br><b>A caption: with a colon</b></div>"],
    ),
    ("![](a.png)\n", ["<div class='image'><img src='a.png'/></div>"]),
    ("Text.\n\n> A quote.\n\nAfter.\n", ['<p><em>"A quote."</em>\n<p>After.']),
    (
        "> One\n> line.\n>\n> Two.\n>\n> Three:\n\n- A list after it.\n",
        ['<p><em>"One line.</em>\n<p><em>Two.</em>\n<p><em>Three:"</em>'],
    ),
    ("> [!NOTE]\n> One.\n>\n> Two.\n", ["One.\n<p>Two."]),
    # a tag directly after a letter: SCDoc needs a character between them that is not a letter
    (
        "A word**bold**, a word*italic*, a word`code`, a word[link](https://example.com) and a word$x$.\n",
        [
            "A word\u2060<strong>bold</strong>, a word\u2060<em>italic</em>, a word\u2060<code>code</code>, "
            "a word\u2060<a href=\"https://example.com\">link</a> and a word\u2060<span class='math'>x</span>."
        ],
    ),
    (
        "Café**bold** and x_**bold** and 2**bold**.\n",
        ["Café\u2060<strong>bold</strong> and x_<strong>bold</strong> and 2<strong>bold</strong>."],
    ),
    (
        "A word[^1] and a word [^2].\n\n[^1]: One.\n[^2]: Two.\n",
        ["<p>A word<a class='footnote anchor' name='footnote_org_1'", "and a word<a class='footnote anchor'"],
    ),
    (
        "Text.[^1] After.\n\n[^1]: Line one\n  and line two.\n",
        ["<div class='footnote'>[<a href='#footnote_org_1'>1</a>] - Line one and line two.</div>"],
    ),
    (
        "Text.[^1] After.\n\n[^1]: Paragraph one,\n    still one.\n\n    Paragraph two.\n\n\tThree.\n\nNot in the note.\n",
        ["] - Paragraph one, still one.\n<p>Paragraph two.\n<p>Three.</div>", "<p>Not in the note."],
    ),
    ("# A::B\n\nText.\n", ["<h1>A::B"]),
    (
        "> [!NOTE]\n> Try this:\n> ```\n> x = 1;\n> ```\n> And then this.\n",
        ["<textarea class='editor'>x = 1;</textarea>", "And then this."],
    ),
    ("It costs $5 and $10, and \\$x\\$ is not math.\n", ["It costs $5 and $10, and $x$ is not math."]),
    ("#1 is text.\n", ["<p>#1 is text."]),
    ("Math $a::b$ in text.\n", ["<span class='math'>a::b</span>"]),
    ("Before.\n\n$$\nx\n::\ny\n$$\n\nAfter.\n", ["x\n::\ny"]),
    ("Use `a::b` and `x\\` here.\n", ["<code>a::b</code>", "<code>x\\</code> here."]),
    ("## Section: with a colon\n\nText.\n", ["<h2>Section: with a colon</h2>"]),
    (
        "Term:\n:   A definition that ends with a colon:\n\nAfter.\n",
        ["<dt>Term:<dd>A definition that ends with a colon:"],
    ),
    (
        "| A | B |\n|---|---|\n| 1 | 2 |\n",
        ["<table>\n<tr><td><strong>A</strong><td><strong>B</strong><tr><td>1<td>2</table>"],
    ),
    ("| | |\n|---|---|\n| 1 | 2 |\n", ["<table>\n<tr><td>1<td>2</table>"]),
    (
        "| A | |\n|---|---|\n| a \\|\\| b | `x \\| y` |\n",
        ["<tr><td><strong>A</strong><td><tr><td>a || b<td><code>x | y</code></table>"],
    ),
]
