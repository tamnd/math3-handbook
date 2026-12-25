---
title: Cartan subalgebras and the root space decomposition
---

In $\mathfrak{sl}_3$ the bracket with a diagonal matrix multiplies each matrix unit $E_{ij}$ by a number. For $i \neq j$ these numbers are six linear functions of the diagonal matrix. Drawn as vectors, they are the corners of a regular hexagon (@fig:rtsp-opening).

::: figure fig:rtsp-opening {fig=a9-rtsp-opening width=0.75}
The six functions $\varepsilon_i - \varepsilon_j$ for $\mathfrak{sl}_3$ as vectors in the plane. Each corner carries the matrix unit $E_{ij}$ on which $\operatorname{diag}(h_1, h_2, h_3)$ acts by $h_i - h_j$. The point $0$ in the center stands for the diagonal matrices.
:::

This chapter finds such a picture in every semisimple Lie algebra $L$ over $\mathbb{C}$. A subalgebra $H$ takes the place of the diagonal matrices, and a finite set of linear functions on $H$, the roots, takes the place of the six corners. Each root comes with its own copy of $\mathfrak{sl}_2$ inside $L$. The modules of these copies, which we know from Chapter 2, give strong conditions on the roots. At the end the roots are vectors in a real space with an inner product, and we compute them for the classical algebras.

## Goals

After this chapter you can:

- decide whether a subalgebra is toral, and split a module into its weight spaces;
- prove that a maximal toral subalgebra is its own centralizer, and show that a subalgebra is or is not a Cartan subalgebra;
- compute the roots, the root spaces and the coroots of a Lie algebra of matrices;
- find the copy of $\mathfrak{sl}_2$ that belongs to a root, and use it to prove that root spaces have dimension $1$;
- compute root strings, and read the integer $\beta(h_\alpha)$ from a string;
- prove that the Killing form gives an inner product on the real span of the roots;
- write down the roots of $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$, and count them.

## Prerequisites

From Chapter 1 you need [[lie-module|modules]], the classical algebras and their block shapes (@ex:lalg-block-shapes). From Chapter 2 you need the irreducible modules $V(m)$ of $\mathfrak{sl}_2$ (@thm:sltw-classification) and complete reducibility for $\mathfrak{sl}_2$. From Chapter 3 you need [[nilpotent-lie-algebra|nilpotent algebras]], Engel's theorem and the triangular form of a solvable algebra. From Chapter 4 you need the [[killing-form|Killing form]]: it is invariant, it is nondegenerate on a semisimple algebra, and we know it for the classical algebras. From Chapter 5 you need the [[abstract-jordan-decomposition|abstract Jordan decomposition]]. From A2 you need the dual space (Chapter 3), commuting diagonalizable operators (Chapter 4) and bilinear forms (Chapter 10). From A1 you need positive definite matrices (Chapter 12).

## Conventions

The field is $\mathbb{C}$, and all Lie algebras and modules have finite dimension. Unless we say otherwise, $L$ is a semisimple Lie algebra over $\mathbb{C}$, and $\kappa$ is its Killing form. In this book the algebra $0$ is not semisimple. It would have $H = 0$ and no roots, and there would be nothing to prove.

In Chapter 2 the letter $h$ was one element of $\mathfrak{sl}_2$. Here $H$ is a subalgebra of $L$, and $h$ is any element of $H$. The element of $\mathfrak{sl}_2$ comes back as $h_\alpha$, with a root $\alpha$ as its index. We write $H^*$ for the dual space of $H$ (@def:dual-space). Its elements are the linear functions $H \to \mathbb{C}$. On diagonal matrices, $\varepsilon_i$ is the function that gives the diagonal entry in place $i$.
