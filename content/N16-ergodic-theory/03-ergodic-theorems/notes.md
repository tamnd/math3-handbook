---
title: Notes and history
---

## History

Von Neumann told Birkhoff in October 1931 that averages converge in the mean. Birkhoff sent his pointwise theorem to the Proceedings of the National Academy on December 1, and it appeared in that month [@birkhoff1931]. Von Neumann's paper followed in January 1932 [@vonneumann1932a]. Birkhoff and Koopman stated soon after that von Neumann's result was the earlier one. Moore tells the story [@moore2015].

Hopf wrote an early book on the subject [@hopf1937]. In 1954 he proved the maximal theorem for operators that keep the order [@hopf1954], and Garsia found the short proof of @thm:bkh-maximal in 1965 [@garsia1965]. Khinchin proved @thm:bkh-khinchin for flows [@khinchin1934].

Borel studied normal numbers in 1909 [@borel1909], before there was an ergodic theorem. Furstenberg and Kesten treated products of random matrices in 1960 [@furstenbergkesten1960]. Kingman's theorem of 1968 was made for a model of a fluid in a random medium, and it contains theirs [@kingman1968].

Bourgain proved that the averages $\frac1N \sum_{n<N} f(T^{n^2}x)$ converge almost everywhere for $f \in L^p$ with $p > 1$ [@bourgain1989].

## Where it goes

Chapter 4 replaces averages by the terms themselves and asks for mixing. Chapter 6 applies @thm:bkh-birkhoff to continued fractions, and Chapter 8 defines entropy with @lem:bkh-fekete. Chapter 10 cuts a system into ergodic parts, and Chapter 11 studies averages over several powers of $T$. Oseledets' theorem is in the planned volume N42, and Bourgain's theorem belongs to N37.

The proof of @cor:bkh-strong-law is the third one in this handbook, after Chapters 4 and 11 of P3. The rising sun lemma in Chapter 1 of N13 has the same picture as @fig:bkh-maximal.

## Other books

Einsiedler and Ward prove the theorems in Chapter 2 [@einsiedler2011], and Petersen in Chapter 2 of his book [@petersen1983]. Walters proves them too [@walters1982]. Krengel's book is about ergodic theorems only [@krengel1985].

Mathlib has @thm:bkh-von-neumann as `ContinuousLinearMap.tendsto_birkhoffAverage_orthogonalProjection`, @thm:bkh-maximal as `setIntegral_support_birkhoffMax_nonneg`, and @lem:bkh-fekete for real numbers as `Subadditive.tendsto_lim` [@mathlib2026].
