---
title: Higher homotopy groups
---

The fundamental group records the loops in a space up to deformation. A loop is a map of the circle $S^1$. This chapter puts the sphere $S^n$ in the place of the circle. The based maps $S^n \to X$ up to based homotopy form a group $\pi_n(X, x_0)$, and for $n \ge 2$ this group is abelian. The groups see things that homology does not see. The Hopf map $\eta \colon S^3 \to S^2$ is zero on all reduced homology groups, but it is not homotopic to a constant map, and so it gives a nonzero element of $\pi_3(S^2)$. Its fibres are circles. @fig:hhgp-opening-fibres shows two of them, and the two circles are linked.

::: figure fig:hhgp-opening-fibres {fig=g10-hhgp-hopf-fibres width=0.8}
Two fibres of the Hopf map $\eta$, drawn in $\mathbb{R}^3$ by the stereographic projection from the point $(0, -i)$ of $S^3$ (@eq:hhgp-stereo). The fibre over $[1 : 0]$ is the unit circle in the horizontal plane. The fibre over $[1 : 1]$ is a tilted circle. At each crossing a gap marks the strand behind, and the two circles link once.
:::

Section 1.1 states this question with the Hopf map. Section 1.2 defines the groups with maps of cubes and proves the group laws. Section 1.3 moves the base point along a path and gives the action of $\pi_1$ on $\pi_n$. Section 1.4 computes the groups of products and of covering spaces, and with them $\pi_n(S^1)$, $\pi_n(T^2)$ and $\pi_n(\mathbb{R}P^m)$ for $n \ge 2$. Section 1.5 builds the relative groups and the long exact sequence of a pair. Section 1.6 relates the groups of $X$ to the groups of its loop space and of its reduced suspension. Section 1.7 treats H-spaces, and Section 1.8 builds the Whitehead product and uses the Hopf invariant to show that $\pi_{2n-1}(S^n)$ is infinite for even $n$. Section 1.9 computes degrees and linking numbers with a short Go program.

## Goals

After this chapter you can:

- define $\pi_n(X, x_0)$ with maps of cubes and with based maps of spheres, and prove that it is a group, abelian for $n \ge 2$;
- move the base point along a path, compute the action of $\pi_1$ on $\pi_n$, and relate based and free homotopy classes;
- compute $\pi_n$ of products and of covering spaces, and use the long exact sequence of a pair;
- move between $\pi_{n+1}(X)$ and $\pi_n(\Omega X)$, and use H-spaces and the Eckmann-Hilton argument;
- build the Whitehead product, compute the Hopf invariant of $[\iota_n, \iota_n]$ and of the maps $(z, w) \mapsto [z^a : w^b]$, and find a summand $\mathbb{Z}$ of $\pi_{2n-1}(S^n)$ for even $n$;
- compute the degree of a simplicial map of spheres and the linking number of two closed curves with the Go package `degrees`.

## Prerequisites

From G5 you need the [[fundamental-group|fundamental group]] with the change of base point (@thm:fgrp-group, @thm:fgrp-basepoint, @prop:fgrp-path-laws), [[covering-space|covering spaces]] and the lifting of homotopies (@thm:covr-homotopy-lifting, @cor:covr-simply-connected-lift), and [[cw-complex|CW complexes]] with the [[homotopy-extension-property|homotopy extension property]] (@thm:cw-hep, @prop:cw-quotient-contractible). You also need cellular approximation for spheres (@cor:cell-spheres-homotopy) and the [[sphere-map-degree|degree]] of a map of spheres (@def:cell-degree, @thm:cell-degree-properties). You need the long exact sequence and excision in homology (@thm:exc-long-exact, @thm:exc-excision), and the [[cup-product|cup product]] with the [[hopf-invariant|Hopf invariant]] (@thm:cup-commutative, @thm:cup-kunneth, @def:cup-hopf-invariant, @thm:cup-hopf-map). From G1 you need [[quotient-topology|quotient spaces]] (@thm:spq-quotient-universal), the pasting lemma (@thm:tmap-pasting), and the [[compact-open-topology|compact-open topology]] with the exponential law (@def:fsp-compact-open, @thm:fsp-exponential-law, @thm:fsp-evaluation).
