---
title: "Noncompact semisimple groups: the Cartan and Iwasawa decompositions"
---

The matrix $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ takes the unit circle to an ellipse. One stretch along the axes of the ellipse does this. We can also shear, stretch along the coordinate axes and turn (@fig:ncss-opening). Which groups of matrices have factorizations like these, and what do the factors say about the group?

::: figure fig:ncss-opening {fig=g12-ncss-opening width=1.0}
The image of the unit circle under $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, in three ways. Top: one stretch along the axes of the ellipse. Middle: turn, stretch along the coordinate axes, turn back. Bottom: shear, stretch, turn. The dots show where two points of the circle go.
:::

A compact connected group has a maximal torus, and all its elements are conjugate into it. In a group like $SL(n, \mathbb{R})$ this fails. The new idea is to compare the group with a subgroup $K$, which is a largest compact subgroup if the center is finite. We prove that $G$ is $K$ times a Euclidean space. An abelian group $A$ of stretches and its images under $K$ sweep out this space. The roots of Chapter 8 come back as eigenvalues of these stretches.

Section 11.1 factors one matrix. Sections 11.2 and 11.3 construct $K$, and Section 11.4 has the restricted roots. Section 11.5 proves the Iwasawa decomposition, and Section 11.6 computes Haar measure in the factors. Section 11.7 decomposes $SL(n)$ into cells. Section 11.8 lists the classical groups, and Section 11.9 has the algorithms. Section 11.10 is an outlook on symmetric spaces.

## Goals

After this chapter you can:

- find a Cartan involution of a real semisimple Lie algebra and its two eigenspaces;
- decide if the group $K$ of a connected semisimple group is compact, and conjugate a compact subgroup into $K$;
- compute the restricted roots of a classical group with their multiplicities;
- factor a matrix as $kan$ and as $k_1ak_2$, and say which factors are unique;
- integrate over a semisimple group in these coordinates;
- find the cell $BwB$ of a matrix and the dimensions of the cells of a flag manifold.

## Prerequisites

From Chapter 3: closed subgroups, the polar decomposition and quotients. From Chapter 4: covering groups. From Chapter 5: Haar measure and means over compact groups. From Chapter 8: maximal tori. From Chapter 10: each complex semisimple Lie algebra has a compact real form. From A9: the Killing form and root systems. From A2: the spectral theorem. Chapter 12 factors $SL(n, \mathbb{R})$ by the Gram-Schmidt process, and this chapter names that only for comparison.
