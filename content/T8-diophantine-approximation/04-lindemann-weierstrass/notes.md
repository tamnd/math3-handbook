---
title: Notes
---

## History

Lindemann proved in 1882 that $\pi$ is transcendental, and he stated the general theorem in the same paper [@lindemann1882]. Weierstrass published a complete and simpler proof in 1885 [@weierstrass1885b]. The proof with one integral for each exponent is in Baker's book [@baker1975b, Chapter 1], which has a new edition from 1990 [@baker1990]. Niven's book has a detailed proof for readers with less algebra [@niven1956, Chapter 9].

Siegel introduced the $E$-functions in 1929 [@siegel1929]. He could treat the Bessel functions, but his method needed a condition that is hard to check. Shidlovskii removed this difficulty in the 1950s, and his book gives the full theory [@shidlovskii1989].

Schanuel's conjecture became known through Lang's book [@lang1966]. The page of Sutherland [@sutherland2026schanuel] records which checks of the formal proof of December 2026 were made, and what they do not cover.

## Where it goes

Chapter 5 proves that $2^{\sqrt2}$ and $e^\pi$ are transcendental, with a new type of auxiliary function. Chapter 6 treats linear forms in logarithms and gives lower bounds in place of "not zero". T22 proves the theorem of Siegel and Shidlovskii.

In Mathlib [@mathlib2026] the analytic part of the proof is in the file `NumberTheory/Transcendental/Lindemann/AnalyticalPart.lean`. The main statement there is `LindemannWeierstrass.exp_polynomial_approx`. The ring of formal sums is `AddMonoidAlgebra`. The version of December 24, 2026 also has the full theorem, as `linearIndependent_exp` and `algebraicIndependent_exp`. The version that this book uses does not have it.

## Other books

[@baker1975b] is short and exact. [@niven1956] is the easiest text for this theorem. [@shidlovskii1989] is the reference for $E$-functions. Bugeaud's book [@bugeaud2004] has the measures of transcendence that sharpen "not zero" to a lower bound.
