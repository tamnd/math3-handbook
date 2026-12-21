---
title: Prime ideals and the spectrum
---

A polynomial $f \in \mathbb{C}[x]$ is a function on the line $\mathbb{C}$, and its value at $a$ is the remainder of $f$ on division by $x - a$. An integer $n$ has a value at each prime $p$ in the same way, the residue $n \bmod p$ in $\mathbb{F}_p$. So $12$ vanishes at $2$ and at $3$, and at no other prime. A polynomial in $\mathbb{Z}[x]$ has values of both kinds at once. On what points does $\mathbb{Z}[x]$ live, and what shape do they form (@fig:prsp-opening)?

::: figure fig:prsp-opening {fig=a7-prsp-opening width=0.95}
Mumford's picture of $\operatorname{Spec}\mathbb{Z}[x]$. Over each prime $p$ of the bottom line stands the fibre $V(p)$, a copy of the line over $\mathbb{F}_p$. The curve $V(x^2 + 1)$ meets the fibre over $5$ in two points, the fibres over $3$ and $7$ in one point each, and the fibre over $2$ in one point where it is tangent.
:::

The answer of this chapter is the prime spectrum. Its points are the prime ideals of the ring, and each element of the ring has a value at each point, in a field that depends on the point. The elements that vanish at every point are the nilpotent elements. The sets of points where some elements vanish are the closed sets of a topology, the Zariski topology. Radical ideals match the closed sets, prime ideals match the irreducible closed sets, and the minimal primes match the irreducible components. The longest chains of irreducible closed sets measure the dimension. We find that $\mathbb{Z}$ has dimension $1$ and $\mathbb{Z}[x]$ dimension $2$, so that @fig:prsp-opening is a surface.

## Goals

After this chapter you can:

- list the primes of $\mathbb{Z}/n$, $k[x]$ and $\mathbb{Z}[x]$, and read ring elements as functions on the spectrum;
- prove that the nilradical is the intersection of the prime ideals, and compute the radical of an ideal;
- find the closed and basic open sets of a spectrum, and prove that it is quasi-compact;
- pass between radical ideals and closed sets, between prime ideals and irreducible closed sets, and between minimal primes and irreducible components;
- find the minimal primes of a monomial ideal, and the closed points of $\operatorname{Spec}\mathbb{Z}[x]$ on a curve;
- compute the Krull dimension and the heights of small rings, and prove that $\mathbb{Z}[x]$ has dimension $2$.

## Prerequisites

From A4 you need [[commutative-ring|commutative rings]], [[ideal|ideals]], [[nilpotent-element|nilpotent]] and [[idempotent-element|idempotent elements]] and [[ring-homomorphism|ring homomorphisms]] (Chapter 1). You need [[quotient-ring|quotient rings]] with the correspondence theorem, and [[prime-ideal|prime]] and [[maximal-ideal|maximal ideals]] (Chapter 2). You need [[principal-ideal-domain|principal ideal domains]] (Chapter 4), [[multivariate-polynomial-ring|polynomial rings in several variables]] and [[gauss-lemma|Gauss's lemma]] (Chapter 5). You need [[product-ring|products of rings]] with the [[ring-chinese-remainder|Chinese remainder theorem]] (Chapter 7), and [[noetherian-ring|Noetherian rings]] with [[affine-variety|affine varieties]] (Chapter 11). From A2, Chapter 1, you need [[zorns-lemma|Zorn's lemma]].
