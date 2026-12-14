# Concepts

This folder holds the concept registry: one file for each shelf, as `concepts/A.yaml` for shelf A. The registry has no entries yet. The first entries come in the pull request that adds the concepts of a volume before its chapters start.

Each concept has one home: the section that defines it, with the term in bold. A later volume recalls the concept with a reference to its home, as `[[basis]]`, and does not define it again. `mhb check` compares the registry with the bold terms in the text, with the `concepts` list of each `chapter.yaml`, and with the reading paths.

An entry looks like this:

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
  prerequisites: [vector-space, linear-independence, span]
  lean: Math3.A1.Basis
  mathlib: Basis
```

An optional field `first_met` names the school section where the reader meets the idea first, when the home is in a university volume.

The full rules are in `docs/content-format.md` (section 6) and `docs/languages.md` (section 4).
