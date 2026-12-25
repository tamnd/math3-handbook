---
title: Notes
---

## History

Serre worked with sheaves on projective space over an algebraically closed field in 1955. In his paper a function on $\mathbb{P}^r$ is locally a fraction $P/Q$ of two homogeneous polynomials of the same degree. Graded modules over the polynomial ring give the sheaves on $\mathbb{P}^r$ [@serre1955]. Grothendieck defined the spectrum of homogeneous primes for every ring with a grading, in Section 2 of the second part of the *Éléments* [@grothendieck1961a]. The same part has projective morphisms (Definition 5.5.2) and the theorem that they are proper (Theorem 5.5.3). It defines the blow-up of a closed subscheme as Proj of a Rees algebra (Definition 8.1.3).

The *Éléments* give the name "lemma of Chow" to Theorem 5.6.1. Chow's own paper from 1957 is on the projective embedding of homogeneous varieties [@chow1957]. Proper varieties that are not projective were found first by Nagata: the *Éléments* cite his examples in Remark 5.5.4. The smooth threefold of @ex:prj-hironaka comes from a paper of Hironaka on deformations of complex manifolds [@hironaka1962].

## Where it goes

Chapter 8 attaches a sheaf to each graded module, and closed subschemes become sheaves of ideals. Chapter 9 describes the morphisms to $\mathbb{P}^n$ by line bundles and proves the universal property of the blow-up. Chapter 12 describes the morphisms from every scheme to $\mathbb{P}^n$ as a functor. The Rees algebra is in Chapter 8 of A7. The graded ring $\bigoplus_n I^n/I^{n + 1}$ is defined there and studied in Chapter 9, and the Hilbert polynomial is in Chapter 9 too. Elimination is in Chapter 13 there. Projective varieties, the Segre embedding and blow-ups of points are in Chapters 2, 3 and 9 of G7.

In Mathlib [@mathlib2026] the scheme is `AlgebraicGeometry.Proj`. The isomorphism of @thm:prj-proj is `Proj.basicOpenIsoSpec`, and the morphism to $\operatorname{Spec} S_0$ is `Proj.toSpecZero`. The library shows that this morphism is separated, and that it is proper if $S_\bullet$ is a finitely generated algebra over $S_0$. We did not find the blow-up of a closed subscheme there.

## Other books

Hartshorne constructs Proj in Chapter II, Section 2, and shows in Section 4 that projective morphisms are proper [@hartshorne1977]. His blow-ups in Section 7 use coherent sheaves of ideals on Noetherian schemes. Vakil has Proj in Chapter 4 and blow-ups in Chapter 22, and he often compares the different definitions of "projective" [@vakil2025]. Görtz and Wedhorn treat projective morphisms in Chapter 13 for quasi-coherent graded algebras over any base [@gortzwedhorn2010]. Eisenbud and Harris draw many pictures of projective schemes and of blow-ups over $\mathbb{Z}$ [@eisenbudharris2000]. The Stacks project keeps the names "projective" and "H-projective" apart: the second one is @def:prj-projective [@stacksproject2026].
