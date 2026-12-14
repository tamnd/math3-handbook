# References

This folder holds one YAML file for each work that the handbook cites, as `refs/axler2024.yaml`. It has no records yet.

The key of a work is the family name of the first author in lower case and the year, as `axler2024`, with a letter after the year when one author has two works in one year. The text cites a work with its key: `[@axler2024]`, or `[@axler2024, Chapter 3]` with a location.

`mhb check` fails when a key in the text has no file here, and warns when a file here is not cited. A record looks like this:

```yaml
key: axler2024
type: book
author: [Sheldon Axler]
title: Linear Algebra Done Right
edition: 4
publisher: Springer
year: 2024
doi: 10.1007/978-3-031-41026-0
```

The full rules are in `docs/content-format.md` (section 8).
