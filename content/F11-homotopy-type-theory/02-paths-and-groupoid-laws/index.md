---
title: Paths, transport and the groupoid laws
---

A path in a type has an inverse, two paths with a common end have a composite, and every function moves paths to paths. None of these laws is an axiom. Each one comes from path induction, and each one holds up to a path one level higher. This chapter works out that algebra, which all later chapters use.

::: figure fig:pths-square {fig=f11-pths-square width=0.85}
Left: in a plane with a hole, a loop that runs twice around the hole, and the path that stands still at its base point. No deformation in the plane with the hole takes one to the other. Right: a square of paths from $a$ to $d$. The two ways around are paths, and the filling $\alpha$ is a path between them.
:::

## Goals

After this chapter you can:

- compose and invert paths, prove the groupoid laws and the pentagon by path induction, and say which law holds by definition and which holds by a path;
- use $\mathrm{ap}$, $\mathrm{apd}$, homotopies and naturality, and compute transport in the common families;
- describe the paths in a type of pairs by a bi-invertible map;
- define loop spaces of pointed types, the two whiskerings and the two horizontal composites, and prove that the second loop space is commutative;
- compute identity types of sums and of the natural numbers with the encode-decode method;
- compute components and loop groups of an action groupoid of a finite group, as a model in sets.

## Prerequisites

You need the identity type with path induction and based path induction (@sec:mltt-identity, @thm:mltt-based-induction), and the operations on paths of F7 (@prop:idty-symm, @prop:idty-trans, @thm:idty-groupoid, @prop:idty-ap, @def:idty-transport, @prop:idty-transport). You need $\Sigma$-types and their eliminator (@sec:mltt-pi-sigma), the types $\mathbf{0}$, $\mathbf{1}$, $A + B$ and $\mathbb{N}$ (@def:mltt-finite-types, @sec:mltt-data), and families defined by recursion into a universe (@sec:mltt-universes). An equivalence is a bi-invertible map (@def:idty-equivalence). @sec:pths-groupoid-models uses group actions, orbits and stabilizers (@thm:act-orbit-stabilizer).
