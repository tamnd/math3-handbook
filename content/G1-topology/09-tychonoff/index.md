---
title: Tychonoff's theorem
---

Chapter 5 proved that a product of two compact spaces is compact, and so a product of finitely many. This chapter proves the same for any family of compact spaces, with any index set. The product $[0, 1]^J$ of copies of the unit interval, one for each element of a set $J$, is then compact. @fig:tych-opening shows a basic open set of this cube. It restricts finitely many coordinates and leaves all the others free.

::: figure fig:tych-opening {fig=g1-tych-opening width=0.9}
A basic open set of $[0, 1]^J$, with each coordinate drawn as a vertical interval. The set restricts the coordinates $j_1$, $j_2$ and $j_3$ to the coloured intervals and leaves all other coordinates free. A point of the cube is a function on $J$, drawn as a path through one value on each interval; the solid path is in the set, and the dashed one is not.
:::

The proof is short with the tools of Chapter 8. An ultrafilter on the product sends an ultrafilter to each factor, each of these converges, and the limits form a point to which the first ultrafilter converges. The axiom of choice enters twice, and Kelley showed that it cannot be avoided: Tychonoff's theorem implies the axiom of choice. The last sections use the theorem. They prove that the Cantor cubes $\{ 0, 1 \}^J$ are compact, that a graph whose finite parts can be coloured with $k$ colours can be coloured with $k$ colours, and that each completely regular space has a largest compactification.

## Goals

After this chapter you can:

- state Tychonoff's theorem, and say why the tube lemma and the box topology do not prove it;
- prove it with ultrafilters, and say where the axiom of choice enters;
- prove the Alexander subbase lemma, and use it to give a second proof;
- prove Kelley's theorem that Tychonoff's theorem implies the axiom of choice;
- use compactness of products to prove the theorem of de Bruijn and Erdős and the compactness theorem of logic;
- build the Stone-Čech compactification of a completely regular space and of $\mathbb{N}$.

## Prerequisites

From F3 you need the axiom of choice, Zorn's lemma and the ultrafilter lemma (@def:cho-choice-function, @thm:cho-zorn, @thm:club-ultrafilter-exists). From N3 you need the Cantor set and the Hilbert cube (@def:cpt-cantor-set, @prop:cpt-cantor-digits, @def:cpt-hilbert-cube). From Chapters 3 and 5 you need the product topology, the tube lemma and compactness by closed sets (@def:spq-product, @def:spq-box, @thm:tcpt-tube, @thm:tcpt-finite-product, @thm:tcpt-fip, @thm:tcpt-homeomorphism). From Chapters 7 and 8 you need the embedding in a cube and compactness by ultrafilters (@thm:ury-cube-embedding, @prop:fil-image-ultrafilter, @thm:fil-compact-ultrafilters).
