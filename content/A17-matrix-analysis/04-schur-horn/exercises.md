---
title: Exercises
---

::: exercise exr:shor-three-three-zero {level=1}
Is $(3, 3, 0)$ the diagonal of a real symmetric matrix with the eigenvalues $4, 2, 0$? If it is, find such a matrix.
:::

::: exercise exr:shor-two-by-two {level=1}
Find all real symmetric $2 \times 2$ matrices with the diagonal $(4, 4)$ and the eigenvalues $7$ and $1$. Then find all complex Hermitian ones.
:::

::: exercise exr:shor-pinch-three {level=1}
Let $A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$. Find the pinching $\mathcal{C}(A)$ for the blocks of sizes $2$ and $1$. Write it as an average of two unitary conjugates of $A$, and check that $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

::: exercise exr:shor-bounds-diag {level=1}
Let $A = \operatorname{diag}(3, 1, 0)$, and let $B$ be diagonal with the entries $2, 1, 0$ in some order. Find $\lambda(A + B)$ for each of the six orders. Compare the six lists with the two bounds of @cor:shor-lidskii-bounds.
:::

::: exercise exr:shor-hadamard {level=2}
Let $A$ be positive semidefinite. Prove Hadamard's inequality $\det A \le a_{11}a_{22} \cdots a_{nn}$. Use @thm:shor-schur and the convex function $-\log$ on $(0, \infty)$, and treat the case $\det A = 0$ apart.
:::

::: exercise exr:shor-diag-equals {level=2}
Let $A \in H_n$. Prove that the diagonal of $A$ is a list of the eigenvalues of $A$ in some order if and only if $A$ is diagonal.
:::

::: exercise exr:shor-unistochastic-three {level=2}
1. Prove that the doubly stochastic matrix $\frac12 \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$ is not unistochastic.
2. Prove that $\frac13 \mathbf{1}\mathbf{1}^T$ is unistochastic. Use $U = \frac{1}{\sqrt 3}(\omega^{(j - 1)(l - 1)})_{j, l}$ with $\omega = e^{2\pi i/3}$.
3. Prove that no real orthogonal $3 \times 3$ matrix $Q$ has $q_{jl}^2 = 1/3$ for all $j, l$.
:::

::: exercise exr:shor-trace-exp {level=2}
Prove that $A \mapsto \operatorname{tr} e^A$ is convex on $H_n$, that $\operatorname{tr} e^A \ge e^{a_{11}} + \dots + e^{a_{nn}}$, and that $\operatorname{tr} e^A \ge n e^{(\operatorname{tr} A)/n}$.
:::

::: exercise exr:shor-l1-bound {level=2}
Let $A, B \in H_n$. Prove that
$$ \sum_{i = 1}^n |\lambda_i(A) - \lambda_i(B)| \le \sum_{i = 1}^n \sigma_i(A - B) . $$
:::

::: exercise exr:shor-frames {level=2}
Let $1 \le k \le n$ and $a_1, \dots, a_n \ge 0$. Prove that there are vectors $v_1, \dots, v_n \in \mathbb{C}^k$ with $\|v_i\| = a_i$ and $\sum_i v_iv_i^* = I_k$ if and only if $a_i \le 1$ for each $i$ and $a_1^2 + \dots + a_n^2 = k$. Use the $k \times n$ matrix $V$ with the columns $v_i$ and @cor:shor-projection.
:::

::: exercise exr:shor-lean-diagonal {level=2 lean=true}
Prove in Lean, with `Matrix.IsHermitian` of Mathlib, that each diagonal entry of a Hermitian complex matrix has the imaginary part $0$.
:::

::: exercise exr:shor-unitary-diagonal {level=3}
Prove that $(d_1, d_2) \in \mathbb{C}^2$ is the diagonal of a unitary $2 \times 2$ matrix if and only if $|d_1| = |d_2| \le 1$.
:::

::: exercise exr:shor-rank-one-sum {level=3}
Let $n \ge 2$ and $\alpha \ge \beta > 0$. Let $A, B \in H_n$ with $\lambda(A) = (\alpha, 0, \dots, 0)$ and $\lambda(B) = (\beta, 0, \dots, 0)$. So each of $A$ and $B$ has two distinct eigenvalues, and the eigenvalue $0$ has the multiplicity $n - 1$. Prove that the possible lists $\lambda(A + B)$ are exactly the lists $(\gamma, \alpha + \beta - \gamma, 0, \dots, 0)$ with $\alpha \le \gamma \le \alpha + \beta$. Express $\gamma$ through $c = |\langle u, v \rangle|$, where $A = \alpha uu^*$ and $B = \beta vv^*$ with unit vectors $u$ and $v$.
:::

::: exercise exr:shor-equality {level=3}
Let $A, B \in H_n$ with $\lambda(A + B) = \lambda(A) + \lambda(B)$. Prove that there is an orthonormal basis $u_1, \dots, u_n$ with $Au_i = \lambda_i(A)u_i$ and $Bu_i = \lambda_i(B)u_i$ for each $i$. Deduce that $AB = BA$. Your proof must allow repeated eigenvalues.
:::

::: exercise exr:shor-horn-three {level=4}
This exercise proves Horn's theorem for $n = 3$ by slices, with @lem:shor-rotation but without @thm:shor-horn. Let $\lambda_1 \ge \lambda_2 \ge \lambda_3$. Let $D$ be the set of the diagonals of the real symmetric matrices with these eigenvalues. Let $M$ be the set of the lists $x \in \mathbb{R}^3$ with $x \prec \lambda$.

1. Show that $x \in M$ if and only if $\lambda_3 \le x_i \le \lambda_1$ for each $i$ and $x_1 + x_2 + x_3 = \lambda_1 + \lambda_2 + \lambda_3$.
2. Let $\lambda_2 \le s \le \lambda_1$. Start with $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, use one rotation $R_{12}(\theta)$ and then one rotation $R_{23}(\phi)$, and show that $D$ contains each list $(s, t, \lambda_1 + \lambda_2 + \lambda_3 - s - t)$ with $\lambda_3 \le t \le \lambda_1 + \lambda_2 - s$.
3. Let $\lambda_3 \le s \le \lambda_2$. Start with $\operatorname{diag}(\lambda_2, \lambda_1, \lambda_3)$, use $R_{13}(\theta)$ and then $R_{23}(\phi)$, and show that $D$ contains each such list with $\lambda_2 + \lambda_3 - s \le t \le \lambda_1$.
4. Show with part 1 that each $x \in M$ lies in one of the sets of parts 2 and 3. Conclude with @thm:shor-schur that $D = M$, and that $D$ is convex.
:::

## Talk about it

- Explain to a friend, with @fig:shor-rotation, why one rotation of $\operatorname{diag}(3, 1, 0)$ cannot give the diagonal $(4/3, 4/3, 4/3)$.
- In the proof of Li and Mathias, what goes wrong if we skip the shift and take the positive part of $A - B$ at once?
- Small project: with `examples/A17/schurhorn`, build real symmetric matrices with random diagonals $d \prec \lambda$, count the rotations, and compare the count with $n - 1$.
