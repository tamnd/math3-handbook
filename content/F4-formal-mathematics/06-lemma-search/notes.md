---
title: Notes
---

## History

Lean 3 had the search of Section 6.2 under the name `library_search`. Already then, the search tactics of Mathlib could print what they found, in a form that is faster and less fragile than the call, so that the call could replace itself in the editor [@mathlib2020]. In Lean 4 the search became `exact?` and `apply?`, and it is now part of Lean itself, in the file of its source that the reference gives [@lean2026librarysearch]. Its index is a discrimination tree, a structure from the provers of first-order logic that finds, among many terms, those that can match a given term.

Loogle, by Joachim Breitner, brought the search by pattern to Mathlib [@breitner2026loogle]. Its name recalls Hoogle, a search engine for the functions of the language Haskell by their types. LeanSearch [@gao2024leansearch] is one of several search engines in words that appeared in 2024. They all depend on language models that translate between formal and informal statements. The library `LeanSearchClient` [@gadgil2024leansearchclient] connects these services to the editor, and its history shows how fast they change: its support for Moogle was removed in October 2025, after that service closed.

## Where it goes

Chapter 7 gives the tactics that combine many lemmas at once: `simp`, `linarith`, `nlinarith`, `positivity` and `aesop`. With them, a search for a lemma is often not needed at all. Chapter 9 uses the searches of this chapter to formalize a chapter of A1. Chapter 11 shows how math3-lean states and places the lemmas that Mathlib lacks, as Section 6.5 did on a small scale.

## Other books

*Mathematics in Lean* [@avigad2020mil] uses `exact?` and `apply?` from its first chapters, and its exercises are a good field for the searches of this chapter. The documentation of Mathlib [@mathlib2026] and the web page of Loogle each explain their own queries, with more forms than Section 6.3 gives.
