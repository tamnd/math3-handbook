---
title: Tubular neighbourhoods
---

Cut a paper strip and join its ends. With one half turn you get a Möbius band, without it an annulus. @fig:tubn-opening shows both, with the middle curve. Now read the pictures in the other direction: take a curve in a surface, and look only at a thin strip around it. What does the strip know about the surface, can you slide it to another place, and what can you build if you cut along its edge and glue again?

::: figure fig:tubn-opening {fig=g9-tubn-opening width=0.95}
Two strips around a closed curve. (a) An annulus. Its edge consists of two circles. (b) A Möbius band. Its edge is one circle, which goes round twice.
:::

This chapter makes the tools for cutting and gluing. A submanifold has a neighbourhood that is a copy of its normal bundle. A motion of a compact submanifold extends to a motion of the whole manifold. So a tube, a collar and an embedded disc are each unique up to such a motion. For this reason glued manifolds, doubles and connected sums are well defined.

## Goals

After this chapter you can:

- find a tube around a submanifold, and write a submanifold with trivial normal bundle as a level set;
- extend an isotopy to the whole manifold, and use this to prove that two submanifolds have diffeomorphic complements;
- glue two manifolds along their boundaries, and decide which gluing maps give the same result;
- compute the homology of a connected sum, and say when the orientations of the pieces matter;
- round a corner of a product of two manifolds with boundary;
- prove that a proper submersion is a fibre bundle, and find the reason if a given submersion is not;
- compute the largest radius of a tube from curvatures and bottlenecks, and bound it with a program.

## Prerequisites

From Chapter 1 you need Whitney's embedding theorem (@thm:msrd-whitney). From Chapter 2 you need the retraction onto a submanifold (@lem:trnv-retraction) and the tube of a compact submanifold (@lem:trnv-compact-tube), and from Chapter 3 one-sided curves (@prop:mint-one-sided). From G4 you need the [[normal-bundle|normal bundle]] and the [[tubular-neighbourhood|tubes]] in $\mathbb{R}^N$ (@thm:vbd-tubular), the [[flow-of-vector-field|flow]] of a vector field (@thm:vff-fundamental-flows) and [[smooth-partition-of-unity|partitions of unity]] (@thm:pou-partition-exists). From G5 you need [[homology-group|homology groups]] with the sequence of Mayer and Vietoris (@thm:exc-mayer-vietoris) and the [[connected-sum|connected sum]] of surfaces. Two exercises use the theorem of Poincaré and Hopf and linking numbers from Chapter 4.
