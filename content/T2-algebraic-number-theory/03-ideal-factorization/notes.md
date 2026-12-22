---
title: Notes
---

## History

Kummer worked with the integers built from a root of unity of prime order. In a paper of 1847 he added ideal prime factors where true ones are missing, defined them by the tests of divisibility that they satisfy, and proved that factorization into them is unique [@kummer1847]. His general proof of Fermat's last theorem for the regular primes appeared in 1850 [@kummer1850]. Edwards follows this path in the order of history, with a chapter on ideal factors and one on regular primes [@edwards1977].

Dedekind replaced the ideal numbers by sets of true numbers. His supplement of 1871 to Dirichlet's lectures introduces ideals for every field of algebraic numbers [@dedekind1871]. The memoir of 1877 explains the theory with the numbers $a + b\sqrt{-5}$ [@dedekind1877], and Stillwell translated it [@dedekind1996]. In 1882 Dedekind and Weber built the theory of algebraic functions of one variable with the same ideals [@dedekindweber1882]. This is one origin of the common theory in A7. Carlitz's characterization of the fields with at most two classes is from 1960 [@carlitz1960].

## Where it goes

Chapter 4 factors $p\mathcal{O}_K$ for each prime number $p$, and it says how the primes of $L$ lie over the primes of $K$. Chapter 6 proves that $\operatorname{Cl}(K)$ is finite for every $K$, computes it for many fields, and takes up the equations of @sec:idfn-equations again. Chapter 8 connects the classes of a quadratic field with binary quadratic forms, and explains the two rows of @fig:idfn-classes. Chapter 9 returns to Kummer's rings, and Chapter 10 counts ideals by their norms.

In Mathlib [@mathlib2026] the norm of an ideal is `Ideal.absNorm`. It is defined as a homomorphism of monoids, so @thm:idfn-norm-multiplicative is a part of the definition. @prop:idfn-norm-determinant is `Ideal.natAbs_det_basis_change`, @prop:idfn-norm-principal is `Ideal.absNorm_span_singleton`, and @prop:idfn-finite is `Ring.HasFiniteQuotients.finite_absNorm_le`. @exr:idfn-norm-inside is `Ideal.absNorm_mem`. The rule that containing is dividing is `Ideal.dvd_iff_le`. The class group is `ClassGroup`, and an ideal has the trivial class exactly when it is principal by `ClassGroup.mk0_eq_one_iff`. The norm of a fractional ideal is `FractionalIdeal.absNorm`.

## Other books

[@marcus2018, Chapter 3] treats prime decomposition in number rings with many exercises. [@stewarttall2015] goes from algebraic numbers to the class group and applies the theory to Fermat's last theorem. [@neukirch1999, Chapter I] is shorter. It proves the factorization for Dedekind domains and then treats norms and classes.
