---
title: Exercises
---

::: exercise exr:hinn-n-three {level=1}
List the tables that give $N_{\lambda\mu}$ for all $\lambda, \mu \vdash 3$, and compare with @ex:hinn-matrices-three. Then compute $N_{(2,2),\mu}$ for the five partitions $\mu$ of $4$.
:::

::: exercise exr:hinn-h21-p21 {level=1}
Compute $\langle h_{21}, p_{21} \rangle$ in two ways: with the power sums, and as a coefficient of $p_{21}$ in the basis $m_\mu$.
:::

::: exercise exr:hinn-e3-h3 {level=1}
Compute $\langle e_3, h_3 \rangle$ and $\langle e_{21}, h_{21} \rangle$.
:::

::: exercise exr:hinn-p21-m {level=1}
Write $p_{21}$ in the basis $m_\mu$ of $\Lambda^3$ with the numbers $R_{\lambda\mu}$.
:::

::: exercise exr:hinn-skew-small {level=1}
Compute $e_1^\perp h_n$ and $h_2^\perp e_n$ for all $n \ge 0$.
:::

::: exercise exr:hinn-hh-tables {level=2}
Show that $\langle h_\lambda, h_\mu \rangle = N_{\lambda\mu}$, the number of contingency tables with row sums $\lambda$ and column sums $\mu$.
:::

::: exercise exr:hinn-eh-matrices {level=2}
Show that $\langle e_\lambda, h_\mu \rangle = M_{\lambda\mu}$, the number of $0$-$1$ matrices with row sums $\lambda$ and column sums $\mu$.
:::

::: exercise exr:hinn-h1n {level=2}
Let $f \in \Lambda^n$. Show that $\langle f, h_1^n \rangle$ is the coefficient of $x_1 x_2 \cdots x_n$ in $f$. Deduce $\langle h_1^n, h_1^n \rangle = n!$.
:::

::: exercise exr:hinn-kernel-finite {level=2}
Let $a, b \ge 1$. Show that $\prod_{i \le a, \, j \le b} 1/(1 - x_i y_j) = \sum_\lambda h_\lambda(x_1, \dots, x_a) \, m_\lambda(y_1, \dots, y_b)$, where $\lambda$ runs over the partitions with $\ell(\lambda) \le b$.
:::

::: exercise exr:hinn-omega-skew {level=2}
Show that $\omega(f^\perp g) = (\omega f)^\perp (\omega g)$ for all $f, g \in \Lambda$. Use it to get the rule for $e_k^\perp$ in @prop:hinn-skewing from the rule for $h_k^\perp$.
:::

::: exercise exr:hinn-tables-333 {level=2 compute=true}
Count the contingency tables with the row sums $(3, 3, 3)$ and the column sums $(3, 3, 3)$ in two ways: directly, and as $\langle h_3^3, h_3^3 \rangle$ with the package `symfun`.
:::

::: exercise exr:hinn-no-monomial-orthonormal {level=2}
Show that no orthonormal basis of $\Lambda^2_{\mathbb{Q}}$ consists of a multiple of $m_2$ and a multiple of $m_{11}$.
:::

::: exercise exr:hinn-lean-transpose {level=2}
In Lean with Mathlib, let `A : Matrix (Fin m) (Fin n) ℕ` be a table. Prove that the sum of all entries of `Aᵀ` is the sum of all entries of `A`. Use `Matrix.transpose_apply` and `Finset.sum_comm`.
:::

::: exercise exr:hinn-gram-det {level=3}
Show that the Gram matrix $(\langle h_\lambda, h_\mu \rangle)_{\lambda, \mu \vdash n}$ has the determinant $1$ for each $n$.
:::

::: exercise exr:hinn-cycle-recursion {level=3}
Let $a_n = r_2(n)$, so $a_0 = 1$ and $a_1 = a_2 = 0$. Show with cycles that $a_n = (n - 1) a_{n-1} + \binom{n-1}{2} a_{n-3}$ for $n \ge 3$.
:::

::: exercise exr:hinn-multigraphs {level=3}
Now allow multiple edges, but no loops. Show that the number of such $k$-regular graphs on $1, \dots, n$ is the coefficient of $x_1^k \cdots x_n^k$ in $\prod_{i < j} 1/(1 - x_i x_j) = \exp \sum_{m \ge 1} (p_m^2 - p_{2m})/(2m)$. Find the numbers for $k = 2$ and $n \le 5$.
:::

::: exercise exr:hinn-lattice-norm-one {level=3}
Let $V$ be a free abelian group of finite rank with a symmetric bilinear form $V \times V \to \mathbb{Z}$ that is positive definite. Show that $V$ has an orthonormal $\mathbb{Z}$-basis if and only if the vectors of norm $1$ span $V$.
:::
