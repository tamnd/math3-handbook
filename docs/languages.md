# Languages

This file decides how Math 3.0 supports more than one language. English is the only source. Translations follow the English text: first Vietnamese, then Chinese (Simplified), then Japanese, then other languages. The design is in place from the first release, so that adding a language later needs data and work, not a change of the toolchain or the format.

## 1. Principles

- **English is the source of truth.** Each change starts in English. A translation never adds, removes or reorders content. An error found by a translator becomes an issue against the English text, and the fix flows back to all languages.
- **Structure is shared, prose is translated.** Labels, numbering, math, figures, citations, exercises levels, the concept graph and the Lean ties are the same in all languages. Only the prose, the captions, the titles and the fixed words change.
- **A translation is never silently out of date.** Each translated file records which English text it comes from. The toolchain knows, file by file, what is current, stale or missing.
- **Release only what is whole.** The PDF and EPUB of a volume in a language are released only when all files of the volume are present and current in that language.
- **Each language has its own style standard.** The plain English rules of [writing.md](writing.md) are for English. Each language gets a style guide in the same spirit: short sentences, one term for each concept, no filler.

## 2. Languages and their tags

| Order | Tag | Folder and URL | Name shown | Script | Terminology standard | Text font (proposal) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | `en` | `content/`, `/` | English | Latin | the English literature | the font of Q3 in [plan/14_risks.md](plan/14_risks.md) |
| 1 | `vi` | `i18n/vi/`, `/vi/` | Tiếng Việt | Latin with stacked diacritics | Vietnamese university textbooks | a face that covers all Vietnamese letters (Noto Serif, Source Serif 4) |
| 2 | `zh-CN` | `i18n/zh-cn/`, `/zh-cn/` | 简体中文 | Han, Simplified | the terms of mainland China (the national committee for scientific terms) | Noto Serif CJK SC |
| 3 | `ja` | `i18n/ja/`, `/ja/` | 日本語 | Kanji and kana | Japanese university textbooks and the terms of the Mathematical Society of Japan | Noto Serif CJK JP |
| later | `zh-TW` | `i18n/zh-tw/`, `/zh-tw/` | 繁體中文 | Han, Traditional | the terms of Taiwan | Noto Serif CJK TC |
| later | `ko`, `es`, `fr`, `de`, `pt-BR` and others | | 한국어, Español, ... | | | |

### Why `zh-CN` and not `zh`

- Tags follow BCP 47, with the region where the region matters. For Chinese the region matters in mathematics, not only the script: mainland China and Taiwan use different standard terms. The best known case is "row" and "column": in mainland China 行 is a row and 列 is a column; in Taiwan 列 is a row and 行 is a column. A linear algebra book cannot use one file for both. So the tags are `zh-CN` (Simplified, mainland terms) and `zh-TW` (Traditional, Taiwan terms), not `zh`, and not only `zh-Hans` and `zh-Hant`.
- `i18n/languages.yaml` records the full tag for tools that want the script (`zh-Hans-CN`, `zh-Hant-TW`), and the short tag for folders and URLs.
- Data keeps the case of BCP 47 (`zh-CN`); folders and URLs use lower case (`zh-cn`), as the Python docs, MDN and the Kubernetes docs do.
- A reader in Hong Kong or Singapore is served by `zh-TW` or `zh-CN` until there is a reviewer for a separate variant.
- A language starts only when there is a reviewer who reads mathematics in it (section 8).

## 3. Repository layout

```
math3-handbook/
  content/<code>-<slug>/...          the English source (docs/content-format.md)
  i18n/
    languages.yaml                   the languages, their state, fonts and reviewers
    <lang>/
      strings.yaml                   fixed words: Theorem, Proof, Exercise, Chapter, Figure, Contents, Index, ...
      style.md                       the style guide of the language
      banned.yaml                    the banned list of the language
      <code>-<slug>/...              one file for each English file, same names and folders
      figs.yaml                      the text of figures in this language, keyed by string id
  concepts/<shelf>.yaml              terms in each language (section 4)
  notation/registry.yaml             shared; notation does not change between languages
```

The English folder stays `content/`, so that the source is never one language among others. A translated file has the same path below `i18n/<lang>/` as the English file below `content/`. File and folder names stay in English in all languages; they are not seen by readers.

### Front matter of a translated file

```markdown
---
title: Khử hàng
source: content/A1-linear-algebra/02-systems/03-row-reduction.md
source_hash: 9c1f4e2a          # hash of the English file at the time of translation
translator: agent:vi-2027-03   # or a person
reviewed_by: Duc-Tam Nguyen    # empty until reviewed
---
```

## 4. Terms

- The concept registry holds the term of each concept in each language:

```yaml
- id: basis
  term:
    en: basis
    vi: cơ sở
    zh-CN: 基
    ja: 基底
  reading:
    ja: きてい
  forms:
    en: [bases]
  home: A1/03-bases/02-basis
```

- A language fixes its terms for a volume before the translation of the volume starts, in one pull request that fills the registry for that volume. Translators use the registry and do not choose their own terms.
- The bold term at the home must be the registry term of that language, as in English (check C001 runs for each language).
- The glossary and the index of a translated volume come from the registry terms of that language, sorted by the collation of the language from Unicode CLDR (Vietnamese alphabet order; pinyin order for `zh-CN`; stroke order for `zh-TW`; gojūon order of the readings for `ja`, which needs the `reading` field in the registry for `ja` terms).
- A term that the literature in a language usually leaves in English (for example some names of spaces) may keep the English word; the registry records this on purpose.

## 5. What is shared and what is translated

| Part | Shared | Translated |
| --- | --- | --- |
| Labels, numbers, cross references | yes | |
| Math (inline and display) | yes | Words inside `\text{}` go through the string table |
| Block structure (kinds, labels, attributes, order) | yes, checked | |
| Prose, titles, captions, goals, summaries | | yes |
| `title` and `description` of `volume.yaml` | | yes |
| Exercises and solutions | levels and labels | text |
| Figures | the program and the data | the text labels, through `figs.yaml` |
| Citations and the bibliography | keys and records | the print style follows the language (for example the order of names for Chinese and Japanese authors) |
| Notes on history | | yes, with the same sources |
| Lean boxes and the formal statements appendix | the Lean statement stays as Lean prints it | the surrounding words; the docstrings of math3-lean stay in English |
| Fixed words of the toolchain | | `strings.yaml` |
| Go listings | the code | comments stay in English |

A translated `volume.yaml` keeps all the keys and values of English except `title`, and can add a `description`. The `description` is one paragraph of plain text in the language, on why to read the volume. It translates the paragraph "Why read it" of the volume in `docs/plan/roadmap/`, or the English `description` when there is one. The page of the volume in that language shows it, and its meta description uses it. Without it, the page has no such paragraph, because the plan is in English only, and the meta description gives only the code, the title and the state of the volume.

### Structure check

`mhb check --lang vi` parses each translated file and compares it with its English file: the same blocks, of the same kinds, with the same labels and attributes, in the same order; the same display math; the same cross references and citations; the same figure references. A difference is a fault (code I001). This makes a translation unable to drop an exercise or change a formula by accident.

## 6. States and checks

Each file in each language has a state, computed by the toolchain:

| State | Meaning |
| --- | --- |
| missing | no translated file |
| draft | a file exists, `reviewed_by` is empty |
| current | reviewed, and `source_hash` equals the hash of the English file now |
| stale | reviewed, but the English file has changed since |

- `mhb i18n status` prints the states for each volume and language, and the share of current files.
- `mhb i18n diff vi A1` shows, for each stale file, the change of the English text since `source_hash`, so the translator updates only what changed. The toolchain keeps the English text of each hash it has seen in `.mhb/i18n-sources/` for this.
- The checks I001 (structure), I002 (terms against the registry), I003 (strings.yaml complete), I004 (banned words of the language) and the style checks that apply to the language run on each translated file.
- English checks never wait for translations: a change in English is merged without touching other languages, and makes their files stale.

## 7. Outputs

- **PDF and EPUB.** `mhb build A1 --lang vi` writes `A1-linear-algebra-0.4.0-vi.pdf` and `.epub`. English keeps the name without a suffix (D4). The build refuses to make a release build unless all files of the volume are current in that language; a draft build marks missing and stale parts in the margin.
- **Fonts.** `i18n/languages.yaml` names the text, math and mono fonts for each language. The PDF uses Tectonic (XeTeX) with `fontspec` for all languages and `xeCJK` for `zh-CN`, `zh-TW` and `ja`; the math font is the same in all languages. The EPUB embeds the fonts or names system fonts for CJK, by size.
- **Typography.** Each language has its own rules in `strings.yaml` and the LaTeX template: quotation marks, the spacing around punctuation, the full stop of `zh-CN`, `zh-TW` and `ja`, line breaking rules for `ja`, and the numbering words ("Chương 2", "第2章").
- **Website.** English at the root of https://math3.tamnd.com; other languages under `/vi/`, `/zh-cn/`, `/ja/`, with the same paths below them (`/vi/A1/02-systems/row-reduction/#thm:rank-nullity`), so that a label has the same anchor in all languages. Each page links its versions in other languages (`hreflang`). A section that is stale in a language shows the translated text with a note and a link to the current English text; a missing section shows the English text with a note. Search has one index for each language.

## 8. Translation process

1. **Terms.** A pull request fills the registry terms of the volume in the language, with sources (standard textbooks in that language, national terminology lists where they exist). The reviewer of the language approves it.
2. **Draft.** Translation agents translate the chapters from the English files, one chapter for each agent, with a brief that has the style guide of the language, the registry terms and the strings. The structure check must pass before a draft is merged.
3. **Review.** A reviewer who reads mathematics in the language reads each chapter and sets `reviewed_by`. For `vi` the author is the first reviewer. For `zh-CN` and `ja`, reviewers are found before the language starts ([plan/14_risks.md](plan/14_risks.md)).
4. **Release.** When all files of a volume are current, the next minor release of the handbook includes the volume in that language, and the website shows it.
5. **Upkeep.** Each release note lists, for each language, the stale files; a patch release of a language updates them.

Translation starts for a volume only after its English text has had its reading of the volume ([quality.md](quality.md)), so that the translators do not chase a moving text. The first translation is Vietnamese of A1, after v1.0.0 of the English edition or earlier if the author wants it, as its own milestone ("v1.1.0 A1 in Vietnamese" or similar).

## 9. What English must do for translations

- Keep sentences short and plain (D13); plain English translates better by people and by machines.
- Never build meaning from English word play, idioms or sentence shape. A pun or an idiom in English is a fault of the English text.
- Keep text out of figures where a label can be a symbol; text in figures goes through the string table.
- Keep each fixed word in `strings.yaml`, never in a template: no "Theorem" or "Proof" written in Python code or LaTeX templates.

## 10. Toolchain support

- One module of `mhb` holds the languages, the strings, the states and hashes, the structure comparison, and the collation of the index for each language.
- Commands: `mhb i18n status`, `mhb i18n diff <lang> <volume>`, `mhb i18n new <lang>`, and `--lang <lang>` on `check`, `build` and `web`.
- The figure helpers take a language and look up figure text through the string table.
- Strings with numbers or plurals use ICU MessageFormat, through a Python library with the CLDR data (Babel or PyICU).
- The site generator writes one tree for each language and the `hreflang` links.

## 11. Practices from other multilingual projects

These follow what large multilingual documentation projects do (the Python docs, MDN, the Kubernetes docs, the Rust book translations), and the standards behind them (BCP 47, Unicode CLDR, ICU, W3C internationalization).

1. **One source language, translations by file.** Each translated file mirrors one English file, with the English hash in its front matter (sections 3 and 6). A translation never changes the content.
2. **Tags from BCP 47, data from CLDR.** Language tags, collation, plural rules, number and date formats come from the standards, through a Python library with the CLDR data, never from tables written by hand.
3. **Messages with ICU MessageFormat.** No string built by joining words: "Chapter {n}" is one message, so that Vietnamese can write "Chương {n}" and Chinese "第{n}章", with the number where the language wants it.
4. **A termbase first.** The concept registry is the termbase: each language fixes its terms for a volume before the translation starts, with the national terminology lists as sources. The names of people get a field too (Gauss is 高斯 in Chinese and ガウス in Japanese), so that one person has one name in each language.
5. **Mark the language everywhere.** `lang` on each HTML page and on each foreign word inside it, `xml:lang` in the EPUB, the language of the PDF in its metadata. CJK fonts choose different glyph shapes for the same Unicode character by language (Han unification), so a missing tag shows Japanese shapes in a Chinese book or the other way round.
6. **Unicode NFC.** All text is normalized to NFC; the check fails on text that is not NFC. Vietnamese is the reason: the same letter can be stored as one code point or as a letter with combining marks, and the two forms break search and sorting.
7. **No automatic redirect by the browser language.** The website shows a small suggestion ("Trang này có bản tiếng Việt") and remembers the choice, but each address shows the language it names. Search engines and shared links stay correct.
8. **`hreflang` with `x-default`.** Each page lists its versions in other languages, and English is `x-default`.
9. **The language switcher shows each language in its own name** (Tiếng Việt, 简体中文, 日本語), never a flag: a language is not a country.
10. **Show the state of the translation.** Each translated page says which English version it matches, and a stale page says so and links the current English text.
11. **Search for each language.** One search index for each language. Chinese and Japanese have no spaces between words, so their index uses character n-grams (or a segmenter), not words.
12. **Typography for each language.** Line breaking rules for Japanese and Chinese (no line that starts with a closing mark or ends with an opening mark), the punctuation of each language, no hyphenation of Vietnamese syllables, and no italic for CJK text (the book uses bold or a different face for stress).
13. **Room for right to left.** Arabic, Hebrew and Persian are not planned, but the web and EPUB templates use logical CSS properties (`margin-inline-start`, not `margin-left`), so a right to left language later needs no rewrite. Mathematics stays left to right inside such text.
14. **Pseudo-localization in the tests.** The tests of math3-agent build Z0 in a fake language that makes every string longer and adds accents, to find fixed words in templates and layouts that break with longer text.
15. **Open formats for human translators.** `mhb i18n export --format xliff` and `import` let a translator work in a translation tool (for example Weblate or Crowdin) with the termbase, and bring the result back as Markdown that passes the structure check.
16. **Numbers stay the same in mathematics.** Math is shared, so numbers in formulas keep the decimal point in all languages. Vietnamese prose normally uses a decimal comma; the front matter of the Vietnamese edition says that the book uses the point, as most university mathematics in Vietnam does in formulas. This is an open question for the Vietnamese reviewer ([plan/14_risks.md](plan/14_risks.md), Q14).
