---
title: Representation categories of groups and Hopf algebras
---

The eight symmetries of a square form a group, and so do the eight quaternions $\pm 1, \pm i, \pm j, \pm k$. The two groups are not isomorphic. But write down the characters of their irreducible representations, and you get the same table twice.

::: figure fig:rphf-d4-q8 {fig=f14-rphf-d4-q8 width=0.95}
One character table with two groups. Left: the columns are the five classes, with their names in $D_4$ and in $Q_8$, and the rows are the irreducible characters. Right: arrows send each class to the class of its squares. The table is the same for both groups, and the arrows are not.
:::

Representations can be added and multiplied, and there are maps between them. So the representations of a group form a monoidal category. How much of the group does this category know? The answer depends on the structure that we keep: the category, its tensor product, or also the flip $V \otimes W \to W \otimes V$. The flip separates the two groups in the picture.

A Hopf algebra has a category of modules with a tensor product too. Here we can see where each part comes from. The coproduct gives the tensor product, the antipode gives the duals, and an element of $H \otimes H$ gives a braiding. The sum of all elements of a group becomes an *integral*, and it decides whether the modules of a finite-dimensional Hopf algebra are semisimple, as in Maschke's theorem.

## Goals

After this chapter you can:

- explain why monoidal structures on the modules of an algebra are coproducts, and compute with tensor products and duals of modules;
- pass between modules and comodules, and find the matrix coefficients of a comodule;
- decompose tensor powers of a representation with the representation ring;
- tell $D_4$ and $Q_8$ apart by the sign of the flip on an invariant tensor;
- find the integrals of a Hopf algebra, and decide with them if it is semisimple;
- check that an element is a universal R-matrix, and write down the braiding that it gives.

## Prerequisites

From this volume you need Hopf algebras (@def:hpfm-hopf-algebra, @thm:hpfm-antipode, @thm:hpfm-taft), braidings (@eq:brcr-hexagons) and duals (@def:rgpv-dual). From A8 we use Maschke's theorem (@thm:msk-maschke), the character table (@thm:chor-basis) and the Frobenius-Schur indicator (@thm:fsi-indicator). From A6 we use [[semisimple-ring|semisimple]] algebras (@thm:ssm-equivalent). The last section is for readers of A9.
