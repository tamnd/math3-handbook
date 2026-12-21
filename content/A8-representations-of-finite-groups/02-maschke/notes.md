---
title: Notes
---

## History

Maschke proved a special case of complete reducibility in a paper of 1898 on the coefficients of finite groups of linear substitutions [@maschke1898], and the general case over the complex numbers in 1899 [@maschke1899]. His title says that a finite group whose matrices share a block of zero coefficients is intransitive, that is, it splits, as in @exr:msk-maschke1899. In 1898 Moore, and independently Loewy, showed that a finite group of linear substitutions keeps a positive definite Hermitian form [@moore1898], which is @thm:msk-invariant-inner-product. A year earlier, Hurwitz had generated invariants by integration over the groups $SO(n)$ and $U(n)$ [@hurwitz1897]. Schur used Hurwitz's integral in 1924 to prove complete reducibility for the rotation groups. In 1925 Weyl extended this to the compact semisimple Lie groups, and by his unitary trick to the complex semisimple groups [@weyl1925]. Schur rebuilt the theory of characters in 1905 from his lemma, with sums over the group as his main tool [@schur1905].

## Where it goes

Chapter 3 applies the averaging of @sec:msk-averaging to $\operatorname{Hom}(V, W)$ and proves the orthogonality of characters. Its Section 3.5 inverts the Fourier transform of @def:msk-fourier, and its Section 3.6 gives the projections onto the isotypic components by characters. Chapter 10 sorts the real representations, and Chapter 11 studies the case where the characteristic divides $|G|$. The semisimple rings of A6, Chapters 10 and 11, are the setting of @cor:msk-semisimple. The inner products, unitary operators and spectral theorem of A2, Chapters 8 and 9, are the tools of @sec:msk-unitary.

In Mathlib [@mathlib2026], @thm:msk-maschke is `MonoidAlgebra.Submodule.exists_isCompl`, and it gives the instance `IsSemisimpleModule` for every module over `MonoidAlgebra k G`. @cor:msk-semisimple is the instance `IsSemisimpleRing`. The averaging element is `GroupAlgebra.average`, the averaging operator is `Representation.averageMap`, and `Representation.isProj_averageMap` says that it is a projection onto the invariants. @prop:msk-invariants-dim is `FDRep.average_char_eq_finrank_invariants`. @thm:msk-invariant-inner-product, @thm:msk-regular and @prop:msk-converse are not yet in Mathlib in this form.

## Other books

[@serre1977, Chapter 1] proves Maschke's theorem by both averages, of a projection and of an inner product, and [@serre1977, Chapter 2] finds the regular representation. [@fultonharris1991, Lecture 1] proves complete reducibility in a few lines and turns at once to characters. [@jamesliebeck2001, Chapter 8] proves Maschke's theorem with many examples, and shows where it fails when the characteristic divides $|G|$.
