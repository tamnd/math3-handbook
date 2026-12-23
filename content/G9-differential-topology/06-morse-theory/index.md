---
title: Morse theory
---

A ring stands upright on a table in an empty tank. Water flows in slowly, and at each moment you look only at the part of the ring that is under water. For most of the time this part grows without a change of its shape. At four moments, and at no others, something happens to it, as in @fig:mrse-opening. How much of a manifold can you know from such a list of moments?

::: figure fig:mrse-opening {fig=g9-mrse-opening width=1.0}
A torus at five levels of the water, with the four critical points of the height. The part under water is a disc, then an annulus, then a torus with a hole, and at last the whole torus. In (c) the level curve has a double point. The hollow points lie on the side that we do not see.
:::

This chapter answers the question for a function on any manifold whose critical points are nondegenerate. Between the critical values the shape stays, and at a critical point one cell is attached. So a list of critical points gives a cell complex, bounds for the homology, and in some cases the homology itself.

## Goals

After this chapter you can:

- find the critical points of a function on a manifold, decide whether they are nondegenerate, and compute their indices;
- change a function a little so that it becomes a Morse function with different critical values;
- compare two sublevel manifolds with the flow of a gradient-like field;
- describe the change at a critical point as the attachment of a cell, and build a finite cell complex from a Morse function;
- use the Morse inequalities in both directions: to bound the homology, and to bound the number of critical points;
- compute the homology of projective spaces, of $SO(3)$ and of sphere bundles from one function;
- replace a function on a grid by a discrete gradient and compute the homology from the critical cells.

## Prerequisites

From Chapter 1 you need Sard's theorem (@thm:msrd-morse-sard), sublevel sets (@prop:msrd-sublevel) and the closed embedding of a manifold (@thm:msrd-whitney). From Chapter 5 you need the collar of a boundary (@thm:tubn-collar), the gluing of manifolds (@prop:tubn-gluing) and the double (@def:tubn-double). From G4 you need flows (@thm:vff-fundamental-flows), [[smooth-partition-of-unity|partitions of unity]] and [[exhaustion-function|exhaustion functions]]. From G5 you need [[cell-attachment|attached cells]], [[cw-complex|CW complexes]] with [[cellular-approximation-theorem|cellular approximation]] (@thm:cell-approximation), and cellular homology (@thm:cell-cellular-singular). The law of inertia for quadratic forms is @thm:form-sylvester.
