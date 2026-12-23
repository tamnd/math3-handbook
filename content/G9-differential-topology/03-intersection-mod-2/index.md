---
title: Degree and intersection numbers mod 2
---

Draw two closed curves on a sheet of paper. If they never touch without a crossing, the number of crossings is even. Draw them on a torus, and one crossing is possible, as @fig:mint-opening shows. You can bend both curves on the torus as you like, and one crossing always stays. What does this parity know about the surface, and what is left of it in dimensions where nobody can draw?

::: figure fig:mint-opening {fig=g9-mint-opening width=1.0}
(a) Two closed curves in the plane with six crossings. (b) A meridian and a parallel of a torus, with one crossing. (c) The same torus as a square whose opposite sides are glued. The parallel, here bent, crosses the meridian three times.
:::

This chapter counts the points of a transverse intersection modulo 2. The count does not change when the maps move, so it can prove that something cannot be moved, filled or pulled apart. It needs no orientation, and it works in the Möbius band and in the projective plane too.

## Goals

After this chapter you can:

- compute the intersection number modulo 2 of a map with a submanifold, from any transverse picture;
- prove that a map does not extend, or that a space is not contractible, with an odd number;
- decide from one number whether a curve in a surface is one-sided, and count the common zeros of polynomials modulo 2;
- prove that a hypersurface cuts a simply connected manifold into exactly two parts;
- prove the theorem of Borsuk and Ulam by counting, and halve $n$ sets in $\mathbb{R}^n$ with one hyperplane;
- write an exact program that decides whether a point lies inside a triangle mesh.

## Prerequisites

From Chapter 2 you need the preimages of @thm:trnv-preimage-boundary, the approximation theorem with its corollary on smooth homotopies (@thm:trnv-whitney-approximation, @cor:trnv-smooth-homotopy), the transversality theorems (@thm:trnv-homotopy, @cor:trnv-fixed-boundary) and the tube of a compact submanifold (@lem:trnv-compact-tube). From G4 you need compact manifolds of dimension 1 (@prop:pou-one-manifolds), the [[mod-2-degree|degree modulo 2]] (@def:pou-mod2-degree) and [[vector-bundle|vector bundles]] (@def:vbd-vector-bundle). From G5 you need [[simply-connected-space|simply connected]] spaces and [[covering-space|covering spaces]] (@def:covr-covering).
