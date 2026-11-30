"""
Characters of the text that have a special meaning in TeX.
"""

import pytest

from md2misc import convert


@pytest.mark.parametrize(
    "markdown, expected",
    [
        ("a $ b", r"a \$ b"),
        ("It costs 5 $.", r"It costs 5 \$."),
        ("$HOME", r"\$HOME"),
        ("a $ b & c % d # e _ f", r"a \$ b \& c \% d \# e \_ f"),
        ("- a $", "\\begin{itemize}\n\\item a \\$ \n\\end{itemize}"),
    ],
)
def test_a_dollar_sign_in_text_stays_a_dollar_sign(markdown, expected):
    assert convert(markdown + "\n").strip() == expected


def test_a_dollar_sign_in_math_and_code_is_not_escaped():
    assert convert("$x$\n").strip() == r"\(x\)"
    assert r"\$" not in convert("`$HOME`\n")
