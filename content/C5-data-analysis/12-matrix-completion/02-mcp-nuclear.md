---
title: The nuclear norm
---

The rank of a diagonal matrix $\operatorname{diag}(x)$ is the number of nonzero entries of $x$. The lasso of Chapter 4 replaces this count by the 1-norm $\sum_i |x_i|$, which is convex. For a general matrix the same step replaces the number of nonzero singular values by their sum.

## The definition

Write $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$ for the inner product of real $m \times n$ matrices, so that $\langle A, A \rangle = \lVert A \rVert_F^2$. Let $\nu = \min(m, n)$.

::: definition def:mcp-nuclear (Nuclear norm)
Let $A \in \mathbb{R}^{m \times n}$ have the singular values $\sigma_1 \ge \dots \ge \sigma_\nu \ge 0$. The **nuclear norm** of $A$, also called the **trace norm**, is
$$ \lVert A \rVert_* = \sum_{i=1}^\nu \sigma_i . $$
:::

::: lean def:mcp-nuclear
:::

It is the Schatten 1-norm of @def:cond-schatten, so it is a unitarily invariant norm, and @cor:eym-nuclear gives its best approximations of low rank. For $B$ with $\lVert B \rVert_2 \le 1$ the trace inequality @eq:cond-trace-inequality gives $|\langle B, A \rangle| \le \sum_i \sigma_i(A) \sigma_i(B) \le \lVert A \rVert_*$. If $A = U \Sigma V^{\mathsf T}$, the matrix $B = U V^{\mathsf T}$ reaches the bound. So, as in the duality of C3,
$$ \lVert A \rVert_* = \max \{ \langle B, A \rangle : \lVert B \rVert_2 \le 1 \} , $$ {#eq:mcp-dual}
and the nuclear norm is the dual norm (@def:cond-dual-norm) of the spectral norm. A positive semidefinite matrix has its eigenvalues as singular values, so its nuclear norm is its trace (@exr:mcp-psd-trace). This explains the second name.

The next result says that on the spectral unit ball no convex function below the rank is larger than the nuclear norm. We state it without proof.

::: proposition prop:mcp-fazel (Convex envelope of the rank) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear norm and no spectral norm"}
Let $\mathcal{B} = \{ A \in \mathbb{R}^{m \times n} : \lVert A \rVert_2 \le 1 \}$. If $g \colon \mathcal{B} \to \mathbb{R}$ is convex and $g(A) \le \operatorname{rank} A$ for all $A \in \mathcal{B}$, then $g(A) \le \lVert A \rVert_*$ for all $A \in \mathcal{B}$ [@fazel2002].
:::

The nuclear norm is itself such a $g$: on $\mathcal{B}$ each $\sigma_i(A) \le 1$, so $\lVert A \rVert_* = \sum_{i \le \operatorname{rank} A} \sigma_i(A) \le \operatorname{rank} A$. So it is the largest convex function below the rank on $\mathcal{B}$, the convex envelope of the rank.

@fig:mcp-balls compares the unit balls on the symmetric $2 \times 2$ matrices. On the diagonal matrices the nuclear ball is the square $|x| + |z| \le 1$, with its corners on the axes, which hold the matrices of rank one. A small ball that meets a line in general position touches it first at a corner, so it picks a matrix of rank one.

::: figure fig:mcp-balls {fig=c5-mcp-balls width=0.95}
The unit balls of the nuclear norm (shaded), the Frobenius norm and the spectral norm (dashed) on the symmetric $2 \times 2$ matrices. (a) The diagonal matrices $\operatorname{diag}(x, z)$. (b) The matrices of trace $\frac12$, in coordinates where the balls are discs of radius $\frac12$, $\frac{\sqrt 7}{4}$ and $\frac34$, and the matrices of rank one form the circle of radius $\frac14$. The darker disc inside it holds the positive semidefinite matrices, where the nuclear norm is the trace $\frac12$.
:::

## The subdifferential

The nuclear norm is not differentiable at a matrix of low rank, in the same way as $|x|$ at 0. Its subdifferential (@def:cvxf-subgradient) is a set.

::: theorem thm:mcp-subdifferential (Subdifferential of the nuclear norm) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear and spectral norms, from which the subdifferential is built"}
Let $A \in \mathbb{R}^{m \times n}$ have rank $r$ and the compact SVD $A = U_r \Sigma_r V_r^{\mathsf T}$, with $U_r \in \mathbb{R}^{m \times r}$ and $V_r \in \mathbb{R}^{n \times r}$. Then
$$ \partial \lVert A \rVert_* = \{ G : \lVert G \rVert_2 \le 1 , \ \langle G, A \rangle = \lVert A \rVert_* \} = \{ U_r V_r^{\mathsf T} + W : U_r^{\mathsf T} W = 0 , \ W V_r = 0 , \ \lVert W \rVert_2 \le 1 \} . $$
:::

::: proof
*The first set.* $G$ is a subgradient when $\lVert B \rVert_* \ge \lVert A \rVert_* + \langle G, B - A \rangle$ for all $B$. If $\lVert G \rVert_2 \le 1$ and $\langle G, A \rangle = \lVert A \rVert_*$, the right side is $\langle G, B \rangle \le \lVert B \rVert_*$ by @eq:mcp-dual. Conversely, $B = 0$ gives $\langle G, A \rangle \ge \lVert A \rVert_*$ and $B = 2A$ gives $\langle G, A \rangle \le \lVert A \rVert_*$. Then the inequality reads $\langle G, B \rangle \le \lVert B \rVert_*$, and $B = x y^{\mathsf T}$ with unit vectors $x, y$ gives $x^{\mathsf T} G y \le 1$, so $\lVert G \rVert_2 \le 1$.

*The second set.* Let $G$ be in the first set, with the columns $u_i$ of $U_r$ and $v_i$ of $V_r$. Then $\sum_{i \le r} \sigma_i \, u_i^{\mathsf T} G v_i = \langle G, A \rangle = \sum_{i \le r} \sigma_i$, each $u_i^{\mathsf T} G v_i \le 1$, and each $\sigma_i > 0$. So $u_i^{\mathsf T} G v_i = 1$. As $\lVert G v_i \rVert \le 1$, equality in the Cauchy-Schwarz inequality gives $G v_i = u_i$, and in the same way $G^{\mathsf T} u_i = v_i$. Put $W = G - U_r V_r^{\mathsf T}$. Then $W V_r = U_r - U_r = 0$ and $U_r^{\mathsf T} W = V_r^{\mathsf T} - V_r^{\mathsf T} = 0$. With $P = V_r V_r^{\mathsf T}$, $W = W(I - P) = G(I - P)$, so $\lVert W \rVert_2 \le 1$.

Conversely, let $G = U_r V_r^{\mathsf T} + W$ as in the second set. Then $\langle W, A \rangle = \operatorname{tr}(W^{\mathsf T} U_r \Sigma_r V_r^{\mathsf T}) = 0$ and $\langle U_r V_r^{\mathsf T}, A \rangle = \operatorname{tr} \Sigma_r = \lVert A \rVert_*$. Write a vector as $x = V_r a + y$ with $V_r^{\mathsf T} y = 0$. Then $G x = U_r a + W y$, and the two terms are orthogonal because $U_r^{\mathsf T} W = 0$. So $\lVert G x \rVert^2 = \lVert a \rVert^2 + \lVert W y \rVert^2 \le \lVert a \rVert^2 + \lVert y \rVert^2 = \lVert x \rVert^2$.
:::

At $A = 0$ the subdifferential is the spectral unit ball. For $A$ of full rank $\nu$, $U_r$ or $V_r$ is square and orthogonal, so $W = 0$ and the nuclear norm has the gradient $U_r V_r^{\mathsf T}$.

## A variational form

A matrix of rank at most $k$ is a product $U V^{\mathsf T}$ with $k$ columns in each factor. The nuclear norm is the least cost of such a product.

::: theorem thm:mcp-variational (Variational form of the nuclear norm) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear norm"}
Let $Z \in \mathbb{R}^{m \times n}$ and $k \ge \operatorname{rank} Z$. Then
$$ \lVert Z \rVert_* = \min \Big\{ \tfrac12 \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) : U \in \mathbb{R}^{m \times k} , \ V \in \mathbb{R}^{n \times k} , \ U V^{\mathsf T} = Z \Big\} . $$ {#eq:mcp-variational}
:::

::: proof
Let $Z = U_z \Sigma V_z^{\mathsf T}$ be a compact SVD of rank $r$. If $U V^{\mathsf T} = Z$, then
$$ \lVert Z \rVert_* = \operatorname{tr}(U_z^{\mathsf T} Z V_z) = \langle U^{\mathsf T} U_z , V^{\mathsf T} V_z \rangle \le \lVert U^{\mathsf T} U_z \rVert_F \, \lVert V^{\mathsf T} V_z \rVert_F \le \lVert U \rVert_F \, \lVert V \rVert_F \le \tfrac12 \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) , $$
by the Cauchy-Schwarz inequality, because $U_z$ and $V_z$ have orthonormal columns, and by $2st \le s^2 + t^2$. Take $U = [U_z \Sigma^{1/2}, 0]$ and $V = [V_z \Sigma^{1/2}, 0]$, with $k - r$ zero columns. Then $U V^{\mathsf T} = Z$ and $\lVert U \rVert_F^2 = \lVert V \rVert_F^2 = \operatorname{tr} \Sigma = \lVert Z \rVert_*$, so the minimum is reached.
:::

The theorem turns a penalty on the nuclear norm into a penalty of ridge type on two factors. @sec:mcp-als uses it.

::: check chk:mcp-nuclear
1. Find the nuclear norm of $\operatorname{diag}(3, -4)$ and of the $2 \times 2$ matrix with all entries 1.
2. Give a subgradient of $\lVert \cdot \rVert_*$ at $e_1 e_1^{\mathsf T} \in \mathbb{R}^{2 \times 2}$ other than $e_1 e_1^{\mathsf T}$.
3. For $Z$ with the rows $(1, 2)$ and $(2, 4)$, find $U$ and $V$ with one column that reach the minimum in @eq:mcp-variational.
:::
