---
title: Positive and completely positive maps
---

The map $X \mapsto V^*XV$ keeps positive semidefinite matrices positive semidefinite, and so does the transpose $X \mapsto X^{\mathsf T}$. This section studies all linear maps with this property. A surprise comes with block matrices: the transpose of each block can destroy positivity. The maps that survive this test have a simple form, and one matrix decides if a map has it.

## Positive maps

::: definition def:psdm-positive-map (Positive and completely positive maps) {lean="none: Mathlib has positive linear maps and completely positive maps of C*-algebras, and we did not tie this definition to them"}
Let $\Psi : M_n \to M_m$ be a linear map.

1. $\Psi$ is positive when $\Psi(A) \succeq 0$ for every $A \succeq 0$ in $M_n$. We then call $\Psi$ a **positive linear map**. It is unital when $\Psi(I_n) = I_m$.
2. For $k \ge 1$ we write a matrix of $M_{kn}$ as a $k \times k$ block matrix $[X_{ij}]$ with blocks $X_{ij} \in M_n$. The map $\Psi$ is $k$-positive when the map $[X_{ij}] \mapsto [\Psi(X_{ij})]$ from $M_{kn}$ to $M_{km}$ is positive.
3. $\Psi$ is completely positive when it is $k$-positive for every $k \ge 1$. We then call $\Psi$ a **completely positive map**.
:::

The map $[X_{ij}] \mapsto [\Psi(X_{ij})]$ is often written $\mathrm{id}_k \otimes \Psi$. A $1$-positive map is a positive map. A $k$-positive map is $j$-positive for $j < k$, since a positive semidefinite matrix $X \in M_{jn}$ gives the positive semidefinite matrix $X \oplus 0$ in $M_{kn}$.

A positive map sends Hermitian matrices to Hermitian matrices. Indeed, a Hermitian $H = \sum_i \lambda_iu_iu_i^*$ is the difference $P - N$ of the positive semidefinite matrices $P = \sum_{\lambda_i > 0} \lambda_iu_iu_i^*$ and $N = \sum_{\lambda_i < 0} (-\lambda_i)u_iu_i^*$. So $\Psi(H) = \Psi(P) - \Psi(N)$ is Hermitian. Writing $X = H + iK$ with Hermitian $H$ and $K$, we also get $\Psi(X^*) = \Psi(X)^*$.

::: example ex:psdm-maps (Four maps)
1. For $V \in M_{n, m}$ the map $\Psi(X) = V^*XV$ is completely positive. For a block matrix, $[V^*X_{ij}V] = W^*[X_{ij}]W$ with the block diagonal matrix $W = I_k \otimes V = V \oplus \dots \oplus V$, and @lem:psdm-basics applies.
2. The trace $\operatorname{tr} : M_n \to M_1$ is completely positive, since $\operatorname{tr} X = \sum_l e_l^*Xe_l$ is a sum of maps as in item 1.
3. The compression $X \mapsto X[S]$ to a principal submatrix is the map of item 1, where $V$ has the columns $e_i$ with $i \in S$.
4. The transpose $\Psi(X) = X^{\mathsf T}$ on $M_n$ is positive. For $A \succeq 0$ the matrix $A^{\mathsf T} = \bar A$ is Hermitian, and $x^*\bar Ax = \overline{\bar x^*A\bar x} \ge 0$. For $n \ge 2$ it is not $2$-positive. For $n = 2$ take the matrix $vv^{\mathsf T} \succeq 0$ with $v = (1, 0, 0, 1)$, and transpose each of its $2 \times 2$ blocks:
$$ \begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 \end{pmatrix} \longmapsto \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
The second matrix sends $(0, 1, -1, 0)$ to $(0, -1, 1, 0)$, so it has the eigenvalue $-1$. @ex:psdm-transpose-choi below treats all $n \ge 2$.
:::

## Kadison's inequality

For numbers, $(\sum_i p_i\lambda_i)^2 \le \sum_i p_i\lambda_i^2$ when $p_i \ge 0$ and $\sum_i p_i = 1$. A unital positive map behaves like such an average.

::: theorem thm:psdm-kadison (Kadison's inequality) {lean="none: Mathlib does not have this inequality"}
Let $\Psi : M_n \to M_m$ be positive and unital.

1. For every $A \in H_n$, $\Psi(A)^2 \preceq \Psi(A^2)$.
2. For every $A \succ 0$, $\Psi(A) \succ 0$ and $\Psi(A)^{-1} \preceq \Psi(A^{-1})$.
:::

::: proof
Write $A = \sum_i \lambda_iP_i$, where the $\lambda_i$ are the distinct eigenvalues and the $P_i$ are the orthogonal projections onto the eigenspaces. Then $\sum_i P_i = I$, and $f(A) = \sum_i f(\lambda_i)P_i$ for every function $f$ on the eigenvalues. Put $Q_i = \Psi(P_i)$. Then $Q_i \succeq 0$ and $\sum_i Q_i = \Psi(I) = I$. The Kronecker product of two positive semidefinite matrices $X$ and $Y$ is positive semidefinite, since $X \otimes Y = (X^{1/2} \otimes Y^{1/2})^2$ with a Hermitian factor by @prop:tp-kronecker-rules.

Part 1. The matrix $\begin{pmatrix} \lambda^2 & \lambda \\ \lambda & 1 \end{pmatrix} = vv^{\mathsf T}$ with $v = (\lambda, 1)$ is positive semidefinite. By @def:tp-kronecker,
$$ \sum_i \begin{pmatrix} \lambda_i^2 & \lambda_i \\ \lambda_i & 1 \end{pmatrix} \otimes Q_i = \begin{pmatrix} \Psi(A^2) & \Psi(A) \\ \Psi(A) & I \end{pmatrix} , $$
and the left side is positive semidefinite. Part 1 of @thm:psdm-block with the corner $I$ gives $\Psi(A^2) \succeq \Psi(A)^2$.

Part 2. By @prop:psdm-cone, $A - \lambda_n(A)I \succeq 0$, so $\Psi(A) \succeq \lambda_n(A)\Psi(I) = \lambda_n(A)I$, and $\lambda_n(A) > 0$. So $\Psi(A) \succ 0$. The matrix $\begin{pmatrix} \lambda^{-1} & 1 \\ 1 & \lambda \end{pmatrix} = vv^{\mathsf T}$ with $v = (\lambda^{-1/2}, \lambda^{1/2})$ is positive semidefinite for $\lambda > 0$. As in part 1,
$$ \sum_i \begin{pmatrix} \lambda_i^{-1} & 1 \\ 1 & \lambda_i \end{pmatrix} \otimes Q_i = \begin{pmatrix} \Psi(A^{-1}) & I \\ I & \Psi(A) \end{pmatrix} \succeq 0 . $$
The corner $\Psi(A)$ is positive definite, and part 1 of @thm:psdm-block gives $\Psi(A^{-1}) \succeq \Psi(A)^{-1}$.
:::

For the compression $\Psi(X) = X[\{1\}] = x_{11}$ and $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, part 1 reads $0 \le (A^2)_{11} = 1$. For the transpose, both sides of part 1 are equal, since $(A^{\mathsf T})^2 = (A^2)^{\mathsf T}$.

## The Choi matrix

Let $E_{ij} \in M_n$ have the entry $1$ in the place $(i, j)$ and zeros elsewhere.

::: definition def:psdm-choi-matrix (Choi matrix) {lean="none: Mathlib has no Choi matrix"}
The **Choi matrix** of a linear map $\Psi : M_n \to M_m$ is the block matrix
$$ C_\Psi = [\Psi(E_{ij})]_{i, j = 1}^n \in M_{nm} , $$ {#eq:psdm-choi}
with $n \times n$ blocks of size $m \times m$.
:::

The Choi matrix determines $\Psi$, since the $E_{ij}$ are a basis of $M_n$. Conversely, each matrix in $M_{nm}$ is the Choi matrix of exactly one linear map. In the notation of the Kronecker product, $C_\Psi = \sum_{i, j} E_{ij} \otimes \Psi(E_{ij})$. Some books, among them [@watrous2018, Section 2.2], put the factors in the other order and write $\sum_{i, j} \Psi(E_{ij}) \otimes E_{ij}$. The entry of $X \otimes Y$ in the row $(i, k)$ and the column $(j, l)$ is $x_{ij}y_{kl}$. This is also the entry of $Y \otimes X$ in the row $(k, i)$ and the column $(l, j)$. So one permutation of the rows and the same permutation of the columns turn $X \otimes Y$ into $Y \otimes X$, for all $X \in M_n$ and $Y \in M_m$. So the two matrices are unitarily similar, and either one is positive semidefinite if and only if the other one is. We keep @eq:psdm-choi throughout.

::: theorem thm:psdm-choi (Choi's theorem) {lean="none: Mathlib has completely positive maps, but not this characterization by the Choi matrix"}
For a linear map $\Psi : M_n \to M_m$ the following are equivalent.

1. $\Psi$ is completely positive.
2. $\Psi$ is $n$-positive.
3. The Choi matrix $C_\Psi$ is positive semidefinite.
4. There are $r \le nm$ matrices $V_1, \dots, V_r \in M_{n, m}$ with $\Psi(X) = \sum_{l = 1}^r V_l^*XV_l$ for all $X \in M_n$.
:::

::: proof
(1) implies (2) by the definition.

(2) implies (3). Let $e = \sum_{i = 1}^n e_i \otimes e_i \in \mathbb{C}^{n^2}$. Split into $n$ blocks of length $n$, the vector $e$ has the block $e_i$ in the place $i$. So $ee^*$ has the block $e_ie_j^* = E_{ij}$ in the place $(i, j)$, that is, $[E_{ij}] = ee^* \succeq 0$. The map of part 2 of @def:psdm-positive-map with $k = n$ sends $[E_{ij}]$ to $[\Psi(E_{ij})] = C_\Psi$. So $C_\Psi \succeq 0$.

(3) implies (4). Let $r$ be the rank of $C_\Psi$, so $r \le nm$. By the spectral theorem, $C_\Psi = \sum_{l = 1}^r w_lw_l^*$, where $w_l = \mu_l^{1/2}u_l$ for the positive eigenvalues $\mu_l$ and orthonormal eigenvectors $u_l$. Split each $w_l$ into $n$ blocks $w_{l, 1}, \dots, w_{l, n} \in \mathbb{C}^m$. The block $(i, j)$ of $C_\Psi$ gives
$$ \Psi(E_{ij}) = \sum_{l = 1}^r w_{l, i}w_{l, j}^* . $$
Let $V_l \in M_{n, m}$ be the matrix with $V_l^*e_i = w_{l, i}$ for each $i$, that is, $V_l^*$ has the columns $w_{l, 1}, \dots, w_{l, n}$. Then $V_l^*E_{ij}V_l = (V_l^*e_i)(V_l^*e_j)^* = w_{l, i}w_{l, j}^*$. So the two linear maps $\Psi$ and $X \mapsto \sum_l V_l^*XV_l$ agree on the basis $E_{ij}$, and they are equal. If $r = 0$, then $\Psi = 0$, and the empty sum works.

(4) implies (1). For a block matrix $[X_{ij}] \in M_{kn}$, item 1 of @ex:psdm-maps gives
$$ [\Psi(X_{ij})] = \sum_{l = 1}^r (I_k \otimes V_l)^*[X_{ij}](I_k \otimes V_l) . $$
Each term is positive semidefinite when $[X_{ij}]$ is, by @lem:psdm-basics.
:::

::: example ex:psdm-transpose-choi (The transpose on $M_2$)
For the transpose, $\Psi(E_{ij}) = E_{ji}$, so
$$ C_\Psi = \begin{pmatrix} E_{11} & E_{21} \\ E_{12} & E_{22} \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
This matrix exchanges the second and the third coordinate. Its eigenvalues are $1$, $1$, $1$ and $-1$, with the eigenvector $(0, 1, -1, 0)$ for $-1$. So the transpose is positive and not completely positive. The proof of @thm:psdm-choi shows more: the positive semidefinite matrix $[E_{ij}] \in M_4$ has the image $C_\Psi$, so the transpose is not even $2$-positive. For $n > 2$ take the block matrix $[E_{ij}]_{i, j = 1}^2$ with $E_{ij} \in M_n$. It equals $vv^*$ for $v = (e_1, e_2) \in \mathbb{C}^{2n}$, and its image contains the matrix above as a principal submatrix. So the transpose on $M_n$ is not $2$-positive either.
:::

When $n = 1$ or $m = 1$, positive maps are completely positive. For $n = 1$, $\Psi(z) = z\Psi(1)$ and $C_\Psi = \Psi(1) \succeq 0$. For $m = 1$ and $x \in \mathbb{C}^n$, let $\bar x$ have the entries $\bar x_i$. Then
$$ x^*C_\Psi x = \sum_{i, j} \bar x_ix_j\Psi(E_{ij}) = \Psi\bigl(\bar x\bar x^*\bigr) \ge 0 , $$
since $\bar x\bar x^*$ has the entries $\bar x_ix_j$ and is positive semidefinite. In both cases @thm:psdm-choi applies. An exercise gives a positive map on $M_2$ that is not $2$-positive and is not the transpose.

::: check chk:psdm-maps
1. Write down the Choi matrix of the identity map on $M_2$, and find its rank.
2. Write the trace $\operatorname{tr} : M_n \to M_1$ in the form of part 4 of @thm:psdm-choi. How many matrices $V_l$ do you need?
3. Check that $(0, 1, -1, 0)$ is an eigenvector of the matrix of @ex:psdm-transpose-choi.
:::
