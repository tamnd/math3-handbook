---
title: Notes
---

## History

Saavedra Rivano's book of 1972 [@saavedra1972] built the theory of Tannakian categories. Deligne and Milne [@delignemilne1982] give a direct proof of @thm:tnag-deligne-milne, their Theorem 2.11. They also show, in 3.15, that a definition in the book needs one more condition: $\operatorname{End}(I)$ must be the field $K$. Deligne's paper of 1990 [@deligne1990] completes the proof of the general theorem on gerbes and proves @thm:tnag-exterior.

In [@delignemilne1982] the object $P_X$ of @sec:tnag-coalgebra is the largest subobject whose elements respect all subobjects of the powers of $X$. Lemma 2.12 there says that it is the smallest one that contains the identity, and we start from this.

## Where it goes

Volume A11 studies algebraic groups with more geometry, and F10 has descent and gerbes. Chapter 12 asks for functors to super vector spaces when there is no fibre functor.

## Mathlib

Mathlib [@mathlib2026] has Hopf algebras, the group of homomorphisms with the convolution product, and affine group schemes in `AlgebraicGeometry/Group/Affine.lean`. We found no comodules there, and no form of @thm:tnag-coalgebra or @thm:tnag-deligne-milne.

## Other books

[@waterhouse1979] begins with affine group schemes as functors. [@milne2017] begins with group schemes that need not be affine, and its Chapters 3 and 4 have Hopf algebras and comodules. [@etingof2015] has the reconstruction of Hopf algebras in Chapter 5.
