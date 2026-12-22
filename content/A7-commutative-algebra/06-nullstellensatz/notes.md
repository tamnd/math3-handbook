---
title: Notes
---

## History

Hilbert proved the theorem of zeros in 1893, in a paper on invariants [@hilbert1893]. He stated it for homogeneous polynomials, and he proved it by eliminating the variables one after another with resultants. @exr:nlst-hilbert is an affine version of this argument. The same paper contains a homogeneous form of Noether normalization. The theorem served him to find generators of rings of invariants. [@stevens2023] follows this proof and the others from the early years in detail.

Rabinowitsch derived the strong form from the weak one in a paper that takes thirteen lines [@rabinowitsch1930]. Noether used normalization in her study of the invariants of finite groups in characteristic $p$ [@noether1926]. In 1947 Zariski gave the proof that rests on his lemma about fields [@zariski1947b], and most modern proofs are variations of it. In 1951 Krull [@krull1951] and Goldman [@goldman1951], independently of each other, studied the rings in which every prime is an intersection of maximal ideals, and proved @prop:nlst-jacobson. Krull named these rings after Jacobson, while Goldman called them Hilbert rings. The survey [@goelpatilverma2018] presents this circle of theorems, with the proof of @exr:nlst-uncountable.

Hermann's paper of 1926 asked for methods that end after a bounded number of steps, and it gave the first bound for the degrees in a certificate [@hermann1926]. The bound of Kollár [@kollar1988] is much smaller. The biography [@reid1970] tells the story of Hilbert and his times.

## Where it goes

Chapter 7 studies the height of a prime by the number of equations that define it, and proves $\dim A[x] = \dim A + 1$ for every Noetherian ring $A$. Chapter 9 measures the dimension of a Noetherian local ring in two more ways. Chapter 13 replaces the search of @alg:nlst-certificate by Gröbner bases. Algebraic geometry starts from @prop:nlst-varieties, and replaces the variety $X$ by the spectrum of $k[X]$, which makes sense for every ring.

In Mathlib [@mathlib2026] an affine algebra is `Algebra.FiniteType`. @thm:nlst-zariski is `finite_of_finite_type_of_isJacobsonRing`, stated for a field that is of finite type over any Jacobson ring. The sets $V(J)$ and $I(X)$ are `MvPolynomial.zeroLocus` and `MvPolynomial.vanishingIdeal`. Part 1 of @thm:nlst-weak is `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton`, and @thm:nlst-strong is `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`. For a prime ideal there is also `MvPolynomial.IsPrime.vanishingIdeal_zeroLocus`. @prop:nlst-finite-field-normalization is `exists_finite_inj_algHom_of_fg`, with `exists_integral_inj_algHom_of_fg` for the integral form. The transcendence degree is `Algebra.trdeg`. The dimension of a polynomial ring is `MvPolynomial.ringKrullDim_of_isNoetherianRing`. A Jacobson ring is `IsJacobsonRing`, and `isJacobsonRing_iff_prime_eq` is the definition of this chapter. @eq:nlst-jacobson is `Ideal.radical_eq_jacobson`. Part 1 of @prop:nlst-jacobson is `isJacobsonRing_of_finiteType`. The fact that dimension $0$ means a finite algebra is `Module.finite_iff_krullDimLE_zero`. The linear changes of variables in @thm:nlst-noether-normalization, and @thm:nlst-dimension, @prop:nlst-catenary and @prop:nlst-z-residue as they stand here, are new to the library.

## Other books

[@atiyahmacdonald1969] proves Zariski's lemma in the text, and leaves normalization and the strong form to the exercises. The chapter "Integral Dependence and the Nullstellensatz" of [@eisenbud1995] works with Jacobson rings from the start. [@matsumura1986] treats the theorem together with the dimension of affine algebras.
