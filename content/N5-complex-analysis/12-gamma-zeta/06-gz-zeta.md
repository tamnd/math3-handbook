---
title: The zeta function
---

Euler studied the sums $\sum n^{-k}$ for integers $k \ge 2$ and found their product over the primes. Riemann took complex exponents and studied the sum as a function of a complex variable. Following him we write $s = \sigma + it$ with $\sigma, t$ real.

## The series

For $n \ge 1$ let $n^{-s} = e^{-s \ln n}$. Then $|n^{-s}| = n^{-\sigma}$, and $n^{-s}$ is an entire function of $s$.

::: definition def:gz-zeta (Riemann zeta function)
For $\operatorname{Re} s > 1$ the **Riemann zeta function** is
$$ \zeta(s) = \sum_{n = 1}^{\infty} \frac{1}{n^s} . $$ {#eq:gz-zeta}
:::

::: lean def:gz-zeta
:::

On each half plane $\sigma \ge \sigma_0 > 1$ the terms are bounded by $n^{-\sigma_0}$, and $\sum n^{-\sigma_0}$ converges. By the M-test (@prop:nsp-m-test) the series converges uniformly there, so $\zeta$ is holomorphic on $\operatorname{Re} s > 1$ by @thm:cif-weierstrass. For real $s = \sigma$ it is the sum of N1, and $\zeta(\sigma) \to \infty$ as $\sigma \to 1^+$, since the [[harmonic-series]] diverges. Chapter 6 computed $\zeta(2) = \frac{\pi^2}{6}$ (@prop:res-basel). The values at the even integers come in @sec:gz-functional-equation.

## The Euler product

::: theorem thm:gz-euler-product (Euler product)
For $\operatorname{Re} s > 1$,
$$ \zeta(s) = \prod_{p} \frac{1}{1 - p^{-s}} = \lim_{N \to \infty} \prod_{p \le N} \frac{1}{1 - p^{-s}} , $$ {#eq:gz-euler-product}
where $p$ runs over the primes in increasing order. Moreover $\zeta(s) \ne 0$ for $\operatorname{Re} s > 1$.
:::

::: proof
For a prime $p$, $|p^{-s}| < 1$, and the geometric series gives $\frac{1}{1 - p^{-s}} = \sum_{k \ge 0} p^{-ks}$. Multiply these absolutely convergent series for the primes $p \le N$. A product of terms is $(p_1^{k_1} \cdots p_r^{k_r})^{-s}$, and by the [[fundamental-theorem-of-arithmetic]] each integer whose prime factors are all at most $N$ appears exactly once. So
$$ \prod_{p \le N} \frac{1}{1 - p^{-s}} = \sum_{n \in S_N} \frac{1}{n^s} , $$
where $S_N$ is the set of the integers $n \ge 1$ with all prime factors at most $N$. Every $n \le N$ lies in $S_N$, so the difference from $\zeta(s)$ is at most $\sum_{n > N} n^{-\sigma}$, which tends to $0$.

For the second claim, $|1 - p^{-s}| \le 1 + p^{-\sigma}$, and $\prod_{p \le N} (1 + p^{-\sigma}) \le \sum_{n \le M} n^{-\sigma} \le \zeta(\sigma)$ for a large $M$, by the same expansion. So each partial product in @eq:gz-euler-product has modulus at least $\frac{1}{\zeta(\sigma)}$, and so has the limit.
:::

::: lean thm:gz-euler-product
:::

The formula @eq:gz-euler-product is the **Euler product** of $\zeta$. It is a form of unique factorization, written as an identity of functions. @fig:gz-euler-product shows the partial products at $s = 2$.

::: figure fig:gz-euler-product {fig=n5-gz-euler-product width=0.52}
The partial Euler products $\prod_{p \le x} (1 - p^{-2})^{-1}$ (accent) and the partial sums $\sum_{n \le x} n^{-2}$ (dashed) for $1 \le x \le 60$, against $\frac{\pi^2}{6} = 1.6449$. The product jumps only at primes and lies above the sum, since it contains all the terms $n^{-2}$ with $n \le x$ and more. At $x = 60$ the product is $1.6396$ and the sum is $1.6284$.
:::

The theorem gives Euler's proof that there are infinitely many primes. If there were finitely many, the product at $s = \sigma > 1$ would stay bounded as $\sigma \to 1^+$, while $\zeta(\sigma) \to \infty$. Taking logarithms gives more. For $\sigma > 1$,
$$ \ln \zeta(\sigma) = \sum_p -\ln(1 - p^{-\sigma}) = \sum_p \frac{1}{p^\sigma} + O(1) , $$
since the terms of the logarithms with $p^{-2\sigma}$ and higher powers add up to at most $\sum_p \frac{1}{p(p - 1)} < 1$. As $\sigma \to 1^+$ the left side tends to $\infty$, so $\sum_p \frac1p$ diverges.

## The continuation to the half plane Re s > 0 {#sec:gz-zeta-half-plane}

::: theorem thm:gz-zeta-continuation (Continuation of the zeta function to Re s > 0)
The function $\zeta(s) - \frac{1}{s - 1}$ extends to a holomorphic function on the half plane $\operatorname{Re} s > 0$. So $\zeta$ extends to a meromorphic function on $\operatorname{Re} s > 0$ whose only pole is a simple pole at $1$ with the residue $1$.
:::

::: proof
For $\operatorname{Re} s > 1$, $\frac{1}{s - 1} = \int_1^\infty x^{-s} \, dx$, and so
$$ \zeta(s) - \frac{1}{s - 1} = \sum_{n = 1}^{\infty} \int_n^{n + 1} \big( n^{-s} - x^{-s} \big) \, dx . $$ {#eq:gz-zeta-minus-pole}
Each term is entire, by @prop:cif-integral-holomorphic. For $n \le x \le n + 1$,
$$ |n^{-s} - x^{-s}| = \Big| s \int_n^x u^{-s - 1} \, du \Big| \le \frac{|s|}{n^{\sigma + 1}} . $$
So on the set $\sigma \ge \sigma_0 > 0$, $|s| \le R$, the $n$-th term is at most $R n^{-\sigma_0 - 1}$. By the M-test the series converges uniformly there, and its sum is holomorphic on $\operatorname{Re} s > 0$. It gives the continuation. The function $\frac{1}{s - 1}$ has a simple pole at $1$ with the residue $1$.
:::

::: lean thm:gz-zeta-continuation
:::

A second formula for the continuation uses the alternating series. For $\operatorname{Re} s > 1$,
$$ \big( 1 - 2^{1 - s} \big) \zeta(s) = \sum_{n = 1}^{\infty} \frac{(-1)^{n + 1}}{n^s} , $$ {#eq:gz-eta}
since $2^{1 - s} \zeta(s) = \sum 2 (2n)^{-s}$ removes the even terms twice. The right side converges for $\operatorname{Re} s > 0$, and its sum is holomorphic there (@exr:gz-eta). So @eq:gz-eta holds on $\operatorname{Re} s > 0$. For real $0 < \sigma < 1$ the alternating sum is positive and $1 - 2^{1 - \sigma} < 0$. So $\zeta(\sigma) < 0$ on $(0, 1)$, and $\zeta$ has no real zeros there.

::: check chk:gz-zeta
1. Find the factors of @eq:gz-euler-product for $p = 2$ and $p = 3$ at $s = 2$, and their product.
2. Why does @eq:gz-euler-product show that $\zeta(\sigma) > 1$ for real $\sigma > 1$?
3. Compute the residue of $\zeta(s)^2$ at $s = 1$, given that $\zeta(s) - \frac{1}{s - 1} \to \gamma$ as $s \to 1$.
:::
