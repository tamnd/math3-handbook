---
title: Exercises
---

::: exercise exr:symf-m21-three {level=1}
List the six monomials of $m_{21}(x_1, x_2, x_3)$ and compute $m_{21}(1, 2, 3)$. Check your number with $m_{21} = e_1 e_2 - 3 e_3$.
:::

::: exercise exr:symf-p3 {level=1}
Write $p_3$ as a polynomial in $e_1, e_2, e_3$ with @eq:symf-newton. Use it to find $p_3$ for the roots of $x^3 - x - 1$, and compare with @sec:symf-opening.
:::

::: exercise exr:symf-h3 {level=1}
Write $h_3$ as a polynomial in $e_1, e_2, e_3$ with @eq:symf-eh. Then apply $\omega$ to get $e_3$ in $h_1, h_2, h_3$.
:::

::: exercise exr:symf-e21-h21 {level=1}
Write $e_2 e_1$ and $h_2 h_1$ in the basis $m_\lambda$. For the first product, compare with @ex:symf-matrices-21.
:::

::: exercise exr:symf-z-four {level=1}
Compute $z_\lambda$ for the five partitions of 4, and show that $\sum_{\lambda \vdash 4} 1/z_\lambda = 1$. Explain the sum with @eq:symf-power-expansions at $x_1 = 1$ and $x_2 = x_3 = \dots = 0$.
:::

::: exercise exr:symf-quartic {level=2}
Let $x_1, \dots, x_4$ be the complex roots of $x^4 + a x^3 + b x^2 + c x + d$. Find $\sum x_i^2$ and $\sum_{i < j} x_i^2 x_j^2$ as polynomials in $a, b, c, d$. Test both answers on $x^4 - 1$.
:::

::: exercise exr:symf-newton-short {level=2}
Show that in $n$ variables $p_k = \sum_{i=1}^{n} (-1)^{i-1} e_i p_{k-i}$ for each $k > n$. Give two proofs: one from @eq:symf-newton, and one from @eq:symf-vieta at each $x_j$. What does the rule say for the opening?
:::

::: exercise exr:symf-transpose {level=2}
Show that $M_{\lambda\mu} = M_{\mu\lambda}$. Write the matrix $(M_{\lambda\mu})$ for the partitions of 3 and check that it is symmetric.
:::

::: exercise exr:symf-ex-m {level=2}
Find $\operatorname{ex}(m_\lambda)$ for each partition $\lambda$. Then compute $\operatorname{ex}(e_\lambda)$ with the matrices $M_{\lambda\mu}$, and compare with $\operatorname{ex}(e_\lambda) = \prod_i t^{\lambda_i}/\lambda_i!$.
:::

::: exercise exr:symf-fermat-roots {level=2}
Let $f$ be a monic polynomial with coefficients in $\mathbb{Z}$, and let $p_k$ be the sum of the $k$-th powers of its complex roots. Show that $p_q \equiv p_1 \pmod{q}$ for each prime $q$.
:::

::: exercise exr:symf-perrin-compute {level=2 compute=true}
For the roots of $x^3 - x - 1$, compute $p_k \bmod k$ for $k = 1, \dots, 1000$ with the rule of @exr:symf-newton-short modulo $k$. Which $k$ divide $p_k$?
:::

::: exercise exr:symf-lean-newton {level=2}
In Mathlib, `MvPolynomial.esymm σ R k` and `MvPolynomial.psum σ R k` are $e_k$ and $p_k$ in the variables indexed by a finite type `σ`. The theorem `MvPolynomial.psum_eq_mul_esymm_sub_sum` is the second identity of @eq:symf-newton, solved for $p_k$. Use it to prove in Lean that `2 * esymm σ R 2 = psum σ R 1 ^ 2 - psum σ R 2` for each commutative ring `R`.
:::

::: exercise exr:symf-m-denominators {level=3}
Show that $m_{11}$ is not in the subgroup of $\Lambda^2$ that $p_2$ and $p_{11}$ generate. More generally, show that the least integer $N \ge 1$ with $N e_n$ in the subgroup that the $p_\lambda$ with $\lambda \vdash n$ generate is $n!$.
:::

::: exercise exr:symf-power-index {level=3}
Show that the $p_\lambda$ with $\lambda \vdash n$ generate a subgroup of $\Lambda^n$ of index $\prod_{\lambda \vdash n} \prod_{i \ge 1} m_i(\lambda)!$, where $m_i(\lambda)$ is the number of parts of $\lambda$ equal to $i$. Hint: the coefficient of $m_\mu$ in $p_\lambda$ is $0$ unless the parts of $\mu$ are sums of disjoint sets of parts of $\lambda$.
:::

::: exercise exr:symf-graphs {level=3}
Consider the graphs on the vertices $1, 2, \dots, \ell(\lambda)$ with $n$ edges and no loops, in which vertex $i$ has the degree $\lambda_i$. Show that their number is the coefficient of $m_\lambda$ in $h_n[e_2]$. Two vertices can have more than one edge between them. Write $h_2[e_2]$ in the $m_\lambda$.
:::

::: exercise exr:symf-integer-values {level=3}
Show that $\frac{1}{2} m_{21}(x_1, \dots, x_n)$ takes integer values at all points of $\mathbb{Z}^n$, but it is not in $\Lambda_n$ for $n \ge 2$. Show also that a homogeneous polynomial in one variable with this property has its coefficient in $\mathbb{Z}$.
:::

::: exercise exr:symf-quintic {level=3}
Let $x_1, \dots, x_5$ be the roots of $x^5 + a x + b$. Show that $\prod_{i < j} (x_i - x_j)^2 = 256 a^5 + 3125 b^4$. Hint: the left side is a polynomial in $e_4$ and $e_5$ with integer coefficients, and it has degree 20 in the roots.
:::
