---
title: Oriented intersection theory and the Poincaré-Hopf theorem
---

Comb a sphere, and somewhere the hair stands up. Draw arrows on a torus, and no such place is needed. Follow two closed loops of wire, and a formula with two integrals tells you how often one goes round the other. The answers are the whole numbers $2$, $0$ and, say, $-3$. Each one comes from crossings that carry a sign, as in @fig:oint-opening. Which manifolds have a field of arrows without a zero, and why does the number of the zeros, counted with signs, depend on the shape only?

::: figure fig:oint-opening {fig=g9-oint-opening width=0.9}
Each crossing of the directed curve $X$ with the directed line $Z$ has the sign $+1$ if $X$ goes from left to right, and $-1$ otherwise. (a) In the plane the sum is $0$. (b) On the torus, drawn as a square with glued sides, the bent curve has the sum $1 - 1 + 1 = 1$.
:::

This chapter counts with signs. The count of Chapter 3 was a parity, and with orientations it becomes an integer. That integer classifies the maps to a sphere, it computes the Euler characteristic from the zeros of a field, and it measures how two curves are linked.

## Goals

After this chapter you can:

- orient the preimage of a submanifold, and compute the sign that a boundary brings;
- compute an intersection number, a degree and a self-intersection from a transverse picture;
- decide whether two maps to a sphere are homotopic, and whether a map extends from a boundary;
- find the index of a zero of a vector field, and use the sum of the indices to compute $\chi(M)$ or to prove that a zero exists;
- turn an intersection number into an integral of a product of forms;
- count the fixed points of a map with signs, from its action on cohomology;
- compute a linking number in three ways: as a degree, from a bounding surface and from a diagram.

## Prerequisites

From Chapter 2 you need preimages with boundary (@thm:trnv-preimage-boundary), the transversality theorems (@thm:trnv-homotopy, @cor:trnv-fixed-boundary, @thm:trnv-parametric), smooth approximation (@thm:trnv-whitney-approximation) and the tube of a compact submanifold (@lem:trnv-compact-tube). From Chapter 3 you need the idea of the count modulo $2$ (@def:mint-intersection-number, @thm:mint-homotopy). From G4 you need [[orientation-of-manifold|orientations]] with the [[boundary-orientation|boundary orientation]] (@def:stk-boundary-orientation), Stokes' theorem (@thm:stk-stokes), [[de-rham-cohomology|de Rham cohomology]] with [[poincare-duality|Poincaré duality]] (@prop:drc-poincare-duality) and the [[degree-of-smooth-map|degree]] (@def:drc-degree). From G5 you need the [[fundamental-class|fundamental class]] (@thm:pdual-fundamental-class) and the [[lefschetz-number|Lefschetz number]] (@def:lef-number).
