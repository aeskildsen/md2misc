"""
Citations in the TeX output: `[@key]` becomes `\\parencite` (biblatex). No text of a citation is lost: the
converter writes it, or stops the conversion.
"""

import warnings

import pytest

from md2misc import Md2miscWarning, ParsingException, convert


def tex(markdown):
    return convert(markdown).strip()


@pytest.mark.parametrize(
    "markdown, expected",
    [
        # the forms of md2tex
        ("[@a]", r"\parencite{a}"),
        ("[-@a]", r"\parencite*{a}"),
        ("[@a, 3]", r"\parencite[p. 3]{a}"),
        ("[@a, p. 3]", r"\parencite[p. 3]{a}"),
        ("[@a, 3-5]", r"\parencite[pp. 3-5]{a}"),
        ("[@a, pp. 3-5]", r"\parencite[pp. 3-5]{a}"),
        # other ways to write pages: the label follows the numbers
        ("[@a, p.106]", r"\parencite[p. 106]{a}"),
        ("[@a, p. 121-122]", r"\parencite[pp. 121-122]{a}"),
        ("[@a, pp. 3]", r"\parencite[p. 3]{a}"),
        ("[@a, p. 3–5]", r"\parencite[pp. 3–5]{a}"),
        ("[@a, 30–35]", r"\parencite[pp. 30–35]{a}"),
        ("[@a, 3--5]", r"\parencite[pp. 3--5]{a}"),
        ("[@a, 3 - 5]", r"\parencite[pp. 3-5]{a}"),
        ("[@a, p.\n3]", r"\parencite[p. 3]{a}"),
        ("[@a , 3]", r"\parencite[p. 3]{a}"),
        ("[-@a, p. 3]", r"\parencite*[p. 3]{a}"),
        # text after the pages
        ("[@a, p. 3, emphasis added]", r"\parencite[p. 3, emphasis added]{a}"),
        # other locators are written as they are
        ("[@a, chap. 2]", r"\parencite[chap. 2]{a}"),
        ("[@a, p. 3 f.]", r"\parencite[p. 3 f.]{a}"),
        ("[@a, 3, 5]", r"\parencite[3, 5]{a}"),
        ("[@a, Steady-state waves | The human voice]", r"\parencite[Steady-state waves | The human voice]{a}"),
        ("[@a, Drum &\nBass, 50%]", r"\parencite[Drum \& Bass, 50\%]{a}"),
        # an empty locator
        ("[@a,]", r"\parencite{a}"),
    ],
)
def test_one_source(markdown, expected):
    assert tex(markdown) == expected


@pytest.mark.parametrize(
    "markdown, expected",
    [
        # the form of md2tex
        ("[@a; @b]", r"\parencites{a, b}"),
        # a locator belongs to its source
        ("[@a, p. 3; @b]", r"\parencites[p. 3]{a}{b}"),
        ("[@a; @b, chap. 2]", r"\parencites{a}[chap. 2]{b}"),
        ("[@a, 3-5;\n@b, p.7]", r"\parencites[pp. 3-5]{a}[p. 7]{b}"),
    ],
)
def test_several_sources(markdown, expected):
    assert tex(markdown) == expected


@pytest.mark.parametrize(
    "markdown, expected",
    [
        ("[-@a; @b]", r"\parencites{a, b}"),
        ("[@a, 3; -@b]", r"\parencites[p. 3]{a}{b}"),
    ],
)
def test_several_sources_cannot_omit_an_author(markdown, expected):
    with pytest.warns(Md2miscWarning, match="author"):
        assert tex(markdown) == expected


@pytest.mark.parametrize(
    "citation",
    ["[@ a]", "[@,]", "[@a b]", "[@a;]", "[@a; see @b]", "[@a @b]", "[@a, 3; b]"],
)
def test_a_badly_formed_citation_stops_with_its_text(citation):
    with pytest.raises(ParsingException) as error:
        convert(f"Text {citation}.\n")
    assert citation in str(error.value)


@pytest.mark.parametrize("text", ["[see @a]", "[@]", "[-@]", "`[@a b]`", "[@a b](https://example.com)"])
def test_text_that_is_not_a_citation(text):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert r"\parencite" not in tex(text)


@pytest.mark.parametrize(
    "markdown, expected",
    [
        ("[@doe_1999]", r"\parencite{doe_1999}"),
        ("[-@doe_1999, 3]", r"\parencite*[p. 3]{doe_1999}"),
        ("[@a_1; @b&c]", r"\parencites{a_1, b&c}"),
        ("[@a$1, 3]", r"\parencite[p. 3]{a$1}"),
        ("[@a_1, chap_2; @b&c]", r"\parencites[chap\_2]{a_1}{b&c}"),
    ],
)
def test_a_key_is_written_as_it_is(markdown, expected):
    # biblatex does not find a key with a TeX escape. a locator is text, thus it is escaped
    assert tex(markdown) == expected
