---
title: Notes
---

## History

Hilbert proved the theorem of zeros in 1893, in a paper on invariants [@hilbert1893]. He stated it for homogeneous polynomials and eliminated the variables one after another with resultants, as @exr:nlst-hilbert does. The same paper contains a homogeneous form of Noether normalization. [@stevens2023] follows this proof and the other early ones in detail.

Rabinowitsch derived the strong form from the weak one in a paper of thirteen lines [@rabinowitsch1930]. Noether used normalization for the invariants of finite groups in characteristic $p$ [@noether1926]. In 1947 Zariski gave the proof that rests on his lemma [@zariski1947b]. In 1951 Krull [@krull1951] and Goldman [@goldman1951] independently studied the rings in which every prime is an intersection of maximal ideals, and proved @prop:nlst-jacobson. Krull named them after Jacobson, and Goldman called them Hilbert rings. [@goelpatilverma2018] surveys these theorems, with the proof of @exr:nlst-uncountable.

Hermann's paper of 1926 gave the first bound for the degrees in a certificate [@hermann1926]. The biography [@reid1970] tells the story of Hilbert and his times.

## Where it goes

Chapter 7 studies the height of a prime by the number of equations that define it. Chapter 9 measures the dimension of a local ring in two more ways, and Chapter 13 replaces the search of @alg:nlst-certificate by Gröbner bases.

In Mathlib [@mathlib2026] an affine algebra is `Algebra.FiniteType`, and @thm:nlst-zariski is `finite_of_finite_type_of_isJacobsonRing`, for any Jacobson ring as the base. Part 1 of @thm:nlst-weak is `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton`, and @thm:nlst-strong is `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`. @prop:nlst-finite-field-normalization is `exists_finite_inj_algHom_of_fg`. The transcendence degree is `Algebra.trdeg`, and a Jacobson ring is `IsJacobsonRing`. The linear changes of variables in @thm:nlst-noether-normalization, and @thm:nlst-dimension, @prop:nlst-catenary and @prop:nlst-z-residue as they stand here, are new to the library.

## Other books

[@atiyahmacdonald1969] proves Zariski's lemma in the text, and leaves normalization and the strong form to the exercises. The chapter "Integral Dependence and the Nullstellensatz" of [@eisenbud1995] works with Jacobson rings from the start. [@matsumura1986] treats the theorem together with the dimension of affine algebras.
