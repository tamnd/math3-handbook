---
title: Finiteness of the class group
---

How far can a ring of integers be from unique factorization? Chapter 3 measured the distance with the class group $\operatorname{Cl}(K)$. Its order is $1$ exactly when every ideal of $\mathcal{O}_K$ is principal, and then elements factor in one way. Chapter 5 found a small element in each ideal. This chapter combines the two results, and it shows that the class group is always finite. Its order is the class number. @fig:fcls-opening shows it for the quadratic fields $\mathbb{Q}(\sqrt d)$ with $\lvert d \rvert \leq 200$.

::: figure fig:fcls-opening {fig=t2-fcls-opening width=0.8}
The class number $h$ of $\mathbb{Q}(\sqrt d)$ for the squarefree $d$ with $\lvert d \rvert \leq 200$. The bars below the axis are the imaginary fields, $d < 0$, and the bars above it are the real fields, $d > 0$. The largest value is $h = 20$ at $d = -194$. For $d > 0$ the values are $1$, $2$, $3$ and $4$ only.
:::

The proof gives more than a bound. It gives a finite list of prime ideals that generate the class group, and elements of small norm give the relations among them. With this method we compute class groups by hand, and we turn it into an algorithm with the Smith normal form. Then we use the finiteness. It solves the equations $x^2 + d = y^3$ for many $d$ at once. It makes every ideal principal after we invert finitely many primes, or after we pass to a larger field. A second proof, due to Hurwitz, uses no volumes at all.

## Goals

After this chapter you can:

- prove that the class group of a number field is finite, and say which ideals represent its classes;
- compute the class group of a small field by hand, with the relations and with a proof that no class is missed;
- set up a relation matrix, read a group from its Smith normal form, and say what a search for relations proves;
- solve $x^2 + d = y^3$ when $3$ does not divide the class number of $\mathbb{Q}(\sqrt{-d})$;
- make a ring of integers into a principal ideal domain by inverting finitely many primes;
- prove the finiteness a second time with Hurwitz's division lemma, and compare its bound with the Minkowski bound.

## Prerequisites

From Chapter 3 you need the [[ideal-class-group|class group]] $\operatorname{Cl}(K)$, the [[norm-of-ideal|norm of an ideal]] and the [[hermite-normal-form-ideal|Hermite normal form of an ideal]]. From Chapter 4 you need the factorization of $p\mathcal{O}_K$ for a prime number $p$, and from Chapter 5 the [[minkowski-bound|Minkowski bound]] $M_K$ of @eq:geon-mk with @thm:geon-small-element. From A3 or A4 you need the [[smith-normal-form|Smith normal form]] of an integer matrix (Chapter 8 of A3, Chapter 9 of A4). From A7, Chapter 10, you need [[dedekind-domain|Dedekind domains]], and from A7, Chapter 2, the [[ring-localization|localization of a ring]].
