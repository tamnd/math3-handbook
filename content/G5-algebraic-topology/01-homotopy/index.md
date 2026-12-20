---
title: Homotopy and homotopy equivalence
---

An old joke says that a topologist cannot tell a coffee cup from a doughnut. The cup is a solid with one hole, the hole of its handle. Make it of soft clay, push the bowl down into the handle, and the cup becomes a solid ring. @fig:htpy-opening shows four stages. The joke is about homeomorphism, but this chapter asks a weaker question. We allow the space to be squeezed and thickened as well as bent, and then many more spaces become alike. A solid ring shrinks onto the circle at its core, and a disc shrinks to its centre. Two spaces that agree up to this kind of deformation have the same homotopy type.

::: figure fig:htpy-opening {fig=g5-htpy-opening width=0.95}
A coffee cup deformed into a doughnut in four stages, seen in a vertical cut. (a) The cup, with the bowl and the handle. (b) The bowl is lower and wider. (c) The bowl is now a flat disc beside the handle. (d) The disc has gone into the handle, and the solid is a ring. Each stage is homeomorphic to the next, and the ring shrinks onto the circle drawn in its core.
:::

The question for this chapter is how to decide whether two spaces have the same homotopy type, and how to see that they do not. Section 1.1 states the question for the capital letters and recalls the six spaces that run through the volume. Sections 1.2 to 1.5 build the tools: homotopy classes of maps, homotopy equivalences, deformation retractions, cylinders and cones. Section 1.6 turns the collapse of a contractible subspace into a homotopy equivalence, and with it a graph becomes a wedge of circles. Section 1.7 treats finite spaces, where a short program decides the question.

## Goals

After this chapter you can:

- write homotopies and deformation retractions with formulas, and check their continuity on quotient spaces;
- decide the homotopy type of the capital letters, the punctured plane, the Möbius band, the punctured torus and a finite graph;
- use mapping cylinders, cones and suspensions, and the homotopy extension property;
- reduce a finite $T_0$ space to its core by hand and with the Go package `finitespace`, and decide whether two finite spaces have the same homotopy type.

## Prerequisites

From G1 you need [[quotient-topology|quotient spaces]] and the test for maps out of a quotient (@thm:spq-quotient-universal, @prop:spq-closed-surjection), [[wedge-sum|wedge sums]] and [[adjunction-space|adjunction spaces]] (@def:spq-wedge, @def:spq-adjunction), and the circle and the spheres (@prop:spq-circle, @prop:tcpt-sphere). You also need [[top-compact-space|compact]] spaces, [[hausdorff-space|Hausdorff spaces]] and the tube lemma (@thm:tcpt-homeomorphism, @thm:tcpt-tube), path-connected spaces, [[path-component|path components]] and the comb space (@def:tcon-path-connected, @def:tcon-path-component, @prop:tcon-comb), and [[homotopy|homotopies]] with the exponential law (@def:fsp-homotopy, @thm:fsp-exponential-law). Section 1.7 uses [[t0-space|$T_0$ spaces]] (@def:sax-t0) and the [[partial-order|partial orders]] and [[hasse-diagram|Hasse diagrams]] of F1. From N3 you need paths (@def:mcon-path) and the Lebesgue number lemma (@thm:cpt-lebesgue-number).
