---
title: Exercises
---

::: exercise exr:schf-s22-three {level=1}
List the tableaux of shape $(2, 2)$ with entries at most $3$, and write $s_{22}(x_1, x_2, x_3)$ in the monomial basis. Check the result with the determinant $h_2^2 - h_1 h_3$.
:::

::: exercise exr:schf-kostka-four {level=1}
Compute the Kostka numbers $K_{\lambda\mu}$ for all $\lambda, \mu \vdash 4$, in the order $(4), (3,1), (2,2), (2,1,1), (1^4)$. Check that the last column gives the numbers $f^\lambda$ and that $\sum_\lambda (f^\lambda)^2 = 24$.
:::

::: exercise exr:schf-s211-determinants {level=1}
Write $s_{211}$ as a determinant in the $h_k$ and as a determinant in the $e_k$, and expand both. Which sizes do the two determinants need?
:::

::: exercise exr:schf-s31-h2 {level=1}
Expand $s_{31} h_2$ in the Schur basis. Check the result with the numbers of standard tableaux on both sides.
:::

::: exercise exr:schf-s22-ones {level=1}
Compute $s_{22}(1^4)$ in two ways: with @eq:schf-hook-content-one, and with the determinant $h_2^2 - h_1 h_3$ at $x_1 = \dots = x_4 = 1$.
:::

::: exercise exr:schf-one-row {level=2}
Let $k \ge 1$. Prove $s_{(k)} = h_k$ and $s_{(1^k)} = e_k$ in three ways: from the tableaux, from @eq:schf-bialternant in $n \ge k$ variables, and from @thm:schf-jacobi-trudi.
:::

::: exercise exr:schf-full-column {level=2}
Let $\lambda$ be a partition with $\ell(\lambda) = n$. Prove that $s_\lambda(x_1, \dots, x_n) = x_1 \cdots x_n \, s_{\lambda - (1^n)}(x_1, \dots, x_n)$, where $\lambda - (1^n) = (\lambda_1 - 1, \dots, \lambda_n - 1)$. Give one proof with tableaux and one with @eq:schf-bialternant.
:::

::: exercise exr:schf-disjoint-skew {level=2}
Let $\mu \subseteq \lambda$, and let $p \ge 1$ with $\lambda_{p+1} \le \mu_p$. Put $\lambda^\uparrow = (\lambda_1, \dots, \lambda_p)$, $\mu^\uparrow = (\mu_1, \dots, \mu_p)$, $\lambda^\downarrow = (\lambda_{p+1}, \lambda_{p+2}, \dots)$ and $\mu^\downarrow = (\mu_{p+1}, \mu_{p+2}, \dots)$. Prove that $s_{\lambda/\mu} = s_{\lambda^\uparrow/\mu^\uparrow} \, s_{\lambda^\downarrow/\mu^\downarrow}$. Apply this to $(3, 1)/(1)$.
:::

::: exercise exr:schf-hooks-pieri {level=2}
Let $a, b \ge 1$. Prove that $h_a e_b = s_{(a, 1^b)} + s_{(a+1, 1^{b-1})}$. Deduce that $s_{(a, 1^b)} = \sum_{k=0}^{b} (-1)^k h_{a+k} e_{b-k}$.
:::

::: exercise exr:schf-staircase {level=2}
Let $n \ge 1$ and $\delta = (n - 1, \dots, 1, 0)$. Find the contents and the hooks of the cells in row $i$ of $\delta$. Then prove with @eq:schf-hook-content-one that $s_\delta(1^n) = 2^{n(n-1)/2}$.
:::

::: exercise exr:schf-box-compute {level=2 compute=true}
With the package `schur`, compare `PlanePartitions(a, b, c)` with `MacMahon(a, b, c)` for $a, b, c \le 4$. How many plane partitions lie in the boxes $3 \times 3 \times 3$ and $4 \times 4 \times 4$? Explain why the coefficients of each polynomial are symmetric.
:::

::: exercise exr:schf-lean-rows {level=2}
In Lean with Mathlib, prove that a $3 \times 3$ integer matrix with two equal rows has the determinant $0$. State it for the matrix `!![a, b, c; a, b, c; d, e, f]`, and use `Matrix.det_zero_of_row_eq`.
:::

::: exercise exr:schf-content-polynomial {level=3}
Let $\lambda$ be a partition. Prove that there is one polynomial $P_\lambda \in \mathbb{Q}[t]$ with $P_\lambda(n) = s_\lambda(1^n)$ for all $n \ge 1$. Show that it has the degree $\lvert \lambda \rvert$, and that its zeros are the integers $-\operatorname{ct}(c)$ for $c \in \lambda$. Prove also that $P_\lambda(-t) = (-1)^{\lvert \lambda \rvert} P_{\lambda'}(t)$.
:::

::: exercise exr:schf-complement {level=3}
Let $m, N \ge 1$, and let $\nu$ be a partition in the box with $m$ rows of length $N$. Put $\nu^\vee = (N - \nu_m, \dots, N - \nu_1)$. Prove that $s_{\nu^\vee}(x_1, \dots, x_m) = (x_1 \cdots x_m)^N \, s_\nu(1/x_1, \dots, 1/x_m)$.
:::

::: exercise exr:schf-jt-zero {level=3}
Let $r \ge 1$ and $\alpha \in \mathbb{Z}^r$, and let $J_\alpha = \det(h_{\alpha_i - i + j})_{i, j = 1}^{r}$ in $\Lambda$. Put $l_i = \alpha_i + r - i$. Prove that $J_\alpha = 0$ if and only if two of the $l_i$ are equal or some $l_i$ is negative. In the other case, show that $J_\alpha = \pm s_\lambda$ for one partition $\lambda$, and find $\lambda$ and the sign.
:::

::: exercise exr:schf-inverse-kernel {level=3}
Prove that $\sum_\lambda (-1)^{\lvert \lambda \rvert} s_\lambda(x) \, s_{\lambda'}(y) = \prod_{i, j \ge 1} (1 - x_i y_j)$, the inverse of the Cauchy kernel. Then prove that in $n$ variables of each kind the sum runs over the $\lambda$ in the box with $n$ rows of length $n$.
:::

::: exercise exr:schf-bounded-sum {level=4}
Let $n \ge 1$ and $c \ge 0$. Prove that in $\mathbb{Z}[x_1, \dots, x_n]$

$$ \sum_{\lambda \subseteq (c^n)} s_\lambda(x_1, \dots, x_n) = \frac{\det \bigl( x_j^{c + 2n - i} - x_j^{i - 1} \bigr)_{i, j = 1}^{n}}{\det \bigl( x_j^{2n - i} - x_j^{i - 1} \bigr)_{i, j = 1}^{n}} , $$

where $\lambda$ runs over the partitions with $\ell(\lambda) \le n$ and $\lambda_1 \le c$.
:::
