---
title: Notes
---

## History

Remez described in 1934 the exchange of points that leads to the best uniform approximation by a polynomial [@remez1934]. Parks and McClellan used an exchange method in 1972 to design filters with linear phase, with the ends of the bands fixed in advance [@parksmcclellan1972]. Kaiser's window comes from the same years. A paper by Kaiser and Schafer of 1980 treats its use for spectra [@kaiserschafer1980].

Wiener wrote his work on the prediction and the smoothing of time series during the Second World War. It appeared as a book in 1949 [@wiener1949]. Widrow and Hoff presented the rule of @alg:fltr-lms in 1960, for a machine that learns to classify patterns [@widrowhoff1960].

## Where it goes

Chapter 5 studies filters with feedback. They reach the same attenuation with far fewer multiplications, but they have no linear phase. It also factors a spectrum, which is the step that a causal Wiener filter needs. Chapter 7 uses pairs of filters, one low-pass and one high-pass, that split a signal without any loss. Chapter 8 returns to signals in noise, and there the best rule is not a linear filter.

## Other books

[@oppenheimschafer2010, Chapter 7] has the design methods of this chapter with many worked examples, among them the rule of Kaiser and the method of Parks and McClellan. [@golubvanloan2013, Section 4.7] has the fast methods for Toeplitz systems.

Mathlib has the tools of our proofs, but not the filters. `Polynomial.card_roots'` bounds the number of zeros of a polynomial and gives the uniqueness in @thm:fltr-alternation. `IsCompact.exists_isMinOn` gives the existence of a best approximation, and `Matrix.PosDef` is the property of $Q$ in @prop:fltr-least-squares [@mathlib2026]. We found no alternation theorem, no statement like @thm:fltr-causal-gap and no Wiener filter in Mathlib. A Lean module for this chapter would be `Math3/C6/Ch04Filters.lean`.
