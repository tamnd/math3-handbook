---
title: Notes
---

## History

In 1931 O. Ore gave the condition that any two nonzero elements have a nonzero common multiple, in a paper on linear equations over division rings [@ore1931]. The question whether every domain lies in a division ring is in van der Waerden's Moderne Algebra of 1930, as A. Malcev reports. Malcev answered it in 1937 with @thm:oreq-malcev [@malcev1937]. The same paper constructs a cancellative semigroup that lies in no group, and so shows that a published proof of A. Suschkewitsch from 1935 is wrong. A. V. Jategaonkar proved the dichotomy in 1969, in a note of two pages [@jategaonkar1969]. L. Makar-Limanov found a free algebra in $D_1(k)$ for every field $k$ of characteristic $0$ in 1983 [@makarlimanov1983].

## Where it goes

Chapters 3 and 4 ask which rings have a ring of fractions that is semisimple, and the theorem of Goldie answers it for Noetherian rings. Chapter 7 builds $K[t; \sigma]$ and the other skew polynomial rings in general. Chapter 10 measures the growth of an algebra. A domain of finite Gelfand-Kirillov dimension over a field contains no free algebra on two letters, so it is Ore on both sides by @thm:oreq-jategaonkar.

## Other books

[@goodearlwarfield2004, Chapters 6 and 10] proves the Ore theorem and builds the rings of fractions of Noetherian rings. [@mcconnellrobson2001, Chapter 2] treats denominator sets with the right-hand forms of the same two conditions. [@lam1999, Sections 9 to 11] has many examples and the right-hand side versions. Mathlib has the construction as `OreLocalization`, with the class `OreLocalization.OreSet` for left denominator sets of a monoid [@mathlib2026].
