# Changelog

## 0.1.0 (2026-12-22)

First release, taken out of the code that keeps [smallvoyage.com](https://www.smallvoyage.com) in British English.

- `to_uk` converts a text and `find_us` lists its American spellings with their positions.
- `Converter` takes extra words, words to ignore, proper names and the contextual words.
- The `uk-english` command checks files, rewrites them with `--write`, or converts standard input.
- A pre-commit hook.
