---
title: Notes
---

## History

Łoś saw in 1954 that all complete theories in countable languages that he knew showed one of four patterns: categorical in all infinite sizes, only in the uncountable ones, only in $\aleph_0$, or in none. He conjectured that there are no others [@los1954; @kruckman2022]. In the same year Vaught published his test for completeness [@vaught1954]. Morley proved the conjecture in his thesis of 1962, and the paper followed in 1965 [@morley1965]. The Morley rank, the ω-stable theories and the use of prime and saturated models come from this work [@kruckman2022].

Ehrenfeucht and Mostowski built models from indiscernible sequences in 1956, to get models with many automorphisms [@ehrenfeuchtmostowski1956; @kruckman2022]. Vaught studied countable models in 1961 [@vaught1961]. His paper with Morley of 1962 treats homogeneous universal models [@morleyvaught1962].

The proof of this chapter is not Morley's first proof. Strongly minimal sets and their dimension come from the thesis of Marsh of 1966. Baldwin, in his thesis under Lachlan, and Lachlan found such a set in the models of each uncountably categorical theory [@baldwinlachlan1971; @kruckman2022]. Lindström published his theorem on model completeness (@exr:mcat-lindstrom) in 1964 [@lindstrom1964]. Shelah's theorem for uncountable languages appeared in 1974 [@shelah1974a].

Mathlib has the definition of a categorical theory as `Cardinal.Categorical`. It also has a proof that the theory of algebraically closed fields is categorical in each uncountable size, as `FirstOrder.Field.ACF_categorical` [@mathlib2026].

## Open questions

Shelah's conjecture on categoricity is about abstract elementary classes, which are classes of structures with a chosen relation of substructure that need not have first-order axioms. It says that categoricity in one large size gives categoricity in all large sizes. On 24 September 2026 OpenAI published two preprints with a claimed proof in ZFC of the form "for each bound on the Löwenheim-Skolem number there is a threshold", and a claimed proof that under the continuum hypothesis one expected value of the threshold is too small [@openai2026ea]. We read only the abstracts, on 27 December 2026. The preprints are not refereed, and we continue to call the statement a conjecture.

Zilber's conjecture on strongly minimal sets is false in general [@hrushovski1993] and true in some settings with more structure [@hrushovskizilber1996; @castle2024]. We do not know a general description of the settings in which it holds.

## Where it goes

Chapter 12 studies stable theories, where types are definable but a rank need not exist. The planned volume F19 treats the classification of theories by their models.

## Other books

- The chapters on indiscernibles and on ω-stable theories [@marker2002, Chapters 5 and 6].
- The chapters on uncountably categorical theories and on Morley rank [@tentziegler2012, Chapters 5 and 6].
- The lecture notes of Kruckman, free, with the same path to the theorem and many examples [@kruckman2022].
- The lecture notes of Chernikov, free, with the theorem in Section 2.9 and then geometric stability theory [@chernikov2017].
- A whole book on the subject after Morley's theorem [@baldwin1988].
