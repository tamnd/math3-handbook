---
title: The Seifert-van Kampen theorem
---

Chapter 2 computed the fundamental group of the circle, of the spheres and of products. Most spaces of this volume are neither. The figure eight is two circles glued at a point, the torus is a square with glued edges (@fig:svk-opening), and the complement of a knot is space with a curve taken out. Each is glued from pieces whose groups we know. This chapter proves the Seifert-van Kampen theorem, which computes the group of a union from the groups of its pieces. It then finds the groups of the six running spaces, of all finite graphs, of the closed surfaces and of the trefoil knot.

::: figure fig:svk-opening {fig=g5-svk-opening width=0.9}
The figure eight $S^1 \vee S^1$ with the loops $a$ and $b$ at the point $x_0$. (a) The loop $a \cdot b$ runs round the left circle and then round the right circle. (b) The loop $b \cdot a$ runs the two circles in the other order. (c) The torus is the square with the word $a b a^{-1} b^{-1}$. In the torus the two loops are homotopic, across the square.
:::

The answers are groups given by generators and relations, the presentations of A3. Two loops on the figure eight do not commute, and the group of the figure eight is the free group on two letters. Attaching a disc to a space adds one relation, and every group is the fundamental group of a space of dimension 2.

Section 3.1 asks whether the two loops of the figure eight commute, and recalls free groups and presentations. Section 3.2 builds the free product and the amalgamated free product of groups. Section 3.3 states and proves the theorem. Section 3.4 applies it to graphs: the group of a connected graph is free, of rank $E - V + 1$. Section 3.5 attaches cells. Section 3.6 finds the groups of the surfaces from their words, tells them apart by their abelianizations, and computes the group of the trefoil. Section 3.7 states the theorem as a pushout, the language of F6.

## Goals

After this chapter you can:

- compute in free products and amalgamated free products, with reduced words and presentations;
- state the Seifert-van Kampen theorem for a cover by open sets, and check its hypotheses;
- find the fundamental group of a connected graph from a maximal tree;
- find the group of a space built from a graph by attaching discs, and in particular of each surface given by a word;
- tell groups apart by their abelianizations, by hand and with the Go package `freegroup`;
- compute the group of the complement of a circle and of the trefoil in $\mathbb{R}^3$.

## Prerequisites

From Chapter 2 you need the fundamental group and its induced homomorphisms (@def:fgrp-fundamental-group, @def:fgrp-induced), the change of basepoint (@thm:fgrp-basepoint) and homotopy invariance (@thm:fgrp-homotopy-invariance). You also need the group of the circle (@thm:fgrp-circle), of a product (@prop:fgrp-product) and of the spheres (@prop:fgrp-sphere). From Chapter 1 you need deformation retractions (@lem:htpy-deformation-equivalence), homotopies on quotients (@cor:htpy-quotient-homotopy) and the collapse of a contractible subspace (@thm:htpy-collapse). From A3 you need [[free-group|free groups]] and [[group-presentation|presentations]] (@def:pres-free-group, @def:pres-presentation, @thm:pres-dyck, @prop:pres-every-group), the abelianization (@prop:hom-abelianization), and the Smith form with the structure of finitely generated abelian groups (@thm:fab-smith, @thm:fab-structure). From G1 you need [[quotient-topology|quotient spaces]] (@thm:spq-quotient-universal), wedge sums and adjunction spaces (@def:spq-wedge, @def:spq-adjunction) and the gluing of polygons (@fig:spq-gluing-words). From N3 you need the Lebesgue number lemma (@thm:cpt-lebesgue-number), and from F3 Zorn's lemma (@thm:cho-zorn).
