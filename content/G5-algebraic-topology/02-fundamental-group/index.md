---
title: The fundamental group
---

Put a rubber band on the surface of a doughnut and let it slide, but keep it on the surface. A small band round a patch of the surface shrinks to a point. A band round the tube, the meridian, seems not to shrink, and a band that goes once round the hole, the longitude, seems not to turn into the meridian. @fig:fgrp-opening shows the three bands. This chapter turns these observations into theorems. It attaches to a space and a point a group, the fundamental group, whose elements are the loops at the point up to deformation. For the torus the group is $\mathbb{Z}^2$, and the meridian and the longitude are two generators of it.

::: figure fig:fgrp-opening {fig=g5-fgrp-opening width=0.95}
Three loops on the torus. (a) A small loop $c$ near the basepoint $x_0$ shrinks to the point $x_0$. (b) The meridian $a$ goes once round the tube. (c) The longitude $b$ goes once round the hole of the doughnut. Neither $a$ nor $b$ shrinks to a point on the surface, and $a$ does not deform into $b$.
:::

Section 2.1 states the question and recalls paths. Section 2.2 defines homotopy of paths with fixed ends, and Section 2.3 shows that the classes of loops form a group, which changes only up to isomorphism when the basepoint moves. Section 2.4 shows that maps induce homomorphisms, and that homotopy equivalent spaces have isomorphic groups. Section 2.5 computes the group of the circle by lifting loops to the real line, and with it the group of the torus. It ends with two programs that compute the degree of a polygon loop. Section 2.6 draws the first consequences. There is no retraction of the disc onto its boundary, and the Brouwer fixed point theorem holds in the plane. The fundamental theorem of algebra and the Borsuk-Ulam theorem for the sphere $S^2$ follow. Section 2.7 links the degree of a loop to the winding number of N2.

## Goals

After this chapter you can:

- write path homotopies with formulas and prove the group laws for loops by reparametrization;
- compute the fundamental groups of convex sets, the circle, the torus, the punctured plane and the spheres;
- use induced homomorphisms to show that a map does not exist, as for a retraction of the disc onto the circle;
- compute the degree of a polygon loop by angle steps and by signed crossings, by hand and with the Go package `winding`.

## Prerequisites

From Chapter 1 you need [[homotopy-rel|homotopies relative to a subspace]] (@def:htpy-rel), [[homotopy-equivalence|homotopy equivalences]] and [[contractible-space|contractible spaces]] (@def:htpy-equivalence, @def:htpy-contractible), [[topological-retraction|retractions]] (@def:htpy-retraction), and the straight line homotopy (@prop:htpy-convex). From G1 you need [[path-connected-space|path-connected spaces]] (@def:tcon-path-connected), the circle and the torus as quotients (@prop:spq-circle), [[product-topology|products]] (@thm:spq-product-universal) and [[topological-group|topological groups]] (@def:spq-topological-group). From N3 you need paths (@def:mcon-path) and the [[lebesgue-number|Lebesgue number]] lemma (@thm:cpt-lebesgue-number). From A3 you need [[group|groups]], [[group-homomorphism|homomorphisms]] and [[group-isomorphism|isomorphisms]]. Section 2.7 uses the winding number of N2, and it names the index of N5 and the degree of a circle map of N10.
