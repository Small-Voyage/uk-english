"""American to British English spelling for prose, Markdown and HTML."""

from .converter import Converter, Finding, find_us, to_uk
from .words import CONTEXTUAL, PROPER_NAMES, SPELLINGS

__all__ = ["CONTEXTUAL", "PROPER_NAMES", "SPELLINGS", "Converter", "Finding", "find_us", "to_uk"]
