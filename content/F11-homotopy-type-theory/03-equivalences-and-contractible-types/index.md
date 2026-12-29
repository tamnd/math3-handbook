---
title: Homotopies, equivalences and contractible types
---

Two shapes are the same for homotopy theory when maps go both ways and both composites can be deformed to the identity. In type theory a deformation is a homotopy, a family of paths. This chapter asks which data make a map of types an equivalence. It gives three answers and turns each one into the other two. On the way it studies contractible types, homotopy fibers of maps, families of maps and pullbacks. @fig:eqvt-letters shows the question in the plane: the capital letters fall into three groups by shape.

::: figure fig:eqvt-letters {fig=f11-eqvt-letters width=0.85}
The 26 capital letters drawn as lines, in three groups. The letters of the first group have no hole and shrink to a point. The letters of the second group have one hole and deform to a circle. The letter B has two holes. The program counts the holes of each letter as the number of independent cycles of its graph of lines.
:::

## Goals

After this chapter you can:

- compose homotopies with maps, and use the naturality of a homotopy to change one homotopy of an inverse so that a triangle law holds;
- prove that a type is contractible with a center and a contraction, and use retracts and Σ-types to get new contractible types;
- compute homotopy fibers, and move between bi-invertible maps, half adjoint equivalences and maps with contractible fibers, with the data that each step makes;
- prove that equivalences satisfy two out of three, act on $\Sigma$, $+$ and paths, and are detected on the fibers of a family of maps;
- find a path type with the fundamental theorem of identity types, and test whether a square of types is a homotopy pullback.

## Prerequisites

You need Chapter 2: [[path-concatenation]] with its laws (@def:pths-concatenation, @prop:pths-cancel), the laws of $\mathrm{ap}$ (@prop:pths-ap-laws), [[homotopy-of-functions|homotopies]] and their naturality (@def:pths-homotopy, @prop:pths-naturality, @cor:pths-homotopy-id), transport (@prop:pths-transport-laws, @thm:pths-transport-paths) and paths in Σ-types (@thm:pths-sigma-paths). From Chapter 1 you need based path induction (@thm:mltt-based-induction) and the path $h$ of @eq:mltt-h. From F7 you need the [[contractible-type]] and the [[bi-invertible-map]] (@def:idty-contractible, @def:idty-equivalence). This chapter uses no axiom. Function extensionality appears only as a named hypothesis (@sec:mltt-axioms).
