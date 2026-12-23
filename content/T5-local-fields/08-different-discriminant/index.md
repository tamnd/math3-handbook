---
title: The different and the discriminant
---

The discriminant of a number field is one whole number. It tells which primes are ramified, and it measures how large the ring of integers is. For the field $\mathbb{Q}(\sqrt[3]{10})$ it is $-300 = -2^2 \cdot 3 \cdot 5^2$. The three prime powers in this number come from three local fields, as @fig:ldif-opening shows. If we know the extensions of $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$ that belong to the field, we know the number, and we need no integral basis.

::: figure fig:ldif-opening {fig=t5-ldif-opening width=0.95}
The discriminant $-2700$ of the polynomial $x^3 - 10$ and the discriminant $-300$ of the field $\mathbb{Q}(\sqrt[3]{10})$. Each square is one prime factor. The two factors $3$ that are missing in the field come from the fact that $x^3 - 10$ is reducible over $\mathbb{Q}_3$.
:::

The local number behind each prime power is the exponent of the different. The different is an ideal of the larger field, and it asks how large a set can be if all its traces are integral. In T2 it was defined for number fields. Here we compute it for a complete field, and there the computation is easy: one derivative is enough. For a Galois extension the exponent is a sum over the ramification groups of Chapter 7. This is a formula of Hilbert.

The last two sections go back to number fields. We find the discriminant of $\mathbb{Q}(\sqrt[p]m)$ for each odd prime $p$. Then we show that there are only finitely many number fields of a given degree that are unramified outside a given finite set of primes, and we list the cubic fields for the set $\{2, 3\}$.

## Goals

After this chapter you can:

- compute the different and the discriminant of an extension of a local field from a derivative;
- use Hilbert's formula, also for a field that is not Galois;
- say which exponents are possible for given $e$ and $p$;
- find the discriminant of a number field prime by prime;
- compute the discriminant of a pure field of prime degree without a list of integers;
- prove that a ramification condition leaves finitely many fields of each degree.

## Prerequisites

From T2 you need the different of a number field and its norm (@def:ramk-different, @thm:ramk-different-norm), and Hermite's theorem (@thm:geon-hermite). From Chapter 5 you need the basis of $\mathcal{O}_L$ (@thm:lext-ef) and the places of a number field over $p$ (@thm:lext-tensor, @cor:lext-local-norm). From Chapter 6 you need Eisenstein polynomials (@thm:lunr-eisenstein) and the largest unramified part of an extension (@cor:lunr-inertia-field). Section 4 uses the ramification groups and the upper numbering of Chapter 7.

In Sections 2 to 5 $K$ is a complete field with a discrete valuation, $\pi$ is a uniformizer and $k$ the residue field. $L/K$ is a finite separable extension of degree $n$ with the residue field $\ell$ and a uniformizer $\Pi$. We write $e = e(L/K)$ and $f = f(L/K)$. The valuations $v_K$ and $v_L$ have the value group $\mathbb{Z}$, and we use $v_L$ also for the elements of $\bar K$.
