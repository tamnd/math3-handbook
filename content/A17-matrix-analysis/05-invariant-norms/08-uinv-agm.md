---
title: A matrix form of the arithmetic-geometric mean inequality
---

For complex numbers $a$ and $b$ we have $2|\bar ab| \le |a|^2 + |b|^2$, since $(|a| - |b|)^2 \ge 0$. For matrices the product $A^*B$ takes the place of $\bar ab$, and $AA^* + BB^*$ takes the place of $|a|^2 + |b|^2$. The inequality then holds for each singular value. The proof uses a block matrix and a change of sign.

::: theorem thm:uinv-agm (Arithmetic-geometric mean inequality for matrices) {lean="none: Mathlib has no singular values of a complex matrix and no theorem on monotone eigenvalues"}
Let $A, B \in M_n$. Then
$$ 2\sigma_j(A^*B) \le \lambda_j(AA^* + BB^*) \qquad (j = 1, \dots, n) . $$
:::

::: proof
Let $X = (A \ B)$ be the $n \times 2n$ matrix with the blocks $A$ and $B$, and let $S = \operatorname{diag}(I_n, -I_n)$. Then
$$ X^*X = \begin{pmatrix} A^*A & A^*B \\ B^*A & B^*B \end{pmatrix} , \qquad SX^*XS = \begin{pmatrix} A^*A & -A^*B \\ -B^*A & B^*B \end{pmatrix} . $$
So $X^*X - SX^*XS = 2J(A^*B)$, with $J(A^*B) = \begin{pmatrix} 0 & A^*B \\ B^*A & 0 \end{pmatrix}$ as in Chapter 2. The matrix $SX^*XS = (XS)^*(XS)$ is positive semidefinite. Hence $2J(A^*B) \preceq X^*X$, and @prop:wmin-monotone gives $\lambda_j(2J(A^*B)) \le \lambda_j(X^*X)$ for each $j$.

Let $j \le n$. By @lem:wmin-jordan-wielandt, $\lambda_j(J(A^*B)) = \sigma_j(A^*B)$, so the left side is $2\sigma_j(A^*B)$. On the right, $\lambda_j(X^*X) = \sigma_j(X)^2$ by the definition of the singular values. The same lemma gives $\sigma_j(X) = \sigma_j(X^*)$, and $\sigma_j(X^*)^2 = \lambda_j(XX^*)$, since $X^*$ has $n$ columns. Finally $XX^* = AA^* + BB^*$.
:::

The matrix $AA^* + BB^*$ is positive semidefinite, so its eigenvalues are its singular values. Part 1 of @lem:uinv-gauge-monotone then gives the form for norms.

::: corollary cor:uinv-agm-norms (The inequality in norms) {lean="none: Mathlib has no unitarily invariant norms"}
For $A, B \in M_n$ and every symmetric gauge function $\Phi$,
$$ 2\lVert A^*B \rVert_\Phi \le \lVert AA^* + BB^* \rVert_\Phi . $$
:::

::: proof
By @thm:uinv-agm, $2\sigma_j(A^*B) \le \sigma_j(AA^* + BB^*)$ for each $j$. Part 1 of @lem:uinv-gauge-monotone gives $\Phi(2\sigma(A^*B)) \le \Phi(\sigma(AA^* + BB^*))$.
:::

For the operator norm the corollary gives $2\lVert A^*B \rVert \le \lVert AA^* + BB^* \rVert$. The right side can be much smaller than $\lVert A \rVert^2 + \lVert B \rVert^2 = \lVert AA^* \rVert + \lVert BB^* \rVert$, which the triangle inequality gives. For $A = \operatorname{diag}(1, 0)$ and $B = \operatorname{diag}(0, 1)$ we have $A^*B = 0$ and $AA^* + BB^* = I$, with the norm $1$, while $\lVert A \rVert^2 + \lVert B \rVert^2 = 2$.

::: check chk:uinv-agm
1. Check @thm:uinv-agm for $A = \operatorname{diag}(1, 2)$ and $B = \operatorname{diag}(3, 1)$.
2. What does the theorem say for $n = 1$?
3. Why is $(XS)^*(XS) = SX^*XS$?
:::
