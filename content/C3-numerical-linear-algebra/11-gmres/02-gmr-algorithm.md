---
title: The algorithm
---

C1 defined GMRES with the start $x_0 = 0$ (@def:itm-gmres). From a general start $x_0$ with residual $r_0 = b - A x_0$, step $k$ of GMRES takes the vector $x_k \in x_0 + \mathcal{K}_k(A, r_0)$ with the smallest residual $\lVert r_k \rVert = \lVert b - A x_k \rVert$. In this chapter $A$ is a real nonsingular $n \times n$ matrix and the norm is the 2-norm.

## The small least squares problem

Run the Arnoldi process (@alg:arn-arnoldi) from $v_1 = r_0 / \beta$, $\beta = \lVert r_0 \rVert$. A vector of $x_0 + \mathcal{K}_k$ is $x = x_0 + V_k y$ with $y \in \mathbb{R}^k$. The Arnoldi relation $A V_k = V_{k + 1} \tilde{H}_k$ (@thm:arn-arnoldi-relation) and $r_0 = \beta V_{k + 1} e_1$ give
$$ b - A x = r_0 - A V_k y = V_{k + 1} \bigl( \beta e_1 - \tilde{H}_k y \bigr) . $$ {#eq:gmr-residual}
The columns of $V_{k + 1}$ are orthonormal, so $\lVert b - A x \rVert = \lVert \beta e_1 - \tilde{H}_k y \rVert$. The problem of size $n$ becomes a least squares problem of size $(k + 1) \times k$.

GMRES solves this problem by Givens rotations. Let $G_j$ be the rotation in the coordinates $j$ and $j + 1$ with cosine $c_j$ and sine $s_j$,
$$ \begin{pmatrix} c_j & s_j \\ -s_j & c_j \end{pmatrix} , \qquad c_j^2 + s_j^2 = 1 . $$
At step $k$ the rotations $G_1, \dots, G_{k - 1}$ of the earlier steps act on the new column of $\tilde{H}_k$. Then $G_k$ is chosen to set its entry $h_{k + 1, k}$ to zero. The same rotations act on $\beta e_1$. Let $\gamma_1 = \beta$. @fig:gmr-givens shows the patterns for $k = 4$.

::: figure fig:gmr-givens {fig=c3-gmr-givens width=0.85}
The rotations at step 4. Shaded entries are nonzero. $G_1, G_2, G_3$ were chosen at earlier steps and act on the new last column. $G_4$ acts on rows 4 and 5 (dashed) and zeroes $h_{5, 4}$. The last entry of the right side is $\gamma_5$, and $\lvert \gamma_5 \rvert$ is the residual norm.
:::

::: proposition prop:gmr-givens-residual (The residual from the rotations) {lean="none: the statement is about the Givens rotations of the GMRES algorithm step by step, and Mathlib has no Givens rotations and no Arnoldi process"}
Let $Q_k = G_k \cdots G_1$. Then $Q_k \tilde{H}_k = \begin{pmatrix} R_k \\ 0 \end{pmatrix}$ with $R_k$ upper triangular, and $Q_k \beta e_1 = (g_1, \dots, g_k, \gamma_{k + 1})^{\mathsf T}$, where
$$ g_k = c_k \gamma_k , \qquad \gamma_{k + 1} = -s_k \gamma_k . $$
If $R_k$ is nonsingular, the GMRES vector is $x_k = x_0 + V_k R_k^{-1} (g_1, \dots, g_k)^{\mathsf T}$ and
$$ \lVert r_k \rVert = \lvert \gamma_{k + 1} \rvert = \beta \, \lvert s_1 s_2 \cdots s_k \rvert . $$ {#eq:gmr-sines}
:::

::: proof
The rotations $G_1, \dots, G_{k - 1}$ make the first $k - 1$ columns upper triangular, by induction on $k$. They do not touch row $k + 1$, so the new column has the entry $h_{k + 1, k}$ in that row and some entry $\rho$ in row $k$. With $c_k = \rho / \sqrt{\rho^2 + h_{k + 1, k}^2}$ and $s_k = h_{k + 1, k} / \sqrt{\rho^2 + h_{k + 1, k}^2}$, the rotation $G_k$ sets the entry in row $k + 1$ to zero. The vector $Q_{k - 1} \beta e_1$ has the entry $\gamma_k$ in row $k$ and zero in row $k + 1$, so $G_k$ changes them to $c_k \gamma_k$ and $-s_k \gamma_k$.

$Q_k$ is orthogonal, so $\lVert \beta e_1 - \tilde{H}_k y \rVert^2 = \lVert g - R_k y \rVert^2 + \gamma_{k + 1}^2$ with $g = (g_1, \dots, g_k)^{\mathsf T}$. The first term is zero at $y = R_k^{-1} g$, and $\gamma_{k + 1}$ does not depend on $y$. The product formula follows from $\gamma_{k + 1} = -s_k \gamma_k$ by induction.
:::

So GMRES knows $\lVert r_k \rVert$ after each step without forming $x_k$, and it forms $x_k$ once, at the end. Each step costs one product with $A$, about $4 n k$ operations for modified Gram-Schmidt, and $O(k)$ for the rotations. After $k$ steps the work is about $2 n k^2$ besides the products, and the storage is $k + 1$ vectors of length $n$.

::: algorithm alg:gmr-gmres (GMRES with rotations)
1. $r_0 \leftarrow b - A x_0$, $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$
2. for $k = 1, 2, \dots$
3. | one step of @alg:arn-arnoldi: column $k$ of $\tilde{H}_k$ and $v_{k + 1}$
4. | apply $G_1, \dots, G_{k - 1}$ to column $k$, then choose $G_k$ that zeroes $h_{k + 1, k}$
5. | $g_k \leftarrow c_k \gamma_k$, $\ \gamma_{k + 1} \leftarrow -s_k \gamma_k$
6. | if $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$ or $h_{k + 1, k} = 0$, leave the loop
7. solve $R_k y = (g_1, \dots, g_k)^{\mathsf T}$ by back substitution, $x_k \leftarrow x_0 + V_k y$
:::

The Go function `GMRES` of `examples/C3/gmres` follows these lines. The Arnoldi process stops when $h_{k + 1, k} = 0$. For GMRES this is a good event.

::: proposition prop:gmr-breakdown (A breakdown gives the solution) {lean="none: the proof uses the Arnoldi relation in the case h_(k+1,k) = 0, thm:arn-arnoldi-relation, which is also not stated"}
If $h_{k + 1, k} = 0$, then $x_k$ solves $A x = b$.
:::

::: proof
Then $A V_k = V_k H_k$. If $H_k y = 0$, then $A V_k y = 0$, so $y = 0$, since $A$ is nonsingular and $V_k$ has orthonormal columns. So $H_k$ is nonsingular. $G_1, \dots, G_{k - 1}$ act on rows 1 to $k$ and make $H_k$ triangular with last diagonal entry $\rho$, so $\rho \ne 0$, $s_k = 0$, and $\lVert r_k \rVert = 0$ by @eq:gmr-sines.
:::

In floating point the true residual $b - A x_k$ can differ from $\lvert \gamma_{k + 1} \rvert$, so a program checks it once at the end, with one more product. @sec:gmr-bicg states how close the two stay.

::: check chk:gmr-algorithm
1. Why is $\lVert b - A x \rVert = \lVert \beta e_1 - \tilde{H}_k y \rVert$ for $x = x_0 + V_k y$?
2. What does $\lvert s_k \rvert = 1$ mean for the residual at step $k$?
3. Why does $h_{k + 1, k} = 0$ give the exact solution?
:::
