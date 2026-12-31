---
title: Fan's dominance theorem
---

Section 5.1 showed two matrices whose norms are ordered in opposite ways in two unitarily invariant norms. When is one matrix smaller than another in all of them? There are infinitely many such norms, but $n$ of them are enough.

::: theorem thm:uinv-dominance (Fan's dominance theorem) {lean="none: Mathlib has no unitarily invariant norms"}
For $A, B \in M_n$ the following are equivalent.

1. $\lVert A \rVert_{(k)} \le \lVert B \rVert_{(k)}$ for $k = 1, \dots, n$.
2. $\sigma(A) \prec_w \sigma(B)$.
3. $\lVert A \rVert_\Phi \le \lVert B \rVert_\Phi$ for every symmetric gauge function $\Phi$ on $\mathbb{R}^n$.
:::

::: proof
The lists $\sigma(A)$ and $\sigma(B)$ are decreasing, so $S_k(\sigma(A)) = \lVert A \rVert_{(k)}$ and $S_k(\sigma(B)) = \lVert B \rVert_{(k)}$. Thus parts 1 and 2 say the same thing. Part 2 implies part 3 by part 2 of @lem:uinv-gauge-monotone, since singular values are $\ge 0$. Part 3 implies part 1, since each $\Phi_{(k)}$ is a symmetric gauge function.
:::

We call @thm:uinv-dominance **Fan's dominance theorem**. It turns each weak majorization of singular values into an inequality in every unitarily invariant norm. To prove an inequality in all these norms, it is enough to prove it for the $n$ Ky Fan norms.

::: example ex:uinv-no-dominance (Neither matrix is smaller)
Let $X = \operatorname{diag}(3, 0)$ and $Y = \operatorname{diag}(2.5, 2.5)$, as in Section 5.1. Then $\lVert X \rVert_{(1)} = 3 > 2.5 = \lVert Y \rVert_{(1)}$, but $\lVert X \rVert_{(2)} = 3 < 5 = \lVert Y \rVert_{(2)}$. So neither $\sigma(X) \prec_w \sigma(Y)$ nor $\sigma(Y) \prec_w \sigma(X)$. By the theorem there is a unitarily invariant norm in which $X$ is larger, and one in which $Y$ is larger. On the other hand, $Z = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ has the eigenvalues $3$ and $-1$, so $\sigma(Z) = (3, 1)$. Since $3 \le 3$ and $3 \le 4$, the matrix $X$ is at most $Z$ in every unitarily invariant norm.
:::

For diagonal matrices the theorem gives a picture. Fix $y \in \mathbb{R}^2$ and look at the lists $x$ with $\Phi(x) \le \Phi(y)$ for every symmetric gauge function $\Phi$. Apply the theorem to $\operatorname{diag}(x)$ and $\operatorname{diag}(y)$. By part 3 of @thm:uinv-von-neumann, $\Phi(x) = \lVert \operatorname{diag}(x) \rVert_\Phi$, and $\sigma(\operatorname{diag}(x)) = |x|^\downarrow$. So these are the lists $x$ with $|x|^\downarrow \prec_w |y|^\downarrow$. For $y = (2, 1)$ this means $\max(|x_1|, |x_2|) \le 2$ and $|x_1| + |x_2| \le 3$, which is the octagon of @fig:uinv-dominance.

::: figure fig:uinv-dominance {fig=a17-uinv-dominance width=0.95}
The lists $x \in \mathbb{R}^2$ with $\Phi(x) \le \Phi(2, 1)$ for every symmetric gauge function $\Phi$ form the shaded octagon, with the corners $(\pm 2, \pm 1)$ and $(\pm 1, \pm 2)$. The curves are the sets $\Phi(x) = \Phi(2, 1)$ for $\Phi_\infty$ (blue square), $\Phi_1$ (teal square), $\Phi_2$ (orange circle) and $\Phi_4$ (red). All pass through the black dot $(2, 1)$. See that the octagon is the part common to the two Ky Fan squares, and that the other balls contain it.
:::

The bounds @eq:uinv-gauge-bounds for the list $\sigma(A)$ compare each unitarily invariant norm with the operator norm and the trace norm.

::: corollary cor:uinv-between (Between the operator norm and the trace norm) {lean="none: Mathlib has no unitarily invariant norms"}
For each symmetric gauge function $\Phi$ on $\mathbb{R}^n$ and each $A \in M_n$,
$$ \Phi(e_1) \lVert A \rVert \le \lVert A \rVert_\Phi \le \Phi(e_1) \lVert A \rVert_1 . $$
In particular $\lVert A \rVert \le \lVert A \rVert_\Phi$ when $\Phi(e_1) = 1$, and $\lVert A \rVert_\Phi$ is a continuous function of $A$.
:::

::: proof
Apply @eq:uinv-gauge-bounds to $x = \sigma(A)$. Then $\max_i |x_i| = \sigma_1(A) = \lVert A \rVert$ and $\sum_i |x_i| = \lVert A \rVert_1$. For the continuity, $|\lVert A \rVert_\Phi - \lVert B \rVert_\Phi| \le \lVert A - B \rVert_\Phi \le \Phi(e_1)\lVert A - B \rVert_1$, and $\lVert A - B \rVert_1 \le n \lVert A - B \rVert \le n \lVert A - B \rVert_F$, which is small when all entries of $A - B$ are small.
:::

All the norms $\Phi_p$ and $\Phi_{(k)}$ have $\Phi(e_1) = 1$. Among all the unitarily invariant norms with $\Phi(e_1) = 1$, the operator norm is the smallest and the trace norm is the largest.

::: check chk:uinv-dominance
1. Is $\operatorname{diag}(2, 2)$ at most $\operatorname{diag}(3, 1/2)$ in every unitarily invariant norm?
2. Prove that $\lVert A \rVert_{(k)} \le k\lVert A \rVert$ for $A \in M_n$ and $1 \le k \le n$.
3. For which real $t$ is $\operatorname{diag}(t, 1)$ at most $\operatorname{diag}(3, 1)$ in every unitarily invariant norm?
:::
