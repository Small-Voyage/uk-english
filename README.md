# uk-english

American to British English spelling for prose, Markdown and HTML, as a Python library and a command.

Built and used in production at [Small Voyage](https://www.smallvoyage.com), which runs small-group tours of Turkey and
writes its site in British English.

```python
>>> from uk_english import to_uk
>>> to_uk("Travelers love the colorful harbor, 200 meters from the amphitheater.")
'Travellers love the colourful harbour, 200 metres from the amphitheatre.'
>>> to_uk('<b style="color: gray">Gray</b> stone, see [the center](/center/)')
'<b style="color: gray">Grey</b> stone, see [the centre](/center/)'
```

## What it does

- **Changes whole words from a fixed list** and keeps their case: `traveler`, `Traveler`, `TRAVELER`.
- **Turns -ize into -ise** (`organize`, `reorganized`, `civilization`) for a list of known stems, so `size`, `prize`,
  `capsize`, Belize and the Turkish city of Rize stay as they are.
- **Changes `meter` only when it is a measure**: `200 meters` becomes `200 metres`, a parking meter stays a meter.
- **Leaves alone** URLs, e-mail addresses, file names and paths, Markdown code and link targets, HTML tags and their
  attributes, `<code>`, `<script>` and `<style>`, Django and Jinja tags, `{placeholders}`, @handles and #hashtags, and
  proper names such as Pearl Harbor and the World Health Organization.

It has no dependencies and runs on Python 3.10+.

## What it does not do

It works on spelling, not on meaning. Words whose British spelling depends on how they are used (`license`, `practice`,
`tire`, `check`, `story`, `draft`) are never touched: they need an editor. A word that is not on the list is missed
rather than guessed. It does not change grammar, dates or punctuation. Do not run it on source code: a variable called
`color` looks like a word.

British English also allows -ize (the Oxford spelling). This package always writes -ise.

## Install

```bash
pip install uk-english
```

## In Python

```python
from uk_english import Converter, find_us, to_uk

to_uk(text)       # the text in British spelling
find_us(text)     # [Finding(start=4, end=9, us='color', uk='colour'), ...]
```

`program`, `dialog`, `analog` and `vacation` are left alone by default, because a computer program is a program in
Britain too. Ask for them where the text calls for it:

```python
to_uk("a vacation program", contextual=True)   # 'a holiday programme'
```

With your own settings:

```python
converter = Converter(
    contextual=True,
    words={"sidewalk": "pavement"},   # added to the list
    ignore=["artifact"],              # left alone
    names=["Color Tours"],            # proper names to keep, case-sensitive
)
converter.convert(text)
converter.find(text)
```

A test that keeps American spellings out of your copy:

```python
def test_copy_is_british():
    assert find_us(Path("about.md").read_text()) == []
```

## On the command line

```console
$ uk-english README.md
README.md:3:14: color -> colour
$ uk-english --write docs/*.md
docs/intro.md: 4 changed
$ echo "the city center" | uk-english
the city centre
```

It exits with 1 when it finds American spellings, so it can run in CI. The options are `--contextual`, `--ignore WORD`
and `--name NAME`.

As a [pre-commit](https://pre-commit.com) hook:

```yaml
- repo: https://github.com/Small-Voyage/uk-english
  rev: v0.1.0
  hooks:
    - id: uk-english
```

## Missing or wrong words

Open an issue or a pull request against [`src/uk_english/words.py`](src/uk_english/words.py). A word belongs in the
main list only if it has one British spelling whatever it means.

## Licence

[MIT](LICENSE)
