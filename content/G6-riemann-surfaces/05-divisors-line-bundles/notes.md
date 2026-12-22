---
title: Notes
---

## History

Riemann asked in 1857 how many functions on a surface have at most simple poles at $m$ given points, and found a lower bound for the number of free constants [@riemann1857]. His student Roch determined the number in 1865 [@roch1865]. The word divisor comes from arithmetic. Dedekind and Weber built the theory in 1882 from the field of functions of a curve, without surfaces and limits [@dedekindweber1882]. Points become ideals or valuations there, as in @exr:divl-dedekind-weber, and the divisors of functions play the part of the factorizations of numbers. Brill and Noether treated the same theory in 1874 through groups of points cut out on a plane curve by other curves [@brillnoether1874]. Linear systems come from this geometric line. Weil gave an algebraic proof of the Riemann-Roch theorem in a letter to Hasse, printed in 1938 [@weil1938]. Serre brought sheaves to algebraic geometry in 1955 [@serre1955].

## Where it goes

Chapter 6 computes $l(D)$ up to a second term: $l(D) - l(K - D) = \deg D + 1 - g$, the Riemann-Roch theorem. Chapter 7 decides which divisors of degree $0$ are principal, with integrals of holomorphic differentials in the place of the sum on a torus. Chapter 8 uses $|n p|$ for large $n$ to embed every compact Riemann surface in a projective space.

In Mathlib [@mathlib2026] the divisor of a function on a subset of $\mathbb{C}$ is `MeromorphicOn.divisor`. Its values are the orders `meromorphicOrderAt`, and its type is `Function.locallyFinsuppWithin`, the functions whose support is locally finite. The rule @eq:divl-div-product is `MeromorphicOn.divisor_mul`, for functions of finite order at every point. We did not find divisors on a compact Riemann surface, their classes or the space $L(D)$ in it.

## Other books

Miranda [@miranda1995] computes divisors, linear systems and their maps on many examples. Forster [@forster1981] works with sheaves from the start, and proves in his Section 29 that every holomorphic line bundle has a meromorphic section. Griffiths and Harris [@griffithsharris1978] treat divisors, line bundles and curvature on complex manifolds of any dimension.
