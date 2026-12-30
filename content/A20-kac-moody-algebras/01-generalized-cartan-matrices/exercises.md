---
title: Exercises
---

In these exercises, "matrix" means a generalized Cartan matrix, and the numbering of the vertices is that of @sec:gcmx-classification.

::: exercise exr:gcmx-size-two {level=1}
List all matrices of size $2$ of finite type, the decomposable one included, and name the type of each.
:::

::: exercise exr:gcmx-transpose-type {level=1}

1. For a matrix $A$ of size $2$, show that $2I - A$ and $2I - A^T$ have the same characteristic polynomial. Conclude that $A$ and $A^T$ have the same type.
2. For $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, find a vector $w > 0$ with $G_2^T w > 0$.
:::

::: exercise exr:gcmx-marks-p3 {level=1}
Find the marks and the comarks of $\begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}$ from the kernels of $A$ and of $A^T$, without @eq:gcmx-comarks. Then check @eq:gcmx-comarks and the row $A_2^{(2)}$ of the table in @sec:gcmx-marks.
:::

::: exercise exr:gcmx-zero-entry {level=1}
Let $A = \begin{pmatrix} 2 & 0 \\ -1 & 2 \end{pmatrix}$.

1. Which condition of @def:gcmx-generalized-cartan fails? Show that no positive $d_1, d_2$ satisfy @eq:gcmx-sym.
2. Let a Lie algebra contain $e_1, e_2, f_1, f_2, h_1, h_2$ with $[e_i, f_j] = 0$ for $i \ne j$, $[e_j, f_j] = h_j$, $[h_i, e_j] = a_{ij} e_j$, and the Serre relation $(\operatorname{ad} e_1)^{1 - a_{12}} e_2 = 0$. Show that $e_1 = 0$. This is why condition 3 is part of the definition.
:::

::: exercise exr:gcmx-trees {level=2}

1. Prove by induction on $n$, without @prop:gcmx-cycles, that a matrix whose diagram is a tree is symmetrizable. Remove a leaf.
2. Find $D$ with $d_0 = 1$ for $C_\ell^{(1)}$, and check @eq:gcmx-comarks against the table in @sec:gcmx-marks.
:::

::: exercise exr:gcmx-minors {level=2}
Let $A$ be indecomposable. Show that all principal minors of $A$ are positive if $A$ is of finite type. Show that all proper principal minors are positive and $\det A = 0$ if $A$ is of affine type.
:::

::: exercise exr:gcmx-path {level=2}
Let $A = A_n$. Then $N = 2I - A$ is the adjacency matrix of the path with $n$ vertices. Show that the vector with the entries $\sin(jk\pi/(n+1))$, $j = 1, \dots, n$, is an eigenvector of $N$ for the eigenvalue $2\cos(k\pi/(n+1))$, for $k = 1, \dots, n$. Conclude that the Perron root is $2\cos(\pi/(n+1))$, and compare with @thm:gcmx-trichotomy.
:::

::: exercise exr:gcmx-det-tree {level=2}
Let $T_{p,q,r}$ with $p, q, r \ge 1$ be the tree with single edges and three arms of $p$, $q$ and $r$ vertices, the centre counted in each. Show that
$$ \det T_{p,q,r} = pq + qr + rp - pqr = pqr \Bigl( \frac{1}{p} + \frac{1}{q} + \frac{1}{r} - 1 \Bigr) . $$
Deduce $\det E_n = 9 - n$ for all $n \ge 4$, and $\det D_n = 4$.
:::

::: exercise exr:gcmx-star {level=2}
Let $p, q, r \ge 2$, and put $s = 1/p + 1/q + 1/r$. Show that $T_{p,q,r}$ is of finite, affine or indefinite type when $s > 1$, $s = 1$ or $s < 1$.
:::

::: exercise exr:gcmx-dl-marks {level=2}
Check the harmonic rule for the marks $1, 1, 2, \dots, 2, 1, 1$ of $D_\ell^{(1)}$, also for $\ell = 4$. Show that their sum is $2\ell - 2$, and compare with the Coxeter number of $D_\ell$ in @prop:wgrp-coxeter-table.
:::

::: exercise exr:gcmx-ade {level=2}
Let $G$ be a connected graph with $n$ vertices, without loops and multiple edges, and let $M$ be its adjacency matrix.

1. Show that the Perron root of $M$ is less than $2$ exactly when $G$ is $A_n$, $D_n$, $E_6$, $E_7$ or $E_8$.
2. Which graphs have the Perron root $2$?
:::

::: exercise exr:gcmx-count-three {level=2 compute=true}
Write a program that lists the hyperbolic matrices of size $3$, up to a renumbering of the vertices. First show that the entries are at least $-4$. Count all of them and the compact ones, and compare with [@carbone2010].
:::

::: exercise exr:gcmx-signature {level=3}
Let $A = DB$ be symmetrizable and hyperbolic, with $D$ positive. Show that $B$ has exactly one negative eigenvalue and no eigenvalue $0$. Use the hyperplanes $x_i = 0$.
:::

::: exercise exr:gcmx-e10-lattice {level=3}
Let $L = \mathbb{Z}^{10}$ with the form $(x, y) = x^T E_{10} y$, and let $\alpha_i$ be the vectors of the standard basis.

1. Show that $(x, x)$ is even for each $x \in L$, and that each linear map $L \to \mathbb{Z}$ is $x \mapsto (x, y)$ for one $y \in L$.
2. Let $\delta$ have the marks of $E_9 = E_8^{(1)}$ on the vertices $1, \dots, 9$ and $\delta_{10} = 0$. Compute $(\delta, \delta)$, $(\delta, \alpha_{10})$ and $(\delta, \alpha_i)$ for $i \le 9$.
3. Show that $L$ is the orthogonal sum of the span of $\alpha_1, \dots, \alpha_8$ and the span of $\delta, \alpha_{10}$, with the matrices $E_8$ and $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$.
:::

::: exercise exr:gcmx-rank-bound {level=4 source=carbone2010}
Show that no hyperbolic diagram has more than $10$ vertices.
:::

::: exercise exr:gcmx-lean {level=2 lean=true}
Mathlib has the matrices `CartanMatrix.E n` and the lemma `CartanMatrix.E_det`, which gives their determinant. Prove in Lean that $\det E_8 = 1$ and $\det E_{10} = -1$.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Tactic

example : (CartanMatrix.E 8).det = 1 ∧ (CartanMatrix.E 10).det = -1 := by
  sorry
```
:::

## Talk about it

- Explain to a friend, with @fig:gcmx-opening, why the cone of $P_4$ misses the positive quadrant. What changes when an entry moves from $-2$ to $-3$?
- A9 found the finite list from root systems, and this chapter found it from Perron roots. Discuss what each proof needs and what each gives.
- Most matrices of size $3$ are of indefinite type. Discuss why a theory of the algebras of all these matrices is hard, and why hyperbolic matrices are a good first test.
