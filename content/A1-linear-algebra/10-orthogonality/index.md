---
title: Inner products and orthogonality
---

A point $\mathbf{b}$ hangs above a plane $W$ through the origin. Which point of the plane is nearest to it? Drop a line from $\mathbf{b}$ that meets the plane at a right angle. Its foot $\mathbf{p}$ is the nearest point, and the error $\mathbf{e} = \mathbf{b} - \mathbf{p}$ is orthogonal to each vector of the plane. For the plane of @fig:orthogonality-opening, spanned by $(1, 1, 0)$ and $(0, 1, 1)$, and for $\mathbf{b} = (2, 2, 3)$, the foot is $\mathbf{p} = (1, 3, 2)$ and the error is $\mathbf{e} = (1, -1, 1)$. A right angle turns the question "which point is nearest?" into a system of linear equations.

::: figure fig:orthogonality-opening {fig=a1-orthogonality-opening width=0.6}
The projection of $\mathbf{b} = (2, 2, 3)$ on the plane $W$ spanned by $(1, 1, 0)$ and $(0, 1, 1)$. The foot $\mathbf{p} = (1, 3, 2)$ is the point of $W$ nearest to $\mathbf{b}$, and the error $\mathbf{e} = (1, -1, 1)$ meets $W$ at a right angle.
:::

Chapter 1 measured lengths and angles in $\mathbb{R}^n$ with the dot product. This chapter takes the four rules that the dot product obeys and makes them the definition of an inner product. The same theorems then hold for functions, for polynomials and for data with weights. With orthogonality we split a space into a subspace and its orthogonal complement, project onto subspaces, and find the nearest point. The Gram-Schmidt process turns any basis into an orthonormal one, and in matrix form it is the factorization $A = QR$. The square matrices with orthonormal columns keep all lengths. The chapter ends with Householder reflections, the way computers find $A = QR$ without losing accuracy. Chapter 11 uses all of this to fit lines and curves to data.

## Goals

After this chapter you can:

- check whether a product on a vector space is an inner product, and compute lengths and angles with it, also for functions;
- find coordinates in an orthonormal basis with inner products, with no system to solve;
- find the orthogonal complement of a subspace, and explain why the null space and the row space of a matrix are orthogonal complements;
- project a vector onto a subspace with the normal equations or with an orthonormal basis, and prove that the projection is the nearest point;
- run the Gram-Schmidt process and write the result as $A = QR$;
- recognize orthogonal matrices and use the facts that they keep lengths and that $Q^{-1} = Q^{\mathsf T}$;
- build a Householder reflection that clears a column, and explain why Householder QR is more accurate than Gram-Schmidt.

## Prerequisites

You need the [[dot-product|dot product]], the [[vector-length|length]], the [[angle]] and the [[orthogonal]] vectors of Chapter 1, with the Cauchy-Schwarz inequality. From Chapter 3 you need the [[transpose]] and the [[inverse-matrix|inverse]], and the identity $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$. From Chapters 4 and 5 you need [[subspace|subspaces]], [[direct-sum|direct sums]], [[basis|bases]] and [[dimension]], and the four subspaces of a matrix, in particular the [[row-space|row space]] and the [[null-space|null space]]. @sec:householder uses the [[determinant]] of Chapter 7 and the cost of elimination of Chapter 2. From the companion volume on proofs, this chapter uses proof by induction.
