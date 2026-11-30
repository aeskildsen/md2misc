"""
Lists at the end of a text: the final newline of the text does not change which lines are in the list.
"""

import pytest

from md2misc import convert, convert_schelp

LISTS = {
    "one item": "- only",
    "two items": "- one\n- two",
    "after text": "text\n\n- one\n- two",
    "nested": "- a\n  - b",
    "continuation line": "- a\n- b\n  more",
    "lazy continuation line": "- a\nmore",
    "numbered": "1. one\n2. two",
}


@pytest.mark.parametrize("function", [convert, convert_schelp])
@pytest.mark.parametrize("markdown", LISTS.values(), ids=LISTS.keys())
def test_a_list_at_the_end_needs_no_final_newline(function, markdown):
    # the amount of white space can differ
    assert function(markdown).split() == function(markdown + "\n").split()


def test_all_items_are_in_the_list():
    assert convert("- one\n- two").split() == [r"\begin{itemize}", r"\item", "one", r"\item", "two", r"\end{itemize}"]
