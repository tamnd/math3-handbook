---
title: Notes
---

## History

Gauss found a fast transform long before there were computers. His Latin treatise on interpolation by sums of cosines and sines splits a set of equally spaced values into smaller sets and joins the results. It was written about 1805 and printed only in 1866, in his collected works [@gauss1866]. [@heideman1984] describes the text and the later work that came close to it. Cooley and Tukey published their paper of five pages in 1965 [@cooley1965].

Dirichlet proved his theorem on primes in progressions in 1837 [@dirichlet1837]. He wrote the characters by means of roots of unity, without the general notion of a group. Walsh introduced in 1923 a complete orthonormal system of functions on an interval with the values $1$ and $-1$ only [@walsh1923].

## Where it goes

Chapter 10 puts the circle, the line, the integers and the finite groups into one theory, Pontryagin duality. Chapter 11 returns to $\mathbb{Z}/N\mathbb{Z}$ and shows that a function and its transform cannot both have few nonzero values. The volume T2 uses Dirichlet characters for the primes, and the volume C6 uses the fast transform for differential equations.

## Other books

[@steinshakarchi2003a, Chapters 7 and 8] treats finite abelian groups, and then proves Dirichlet's theorem in full. [@levin2017] is a book on mixing times, and [@higham2002, Chapter 24] studies the rounding errors of the fast transform.

Mathlib has characters of a finite abelian group as `AddChar G ℂ`, and those of $\mathbb{Z}/N\mathbb{Z}$ as `AddChar.zmod` [@mathlib2026]. @thm:fagr-orthogonality is `AddChar.wInner_cWeight_eq_boole`, the sum over the characters in @eq:fagr-dual-orthogonality is `AddChar.sum_apply_eq_ite`, and the basis of characters is `AddChar.complexBasis`. The transform on $\mathbb{Z}/N\mathbb{Z}$ is `ZMod.dft`, a plain sum by `ZMod.dft_apply`, with the inversion `ZMod.invDFT_apply`. @thm:fagr-double-dual is `AddChar.doubleDualEquiv`. Dirichlet characters are `DirichletCharacter`, and Dirichlet's theorem is `Nat.infinite_setOfPred_prime_and_eq_mod`. We found no fast transform and no Walsh-Hadamard transform in Mathlib. A Lean module for this chapter would be `Math3/N8/Ch09FiniteAbelianGroups.lean`.
