---
title: The sum of the reciprocals of the primes
---

The squares are rare among the integers, and $\sum 1/n^2$ converges. The primes are much more frequent. In 1737 Euler showed that the sum of $1/p$ over the primes is infinite, and wrote that it behaves like the logarithm of $\sum 1/n$ [@euler1737]. The proof below follows his idea with an explicit bound.

::: proposition prop:cheb-reciprocals (Euler's divergence) {lean="none: this library has the divergence of the sum of the reciprocals of the primes, but not the lower bound log log x minus 1"}
For every real $x \geq 2$,
$$
\sum_{p \leq x} \frac{1}{p} > \log \log x - 1 .
$$
So the sum of $1/p$ over all primes diverges.
:::

::: proof
Let $P(x) = \prod_{p \leq x} (1 - 1/p)^{-1}$. Each factor is a geometric series, $(1 - 1/p)^{-1} = \sum_{k \geq 0} p^{-k}$. Multiply out the finitely many series. Each term of the product is $1/m$ for a number $m$ whose prime factors are all at most $x$. By unique factorization (@thm:fundamental-theorem-arithmetic), each such $m$ appears once. Every $m \leq x$ is such a number, so by @lem:arf-harmonic,
$$
P(x) \geq \sum_{m \leq x} \frac{1}{m} > \log x .
$$
For $0 \leq t \leq 1/2$,
$$
-\log(1 - t) = t + \frac{t^2}{2} + \frac{t^3}{3} + \cdots \leq t + \frac{t^2}{2}(1 + t + t^2 + \cdots) = t + \frac{t^2}{2(1 - t)} \leq t + t^2 .
$$
Take logarithms of $P(x)$ and apply this with $t = 1/p$:
$$
\log \log x < \log P(x) = \sum_{p \leq x} -\log\Big(1 - \frac1p\Big) \leq \sum_{p \leq x} \frac1p + \sum_{p \leq x} \frac{1}{p^2} .
$$
The last sum is less than $\sum_{n \geq 2} \frac{1}{n(n - 1)} = 1$, which proves the bound.
:::

@fig:cheb-reciprocals compares the sum with $\log \log x$. The difference settles quickly. It is $0.342$ at $x = 10$, $0.276$ at $x = 100$ and $0.2615$ at $x = 10^6$.

::: figure fig:cheb-reciprocals {fig=t1-cheb-reciprocals width=0.85}
The sum $\sum_{p \leq x} 1/p$ for $x \leq 10^6$, on a logarithmic scale in $x$, against $\log \log x + 0.2615$ (solid curve) and the lower bound $\log \log x - 1$ of @prop:cheb-reciprocals (dashed).
:::

In 1874 Mertens proved that the difference has a limit [@mertens1874]:
$$
\sum_{p \leq x} \frac{1}{p} = \log \log x + M + E(x), \qquad |E(x)| \leq \frac{c}{\log x} ,
$$
with a constant $c$ and the Meissel-Mertens constant $M = 0.2614972\ldots$. The sum grows so slowly that it first exceeds 3 at the prime $5195977$, and it passes 4 only near $x = 2 \cdot 10^{18}$.

The proposition gives a second proof that there are infinitely many primes. It says more: the primes are not as rare as the squares, nor as the powers of 2. Erdős found in 1938 a proof of the divergence that only counts integers [@erdos1938]. @exr:cheb-erdos-reciprocals follows it.

::: check chk:cheb-reciprocals
1. Compute $\sum_{p \leq 30} 1/p$ and compare it with $\log \log 30 - 1$ and $\log \log 30 + M$.
2. Show that $\prod_{p \leq x}(1 - 1/p) < 1/\log x$ for $x \geq 2$.
3. Why does $\sum_{p} 1/p^2$ converge?
:::
