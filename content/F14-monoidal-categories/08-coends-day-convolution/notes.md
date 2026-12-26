---
title: Notes
---

## History

Yoneda used ends and coends in 1960, in a paper on $\operatorname{Ext}$ [@loregian2021]. Day built the convolution in 1970, for categories enriched in a symmetric monoidal closed category [@day1970]. Im and Kelly proved its universal property in 1986 [@imkelly1986]. Joyal introduced species in 1981 for a combinatorial theory of formal power series [@joyal1981].

## Where it goes

Chapter 11 builds a coalgebra $B$ from a functor $\omega$ to vector spaces, with $\operatorname{Nat}(\omega, \omega \otimes V) \cong \operatorname{Hom}(B, V)$, and Fubini's theorem is used for the product of $B$. Chapter 12 adds sums and images of idempotents, as in @sec:cody-karoubi, to build a category like the representations of $S_n$ with a number $t$ in place of $n$.

## Mathlib

Mathlib [@mathlib2026] has ends and coends as `end_` and `coend`, the envelope as `Idempotents.Karoubi`, the convolution as `MonoidalCategory.DayConvolution` with its internal hom, and `Profunctor`. In the version that we cite, a search did not find @prop:cody-trace and @prop:cody-cauchy. The file on `DayFunctor` lists the universal property of @thm:cody-day-universal as still to be done.

## Other books

[@maclane1998, Chapters IX and X] has ends, Fubini's theorem and Kan extensions. [@loregian2021] is a whole book on the calculus, with profunctors in Chapter 5. [@riehl2016, Chapter 6] builds Kan extensions from limits and colimits.
