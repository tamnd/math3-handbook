---
title: Determinants
---

A matrix moves the plane. It sends the unit square to a parallelogram, and every other square of the grid to a copy of that parallelogram. So the map multiplies all areas by one number, the area of the image of the unit square. For the matrix $\begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ of @fig:determinants-opening this number is $3 \cdot 2 - 1 \cdot 1 = 5$. The number also has a sign. It is negative when the map turns the plane over, as a mirror does. This signed number is the determinant of the matrix.

::: figure fig:determinants-opening {fig=a1-determinants-opening width=0.95}
The determinant as an area. (a) The unit square goes to the parallelogram on the columns $(3, 1)$ and $(1, 2)$ of $A$, with area $\det A = 5$. The order of the sides stays counterclockwise. (b) The matrix $B$ with columns $(1, 2)$ and $(2, 1)$ turns the plane over: the image of $\mathbf{e}_1$ comes after the image of $\mathbf{e}_2$ in the clockwise order, and $\det B = -3$.
:::

The determinant is one number for each square matrix, and it answers several questions at once. Is the matrix invertible? Exactly when its determinant is not zero. By how much does the map change volumes? By the absolute value of the determinant. Does it keep or reverse orientation? The sign tells. We meet four ways to compute it: three rules about rows, elimination, a sum over permutations, and an expansion by smaller determinants. The rules come first, because they explain the other three. Then we prove the product rule $\det AB = \det A \det B$, find formulas for $A^{-1}$ and for the solution of $A\mathbf{x} = \mathbf{b}$, and come back to volume at the end.

## Goals

After this chapter you can:

- compute the area of a parallelogram and the volume of a parallelepiped from the coordinates of their edges, with a sign for the orientation;
- state the three rules that define the determinant, and derive from them the effect of each row operation;
- compute a determinant by elimination, and explain why this is the method that programs use;
- write the determinant as a sum over permutations, and find the sign of a permutation from its inversions;
- expand a determinant along any row or column by cofactors;
- use the product rule, and decide with the determinant whether a matrix is invertible;
- write $A^{-1}$ with the adjugate, solve a small system by Cramer's rule, and say why large systems need elimination;
- find how a linear map changes areas and volumes.

## Prerequisites

You need the [[elementary-matrix|elementary matrices]], the [[inverse-matrix|inverse]] and the [[transpose]] of Chapter 3, and the [[row-operation|row operations]] and the [[echelon-form|echelon form]] of Chapter 2. @sec:volume and @sec:volume-scaling use the [[cross-product|cross product]] and the triple product of Chapter 1. @sec:permutations uses [[permutation-matrix|permutation matrices]] and teaches the facts about permutations that it needs. From the companion volume on proofs, the chapter uses proofs by induction.
