---
title: Matrices and diagrams
---

This section gives the definition of the matrices that the whole volume uses, fixes the convention for their entries, and attaches a diagram to each of them.

::: definition def:gcmx-generalized-cartan (Generalized Cartan matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $n \ge 1$. A **generalized Cartan matrix** of size $n$ is a matrix $A = (a_{ij})$ with integer entries, $1 \le i, j \le n$, such that

1. $a_{ii} = 2$ for each $i$;
2. $a_{ij} \le 0$ for $i \ne j$;
3. $a_{ij} = 0$ exactly when $a_{ji} = 0$.
:::

The four matrices of @eq:gcmx-four are generalized Cartan matrices. The matrix $\begin{pmatrix} 2 & 0 \\ -1 & 2 \end{pmatrix}$ is not one, since it breaks condition 3. The three conditions do not change when we transpose $A$, so $A^T$ is a generalized Cartan matrix when $A$ is one. In this chapter, "matrix" means a generalized Cartan matrix, unless we say otherwise. We write $I$ for the identity matrix.

## The convention for the entries

Let $\alpha_1, \dots, \alpha_n$ be a base of a finite root system, with the inner product $(\ ,\ )$, and let $\alpha_i^\vee = 2\alpha_i / (\alpha_i, \alpha_i)$ be the coroots. This volume puts

$$ a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle = \frac{2 (\alpha_i, \alpha_j)}{(\alpha_i, \alpha_i)} . $$ {#eq:gcmx-entry}

So we divide by the squared length of the root of the row. This is the convention of [@kac1990, Chapter 1]. In a Lie algebra it reads $[h_i, e_j] = a_{ij} e_j$: the row is the element $h_i$ of the Cartan subalgebra, and the column is the root of $e_j$. A9 divides by the squared length of the root of the column: its Cartan matrix $C$ has $c_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_j, \alpha_j)$ by @eq:dynk-entry. So

$$ A = C^T . $$

Take the base of $B_2$ with $\alpha_1$ long and $\alpha_2$ short, with $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 1$ and $(\alpha_1, \alpha_2) = -1$. Then

$$ A = \begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}, \qquad C = \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix} . $$

In $A$ the entry $-2$ is in the row of the short root. Each citation of A9 in this volume uses $A = C^T$. The Cartan matrices of A9 satisfy the three conditions of @def:gcmx-generalized-cartan, and so do their transposes.

::: pitfall pit:gcmx-transpose
Books and programs use both conventions. [@kac1990] uses @eq:gcmx-entry. [@humphreys1972] and A9 use the transpose, and so do the matrices `CartanMatrix.B`, `CartanMatrix.C` and `CartanMatrix.F₄` of Mathlib [@mathlib2026]. Before you copy a matrix of type $B_\ell$, $C_\ell$, $F_4$ or $G_2$, check its convention. Find out whether we divide by the squared length of the root of the row or of the column.
:::

## The diagram

::: definition def:gcmx-diagram (Diagram of a matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
The *diagram* of $A$ has the vertices $1, \dots, n$. Two vertices $i \ne j$ with $a_{ij} = 0$ have no edge. If $a_{ij} \ne 0$, label the two vertices so that $|a_{ij}| \ge |a_{ji}|$.

1. If $a_{ij} a_{ji} \le 4$, the vertices are joined by $|a_{ij}|$ lines. If $|a_{ij}| > 1$, the lines carry an arrow that points to $i$. If $a_{ij} = a_{ji} = -2$, there are arrows to both ends.
2. If $a_{ij} a_{ji} > 4$, the vertices are joined by one edge with the label $(|a_{ij}|, |a_{ji}|)$, where $|a_{ij}|$ is next to $i$.
:::

The diagram gives the matrix back. In case 1, the number of lines is $|a_{ij}|$, and the other entry is $-1$, except for the double line with two arrows, where it is $-2$. So the possible pairs $(|a_{ij}|, |a_{ji}|)$ are $(1, 1)$, $(2, 1)$, $(3, 1)$, $(4, 1)$ and $(2, 2)$. In case 2 the label gives both entries.

For a root system, $a_{ij}/a_{ji} = (\alpha_j, \alpha_j)/(\alpha_i, \alpha_i)$ by @eq:gcmx-entry. So $|a_{ij}| \ge |a_{ji}|$ means that $\alpha_i$ is the shorter root, and the arrow points to the shorter root, as in A9. The diagram of $A = C^T$ is the Dynkin diagram of A9, with the same arrows. If you read the matrix $C$ itself as a generalized Cartan matrix, each arrow turns round, since $C = A^T$ exchanges $a_{ij}$ and $a_{ji}$.

For example, $B_3$ in the numbering of A9 has the short root $\alpha_3$, so $a_{32} = -2$:

$$ A = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -2 & 2 \end{pmatrix} . $$

Its diagram is the path $1 - 2 \Rightarrow 3$, with a double line between $2$ and $3$ and the arrow at $3$. Of the matrices in @eq:gcmx-four, $P_1$ has one line and $P_2$ has a double line with two arrows. $P_3$ has four lines with the arrow at $1$, and $P_4$ has one edge with the label $(3, 3)$.

## Indecomposable matrices

Let $J$ be a nonempty subset of $\{1, \dots, n\}$. The *principal submatrix* $A_J$ keeps the rows and the columns with an index in $J$. It is a generalized Cartan matrix, and its diagram is the part of the diagram of $A$ on the vertices of $J$, with all edges between them. A *relabelling* of $A$ is a matrix $PAP^{-1}$ with $P$ a permutation matrix. It permutes the rows and the columns in the same way, and it renames the vertices of the diagram.

::: definition def:gcmx-indecomposable (Indecomposable matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
A matrix $A$ is *decomposable* if the indices split into two nonempty sets $J$ and $K$ with $a_{jk} = 0$ for all $j \in J$ and $k \in K$. Otherwise $A$ is *indecomposable*.
:::

By condition 3, $a_{jk} = 0$ for all $j \in J$, $k \in K$ implies $a_{kj} = 0$ for the same pairs. So a relabelling puts a decomposable matrix into the block form with the blocks $A_J$ and $A_K$. A set $J$ with $a_{jk} = 0$ for $j \in J$, $k \notin J$ is a union of connected parts of the diagram. So $A$ is indecomposable exactly when its diagram is connected. Each matrix is, after a relabelling, a block diagonal matrix whose blocks are the indecomposable matrices of the connected parts of its diagram.

We often use the matrix

$$ N = 2I - A . $$ {#eq:gcmx-n}

It has $0$ on the diagonal and $-a_{ij} \ge 0$ off it, so it is a nonnegative matrix. Let $n \ge 2$. Then $N$ is [[irreducible-matrix|irreducible]] (@def:man-irreducible) exactly when $A$ is indecomposable. Indeed, the entry $N_{ij}$ is positive exactly when $i$ and $j$ are joined in the diagram. So a path from $j$ to $i$ in the diagram is a path of the same length for $N$. For $i = j$, go from $i$ to a neighbour and back, which needs $n \ge 2$. For $n = 1$ the matrix $N = (0)$ is not irreducible, and $A = (2)$ is the only matrix.

::: check chk:gcmx-matrices

1. Which of these matrices are generalized Cartan matrices: $\begin{pmatrix} 2 & -1 \\ 0 & 2 \end{pmatrix}$, $\begin{pmatrix} 2 & -5 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$?
2. Draw the diagram of $\begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix}$. Which root is short when the matrix comes from a root system?
3. Write the matrix $C$ of A9 for the base of $B_3$ above, read it as a generalized Cartan matrix, and draw its diagram.
:::
