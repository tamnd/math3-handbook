# References

This folder holds one YAML file for each work that the handbook cites, as `refs/axler2024.yaml`. It has no records yet.

The key of a work is the family name of the first author in lower case ASCII and the year, as `axler2024`, with a letter after the year when one author has two works in one year (`gowers2001a`). The text cites a work with its key: `[@axler2024]`, or `[@axler2024, Chapter 3]` with a location ([docs/content-format.md](../docs/content-format.md), section 8).

## Rules for sources

- **Write from understanding, not from one source.** A chapter uses at least three sources for its main content: at least one classic text, one recent text (published 2015 or later), and one source of a different kind (a paper, lecture notes, a survey or a Mathlib file). The text follows its own order and its own examples.
- **No copied text.** No sentence, proof or exercise is copied from a source. Standard proofs are written again in the voice of the book. An exercise taken from a source names the source in its `source` attribute.
- **Primary sources for history.** A claim about who proved what and when cites the original paper or a reliable history (for example the MacTutor archive or a published history), never a second-hand blog.
- **Recent results with care.** A result from 2020 or later is cited from its paper (journal, or arXiv with its identifier) and, where it exists, a survey. If a result is not yet refereed, the notes say so.
- **Open sources first.** Where two sources are equal, the book cites the one that the reader can get for free.
- **Mathlib as a source.** A Mathlib file can be cited as a work, with its path and the Mathlib tag, when the book uses its proof or its organization.

## The record of a work

```yaml
key: axler2024
type: book                      # book, article, chapter, thesis, notes, preprint, web, software
authors: [Sheldon Axler]
title: Linear Algebra Done Right
edition: 4
publisher: Springer
series: Undergraduate Texts in Mathematics
year: 2024
isbn: 978-3-031-41025-3
doi: 10.1007/978-3-031-41026-0
url: https://linear.axler.net/
open: true                      # the reader can get it for free
note: Free PDF from the author's site under CC BY-NC.
```

| Type | Required fields |
| --- | --- |
| book | authors, title, publisher, year, and isbn or doi or url |
| article | authors, title, journal, volume, year, pages, and doi or url |
| chapter | authors, title, in (the key of the book), pages |
| preprint | authors, title, year, arxiv |
| notes | authors, title, year, url |
| software | title, version or tag, url (Mathlib: tag and commit) |
| web | title, url, accessed |

## Checks

`mhb check` fails when a key in the text has no file here, and warns when a file here is not cited. `mhb refs check` runs with network access on a server and caches its report: a DOI must resolve and match the title and year in Crossref, an ISBN must have a valid check digit, an arXiv identifier must exist, and a URL must answer. The same work under two keys is a fault.

## Printing

In the text a citation prints as "[Axler 2024]" or "[Axler 2024, Chapter 3]"; two authors as "[Lax and Evans 2002]"; three or more as "[Hoffman et al. 1971]". Each chapter ends with the works it cites, and each volume has a bibliography in the order of the keys, with DOI and URL as links in the EPUB. The style is one fixed author-year style of the toolchain, close to the AMS author-year style.
