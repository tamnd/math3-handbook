---
title: Exercises
---

::: exercise exr:uinv-ky-fan-small {level=1}
Find the Ky Fan norms $\lVert \cdot \rVert_{(1)}$ and $\lVert \cdot \rVert_{(2)}$ of
$$ A = \begin{pmatrix} 1 & 0 \\ 0 & -2 \end{pmatrix} , \qquad B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad C = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix} . $$
For which pairs is one matrix at most the other in every unitarily invariant norm?
:::

::: exercise exr:uinv-rank-one {level=1}
Let $A$ have rank $1$. Prove that $\lVert A \rVert_\Phi = \Phi(e_1)\lVert A \rVert$ for every symmetric gauge function $\Phi$. Find $\lVert A \rVert_p$ for $A = \begin{pmatrix} 3 & 0 \\ 4 & 0 \end{pmatrix}$ and each $p$.
:::

::: exercise exr:uinv-dual-operator {level=1}
Let $B = \operatorname{diag}(a, b)$ with complex $a$ and $b$. Find a matrix $A$ with $\lVert A \rVert \le 1$ and $\operatorname{tr} A^*B = |a| + |b|$. Use @cor:uinv-holder to prove that $|a| + |b|$ is the largest such value.
:::

::: exercise exr:uinv-compound-e3 {level=1}
Find $C_2(E)$ for
$$ E = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} , $$
and check that $\det C_2(E) = (\det E)^2$.
:::

::: exercise exr:uinv-nearest-two {level=1}
Find a unitary matrix that is nearest to $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ in every unitarily invariant norm, and its distance from $A$ in the Frobenius norm. For a positive semidefinite $2 \times 2$ matrix $M \ne 0$ you can use $M^{1/2} = (M + \sqrt{\det M} \, I)/\sqrt{\operatorname{tr} M + 2\sqrt{\det M}}$.
:::

::: exercise exr:uinv-unitary-hull {level=2}
Prove that the set $\{A \in M_n : \lVert A \rVert \le 1\}$ is the convex hull of the unitary matrices. For $A = U\operatorname{diag}(s)V^*$ with $0 \le s_i \le 1$, use the matrices $U\operatorname{diag}(\varepsilon)V^*$ with $\varepsilon \in \{1, -1\}^n$ and the weights $\prod_i (1 + \varepsilon_is_i)/2$.
:::

::: exercise exr:uinv-ky-fan-not-schatten {level=2}
Prove that there is no constant $c$ and no $p \in [1, \infty]$ with $\lVert A \rVert_{(2)} = c\lVert A \rVert_p$ for all $A \in M_3$. Then show that each Ky Fan norm on $M_2$ is a Schatten norm.
:::

::: exercise exr:uinv-trace-equality {level=2}
Prove that equality holds in @eq:uinv-trace for $B = A^*$, and for $B = A$ when $A$ is Hermitian. Show that it fails for $B = A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: exercise exr:uinv-three-holder {level=2}
Let $1 \le p, q < \infty$ and $1/r = 1/p + 1/q$. Prove that
$$ \Big( \sum_{i = 1}^n \sigma_i(AB)^r \Big)^{1/r} \le \lVert A \rVert_p \lVert B \rVert_q \qquad (A, B \in M_n) . $$
Use @thm:uinv-horn-product, @prop:majz-log and @lem:uinv-holder-lists with the exponents $p/r$ and $q/r$.
:::

::: exercise exr:uinv-nearest-psd {level=2}
Let $A \in M_n$, $H = (A + A^*)/2 = \sum_i \lambda_iu_iu_i^*$ with an orthonormal eigenbasis $u_1, \dots, u_n$, and $H_+ = \sum_i \max(\lambda_i, 0)u_iu_i^*$. Prove that $\lVert A - H_+ \rVert_F \le \lVert A - X \rVert_F$ for every positive semidefinite $X$. First show that $\lVert A - X \rVert_F^2 = \lVert H - X \rVert_F^2 + \lVert (A - A^*)/2 \rVert_F^2$.
:::

::: exercise exr:uinv-frobenius-between {level=2}
Prove that $\lVert A \rVert_F^2 \le \lVert A \rVert_1 \lVert A \rVert$ for $A \in M_n$. When does equality hold?
:::

::: exercise exr:uinv-pinching-norm {level=2}
Let $\mathcal{C}(A)$ be a pinching of $A \in M_n$, as in Chapter 4. Prove that $\lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$ for every symmetric gauge function $\Phi$. Deduce that $\Phi(|a_{11}|, \dots, |a_{nn}|) \le \lVert A \rVert_\Phi$.
:::

::: exercise exr:uinv-lean-diagonal {level=2 lean=true}
Prove in Lean, with Mathlib, that $\operatorname{diag}(d)^*\operatorname{diag}(d) = \operatorname{diag}(\bar d_1 d_1, \dots, \bar d_n d_n)$ for $d \in \mathbb{C}^n$, and that $\bar z z = |z|^2$ for $z \in \mathbb{C}$. Then explain in words, without Lean, why this gives $\lVert \operatorname{diag}(d) \rVert_1 = |d_1| + \dots + |d_n|$.
:::

::: exercise exr:uinv-p-less-one {level=3}
Let $0 < p \le 1$. Prove that $\sum_i \sigma_i(A + B)^p \le \sum_i \sigma_i(A)^p + \sum_i \sigma_i(B)^p$ for $A, B \in M_n$. Follow these steps.

1. Let $X$ be positive semidefinite, $s > 0$, and $E$ an orthogonal projection. Prove that $\sum_i \min(\lambda_i(X), s) \le s\operatorname{rank} E + \operatorname{tr}((I - E)X)$. Use @thm:wmin-ky-fan.
2. Let $P, Q$ be positive semidefinite. Apply step 1 to $X = P + Q$, where $E$ is the projection onto the span of the eigenvectors of $P$ and of $Q$ with eigenvalues $> s$. Deduce that $g_{P + Q}(s) \le g_P(s) + g_Q(s)$, where $g_X(s) = \sum_i \min(\lambda_i(X), s)$.
3. For $0 < p < 1$ and $t \ge 0$ prove that $t^p = p(1 - p)\int_0^\infty \min(t, s)s^{p - 2}\,ds$. Deduce that $\sum_i \lambda_i(P + Q)^p \le \sum_i \lambda_i(P)^p + \sum_i \lambda_i(Q)^p$.
4. Let $A + B = WR$ be a polar decomposition. Write $R = W^*A + W^*B$ as a sum of two Hermitian parts, and use @lem:uinv-real-part and @prop:wmin-monotone.
:::

::: exercise exr:uinv-weyl-two {level=3}
Let $\lambda_1, \lambda_2 \in \mathbb{C}$ with $|\lambda_1| \ge |\lambda_2|$, and let $s_1 \ge s_2 \ge 0$ with $|\lambda_1| \le s_1$ and $|\lambda_1\lambda_2| = s_1s_2$. Prove that there is a $c \ge 0$ such that $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ has the singular values $s_1$ and $s_2$. So the conditions of @thm:uinv-weyl-majorant are the only ones for $n = 2$.
:::

::: exercise exr:uinv-scalar-distance {level=3}
Let $A \in M_n$.

1. Prove that $\min_{\lambda \in \mathbb{C}} \lVert A - \lambda I \rVert_F$ is reached at $\lambda = \operatorname{tr}A/n$, and that the minimum is $(\lVert A \rVert_F^2 - |\operatorname{tr} A|^2/n)^{1/2}$.
2. For $A = \operatorname{diag}(0, 1, 3)$ find the minimum of $\lVert A - \lambda I \rVert$, and compare the minimizer with that of part 1.
3. Prove that $\lVert A - (\operatorname{tr} A/n)I \rVert_\Phi \le 2\lVert A - \lambda I \rVert_\Phi$ for every $\lambda \in \mathbb{C}$ and every symmetric gauge function $\Phi$. Show first that $\lVert (\operatorname{tr} X/n)I \rVert_\Phi \le \lVert X \rVert_\Phi$.
:::

::: exercise exr:uinv-weyl-converse {level=4}
Let $\lambda \in \mathbb{C}^n$ with $|\lambda_1| \ge \dots \ge |\lambda_n|$, and let $\sigma_1 \ge \dots \ge \sigma_n \ge 0$ with $|\lambda| \prec_{\log} \sigma$. Prove that there is an upper triangular matrix with the diagonal $\lambda$ and the singular values $\sigma$. Use induction on $n$, and follow these steps for $n \ge 2$.

1. If $\lambda_1 = 0$, use the matrix with $\sigma_1, \dots, \sigma_{n - 1}$ above the diagonal. If $0 < |\lambda_1| \le \sigma_n$, prove that all $|\lambda_i|$ and all $\sigma_i$ are equal.
2. Otherwise let $j$ be the largest index with $\sigma_j \ge |\lambda_1|$, put $\mu = \sigma_j\sigma_{j + 1}/|\lambda_1|$, and show that $(\lambda_2, \dots, \lambda_n)$ and $\sigma' = (\sigma_1, \dots, \sigma_{j - 1}, \mu, \sigma_{j + 2}, \dots, \sigma_n)$ satisfy the same conditions.
3. Let $A' = U'D'V'^*$ be the matrix that the induction gives for these lists, with $D' = \operatorname{diag}(\sigma')$. Take $M = \begin{pmatrix} \lambda_1 & y^* \\ 0 & A' \end{pmatrix}$ with $y = cV'e_j$ and a suitable $c \ge 0$, and use @exr:uinv-weyl-two. The number $\mu$ can be larger than $|\lambda_1|$. Show first that the singular values of $\begin{pmatrix} a & c \\ 0 & b \end{pmatrix}$ do not change when you exchange $a$ and $b$.
:::

## Talk about it

- Explain to a friend, with @fig:uinv-lowrank, why the best approximation of rank $1$ is unique in the Frobenius norm but not in the operator norm.
- Weyl's theorem compares products of eigenvalues with products of singular values. Why does no single inequality $|\lambda_j| \le \sigma_j$ hold for $j \ge 2$? Find a $2 \times 2$ example.
- Small project: with `examples/A17/norms`, compute the best approximations of rank $k$ of random matrices, and check @thm:uinv-mirsky and the Ky Fan norms of the errors.
