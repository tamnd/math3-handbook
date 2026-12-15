---
title: Summary
---

- Search in the order of @fig:srch-opening: a guess of the name, a library search, a pattern, words, and at the end a proof of your own. Each step costs more than the one before it.
- A guess follows the naming conventions of Section 5.5. Check it with `#check`, `#check @` for the implicit arguments, the hover, autocompletion and go to definition. Neighbours of a name often exist with one word changed.
- A library search (@def:srch-library-search) unifies the conclusion of each candidate with the goal and closes the remaining hypotheses from the context. An index of conclusions, built at the first call, makes it fast. `exact?` closes the goal, `apply?` lists partial answers and `rw?` lists rewrites. None of them combines lemmas of the same weight or does algebra on the goal.
- The term that a search finds goes through the kernel like any other term, so the search adds no trust (@prop:srch-exact-question). Keep the printed line in the file, not the search.
- A search by pattern (@def:srch-type-search) finds the declarations that contain a pattern with holes `_` and `?a`. Loogle first selects the declarations that use all the constants, then unifies. Use `?a` to tie places, `⊢` for the conclusion, and the forms of Mathlib.
- A web service runs its own version of Mathlib, which can differ from your pin. Check each name in your project. `#find` searches your own imports, and it is practical only with small imports.
- A search in words, such as LeanSearch, compares meanings, not words. Services can fail or close; the documentation, the module docstrings and the source in `.lake/packages/mathlib` are always there.
- When a fact is missing, prove it, state it in the most general type that the proof allows, name it by the conventions in your own namespace, and put it where it belongs.
- A search fails when the goal is a shifted form of a lemma. Change the goal into the form of the library, and the search does the rest.
