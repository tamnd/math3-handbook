---
title: Three ways to cut a matrix
---

Let $G = SL(2, \mathbb{R})$. It has the subgroup $K = SO(2)$ of the rotations, the subgroup $A$ of the diagonal matrices with positive entries, and the subgroup $N$ of the matrices $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$. All three appear in each factorization below.

::: example ex:ncss-three (One matrix, three factorizations)
Let $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.

*Rotation, diagonal, triangular.* The first column has the length $\sqrt5$. The rotation $k$ that takes $e_1$ to its direction gives
$$ g = kan = \begin{pmatrix} 0.8944 & -0.4472 \\ 0.4472 & 0.8944 \end{pmatrix} \begin{pmatrix} 2.2361 & 0 \\ 0 & 0.4472 \end{pmatrix} \begin{pmatrix} 1 & 0.6 \\ 0 & 1 \end{pmatrix} . $$ {#eq:ncss-kan}
Here $k = \frac{1}{\sqrt5}\begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$, $a = \operatorname{diag}(\sqrt5, \frac{1}{\sqrt5})$, and $n$ has the entry $\frac35$.

*Rotation times positive matrix.* By the polar decomposition (@thm:spec-polar) $g = kp$, where $p$ is the positive square root of $g^Tg$. Our $g$ is itself symmetric with positive eigenvalues, so here $p = g$ and $k = 1$.

*Rotation, diagonal, rotation.* The eigenvalues of $g$ are $\frac{3 \pm \sqrt5}{2}$, and $g = kDk^{-1}$ with
$$ D = \operatorname{diag}(2.6180, 0.3820) = \exp\operatorname{diag}(0.9624, -0.9624) . $$ {#eq:ncss-kdk}
The number $2.6180$ is $\varphi^2$ for the golden ratio $\varphi = \frac{1 + \sqrt5}{2}$, and $0.9624 = 2\log\varphi$.
:::

The two diagonal matrices are different. The one in @eq:ncss-kan has the length of a column, and the one in @eq:ncss-kdk has the half axes of the ellipse $g(S^1)$. We must always say which factorization we mean.

Each factorization says something else about the motion $\tau \mapsto \frac{2\tau + 1}{\tau + 1}$ of the upper half-plane. The point $i$ goes to
$$ g(i) = \frac{2i + 1}{i + 1} = \frac{3 + i}{2} . $$
In @eq:ncss-kan the factor $n$ moves $i$ to $i + 0.6$ along a horizontal line. Then $a$ multiplies by $a_1/a_2 = 5$ and gives $3 + 5i$. Finally $k$ turns about its fixed point $i$. In @eq:ncss-kdk the first factor fixes $i$, and $D$ moves it straight up to $\varphi^4i$. The last factor turns about $i$ again. So $i$ moves by the hyperbolic distance
$$ d(i, g(i)) = 4\log\varphi = 1.9248 , $$ {#eq:ncss-distance}
twice the entry of $\log D$. As $g$ is symmetric, it is a translation along the geodesic through $i$ whose ends are the fixed points $\varphi$ and $-1/\varphi$ of $g$ on the real line.

## The setting {#sec:ncss-setting}

In this chapter $\mathfrak{g} \ne 0$ is a real semisimple Lie algebra of finite dimension with the Killing form $\kappa$. The letter $G$ denotes a connected Lie group with the Lie algebra $\mathfrak{g}$. We do *not* assume that $G$ is a group of matrices, or that its center $Z(G)$ is finite. If a statement needs one of these, it says so. The center is discrete, since $\mathfrak{g}$ has the center $0$. The map $\operatorname{Ad} \colon G \to \operatorname{Aut}(\mathfrak{g})$ has the kernel $Z(G)$ (@cor:gliea-center).

Three groups test each theorem.

1. $SL(2, \mathbb{R})$, or its quotient by $\pm 1$. Here we can compute everything.
2. The universal covering group $\widetilde{SL}(2, \mathbb{R})$. Its center is infinite cyclic, and it is not a group of matrices (@thm:lcor-not-matrix). The group $K$ of the theorems will be $\mathbb{R}$, which is not compact.
3. A compact group such as $SU(2)$. There $K = G$, and the other factors are trivial. A product like $SU(2) \times SL(2, \mathbb{R})$ has a compact simple factor and a noncompact one.

In Chapter 8 the letter $\Phi$ denotes the roots for a maximal torus. In this chapter it denotes the restricted roots of Section 11.4, and the roots of Chapter 8 are not used.

::: check chk:ncss-opening
1. Find the matrices $k$, $a$, $n$ for $g = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$.
2. Find $k_1$, $D$, $k_2$ for $g = \begin{pmatrix} 0 & -2 \\ \frac12 & 0 \end{pmatrix}$, with a diagonal matrix $D$ whose first entry is at least $1$.
3. How far does $\operatorname{diag}(e^t, e^{-t})$ move the point $i$?
:::
