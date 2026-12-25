---
title: Thresholding the singular values
---

Soft thresholding $S_\lambda$ of @def:prox-soft-thresholding is the proximal operator of $\lambda$ times the 1-norm. The nuclear norm is the 1-norm of the singular values, and its proximal operator soft thresholds them. We identify $\mathbb{R}^{m \times n}$ with $\mathbb{R}^{mn}$, so that the Frobenius norm is the Euclidean norm and the proximal operator of @def:prox-operator applies to matrices.

## The operator

::: definition def:mcp-svt (Singular value thresholding)
Let $A = U \operatorname{diag}(\sigma_1, \dots, \sigma_\nu) V^{\mathsf T}$ be an SVD and $\lambda \ge 0$. The **singular value thresholding** of $A$ at $\lambda$, or **SVT**, is
$$ \mathcal{D}_\lambda(A) = U \operatorname{diag}\big( S_\lambda(\sigma_1), \dots, S_\lambda(\sigma_\nu) \big) V^{\mathsf T} , \qquad S_\lambda(\sigma) = \max(\sigma - \lambda, 0) . $$
:::

::: lean def:mcp-svt
:::

If $\sigma_i = \sigma_{i+1}$, the SVD is not unique, but both values move by the same amount, so $\mathcal{D}_\lambda(A)$ does not depend on the choice. Its rank is the number of the $\sigma_i$ above $\lambda$, and $\mathcal{D}_\lambda(A) = 0$ when $\lambda \ge \lVert A \rVert_2$.

::: theorem thm:mcp-svt (The proximal operator of the nuclear norm) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no singular value thresholding and no nuclear norm"}
Let $A \in \mathbb{R}^{m \times n}$ and $\lambda > 0$. Then $\mathcal{D}_\lambda(A)$ is the unique minimizer of
$$ \tfrac12 \lVert A - Z \rVert_F^2 + \lambda \lVert Z \rVert_* $$ {#eq:mcp-prox}
over $Z \in \mathbb{R}^{m \times n}$. So $\mathcal{D}_\lambda = \operatorname{prox}_{\lambda \lVert \cdot \rVert_*}$.
:::

::: proof
The nuclear norm is a norm, so it is convex and continuous, and @prop:prox-well-defined gives one minimizer. By @prop:prox-characterization, $Z$ is the minimizer if and only if $(A - Z) / \lambda \in \partial \lVert Z \rVert_*$. Split the SVD of $A$ into the terms with $\sigma_i > \lambda$, collected in $U_0 \Sigma_0 V_0^{\mathsf T}$, and the other terms $U_1 \Sigma_1 V_1^{\mathsf T}$. Then $Z = \mathcal{D}_\lambda(A) = U_0 (\Sigma_0 - \lambda I) V_0^{\mathsf T}$ is a compact SVD of $Z$, and
$$ A - Z = \lambda U_0 V_0^{\mathsf T} + U_1 \Sigma_1 V_1^{\mathsf T} = \lambda \big( U_0 V_0^{\mathsf T} + W \big) , \qquad W = \lambda^{-1} U_1 \Sigma_1 V_1^{\mathsf T} . $$
The columns of $U_0$ are orthogonal to those of $U_1$, and those of $V_0$ to those of $V_1$, so $U_0^{\mathsf T} W = 0$ and $W V_0 = 0$. The singular values of $W$ are the $\sigma_i / \lambda \le 1$ of the second group, so $\lVert W \rVert_2 \le 1$. By @thm:mcp-subdifferential, $(A - Z) / \lambda \in \partial \lVert Z \rVert_*$.
:::

::: algorithm alg:mcp-svt (Singular value thresholding)
Input: a matrix $A \in \mathbb{R}^{m \times n}$ with $n \le m$, and $\lambda \ge 0$.
1. compute the eigenvalues $\sigma_i^2$ and orthonormal eigenvectors $v_i$ of $A^{\mathsf T} A$
2. $w_i \leftarrow \max(\sigma_i - \lambda, 0) / \sigma_i$, and $w_i \leftarrow 0$ when $\sigma_i = 0$
3. return $Z = A \big( \sum_i w_i v_i v_i^{\mathsf T} \big)$, its rank $\#\{ i : \sigma_i > \lambda \}$ and $\lVert Z \rVert_* = \sum_i \max(\sigma_i - \lambda, 0)$
:::

Since $A v_i = \sigma_i u_i$, step 3 gives $\sum_i (\sigma_i - \lambda)_+ u_i v_i^{\mathsf T}$. The function `SVT` of the package `complete` follows the algorithm, with the symmetric eigensolver of Chapter 10. For the digits $n = 64$, so the eigenproblem is small even when $m = 1797$. The squared singular values lose the small $\sigma_i$ to rounding, but those are set to zero anyway.

## Hard thresholding

The hard thresholding $H_\tau(A)$ keeps the terms of the SVD with $\sigma_i > \tau$ and drops the others. It solves a problem with the rank in place of the nuclear norm:
$$ H_\tau(A) \in \operatorname*{arg\,min}_Z \ \tfrac12 \lVert A - Z \rVert_F^2 + \tfrac{\tau^2}{2} \operatorname{rank} Z . $$
Over the $Z$ of rank $k$ the best is $A_k$, with the value $\frac12 \sum_{j > k} \sigma_j^2 + \frac12 \tau^2 k$, by @thm:eym-mirsky-approximation. Going from $k$ to $k + 1$ changes the value by $\frac12 (\tau^2 - \sigma_{k+1}^2)$, which is negative exactly when $\sigma_{k+1} > \tau$. So the best $k$ is the number of the $\sigma_i$ above $\tau$. Hard thresholding keeps the large singular values intact but jumps when a $\sigma_i$ crosses $\tau$. Soft thresholding moves continuously with $A$, and shrinks every kept value by $\lambda$.

@fig:mcp-svt shows both on the digits of @sec:mcp-opening at $f = \frac12$. The matrix is the centred digits with zeros in the hidden entries, and $\lambda = 105.90$, the third penalty of the path of @sec:mcp-soft-impute. Of the 64 singular values, from $\sigma_1 = 308.75$ down, 33 exceed $\lambda$.

::: figure fig:mcp-svt {fig=c5-mcp-svt width=0.9}
The singular values of the centred digits with the hidden entries set to zero at $f = \frac12$ (hollow), their hard thresholds and their soft thresholds at $\lambda = 105.90$ (dashed).
:::

::: check chk:mcp-svt
1. Find $\mathcal{D}_1(A)$ and $H_1(A)$ for $A = \operatorname{diag}(3, \frac12)$.
2. For which $\lambda$ is $\mathcal{D}_\lambda(A) = 0$?
3. Why does @thm:mcp-svt need the second set of @thm:mcp-subdifferential and not only the first?
:::
