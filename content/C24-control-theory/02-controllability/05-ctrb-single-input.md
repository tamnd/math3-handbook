---
title: One input and the controller form
---

The equation $y'' + a_1 y' + a_2 y = u$ of a mass on a spring with friction becomes a system with the state $z = (y, y')$:
$$ z' = \begin{bmatrix} 0 & 1 \\ -a_2 & -a_1 \end{bmatrix} z + \begin{bmatrix} 0 \\ 1 \end{bmatrix} u . $$
Here $\mathcal{C} = \begin{bmatrix} 0 & 1 \\ 1 & -a_1 \end{bmatrix}$ has the determinant $-1$, so the pair is controllable for all $a_1$ and $a_2$. This section shows the converse: each controllable pair with one input is such an equation of order $n$ in suitable coordinates. The coordinates are unique, and Chapter 4 uses them to place the eigenvalues of $A + bk$.

## The theorem

For $m = 1$ we write $b$ for the column $B$. Let the characteristic polynomial of $A$ be
$$ \chi_A(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \dots + a_{n-1} s + a_n , $$
and let $A_c$ be the $n \times n$ matrix with ones directly above the diagonal, the last row $(-a_n, -a_{n-1}, \dots, -a_1)$, and zeros elsewhere. Recall a cyclic vector from @def:rcf-cyclic-subspace: $b$ is cyclic for $A$ if $b, Ab, A^2 b, \dots$ span $\mathbb{R}^n$.

::: theorem thm:ctrb-companion (Controller form) {lean="none: no Lean tie is planned"}
Let $b \in \mathbb{R}^n$.

1. The pair $(A, b)$ is controllable if and only if $b$ is a cyclic vector of $A$. Such a $b$ exists if and only if the [[minimal-polynomial|minimal polynomial]] of $A$ equals $\chi_A$.
2. If $(A, b)$ is controllable, there is exactly one invertible matrix $S$ with
$$ S^{-1} A S = A_c , \qquad S^{-1} b = e_n . $$ {#eq:ctrb-controller-form}
It is $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_n)^{-1}$.
3. In the coordinates $z = S^{-1} x$ the system reads $z_k' = z_{k+1}$ for $k < n$, and $z_1$ solves
$$ z_1^{(n)} + a_1 z_1^{(n-1)} + \dots + a_{n-1} z_1' + a_n z_1 = u . $$ {#eq:ctrb-order-n}
:::

::: proof
Part 1. By @thm:minp-cayley-hamilton the span of $b, Ab, A^2 b, \dots$ is the span of the $n$ columns of $\mathcal{C}(A, b) = [b, Ab, \dots, A^{n-1} b]$. So $b$ is cyclic exactly when this matrix has rank $n$, which is controllability by @thm:ctrb-kalman. By @cor:rcf-cyclic-test, $A$ has a cyclic vector exactly when its minimal polynomial equals $\chi_A$.

Part 2, existence. Put $v_n = b$ and $v_k = A v_{k+1} + a_{n-k} b$ for $k = n - 1, \dots, 1$. By induction,
$$ v_k = A^{n-k} b + a_1 A^{n-k-1} b + \dots + a_{n-k} b . $$
So $v_k$ is $A^{n-k} b$ plus a combination of lower powers. The vectors $v_n, v_{n-1}, \dots, v_1$ come from $b, Ab, \dots, A^{n-1} b$ by a triangular change with ones on the diagonal, so they form a basis, and $S = [v_1, \dots, v_n]$ is invertible. For $k \ge 2$ the definition gives $A v_k = v_{k-1} - a_{n-k+1} v_n$. For $k = 1$,
$$ A v_1 = A^n b + a_1 A^{n-1} b + \dots + a_{n-1} A b = \chi_A(A) b - a_n b = -a_n v_n $$
by @thm:minp-cayley-hamilton. Column $k$ of $S^{-1} A S$ holds the coordinates of $A v_k$ in this basis: $-a_n e_n$ for $k = 1$, and $e_{k-1} - a_{n-k+1} e_n$ for $k \ge 2$. These are the columns of $A_c$. Also $S^{-1} b = S^{-1} v_n = e_n$.

Part 2, uniqueness. Let $S$ satisfy @eq:ctrb-controller-form. By @eq:ctrb-coordinates, $\mathcal{C}(A_c, e_n) = S^{-1} \mathcal{C}(A, b)$. Both matrices have rank $n$, so $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_n)^{-1}$, and no other $S$ is possible.

Part 3. The rows of $z' = A_c z + e_n u$ are $z_k' = z_{k+1}$ for $k < n$ and $z_n' = -a_n z_1 - \dots - a_1 z_n + u$. The first rows give $z_k = z_1^{(k-1)}$, so $z_1$ has $n - 1$ continuous derivatives, and $z_1^{(n-1)} = z_n$ is absolutely continuous. The last row becomes @eq:ctrb-order-n, for almost every $t$.
:::

The pair $(A_c, e_n)$ is the **controller canonical form** of $(A, b)$. It depends only on $\chi_A$. Each controllable pair $(A, b)$ with the same characteristic polynomial has the same controller form, so two such pairs are related by a unique change of coordinates.

Compare @thm:rcf-cyclic-companion. In the basis $b, Ab, \dots, A^{n-1} b$ the matrix of $A$ is the companion matrix $C(\chi_A)$ of A2, with ones below the diagonal and the last column $(-a_n, \dots, -a_1)$, and $b$ becomes $e_1$. The controller form is the transpose, $A_c = C(\chi_A)^{\mathsf T}$, with the input in the last coordinate. The transpose is the form that turns into the single equation @eq:ctrb-order-n, and this volume uses it from now on.

::: example ex:ctrb-controller-form (A controller form by hand)
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ and $b = e_2$. Then $Ab = (1, 2)^{\mathsf T}$, $\det \mathcal{C}(A, b) = -1$, and $\chi_A(s) = (s - 1)(s - 2) = s^2 - 3s + 2$. So $a_1 = -3$, $a_2 = 2$ and
$$ A_c = \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix} , \qquad v_2 = b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad v_1 = Ab - 3b = \begin{bmatrix} 1 \\ -1 \end{bmatrix} , \qquad S = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} . $$
Check: $AS = \begin{bmatrix} 0 & 1 \\ -2 & 2 \end{bmatrix} = S A_c$. In the new coordinates $z_1 = x_1$, and $z_1'' - 3 z_1' + 2 z_1 = u$.
:::

With one input the condition on the minimal polynomial cannot be dropped. For $A = I_2$ the minimal polynomial is $s - 1$, while $\chi_A(s) = (s - 1)^2$. Each $b$ gives $Ab = b$, so $\mathcal{C}(A, b)$ has rank at most $1$, and no single input controls this system. With two inputs, $B = I_2$ works.

::: check chk:ctrb-single-input
1. Write the controller form of $A = \operatorname{diag}(-1, -2)$ with $b = (1, 1)^{\mathsf T}$, and the equation @eq:ctrb-order-n.
2. For which real $\lambda_1, \lambda_2$ has $A = \operatorname{diag}(\lambda_1, \lambda_2)$ a cyclic vector?
3. In @ex:ctrb-controller-form, compute $\mathcal{C}(A_c, e_2)$ and check the formula $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_2)^{-1}$.
:::
