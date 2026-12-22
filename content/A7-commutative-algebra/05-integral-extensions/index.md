---
title: Integral extensions, going up and going down
---

The number $\omega = (1 + \sqrt{-3})/2$ is not in $\mathbb{Z}[\sqrt{-3}]$, yet it behaves like an integer. It is a root of $x^2 - x + 1$, a monic polynomial with integer coefficients, as $\sqrt{-3}$ is a root of $x^2 + 3$. The ring $\mathbb{Z}[\omega]$ contains $\mathbb{Z}[\sqrt{-3}]$ with index $2$ (@fig:intx-opening). A4 showed that unique factorization fails in the smaller ring and holds in the larger one. Which numbers deserve to be called integers, and what do the primes of the larger ring look like over those of the smaller one?

::: figure fig:intx-opening {fig=a7-intx-opening width=0.6}
The lattice $\mathbb{Z}[\omega]$ in the complex plane, with $\omega = (1 + \sqrt{-3})/2$. The filled points form the sublattice $\mathbb{Z}[\sqrt{-3}]$ of index $2$. The hollow points, such as $\omega$ itself, are the numbers $a + b\omega$ with $b$ odd.
:::

The answer of this chapter is integrality. An element is integral over a ring when it is a root of a monic polynomial over that ring. The integral elements form a ring, and a domain is integrally closed when it already holds all the integral elements of its field of fractions. Over an integral extension the primes behave as they do for $\mathbb{Z} \subset \mathbb{Z}[i]$. Every prime has a prime above it, chains lift upward, and over an integrally closed base they lift downward too. So the two rings have the same dimension.

## Goals

After this chapter you can:

- decide whether an element is integral, by a monic polynomial or by a finite module, and use the determinant trick;
- find the integral closure of $\mathbb{Z}$ in a quadratic field $\mathbb{Q}(\sqrt d)$, and of $k[x^2, x^3]$ in $k(x)$;
- prove that a unique factorization domain is integrally closed, and that being integrally closed is a local property;
- state and prove lying over, going up, incomparability and going down, and deduce that an integral extension keeps the dimension;
- read the primes of $\mathbb{Z}[i]$ over $2$, $3$ and $5$ as an example of these theorems;
- prove that the integral closure in a finite separable extension is a finite module, by the trace form, and compute the discriminant of a quadratic ring.

## Prerequisites

From A4 you need [[quadratic-integer-ring|quadratic integer rings]] and the [[ring-norm|norm]] (Chapter 3), and [[unique-factorization-domain|unique factorization domains]] with the Gaussian primes (Chapter 4). You also need [[noetherian-module|Noetherian modules]] (A4, Chapter 11). From A4 you also need the existence of maximal ideals (Chapter 2), unique factorization in $k[x, y]$ (Chapter 5) and the Chinese remainder theorem (Chapter 7). The Smith normal form and submodules of free modules come from A4, Chapter 9. From A5 you need the [[element-minimal-polynomial|minimal polynomial]] and the [[field-trace|field trace]] (Chapter 1), and [[separable-extension|separable extensions]] with the [[primitive-element-theorem|primitive element theorem]] (Chapter 4). From A6 you need the Cayley-Hamilton theorem over a commutative ring, with the [[adjugate|adjugate]] behind it (Chapter 8), and that localization is exact (Chapter 7). From this book you need the [[prime-spectrum|spectrum]] and the [[krull-dimension|Krull dimension]] (Chapter 1), and the [[ring-localization|localization]] with [[local-property|local properties]] and [[ring-map-fibre|fibres]] (Chapter 2).
