import re

import pytest

from uk_english import CONTEXTUAL, SPELLINGS, Converter, find_us, to_uk
from uk_english.words import ISE_STEMS


@pytest.mark.parametrize(
    ("us", "uk"),
    [
        ("Travelers love the colorful harbor.", "Travellers love the colourful harbour."),
        ("TRAVELER, Traveler, traveler's", "TRAVELLER, Traveller, traveller's"),
        ("a Roman amphitheater and archeological museum", "a Roman amphitheatre and archaeological museum"),
        ("organized, ORGANIZED, Civilization", "organised, ORGANISED, Civilisation"),
        ("reorganize an unauthorized, unrecognizable list", "reorganise an unauthorised, unrecognisable list"),
        ("We analyzed it; the analyzer was paralyzed.", "We analysed it; the analyser was paralysed."),
        ("200 meters, a 200-meter wall, 5 square meters", "200 metres, a 200-metre wall, 5 square metres"),
        ("a few meters away", "a few metres away"),
        ("color-coded", "colour-coded"),
    ],
)
def test_converts(us, uk):
    assert to_uk(us) == uk
    assert to_uk(uk) == uk


@pytest.mark.parametrize(
    "text",
    [
        "The size of the prize; seize it before we capsize near Rize or in Belize.",
        "a parking meter",
        "a driving license, a flat tire, a cheque",
        "Pearl Harbor, the World Health Organization and Condé Nast Traveler",
        "https://example.com/color/traveler?center=1 and www.color.com, color.com",
        "mail traveler@color-center.com",
        "[grey](/img/gray.png) and ![x](gray-color.png)",
        "`color: gray` and ```\ncolor = gray\n```",
        '<p style="color: gray">x</p><style>a { color: gray }</style><code>center</code>',
        "{{ color }} {% color %} {traveler} %(traveler)s",
        "./color/center.css, /traveler/, theme-color.css, --color",
        "@traveler #favorite color_scheme",
    ],
)
def test_leaves_alone(text):
    assert to_uk(text) == text
    assert find_us(text) == []


def test_text_around_protected_spans_is_converted():
    assert to_uk('<b class="color">color</b>') == '<b class="color">colour</b>'
    assert to_uk("[the harbor](/harbor/)") == "[the harbour](/harbor/)"
    assert to_uk("3 < 4 color > gray") == "3 < 4 colour > grey"


def test_contextual_words_are_opt_in():
    assert to_uk("a vacation program") == "a vacation program"
    assert to_uk("a vacation program", contextual=True) == "a holiday programme"


def test_findings_carry_positions():
    text = "`color` Center, then 5 meters of color"
    findings = find_us(text)
    assert [(f.us, f.uk) for f in findings] == [("Center", "Centre"), ("meters", "metres"), ("color", "colour")]
    assert all(text[f.start : f.end] == f.us for f in findings)


def test_own_settings():
    converter = Converter(words={"sidewalk": "pavement"}, ignore=["Gray", "realize"], names=["Color Tours"])
    assert converter.convert("Color Tours: a gray sidewalk, color") == "Color Tours: a gray pavement, colour"
    assert converter.convert("realize, organize") == "realize, organise"
    assert to_uk("sidewalk gray") == "sidewalk grey"


def test_empty_text():
    assert to_uk("") == ""
    assert find_us("") == []


def test_lists_are_consistent():
    table = {**SPELLINGS, **CONTEXTUAL}
    assert not set(SPELLINGS) & set(CONTEXTUAL)
    for us, uk in table.items():
        assert re.fullmatch("[a-z]+", us) and re.fullmatch("[a-z]+", uk) and us != uk
        assert to_uk(uk, contextual=True) == uk, f"{us} -> {uk} is converted again"
    assert len(set(ISE_STEMS)) == len(ISE_STEMS)
