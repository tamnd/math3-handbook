---
title: Euclidean domains, principal ideal domains and unique factorization domains
---

In the integers, $6 = 2 \cdot 3$, and no other factorization into primes exists. Now work in the ring $\mathbb{Z}[\sqrt{-5}]$ of the numbers $a + b\sqrt{-5}$ with integers $a$ and $b$. There $6$ has a second factorization,
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
None of the four factors splits further, and no factor on the left is a unit times a factor on the right (@fig:ufd-opening). So factorization into pieces that do not split is not unique in this ring.

::: figure fig:ufd-opening {fig=a4-ufd-opening width=0.9}
The two factor trees of $6$ in $\mathbb{Z}[\sqrt{-5}]$. Left: $6 = 2 \cdot 3$. Right: $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Under each leaf is its norm $a^2 + 5b^2$. The norms are 4, 9, 6 and 6, and no element of the ring has norm 2 or 3, so no leaf splits.
:::

This chapter asks which domains behave like $\mathbb{Z}$. It first separates two properties that agree in $\mathbb{Z}$: an irreducible element cannot be split, and a prime element divides one factor of each product that it divides. Then it builds a chain of conditions, each one weaker than the one before. A Euclidean domain has division with remainder. A principal ideal domain has only principal ideals. A unique factorization domain has unique factorization into irreducible elements. Each condition implies the next, and the proofs are the proofs of F1 for the integers, written for ideals.

The Gaussian integers $\mathbb{Z}[i]$ are the main example. They have division with remainder, so they have unique factorization. The primes of $\mathbb{Z}[i]$ answer an old question: which primes are sums of two squares? A Go package computes gcds and factorizations in $\mathbb{Z}[i]$. The chapter ends with rings where factorization fails, and with the ideals that Kummer and Dedekind invented to repair it.

## Goals

After this chapter you can:

- translate divisibility into the inclusion of principal ideals, and decide when two elements are associates;
- tell irreducible elements from prime elements, and show that 2 is irreducible but not prime in $\mathbb{Z}[\sqrt{-5}]$;
- divide with remainder in $\mathbb{Z}[i]$, and run the extended Euclidean algorithm there;
- prove that a Euclidean domain is a principal ideal domain, and that a principal ideal domain is a unique factorization domain;
- find the primes of $\mathbb{Z}[i]$, factor a Gaussian integer, and decide which primes are sums of two squares;
- show that factorization fails in $\mathbb{Z}[\sqrt{-5}]$, $\mathbb{Z}[\sqrt{-3}]$ and the ring of polynomials with no term in $x$.

## Prerequisites

From Chapter 3 you need [[integral-domain|domains]], the [[quadratic-integer-ring|quadratic integer rings]] $\mathbb{Z}[\sqrt d]$ and their [[ring-norm|norm]]. From Chapters 1 and 2 you need [[ring-unit|units]], [[ideal|ideals]], [[principal-ideal|principal ideals]], [[prime-ideal|prime ideals]] and [[maximal-ideal|maximal ideals]]. From F1 you need [[divides|divisibility]], the [[greatest-common-divisor|greatest common divisor]], the [[euclidean-algorithm|Euclidean algorithm]], [[bezout-identity|Bézout's identity]], [[euclid-lemma|Euclid's lemma]] and the [[prime-factorization|factorization into primes]] (Chapters 8 and 9). From A2, Chapter 5 you need [[irreducible-polynomial|irreducible polynomials]] and unique factorization in $F[x]$.
