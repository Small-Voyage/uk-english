"""Find American spellings in English prose and rewrite them as British ones."""

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from functools import lru_cache

from .words import CONTEXTUAL, ISE_STEMS, PROPER_NAMES, SPELLINGS, YSE_STEMS

_ISE_RE = re.compile(
    r"\b(?:un|re|dis|de|mis)?(?:" + "|".join(ISE_STEMS) + r")"
    r"(?P<z>iz)(?:e|es|ed|ing|ation|ations|er|ers|able)\b",
    re.IGNORECASE,
)
_YSE_RE = re.compile(
    r"\b(?:un|re|over)?(?:" + "|".join(YSE_STEMS) + r")(?P<z>yz)(?:e|es|ed|ing|er|ers)\b",
    re.IGNORECASE,
)
# "meter" is also a device ("a parking meter"), so only a measure is changed.
_METRE_RE = re.compile(
    r"(?:\d|\b(?:hundred|thousand|million|few|several|per))(?:\s|-)?(?:(?:square|cubic)\s)?"
    r"(?P<unit>meters?)\b",
    re.IGNORECASE,
)

#: Spans that are never rewritten.
_PROTECTED = (
    r"```.*?```|~~~.*?~~~|`[^`]*`",  # Markdown code
    r"<!--.*?-->",
    r"<(?P<tag>script|style|code|pre|kbd|samp)\b.*?</(?P=tag)\s*>",
    r"</?[a-z][^>]*>",  # any other tag, with its attributes
    r"https?://[^\s<>]+|\bwww\.[^\s<>]+",
    r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+",  # e-mail
    r"\]\([^)]*\)",  # Markdown link and image targets
    r"\{\{.*?\}\}|\{%.*?%\}|\{#.*?#\}",  # Django / Jinja
    r"\{[^{}\s]*\}|%\([^)]*\)[a-z]",  # str.format and %-format fields
    r"(?<![\w/])\.{0,2}/[\w.-]+(?:/[\w.-]*)*",  # paths
    r"\b[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|io|dev|css|js|ts|py|html?|json|ya?ml|toml|md|txt|png|jpe?g|webp|svg)\b",
    r"(?<!\S)--[a-z][\w-]*",  # command-line options
    r"(?<!\w)[@#]\w+",  # handles and hashtags
)


@dataclass(frozen=True)
class Finding:
    """One American spelling: ``text[start:end] == us``."""

    start: int
    end: int
    us: str
    uk: str


def _match_case(original: str, replacement: str) -> str:
    if len(original) > 1 and original.isupper():
        return replacement.upper()
    if original[0].isupper():
        return replacement[0].upper() + replacement[1:]
    return replacement


class Converter:
    """American → British spelling with your own settings.

    contextual  also change the words in ``CONTEXTUAL`` (program → programme,
                vacation → holiday …), whose British form depends on the sense
    words       extra ``{american: british}`` pairs, added to the built-in list
    ignore      words to leave alone, in their American spelling
    names       extra proper names to keep as they are, matched case-sensitively
    """

    def __init__(
        self,
        *,
        contextual: bool = False,
        words: Mapping[str, str] | None = None,
        ignore: Iterable[str] = (),
        names: Iterable[str] = (),
    ) -> None:
        self._ignore = frozenset(word.lower() for word in ignore)
        table = {**SPELLINGS, **(CONTEXTUAL if contextual else {})}
        table.update({us.lower(): uk for us, uk in (words or {}).items()})
        self._table = {us: uk for us, uk in table.items() if us not in self._ignore}
        longest_first = sorted(self._table, key=len, reverse=True)
        self._word_re = re.compile(r"\b(?:" + "|".join(map(re.escape, longest_first)) + r")\b", re.IGNORECASE)
        keep = sorted({*PROPER_NAMES, *names}, key=len, reverse=True)
        self._names_re = re.compile(r"\b(?:" + "|".join(map(re.escape, keep)) + r")(?!\w)")
        self._protected_re = re.compile("|".join(_PROTECTED), re.DOTALL | re.IGNORECASE)

    def find(self, text: str) -> list[Finding]:
        """The American spellings in a text, in order of position."""
        if not text:
            return []

        def blank(match: re.Match[str]) -> str:
            return "\0" * len(match.group(0))

        plain = self._names_re.sub(blank, self._protected_re.sub(blank, text))
        found = [
            Finding(m.start(), m.end(), m.group(0), _match_case(m.group(0), self._table[m.group(0).lower()]))
            for m in self._word_re.finditer(plain)
        ]
        for pattern in (_ISE_RE, _YSE_RE):
            for m in pattern.finditer(plain):
                us, at = m.group(0), m.start("z") - m.start() + 1
                uk = us[:at] + ("S" if us[at].isupper() else "s") + us[at + 1 :]
                if us.lower() not in self._ignore and us.lower() not in self._table:
                    found.append(Finding(m.start(), m.end(), us, uk))
        if "meter" not in self._ignore:
            for m in _METRE_RE.finditer(plain):
                us = m.group("unit")
                uk = _match_case(us, "metres" if us.lower().endswith("s") else "metre")
                found.append(Finding(m.start("unit"), m.end("unit"), us, uk))
        return sorted(found, key=lambda finding: finding.start)

    def convert(self, text: str) -> str:
        """The same text in British spelling."""
        out, last = [], 0
        for finding in self.find(text):
            if finding.start < last:
                continue
            out += [text[last : finding.start], finding.uk]
            last = finding.end
        return "".join([*out, text[last:]]) if out else text


@lru_cache(maxsize=2)
def _default(contextual: bool) -> Converter:
    return Converter(contextual=contextual)


def to_uk(text: str, *, contextual: bool = False) -> str:
    """The text in British spelling, with the built-in lists."""
    return _default(contextual).convert(text)


def find_us(text: str, *, contextual: bool = False) -> list[Finding]:
    """The American spellings in the text, with the built-in lists."""
    return _default(contextual).find(text)
