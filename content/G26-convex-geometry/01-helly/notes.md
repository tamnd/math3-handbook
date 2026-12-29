---
title: Notes
---

## History

Carathéodory proved that a point of the hull of a finite set in $\mathbb{R}^d$ is a convex combination of at most $d + 1$ of its points [@caratheodory1907; @deloera2019, Section 3.1]. Steinitz proved the form with $2d$ points for interior points [@steinitz1913; @deloera2019, Section 3.1]. Radon proved his lemma in 1921 and used it in his proof of Helly's theorem [@radon1921; @baranysoberon2018, Section 1.1]. Helly's own proof used the separation of compact convex sets and induction on the dimension, and the proof by Radon's lemma is now the most common one [@helly1923; @deloera2019, Section 3.2].

Jung's theorem is from [@jung1901], and we state it as in [@limmccann2021, Theorem A.1]. De Loera and his coauthors explain how Kirchberger's theorem [@kirchberger1903] reduces to Helly's theorem [@deloera2019, Section 1.1]. Rado first proved the centre point theorem, in 1947 [@deloera2019, Section 7.4]. The colourful Carathéodory theorem is due to Bárány [@barany1982], and De Loera and his coauthors give the proof by the least distance [@deloera2019, Section 3.1].

Tverberg's theorem is from [@tverberg1966]. Birch proved the case $d = 2$ in 1959 and conjectured the general case. Tverberg came to the theorem from the centre point theorem [@baranysoberon2018, Section 1.1]. The proof of @sec:cvxh-tverberg is Sarkaria's tensor trick [@baranysoberon2018, Section 1.2].

## The topological Tverberg theorem

Bárány and Soberón state it as follows, with their symbols [@baranysoberon2018, Theorem 2.2]. Let $N = (r - 1)(d + 1)$, let $r$ be a prime power, and let $f$ be a continuous map from the $d$-skeleton of the simplex $\Delta_N$ of dimension $N$ to $\mathbb{R}^d$. Then there are disjoint faces $F_1, \dots, F_r$ of $\Delta_N$ whose images $f(F_j)$ have a common point. After the theorem they report the following. Bárány, Shlosman and Szűcs proved the case of a prime $r$ in 1981, and Özaydin the case of a prime power in 1987. Frick found counterexamples for each $r$ that is not a prime power. His example has $r = 6$ and $d = 19$.

## Where it goes

The later chapters of this volume use separation and support often. Mathlib has `convexHull`, `Convex.radon_partition`, `Convex.helly_theorem`, `Convex.helly_theorem_compact`, `closure_convexHull_extremePoints` and `geometric_hahn_banach_compact_closed` [@mathlib2026].

## Other books

Rockafellar treats relative interiors and separation in full [@rockafellar1970]. Matoušek explains the topological methods behind the topological Tverberg theorem [@matousek2003]. In this handbook, C4 Chapter 1 treats convex sets and separation, D11 Chapter 10 treats combinatorial geometry, and N7 proves the theorem of Krein and Milman.
