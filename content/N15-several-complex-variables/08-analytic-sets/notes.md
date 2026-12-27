---
title: Notes
---

## History

Rückert proved @thm:aset-nullstellensatz in 1933, with the algebra of the ring of germs [@ruckert1933]. Chow published his theorem on compact analytic sets in projective space in 1949 [@chow1949].

Remmert and Stein asked when the closure of an analytic set is analytic. Their paper of 1953 on the essential singularities of analytic sets has the extension theorem that we state in @sec:aset-remmert [@remmertstein1953]. Remmert's paper of 1957 on holomorphic maps has the theorem on images under proper maps [@remmert1957].

In 1971 Zariski asked whether two reduced germs of hypersurfaces have the same multiplicity if a homeomorphism of the surrounding space carries one to the other [@zariski1971]. A preprint of OpenAI from 24 September 2026 claims a negative answer, with the multiplicities $2$ and $3$ in $\mathbb{C}^N$ for some $N$ divisible by $8$ [@openai2026multtwo]. A second one from 27 September 2026 claims a negative answer in $\mathbb{C}^4$, with the multiplicities $4$ and $5$ [@openai2026multfour]. The two preprints are not refereed, and we did not check their proofs.

## Where it goes

Chapter 9 asks for finitely many generators of the ideal of a set, near a point and not only at it. It uses the polynomials of @sec:aset-parametrization and their discriminants. Chapters 10 and 12 use the dimension and the irreducible components.

By @thm:aset-chow the analytic sets in projective space are the projective varieties of G7. The coverings of curves in G6 are the case $d = 1$ of @thm:aset-parametrization. G29 studies the singular points themselves.

## Other books

Demailly's second chapter has the local parametrization, the theorems of Remmert and Stein, and the theorem of Chow, for complex spaces also [@demailly2012]. Gunning and Rossi treat analytic sets in several chapters of their book [@gunningrossi2009]. Grauert and Remmert start from finite holomorphic maps [@grauertremmert1984].

## Lean

Mathlib has the algebra around this chapter [@mathlib2026]. The dimension of a ring is `ringKrullDim`. The resultant and the discriminant are `Polynomial.resultant` and `Polynomial.discr`, and coverings are `IsCoveringMap`. For polynomials the theorem on ideals and zero sets is `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`. We know no version there for germs of holomorphic functions, and no analytic sets.
