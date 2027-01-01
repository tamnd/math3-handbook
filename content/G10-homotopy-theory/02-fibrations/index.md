---
title: Fibrations and the long exact sequence
---

A covering map lifts every homotopy, and Chapter 1 used this to compute the higher homotopy groups of a covering space. This chapter asks for the lifting property and allows fibres that are not discrete. A map with this property is a fibration. Its fibre $F$, its total space $E$ and its base $B$ fit into a long exact sequence $\cdots \to \pi_n(F) \to \pi_n(E) \to \pi_n(B) \to \pi_{n-1}(F) \to \cdots$. The Hopf map $\eta \colon S^3 \to S^2$ is the first example. Its fibres are circles, and the sequence gives $\pi_2(S^2) \cong \mathbb{Z}$ and $\pi_3(S^2) \cong \pi_3(S^3)$. @fig:fibr-hopf-tori shows how the circles fill $S^3$.

::: figure fig:fibr-hopf-tori {fig=g10-fibr-hopf-tori width=0.8}
Fibres of the Hopf map $\eta$, drawn in $\mathbb{R}^3$ by the stereographic projection from the point $(0, -i)$ of $S^3$, as in @fig:hhgp-opening-fibres. The points $[z : w]$ with $|z|^2 = c$ form a circle of latitude on $S^2$, and their fibres fill a torus. The figure shows the tori for three values of $c$, one inside the other, and some fibres on each torus. Each fibre goes once around the torus in each direction.
:::

Section 2.1 states the question with the Hopf map. Section 2.2 defines Hurewicz and Serre fibrations and proves that fibre bundles are Serre fibrations. Section 2.3 proves the long exact sequence of a Serre fibration. Section 2.4 builds the Hopf bundles over the complex and the quaternionic projective spaces and over $S^8$. It also builds the bundles of the groups $SO(n)$, $U(n)$ and $SU(n)$ and of the Stiefel manifolds. Section 2.5 turns each map into a fibration, up to homotopy equivalence, and defines the homotopy fibre. Section 2.6 moves the fibres along paths and gives the action of $\pi_1$ of the base on the fibre. Section 2.7 builds the dual theory of cofibrations, mapping cones and the Puppe sequence, and Section 2.8 builds the fibre sequence and fixes the sign of the connecting map. Section 2.9 computes the classical groups in degrees up to three, with a Go program that fills in exact sequences.

## Goals

After this chapter you can:

- define Hurewicz and Serre fibrations and fibre bundles, and prove that a fibre bundle is a Serre fibration;
- prove the long exact sequence of a Serre fibration and use it with maps of fibrations;
- compute homotopy groups with the Hopf bundles, the bundles $SO(n) \to SO(n + 1) \to S^n$ and their complex and quaternionic forms, and the Stiefel manifolds;
- replace a map by a fibration, and compare the fibre of a fibration with its homotopy fibre;
- move fibres along paths, show that pullbacks along homotopic maps are fibre homotopy equivalent, and compute the action of $\pi_1$ of the base on the fibre;
- build the Puppe sequence of a map and the fibre sequence of a map, and use the exact sequences of homotopy classes that they give;
- compute $\pi_i$ of $SO(n)$, $U(n)$, $SU(n)$ and $Sp(n)$ for $i \le 3$, with their stable ranges, and fill in exact sequences with the Go package `fibrations`.

## Prerequisites

From Chapter 1 you need the homotopy groups (@def:hhgp-homotopy-group, @lem:hhgp-cube-sphere), the change of base point (@prop:hhgp-change-basepoint), and the groups of products and coverings (@prop:hhgp-product, @prop:hhgp-covering). You also need the relative groups with the sequence of a pair (@def:hhgp-relative, @prop:hhgp-compression-criterion, @thm:hhgp-pair-sequence), and loop spaces, reduced suspensions and H-spaces (@thm:hhgp-suspension-loop, @cor:hhgp-loop-shift, @cor:hhgp-h-space-sum). From G5 you need [[covering-space|covering spaces]] with the lifting of homotopies (@thm:covr-homotopy-lifting, @prop:covr-so3). You also need [[cw-complex|CW complexes]] (@thm:cw-compact-finite, @prop:cw-projective, @prop:cw-quotient-contractible), the [[homotopy-extension-property|homotopy extension property]] and the [[mapping-cylinder|mapping cylinder]] (@def:htpy-hep, @thm:cw-hep, @thm:htpy-mapping-cylinder), and the [[sphere-map-degree|degree]] of a map of spheres (@thm:cell-degree-properties). From G1 you need [[quotient-topology|quotient spaces]] (@thm:spq-quotient-universal), the pasting lemma (@thm:tmap-pasting), compact spaces (@thm:tcpt-image, @thm:tcpt-homeomorphism), and the [[compact-open-topology|compact-open topology]] with the exponential law (@def:fsp-compact-open, @thm:fsp-exponential-law, @thm:fsp-evaluation). Section 2.9 uses the structure of finitely generated abelian groups from A3 (@thm:fab-structure, @def:fab-rank).
