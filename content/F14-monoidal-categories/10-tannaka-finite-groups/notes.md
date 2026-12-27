---
title: Notes
---

## History

Tannaka proved in 1939 a duality theorem for groups that need not be commutative [@tannaka1939]. By [@etingof2015] Cartier and Grothendieck's school later adapted this duality to algebraic groups, and this led to Tannakian categories. The paper [@cartier1962] has a duality between commutative affine group schemes and commutative formal groups over a field. Fibre functors on symmetric categories are the subject of Section 3 of [@delignemilne1982]. Before 1990 it was known that an exact faithful symmetric monoidal functor to spaces on a rigid symmetric category gives a commutative Hopf algebra. Ulbrich showed in 1990 that without the symmetry there is still a Hopf algebra [@ulbrich1990]. @thm:tnfg-cocommutative is a case of a theorem of Cartier, Gabriel and Kostant, which [@etingof2015] proves in Section 5.10.

## Where it goes

Chapter 11 takes commutative Hopf algebras in place of the algebra $K^G$ and gets affine group schemes. Its last section and Chapter 12 ask when a symmetric category has a fibre functor at all, to spaces or to super vector spaces.

## Mathlib

Mathlib [@mathlib2026] has @thm:tnfg-tannaka in `RepresentationTheory/Tannaka.lean`, for a finite group and an integral domain. Its proof uses the functions on $G$ with the action of the second proof of @sec:tnfg-theorem. We found no form of @thm:tnfg-recognition, @thm:tnfg-cocommutative or @prop:tnfg-twisted there.

## Other books

[@joyalstreet1991b] begins with compact groups and goes on to Hopf algebras and braided categories. [@etingof2015] treats reconstruction in Sections 5.1 to 5.4, first in finite dimension.
