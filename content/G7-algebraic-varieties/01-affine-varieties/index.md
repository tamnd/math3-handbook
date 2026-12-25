---
title: Affine varieties and the Nullstellensatz in geometry
---

The curve $y^2 = x^3 + x^2$ crosses itself at the origin (@fig:avar-opening). Put the picture away and keep one thing: the polynomials in $x$ and $y$, as functions on the curve. You no longer see any point. What do you still know about the curve? Can you find its points again, count its pieces, and tell that it crosses itself?

::: figure fig:avar-opening {fig=g7-avar-opening width=0.8}
The real points of the curve $y^2 = x^3 + x^2$, drawn by the map $t \mapsto (t^2 - 1, \, t^3 - t)$. The number beside each dot is its value of $t$. The two values $t = 1$ and $t = -1$ give the same point, the origin.
:::

Over an algebraically closed field the answer is that you know everything. The points of a variety are the maximal ideals of its ring of polynomial functions. Its closed subsets are the radical ideals, and its irreducible closed subsets are the prime ideals. A map between two varieties that is given by polynomials is the same thing as a homomorphism between their rings, in the other direction. The crossing is visible too: the ring of the curve is a subring of $k[t]$, and it is smaller than $k[t]$ since its functions cannot tell $t = 1$ from $t = -1$. The theorem behind this dictionary is the Nullstellensatz of A7. This chapter reads it as geometry.

## Goals

After this chapter you can:

- pass between a variety, its ideal and its coordinate ring;
- find closures in the Zariski topology, and prove identities on a dense open set;
- split a variety into its irreducible components, and a hypersurface by factoring its equation;
- compute the pullback of a polynomial map, and read from it whether the map is dominant or an isomorphism onto a closed subvariety;
- work with products and with principal open sets, and see $\mathrm{GL}_n$ and $\mathrm{SL}_n$ as affine varieties;
- find the equation of a curve given by polynomials in $t$, and count the points of a variety over $\mathbb{F}_p$ by a program.

## Prerequisites

From A7 you need the [[prime-spectrum|prime spectrum]], the [[zariski-topology|Zariski topology]], [[irreducible-space|irreducible spaces]] and [[irreducible-component|their components]] (Chapter 1) and the ring $A_f$ in which an element $f$ is inverted (Chapter 2). One example uses [[integral-extension|integral extensions]] (Chapter 5). From A7, Chapter 6 you need the [[hilbert-nullstellensatz|Nullstellensatz]] and the [[coordinate-ring|coordinate ring]]; both are stated again in @sec:avar-dictionary. From A4 you need [[affine-variety|affine varieties]] and [[noetherian-ring|Noetherian rings]] (Chapter 11), and [[unique-factorization-domain|unique factorization]] in [[multivariate-polynomial-ring|polynomial rings in several variables]] with Gauss's lemma (Chapter 5). From A5 you need the [[resultant|resultant]] (Chapter 2). From A6 you need the [[tensor-product-algebras|tensor product of two algebras]] (Chapter 5). From G1 you need [[topological-space|topologies]], bases, closures, continuous maps, subspaces, products and connected spaces (Chapters 1 to 4), and Hausdorff spaces (Section 5.2).
