---
title: Notes
---

## History

A. W. Goldie proved in 1958 that a prime ring with ascending chain conditions on annihilators and with no infinite direct sums of one-sided ideals has a ring of quotients. This ring is a matrix ring over a division ring [@goldie1958]. In 1960 he extended the theorem to semiprime rings, whose rings of quotients are semisimple [@goldie1960]. L. Lesieur and R. Croisot treated prime left Noetherian rings in a paper of 1959, and their paper cites the work of Goldie [@lesieurcroisot1959]. Their Théorème 12 says that the ring of left quotients is the injective hull of the ring. C. Faith and Y. Utumi published their paper on Noetherian prime rings in 1965 [@faithutumi1965]. L. W. Small decided in 1966 when a Noetherian ring has an Artinian ring of quotients [@small1966], and P. F. Smith states this theorem in a paper of 1972 on two-sided Artinian quotient rings [@smith1972]. With the ring of quotients, the theorem of Artin and Wedderburn now describes the semiprime Noetherian rings.

## Where it goes

Chapter 5 studies primitive rings, which are prime. Chapter 9 proves Posner's theorem: a prime ring with a polynomial identity is a Goldie ring whose denominators can be taken central. [@bavula2015] gives four new criteria for a ring to have a semisimple ring of left fractions. One of them uses the minimal primes $P$ and asks that each $R/P$ be left Goldie, close to @prop:gold-minimal-primes.

## Other books

[@goodearlwarfield2004, Chapters 5 and 6] treat essential submodules, uniform dimension and Goldie's theorem in the order of this chapter. [@mcconnellrobson2001, Chapter 2] gives the theorem with the regular elements and the singular ideal, and Small's theorem. [@lam1999, Sections 6 and 11] treat uniform dimension and the theorem from the side of rings of quotients. Mathlib has `OreLocalization` and `IsSemisimpleRing`, but the version that we cite has no uniform dimension and no Goldie rings [@mathlib2026].
