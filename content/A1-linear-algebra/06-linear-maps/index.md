---
title: Linear maps
---

Draw a face on squared paper and apply a matrix to each point of the paper. The squares become parallelograms, all of the same shape, and the face is stretched and slanted with them. @fig:linear-maps-opening shows the result. The lines of the grid stay straight, parallel lines stay parallel, and the origin stays where it was. Chapter 3 showed that a matrix acts in this way because it keeps sums and multiples. This chapter starts from those two rules and studies every map that keeps them, between any two vector spaces.

::: figure fig:linear-maps-opening {fig=a1-linear-maps-opening width=0.95}
A face before and after the linear map with the matrix $A = \begin{bmatrix} 1.25 & 0.5 \\ -0.25 & 1 \end{bmatrix}$. (a) The face on the square grid. (b) Its image. Each unit square goes to a copy of the parallelogram on the columns $(1.25, -0.25)$ and $(0.5, 1)$ of $A$, the lines of the grid stay straight and parallel, and the origin does not move.
:::

The maps of this chapter are the linear maps. Matrices give them, and so do the derivative of polynomials, the integral from 0 to $x$, the shift of a sequence and the transpose of a matrix. Each linear map has two subspaces: the kernel, the vectors that it sends to zero, and the image, the vectors that it reaches. The rank-nullity theorem ties their dimensions together. A choice of bases turns each linear map between spaces of finite dimension into a matrix, and a change of the bases changes the matrix to a similar one. At the end, a trick with one extra coordinate turns the moves of computer graphics into products of matrices, even the moves that are not linear.

## Goals

After this chapter you can:

- decide whether a map between vector spaces is linear, and give examples on spaces of polynomials, matrices and sequences;
- find the kernel and the image of a linear map, and decide from the kernel whether the map is injective;
- state and prove the rank-nullity theorem, and use it to decide whether a map can be injective or surjective;
- write the matrix of a linear map in given bases, column by column, and find the matrix of a composition;
- change the basis of a space and compute the new matrix $P^{-1}AP$ of an operator;
- tell which spaces are isomorphic, and use the invertible matrix theorem with its seven equivalent statements;
- write translations, rotations about a point and the perspective projection of a camera as matrices in homogeneous coordinates.

## Prerequisites

You need the [[matrix|matrices]] of Chapter 3 as maps, with the [[matrix-product|product]] as composition and the [[inverse-matrix|inverse]]. From Chapter 4 you need the [[vector-space|vector spaces]], above all $\mathbb{R}^n$, the polynomial spaces $\mathcal{P}_n$ and the matrix spaces $\mathbb{R}^{m \times n}$, the [[subspace|subspaces]], and the [[column-space|column space]] and the [[null-space|null space]] of a matrix. From Chapter 5 you need the [[basis|bases]], the [[dimension]] and the [[coordinate-vector|coordinate vectors]]. The words injective and surjective for [[function>|functions]] come from the companion volume on proofs, and this chapter recalls them where it needs them.
