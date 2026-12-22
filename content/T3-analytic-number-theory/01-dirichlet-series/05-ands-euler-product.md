---
title: Euler products
---

Take only the integers with no prime factor other than 2 and 3. The product
$$ \Big( 1 + \frac{1}{2^s} + \frac{1}{4^s} + \cdots \Big) \Big( 1 + \frac{1}{3^s} + \frac{1}{9^s} + \cdots \Big) $$
contains each number $2^i 3^j$ exactly once. With all primes we get every integer once, because the factorization into primes is unique. This is Euler's product for $\zeta(s)$ (@thm:gz-euler-product). The same works when the coefficients are multiplicative (@def:arf-multiplicative), that is, when $f(2^i 3^j) = f(2^i) f(3^j)$ and so on.

::: theorem thm:ands-euler-product (Euler product of a multiplicative function)
Let $f$ be a multiplicative function, and let $F(s) = \sum f(n) n^{-s}$ converge absolutely at $s$. Then
$$ F(s) = \prod_p \Big( 1 + \frac{f(p)}{p^s} + \frac{f(p^2)}{p^{2s}} + \cdots \Big) , $$ {#eq:ands-euler-product}
where the product over the primes converges absolutely. If $f$ is completely multiplicative, then
$$ F(s) = \prod_p \frac{1}{1 - f(p) p^{-s}} , $$ {#eq:ands-euler-complete}
and $F(s) \ne 0$.
:::

::: proof
Let $u_p = \sum_{k \ge 1} f(p^k) p^{-ks}$. The prime powers are different integers, so $\sum_p \lvert u_p \rvert \le \sum_n \lvert f(n) \rvert n^{-\sigma} < \infty$. By @thm:ent-product-convergence the product of the factors $1 + u_p$ converges, and it is 0 only if one factor is 0.

Let $N \ge 2$, and multiply the factors with $p \le N$. This is a finite product of absolutely convergent series, so we may multiply out and order the terms as we like. A choice of the exponents $k_p \ge 0$ for $p \le N$ gives the term
$$ \prod_{p \le N} \frac{f(p^{k_p})}{p^{k_p s}} = \frac{f(n)}{n^s} , \qquad n = \prod_{p \le N} p^{k_p} . $$
By @thm:fundamental-theorem-arithmetic each integer $n$ with all prime factors at most $N$ occurs exactly once. All $n \le N$ are among them. So the finite product differs from $F(s)$ by at most $\sum_{n > N} \lvert f(n) \rvert n^{-\sigma}$, and this tends to 0.

If $f$ is completely multiplicative, then $f(p^k) p^{-ks} = (f(p) p^{-s})^k$. The geometric series converges, so $\lvert f(p) p^{-s} \rvert < 1$, and the factor is $\frac{1}{1 - f(p) p^{-s}} \ne 0$.
:::

## A table of series

To find the function of a multiplicative $f$, write $X = p^{-s}$ and sum the series of the factor at $p$. Compare it with powers of $\frac{1}{1 - X}$ for $\zeta(s)$, of $\frac{1}{1 - pX}$ for $\zeta(s - 1)$ and of $\frac{1}{1 - X^2}$ for $\zeta(2s)$.

::: example ex:ands-two-omega (Two factors)
The function $2^{\omega(n)}$ is 2 at each prime power $p^k$ with $k \ge 1$. Its factor is
$$ 1 + 2X + 2X^2 + \cdots = 1 + \frac{2X}{1 - X} = \frac{1 + X}{1 - X} = \frac{1 - X^2}{(1 - X)^2} . $$
So the function is $\frac{\zeta(s)^2}{\zeta(2s)}$ for $\sigma > 1$. The function $\sigma(n)$ is $1 + p + \cdots + p^k$ at $p^k$. The product of $1 + X + X^2 + \cdots$ and $1 + pX + p^2X^2 + \cdots$ has these coefficients, so the series is $\zeta(s)\, \zeta(s - 1)$ for $\sigma > 2$.
:::

| $f(n)$ | factor at $p$, with $X = p^{-s}$ | series | absolute convergence |
| --- | --- | --- | --- |
| $1$ | $\frac{1}{1 - X}$ | $\zeta(s)$ | $\sigma > 1$ |
| $\mu(n)$ | $1 - X$ | $\frac{1}{\zeta(s)}$ | $\sigma > 1$ |
| $\mu(n)^2$ | $1 + X$ | $\frac{\zeta(s)}{\zeta(2s)}$ | $\sigma > 1$ |
| $\lambda(n)$ | $\frac{1}{1 + X}$ | $\frac{\zeta(2s)}{\zeta(s)}$ | $\sigma > 1$ |
| $\tau(n)$ | $\frac{1}{(1 - X)^2}$ | $\zeta(s)^2$ | $\sigma > 1$ |
| $2^{\omega(n)}$ | $\frac{1 + X}{1 - X}$ | $\frac{\zeta(s)^2}{\zeta(2s)}$ | $\sigma > 1$ |
| $\varphi(n)$ | $\frac{1 - X}{1 - pX}$ | $\frac{\zeta(s - 1)}{\zeta(s)}$ | $\sigma > 2$ |
| $\sigma(n)$ | $\frac{1}{(1 - X)(1 - pX)}$ | $\zeta(s)\, \zeta(s - 1)$ | $\sigma > 2$ |
| $\log n$ | not multiplicative | $-\zeta'(s)$ | $\sigma > 1$ |
| $\Lambda(n)$ | not multiplicative | $-\frac{\zeta'(s)}{\zeta(s)}$ | $\sigma > 1$ |

The lines for $\mu(n)^2$ and $\lambda(n)$ are @exr:ands-squarefree-series.

What does a factor $\zeta(2s)$ mean? The series $\zeta(2s) = \sum m^{-2s}$ has the coefficient 1 at the squares and 0 elsewhere. Every integer is in exactly one way a square times a squarefree number, so $\zeta(s) = \zeta(2s) \cdot \frac{\zeta(s)}{\zeta(2s)}$. A factor $\zeta(2s)$ in the denominator takes the squares out, as @fig:ands-table shows.

::: figure fig:ands-table {fig=t3-ands-table width=1}
The coefficients of five series for $n \le 30$. A dark square is a coefficient $1$, an open square is $-1$, and a dot is $0$. In the last row a larger coefficient is printed in the square.
:::

## The logarithm of the zeta function

The product gives a series for the logarithm, and its first part is a sum over primes. By @eq:gz-log-zeta, for real $\sigma > 1$,
$$ \log \zeta(\sigma) = \sum_p \sum_{k = 1}^{\infty} \frac{1}{k p^{k\sigma}} = \sum_p \frac{1}{p^\sigma} + \sum_p \sum_{k \ge 2} \frac{1}{k p^{k\sigma}} . $$ {#eq:ands-log-zeta}
The double sum with $k \ge 2$ is at most $\sum_p \frac{1}{2 p (p - 1)} < \frac12$, also at $\sigma = 1$. The left side is $\log \frac{1}{\sigma - 1} + O(\sigma - 1)$ for $1 < \sigma \le 2$. So $\sum p^{-\sigma} = \log \frac{1}{\sigma - 1} + O(1)$, and this has no bound for $\sigma \to 1$. Euler saw in this way that $\sum \frac1p$ diverges, and T1 has another proof (@prop:cheb-reciprocals). In @sec:ands-mertens the same equation gives the constant in the sum of $\frac1p$ for $p \le x$.

::: check chk:ands-euler-product
1. Let $f(n) = 1$ for odd $n$ and $f(n) = 0$ for even $n$. Write its series with $\zeta(s)$.
2. Which multiplicative function has the factor $1 + X^2 + X^4 + \cdots$?
3. Use the table to express $\mu(n)^2$ as a convolution of two functions.
:::
