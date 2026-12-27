---
title: Notes
---

## History

Langford eliminated quantifiers for dense orders in 1926 [@langford1926]. Presburger presented his theorem on the integers with addition in Warsaw in 1929 [@presburger1929]. He showed that the theory is complete, and his method also gives a decision procedure. Lectures by Tarski gave him the impulse. Tarski treated the real numbers with addition and multiplication [@tarski1951].

Abraham Robinson wrote on ordered fields and definite functions in 1955 [@robinson1955], and Chapter 6 returns to this theme. Marker says that most of the material of his lectures is due to Tarski or to Robinson [@marker2000]. The paper of Eklof and Sabbagh on model completions and modules appeared in 1971 [@eklofsabbagh1971]. Later authors cite Eklof and Sabbagh for the criterion in @thm:qelm-companion.

Cooper showed in 1972 how to work without a disjunctive normal form [@cooper1972]. Fischer and Rabin proved the lower bound of Section 4.9 in 1974 [@fischer1974]. Oppen showed in 1978 that Cooper's algorithm needs at most triply exponential time, and Haase's survey tells this story [@haase2018]. Reddy and Loveland improved the procedure for sentences with few alternations of quantifiers [@reddyloveland1978].

## Where it goes

Chapter 5 eliminates quantifiers for algebraically closed fields, and Chapter 6 for real closed fields. Chapter 13 starts from @cor:qelm-doag-line. F5 treats undecidable theories.

## Other books

- Lectures that treat elimination and model completeness in a few pages, free to read [@marker2000].
- Quantifier elimination in a graduate text [@marker2002, Section 3.1].
- Preservation theorems, elimination and examples in a short form [@tentziegler2012, Chapter 3].
- Elimination by formulas and by games [@hodges1993, Sections 2.7 and 3.3]; Chapter 8 has existentially closed models and model completeness.
- The theorem `dlo_isComplete` on dense orders, and `definable_iff_isSemilinearSet` on the natural numbers with addition [@mathlib2026].
