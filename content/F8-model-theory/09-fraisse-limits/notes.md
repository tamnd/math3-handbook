---
title: Notes
---

## History

Fraïssé published his paper on the extension of properties of orders to relations in 1954 [@fraisse1954]. Erdős and Rényi wrote on asymmetric graphs in 1963 [@erdosrenyi1963]. Rado built the digits graph of Section 9.1 in 1964 and proved that each countable graph is an induced subgraph of it [@rado1964].

Henson showed in 1971 that the graph of Rado is ultrahomogeneous. In the same paper he built an ultrahomogeneous universal graph without a complete subgraph on $p$ vertices, for each $p \geq 3$ [@henson1971].

Gurevich tells the history of the zero-one law [@gurevich2023]. Glebsky announced the law at the International Congress of Mathematicians in Moscow in 1966. He published a proof in 1969 with three of his students, Kogan, Liogonky and Talanov [@glebskii1969]. Fagin found the law independently and announced it in 1972, and his paper appeared in 1976 [@fagin1976]. Fagin's proof uses a complete theory that he credits to Gaifman [@gaifman1964a].

Lachlan and Woodrow found all countable ultrahomogeneous graphs in 1980 [@lachlanwoodrow1980]. Cherlin found all countable ultrahomogeneous directed graphs [@cherlin1998]. Kechris, Pestov and Todorcevic connected limits with topological dynamics in 2005 [@kechrispestovtodorcevic2005].

## Where it goes

Chapter 12 shows that the random graph is not stable. The planned volume F19 treats simple theories, a class that contains the theory of the random graph. Chapter 11 of the volume D7 treats limits of dense graphs, a different notion of limit.

Recent work on the question of Section 9.7 is not yet refereed, and no argument of this chapter uses it. On 28 November 2026, Carter posted a preprint that claims to construct, for each $k$, a finite triangle-free graph that satisfies the extension axioms of the triangle-free graphs for $k$ vertices [@carter2026]. On 16 December 2026, Martinez Lockhart posted a preprint that claims that each Fraïssé limit of a class with free amalgamation in a finite language of relations is pseudofinite [@martinezlockhart2026].

## Other books

- A treatment of Fraïssé's construction in a graduate text [@hodges1993, Chapter 7].
- A short account of Fraïssé limits [@tentziegler2012, Section 4.4].
- A survey of the ultrahomogeneous structures, with their classification [@macpherson2011].
- Lecture notes with the lists of the ultrahomogeneous graphs [@hubicka2019].
- The library Mathlib has the age `FirstOrder.Language.age`, the classes `FirstOrder.Language.IsFraisse`, the uniqueness of the limit `FirstOrder.Language.IsFraisseLimit.nonempty_equiv`, and @thm:frai-age as `FirstOrder.Language.exists_countable_is_age_of_iff` [@mathlib2026].
