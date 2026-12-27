---
title: The central binomial coefficient
---

The number $\binom{2n}{n}$ is the middle entry of row $2n$ of Pascal's triangle. It is a good tool for counting primes for two reasons. Its size is close to $4^n$, and its prime factors are all at most $2n$, each with a small exponent.

::: proposition prop:cheb-central-bounds (Size of the central coefficient)
For every $n \geq 1$,
$$
\frac{4^n}{2n} \leq \binom{2n}{n} < 4^n .
$$
:::

::: proof
By the binomial theorem (@thm:binomial-theorem), the $2n + 1$ numbers $\binom{2n}{k}$ add up to $(1 + 1)^{2n} = 4^n$. All of them are positive, so $\binom{2n}{n} < 4^n$. For the lower bound, merge the two end terms $\binom{2n}{0} + \binom{2n}{2n} = 2$ into one term. This leaves $2n$ terms with sum $4^n$, and the largest of them is at least their average $4^n/(2n)$. The largest term is $\binom{2n}{n}$, since $\binom{2n}{k + 1}/\binom{2n}{k} = (2n - k)/(k + 1) \geq 1$ for $k < n$. It is also at least 2.
:::

::: lean prop:cheb-central-bounds
:::

So $\log \binom{2n}{n}$ lies between $n \log 4 - \log 2n$ and $n \log 4$. For $n = 30$ the bounds are $1.9 \cdot 10^{16}$ and $1.2 \cdot 10^{18}$, and $\binom{60}{30} = 118264581564861424$ lies between them.

## Its prime factors

By Legendre's formula, the exponent of $p$ in $\binom{2n}{n} = (2n)!/(n!)^2$ is
$$
v_p \binom{2n}{n} = \sum_{k \geq 1} \left( \left\lfloor \frac{2n}{p^k} \right\rfloor - 2 \left\lfloor \frac{n}{p^k} \right\rfloor \right) .
$$
For real $y$, $\lfloor 2y \rfloor - 2\lfloor y \rfloor$ is 0 or 1: it is 1 when the fractional part of $y$ is at least $1/2$. So each term of the sum is 0 or 1, and it is 0 when $p^k > 2n$.

::: proposition prop:cheb-central-primes (Primes in the central coefficient)
Let $n \geq 1$, let $p$ be a prime and let $N = \binom{2n}{n}$.

1. $p^{v_p(N)} \leq 2n$. In particular, every prime factor of $N$ is at most $2n$.
2. If $p > \sqrt{2n}$, then $v_p(N) \leq 1$.
3. If $n < p \leq 2n$, then $v_p(N) = 1$.
4. If $n \geq 3$ and $2n/3 < p \leq n$, then $p \nmid N$.
:::

::: proof
(1) Only the $k$ with $p^k \leq 2n$ can give a term 1, and there are at most $v$ such $k$ when $p^{v} \leq 2n < p^{v + 1}$. So $v_p(N) \leq v$ and $p^{v_p(N)} \leq p^v \leq 2n$.

(2) If $p^2 > 2n$, only $k = 1$ can give a term 1.

(3) Here $p^2 > 2n$, $\lfloor 2n/p \rfloor = 1$ and $\lfloor n/p \rfloor = 0$, so the sum is $1$.

(4) Here $1 \leq n/p < 3/2$, so $\lfloor n/p \rfloor = 1$ and $\lfloor 2n/p \rfloor = 2$, and the term for $k = 1$ is 0. Also $p > 2n/3 \geq 2$, so $p \geq 3$ and $p^2 \geq 3p > 2n$. So the other terms are 0 too.
:::

::: lean prop:cheb-central-primes
:::

@fig:cheb-central shows these facts for $n = 30$. The primes 31 to 59 appear once each. The primes 23 and 29 lie in $(20, 30]$ and do not appear. The primes up to $\sqrt{60} < 8$ can appear with higher powers, but $2^4 = 16$, the largest of these, is still below 60.

::: figure fig:cheb-central {fig=t1-cheb-central width=0.9}
The factorization of $\binom{60}{30}$: one bar of height $\log p^{v_p}$ for each prime $p \leq 60$. No bar passes the dashed line $\log 60$. The primes in $(20, 30]$ do not divide $\binom{60}{30}$, and each prime in $(30, 60]$ divides it once.
:::

In terms of $\theta$ and $\pi$, the proposition and the bounds give two estimates. By (3), the product of the primes in $(n, 2n]$ divides $N$, so
$$
\theta(2n) - \theta(n) \leq \log N < n \log 4 .
$$
By (1), $N \leq (2n)^{\pi(2n)}$, so $\pi(2n) \log 2n \geq \log N \geq n \log 4 - \log 2n$. @sec:cheb-bounds turns these into Chebyshev's bounds.

::: check chk:cheb-central
1. Factor $\binom{20}{10} = 184756$ into primes, and check each part of @prop:cheb-central-primes.
2. Why is $\binom{2n}{n}$ even for every $n \geq 1$?
3. Which primes $p \leq 100$ divide $\binom{100}{50}$ more than once?
:::
