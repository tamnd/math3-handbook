---
title: Schur products
---

The ordinary product of two positive semidefinite matrices need not be Hermitian. The product entry by entry keeps positivity, and this section proves it.

::: definition def:psdm-schur-product (Schur product) {lean="none: Mathlib has this product as Matrix.hadamard, and we did not tie the definition to it"}
The **Schur product** of two matrices $A = [a_{ij}]$ and $B = [b_{ij}]$ in $M_{m, n}$ is the matrix $A \circ B = [a_{ij}b_{ij}]$ in $M_{m, n}$. It is also called the Hadamard product.
:::

The Schur product is commutative, associative and bilinear. Its unit is the matrix $J$ with all entries $1$, so $J \circ X = X$ for each $X$. For diagonal matrices $D$ and $D'$ we have $D(A \circ B)D' = (DAD') \circ B$, since both sides have the entries $d_ia_{ij}b_{ij}d'_j$. For a vector $v \in \mathbb{C}^n$ let $D_v$ be the diagonal matrix with the diagonal $v$. The matrix $vv^*$ has the entries $v_i\bar v_j$, so
$$ A \circ (vv^*) = D_vAD_v^* . $$ {#eq:psdm-rank-one-product}

## The Schur product theorem

The next result is the **Schur product theorem**.

::: theorem thm:psdm-schur-product (Schur product theorem) {lean="none: Mathlib has the first part as Matrix.PosSemidef.hadamard, but not the definite case with a positive diagonal"}
Let $A, B \in M_n$ be positive semidefinite.

1. The Schur product $A \circ B$ is positive semidefinite.
2. If $A \succ 0$ and all diagonal entries of $B$ are positive, then $A \circ B \succ 0$.
:::

::: proof
Write $B = \sum_{k = 1}^n \mu_kv_kv_k^*$ with eigenvalues $\mu_k \ge 0$ and an orthonormal basis of eigenvectors $v_k$. The Schur product is linear in $B$, so @eq:psdm-rank-one-product gives
$$ A \circ B = \sum_{k = 1}^n \mu_k D_{v_k}AD_{v_k}^* . $$
Each term is positive semidefinite by @lem:psdm-basics, and so is the sum. This proves part 1.

For part 2 let $x \in \mathbb{C}^n$ with $x^*(A \circ B)x = 0$. Then
$$ 0 = \sum_{k = 1}^n \mu_k (D_{v_k}^*x)^*A(D_{v_k}^*x) , $$
and each term is at least $0$. So $D_{v_k}^*x = 0$ for each $k$ with $\mu_k > 0$, since $A \succ 0$. The vector $D_{v_k}^*x$ has the entries $\bar v_{k, i}x_i$. Now suppose $x_i \neq 0$ for some $i$. Then $v_{k, i} = 0$ for all $k$ with $\mu_k > 0$, and $b_{ii} = \sum_k \mu_k|v_{k, i}|^2 = 0$. This is false, so $x = 0$, and $A \circ B \succ 0$.
:::

::: remark rem:psdm-schur-kronecker (A second proof by the Kronecker product)
Let $A, B \succeq 0$ in $M_n$, and put $X = A^{1/2} \otimes B^{1/2}$. By the rules of @prop:tp-kronecker-rules, $X$ is Hermitian and $X^2 = A \otimes B$. So $A \otimes B \succeq 0$ by @lem:psdm-basics. By @def:tp-kronecker, the entry of $A \otimes B$ in the row $(i - 1)n + i$ and the column $(j - 1)n + j$ is $a_{ij}b_{ij}$. So $A \circ B$ is the principal submatrix of $A \otimes B$ in these rows and columns, and it is positive semidefinite. The Lean exercise of this chapter follows this proof.
:::

::: example ex:psdm-unit-product (The unit and a zero diagonal entry)
The matrix $J = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ is positive semidefinite and singular, and $J \circ X = X$ for each $X \in M_2$. So a Schur product with a singular factor can be positive definite, for example $J \circ I = I$. It can also be singular: $J \circ J = J$. In part 2 the diagonal of $B$ matters. For $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} \succ 0$ and $B = \operatorname{diag}(1, 0)$ we get $A \circ B = \operatorname{diag}(2, 0)$, which is singular.
:::

## The norm of a Schur product

The map $B \mapsto A \circ B$ with a fixed positive semidefinite $A$ changes the norm by at most the largest diagonal entry of $A$. The proof combines the theorem with the block test of Section 7.2.

::: corollary cor:psdm-schur-multiplier (The norm of a Schur product) {lean="none: Mathlib does not state this bound"}
Let $A \in M_n$ be positive semidefinite, and let $B \in M_n$ be any matrix. Then
$$ \lVert A \circ B \rVert \le \bigl(\max_i a_{ii}\bigr) \lVert B \rVert . $$ {#eq:psdm-schur-multiplier}
Equality holds for $B = I$.
:::

::: proof
Put $c = \lVert B \rVert$ and $d = \max_i a_{ii}$. If $c = 0$, then $B = 0$. If $d = 0$, then $A = 0$ by part 3 of @lem:psdm-basics. In both cases both sides are $0$. Let $c, d > 0$. Then $B^*B \preceq c^2I$ by part 6 of @lem:psdm-basics, and part 1 of @thm:psdm-block gives
$$ \begin{pmatrix} cI & B \\ B^* & cI \end{pmatrix} \succeq 0 , \qquad \begin{pmatrix} A & A \\ A & A \end{pmatrix} = \begin{pmatrix} I \\ I \end{pmatrix} A \begin{pmatrix} I & I \end{pmatrix} \succeq 0 . $$
Their Schur product is positive semidefinite by @thm:psdm-schur-product. Let $D$ be the diagonal part of $A$. Since $A$ is Hermitian, $A \circ B^* = (A \circ B)^*$, and the product is
$$ \begin{pmatrix} cD & A \circ B \\ (A \circ B)^* & cD \end{pmatrix} \succeq 0 . $$
Add the matrix $c(dI - D) \oplus c(dI - D)$, which is positive semidefinite. So the block matrix with the corners $cdI$ and the block $A \circ B$ is positive semidefinite. Part 1 of @thm:psdm-block gives $(A \circ B)^*(A \circ B) \preceq (cd)^2I$, and part 6 of @lem:psdm-basics gives $\lVert A \circ B \rVert \le cd$. For $B = I$ the product $A \circ I = D$ has the norm $d$.
:::

With $A = J$ the corollary says only $\lVert B \rVert \le \lVert B \rVert$. With $A = I$ it says that the diagonal part of $B$ has norm at most $\lVert B \rVert$.

## Functions entry by entry

For $A \in M_n$ and $k \ge 1$ write $A^{\circ k} = A \circ \dots \circ A$ with $k$ factors, and $A^{\circ 0} = J$. By @thm:psdm-schur-product and induction, $A^{\circ k} \succeq 0$ for $A \succeq 0$. The matrix $J = ee^*$ with $e = (1, \dots, 1)$ is positive semidefinite too.

::: proposition prop:psdm-power-series (Power series entry by entry) {lean="none: Mathlib does not state this"}
Let $f(t) = \sum_{k = 0}^\infty c_kt^k$ with all $c_k \ge 0$, and let the series converge for $|t| < \rho$, where $0 < \rho \le \infty$. Let $A \in M_n$ be positive semidefinite with $\max_i a_{ii} < \rho$. Then the matrix $[f(a_{ij})]$ is positive semidefinite.
:::

::: proof
By part 3 of @lem:psdm-basics, $|a_{ij}| \le (a_{ii}a_{jj})^{1/2} \le \max_i a_{ii} < \rho$. So each series $\sum_k c_ka_{ij}^k$ converges absolutely, and $f(a_{ij})$ is its sum, also for a complex entry $a_{ij}$. The partial sums $\sum_{k = 0}^N c_kA^{\circ k}$ are positive semidefinite by @prop:psdm-cone, and they tend to $[f(a_{ij})]$ entry by entry. The cone is closed.
:::

For example $[e^{a_{ij}}] \succeq 0$ for every positive semidefinite $A$, and $[1/(1 - a_{ij})] \succeq 0$ when all $a_{ii} < 1$. I. J. Schoenberg proved a converse for real matrices. We state it in the form of [@beltonguillotkhareputinar2019, Theorem 2.12].

::: theorem thm:psdm-positive-functions (Schoenberg's theorem on positive functions) {lean="none: stated without proof"}
Let $f : [-1, 1] \to \mathbb{R}$ be continuous. The following are equivalent.

1. The matrix $[f(a_{ij})]$ is positive semidefinite for all $n \ge 1$ and all positive semidefinite $A \in M_n$ with real entries in $[-1, 1]$.
2. $f(t) = \sum_{k = 0}^\infty c_kt^k$ on $[-1, 1]$ with all $c_k \ge 0$ and $\sum_k c_k < \infty$.
:::

We do not prove @thm:psdm-positive-functions, and no proof in this chapter uses it. The step from (2) to (1) has the proof of @prop:psdm-power-series. Here the entries can also be $1$ or $-1$. This makes no difference, since $\sum_k c_k < \infty$ makes the series converge absolutely for all $|t| \le 1$. The source calls the other direction Schoenberg's theorem of 1942 and surveys its later forms.

::: check chk:psdm-schur-product
1. Compute $A \circ A$ for $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, and check that it is positive definite.
2. Show with @prop:psdm-power-series that $\begin{pmatrix} e & e^{-1} \\ e^{-1} & e \end{pmatrix}$ is positive semidefinite. Which matrix $A$ do you use?
3. Why does part 2 of @thm:psdm-schur-product not apply to the pair $A = J$ and $B = I$, although $J \circ I = I$ is positive definite?
:::
