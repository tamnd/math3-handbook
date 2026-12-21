---
title: Maschke's theorem
---

The swap $s(x, y) = (y, x)$ of $\mathbb{R}^2$ keeps the diagonal line $y = x$, and it also keeps the line $y = -x$. So the plane splits into two lines that the swap keeps. The shear $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ of @sec:rgal-small, over $\mathbb{F}_2$, keeps the line of $e_1$ and moves the two other lines (@fig:msk-opening). Both are representations of the group $C_2$ of order $2$ on a plane. Why does the first split into two lines while the second does not?

::: figure fig:msk-opening {fig=a8-msk-opening width=0.95}
Left: the shear $A$ on the four points of $\mathbb{F}_2^2$. It keeps the line $\{00, 10\}$ and swaps the lines $\{00, 01\}$ and $\{00, 11\}$, so the invariant line has no invariant complement. Right: the swap $s$ of $\mathbb{R}^2$ keeps the lines $y = x$ and $y = -x$. The point $\bar{\pi}v$ is the midpoint of $v$ and $sv$, and it lies on the diagonal.
:::

This chapter answers with Maschke's theorem. If the characteristic of $k$ does not divide $|G|$, then each subrepresentation has an invariant complement, and each representation is a direct sum of irreducible ones. The proof takes any projection onto the subrepresentation and averages it over the group. The same average gives the vectors that the group fixes. Over $\mathbb{C}$ it gives an inner product that the group keeps, so that every representation is unitary. Then we split a representation into its isotypic components, show that the regular representation holds each irreducible representation as often as its degree, and see how the answers change with the field.

## Goals

After this chapter you can:

- average a projection over a finite group to find an invariant complement, and say why this fails when the characteristic divides $|G|$;
- prove Maschke's theorem and its converse, and deduce that $k[G]$ is a semisimple ring;
- compute $\dim V^G$ from traces with the averaging element;
- build an invariant inner product, make a representation unitary, and prove that each $\rho(g)$ is diagonalizable over $\mathbb{C}$;
- find isotypic components, and find multiplicities as dimensions of spaces of intertwining maps;
- show that $\mathbb{C}[G]$ holds each irreducible representation $W$ exactly $\dim W$ times, and write the Fourier transform of $C_n$ and of $S_3$;
- say for which fields $k[S_3]$ is semisimple.

## Prerequisites

From Chapter 1 you need [[subrepresentation|subrepresentations]], [[intertwining-map|intertwining maps]], [[invariant-vectors|invariant vectors]] and the [[regular-representation|regular representation]], with the dictionary between representations and modules. From A6 you need [[semisimple-module|semisimple modules]], [[isotypic-component|isotypic components]] and [[schur-lemma|Schur's lemma]] (Chapter 10), and the [[artin-wedderburn-theorem|Artin-Wedderburn theorem]] for group algebras (Chapter 11). From A2 you need [[hermitian-inner-product|Hermitian inner products]], [[unitary-operator|unitary matrices]] and the [[discrete-fourier-transform|discrete Fourier transform]] (Chapter 8), and the [[minimal-polynomial|minimal polynomial]] (Chapter 5). From A3 you need [[burnside-lemma|Burnside's lemma]] (Chapter 4), and from A4 [[idempotent-element|idempotents]] and the [[module-of-operator|module of an operator]].
