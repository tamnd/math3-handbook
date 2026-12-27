---
title: M-matrices
---

The 5-point matrix has a positive diagonal, entries $\le 0$ off the diagonal, and an inverse with positive entries. These sign facts are enough to prove that Jacobi and Gauss-Seidel converge. We write $B \ge C$ when $b_{ij} \ge c_{ij}$ for all $i, j$, and $x > 0$ when every entry of the vector $x$ is positive.

## Nonnegative matrices

The Perron-Frobenius theorem of A2 (@thm:man-perron-frobenius) is for irreducible matrices. We need three weaker facts for all nonnegative matrices.

::: lemma lem:cit-nonnegative (Nonnegative matrices) {lean="none: the three parts are the theorem of Perron and Frobenius for nonnegative matrices and its consequences, and Mathlib has no Perron-Frobenius theorem"}
Let $B \ge 0$ be a square matrix.

1. $\rho(B)$ is an eigenvalue of $B$ with an eigenvector $v \ge 0$, $v \ne 0$.
2. If $0 \le B \le C$, then $\rho(B) \le \rho(C)$.
3. If $x > 0$ and $Bx < sx$ for a number $s$, then $\rho(B) < s$.
:::

::: proof
1. Let $E$ be the matrix of ones. For $\varepsilon > 0$ the matrix $B + \varepsilon E$ is positive, so it is irreducible, and it has an eigenvector $x_\varepsilon > 0$ for $\rho(B + \varepsilon E)$ with entries of sum 1. These vectors lie in a compact set, so a sequence $\varepsilon_j \to 0$ gives $x_{\varepsilon_j} \to v$ with $v \ge 0$ and entries of sum 1. The eigenvalues depend continuously on the entries, so $\rho(B + \varepsilon_j E) \to \rho(B)$, and the limit of the eigenvalue equations is $Bv = \rho(B) v$.

2. From $0 \le B \le C$ we get $0 \le B^{k} \le C^{k}$, so $\lVert B^{k} \rVert_\infty \le \lVert C^{k} \rVert_\infty$. Take $k$-th roots and let $k \to \infty$ in Gelfand's formula (@thm:man-gelfand).

3. Let $X$ be the diagonal matrix with the entries of $x$. The matrix $X^{-1} B X \ge 0$ has the row sums $(Bx)_i / x_i < s$, so $\lVert X^{-1} B X \rVert_\infty < s$. Similar matrices have the same spectral radius, and $\rho \le \lVert \cdot \rVert_\infty$.
:::

## Z-matrices and M-matrices

::: definition def:cit-m-matrix (M-matrix)
A real square matrix $A$ is a **Z-matrix** if $a_{ij} \le 0$ for all $i \ne j$. It is an **M-matrix** if $A = sI - B$ with $B \ge 0$ and $s > \rho(B)$.
:::

::: lean def:cit-m-matrix
:::

Every M-matrix is a Z-matrix. The 5-point matrix is $4I - B$, where $B$ has a 1 for each pair of neighbours, and $\rho(B) = 4 \cos \pi h < 4$ by @eq:cit-jacobi-eig. So it is an M-matrix.

::: theorem thm:cit-m-matrix (Three forms of an M-matrix) {lean="none: the proof uses the Perron-Frobenius facts of lem:cit-nonnegative, which Mathlib does not have, and they are also not stated here"}
For a Z-matrix $A$, the following are equivalent.

1. $A$ is an M-matrix.
2. $A$ is invertible and $A^{-1} \ge 0$.
3. There is a vector $x > 0$ with $Ax > 0$.
:::

::: proof
(1) implies (2). Write $A = s(I - B/s)$ with $\rho(B/s) < 1$. The Neumann series (@prop:man-neumann) gives $A^{-1} = s^{-1} \sum_{k \ge 0} (B/s)^{k}$, a sum of nonnegative matrices.

(2) implies (3). Let $e$ be the vector of ones and $x = A^{-1} e \ge 0$. If $x_i = 0$, then row $i$ of $A^{-1} \ge 0$ is zero, which is impossible for an invertible matrix. So $x > 0$, and $Ax = e > 0$.

(3) implies (1). Let $s$ be the largest diagonal entry of $A$ and $B = sI - A$. Then $B \ge 0$, since $A$ is a Z-matrix. The condition $Ax > 0$ says $Bx < sx$, and @lem:cit-nonnegative gives $\rho(B) < s$.
:::

Condition 3 is the easiest to check. For a Z-matrix with a positive diagonal and strict diagonal dominance, the vector of ones gives $Ax > 0$ (@exr:cit-dominant-m). The 5-point matrix is only weakly dominant: an inner row of $A e$ is 0. The vector $x$ with the entries $\sin(i\pi h) \sin(j\pi h)$ works, since it is an eigenvector with $Ax = (8 \sin^{2}(\pi h/2)) x > 0$ by @prop:itm-laplacian-eigen.

Condition 2 is a discrete maximum principle: if $Au = f$ and $f \ge 0$, then $u \ge 0$. For the Poisson equation, a nonnegative source gives a nonnegative solution.

::: proposition prop:cit-five-point-m (The 5-point matrix) {lean="none: the proof needs the M-matrix test of thm:cit-m-matrix and the irreducibility of the 5-point matrix, and neither is stated here"}
The 5-point matrix of the $m \times m$ grid is an M-matrix, and every entry of its inverse is positive.
:::

::: proof
We saw that $A = 4I - B$ with $\rho(B) < 4$. By the proof of @thm:cit-m-matrix, $A^{-1} = \frac{1}{4} \sum_{k} (B/4)^{k}$. The entry $(B^{k})_{ij}$ is the number of walks of length $k$ from point $i$ to point $j$ along grid edges. The grid is connected, so for every $i, j$ some power has $(B^{k})_{ij} > 0$.
:::

@fig:cit-m-matrix shows $A$ and $A^{-1}$ for $m = 3$.

::: figure fig:cit-m-matrix {fig=c3-cit-m-matrix width=0.85}
The 5-point matrix of the $3 \times 3$ grid, $n = 9$. (a) The sign pattern: 4 on the diagonal (accent) and $-1$ for the 24 entries of neighbours (grey). (b) The inverse as a heat map: every entry is positive, from $3/224 \approx 0.013$ to $3/8$ at the centre.
:::

Non-example: the Z-matrix $\begin{pmatrix} 1 & -2 \\ -2 & 1 \end{pmatrix}$ is not an M-matrix. Its inverse is $\frac{1}{3} \begin{pmatrix} -1 & -2 \\ -2 & -1 \end{pmatrix}$, and for $x > 0$ the vector $Ax = (x_1 - 2x_2, x_2 - 2x_1)$ cannot have two positive entries.

## Nonnegative matrices in A2 {#sec:cit-link-a2 link=A2}

A2 proves the Perron-Frobenius theorem for [[irreducible-matrix|irreducible]] matrices (@def:man-irreducible), with a positive eigenvector for the [[perron-root|Perron root]]. @lem:cit-nonnegative is its limit for all nonnegative matrices: the eigenvector can have zero entries. Item 3 of the lemma is one half of the bounds of Collatz and Wielandt (@cor:man-collatz-wielandt). An M-matrix $sI - B$ with $B$ irreducible has an inverse with positive entries, by the argument of @prop:cit-five-point-m.

::: check chk:cit-m-matrices
1. Is $\begin{pmatrix} 3 & -1 \\ -2 & 3 \end{pmatrix}$ an M-matrix? Give $s$, $B$ and $\rho(B)$.
2. Why does an M-matrix have a positive diagonal?
3. Is the inverse of an M-matrix always positive in every entry?
:::
