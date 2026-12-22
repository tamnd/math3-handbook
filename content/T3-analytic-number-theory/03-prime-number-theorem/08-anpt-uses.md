---
title: First uses
---

An asymptotic formula for $\pi(x)$ answers questions that the bounds of Chebyshev leave open. We look at four of them.

## Primes in short intervals

Bertrand's postulate gives a prime between $n$ and $2n$. The count between $x$ and $1.1x$ is as follows.

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| primes in $(x, 1.1x]$ | 4 | 16 | 106 | 861 | 7 216 |
| $\frac{0.1x}{\log x}$ | 2.2 | 14.5 | 108.6 | 868.6 | 7 238.2 |

::: corollary cor:anpt-short-intervals (Primes between x and (1 + ε)x)
Let $\varepsilon > 0$. For $x \to \infty$
$$ \pi((1 + \varepsilon)x) - \pi(x) \sim \frac{\varepsilon x}{\log x} . $$
So there is a number $x_0(\varepsilon)$ such that for every $x \ge x_0(\varepsilon)$ there is a prime $p$ with $x < p \le (1 + \varepsilon)x$.
:::

::: proof
Since $\log((1 + \varepsilon)x) \sim \log x$, @thm:anpt-prime-number gives $\pi((1 + \varepsilon)x) \cdot \frac{\log x}{x} \to 1 + \varepsilon$. Subtract $\pi(x) \cdot \frac{\log x}{x} \to 1$.
:::

In particular $\frac{p_{n + 1}}{p_n} \to 1$. The case $\varepsilon = 1$ says that $(x, 2x]$ has about as many primes as $(0, x]$, although the density decreases. For $x = 10^6$ the numbers are 70 435 and 78 498, and the quotient $0.897$ tends to 1 slowly.

::: pitfall pit:anpt-short
In the corollary $\varepsilon$ is fixed while $x \to \infty$. The theorem says nothing about the interval $(x, x + \sqrt x]$. The error in $\pi(x) \sim \frac{x}{\log x}$ is $o\big( \frac{x}{\log x} \big)$, and this can be much larger than the number of primes in so short an interval.
:::

## The least common multiple

By T1 (@exr:cheb-lcm) $\psi(n) = \log \operatorname{lcm}(1, 2, \dots, n)$. So $\psi(n) \sim n$ says that
$$ \operatorname{lcm}(1, 2, \dots, n) = e^{n + o(n)} , \qquad \sqrt[n]{\operatorname{lcm}(1, 2, \dots, n)} \to e . $$ {#eq:anpt-lcm}
The number $e$ is a limit of roots of integers that know only divisibility. For $n = 100$ the multiple has 41 digits, and its 100th root is $e^{0.940453} = 2.561$. For $n = 10^6$ the root is $e^{0.99958660} = 2.7172$. The prime number theorem is equivalent to this limit, by @prop:anpt-equivalents.

## Gaps between primes

How far is it from one prime to the next? The mean of the first $N$ gaps is
$$ \frac1N \sum_{n = 1}^N (p_{n + 1} - p_n) = \frac{p_{N + 1} - 2}{N} \sim \log N , $$ {#eq:anpt-gaps}
since $p_{N + 1} \sim N \log N$. For $N = 78\,498$ the prime $p_{N + 1}$ is $1\,000\,003$, and the mean gap is $12.739$. Single gaps are far from the mean. Between $492\,113$ and the next prime there is a gap of 114, the largest one for the primes below $10^6$. And the gap 2 still occurs near $10^6$, as with $999\,959$ and $999\,961$. The theorem gives the mean and does not control one gap, beyond $p_{n + 1} - p_n = o(p_n)$.

## Products of two primes

How many integers up to $x$ are products of two primes? For $x = 30$ they are $4, 6, 9, 10, 14, 15, 21, 22, 25, 26$, ten numbers. For large $x$ we add over the smaller prime $p$. For each small $p$ there are about $\frac{x}{p \log x}$ primes $q$ with $pq \le x$, and $\sum \frac1p$ is about $\log \log x$.

::: proposition prop:anpt-two-primes (Products of two primes)
Let $\pi_2(x)$ be the number of integers $n \le x$ of the form $n = pq$ with primes $p \le q$. The squares $p^2$ count too. For $x \to \infty$
$$ \pi_2(x) \sim \frac{x \log \log x}{\log x} . $$ {#eq:anpt-two-primes}
:::

::: proof
The smaller prime satisfies $p \le \sqrt x$, and for each such $p$ the prime $q$ runs from $p$ to $\frac xp$. So
$$ \pi_2(x) = \sum_{p \le \sqrt x} \Big( \pi\Big( \frac xp \Big) - \pi(p) + 1 \Big) . $$
The part $\sum_{p \le \sqrt x} (\pi(p) - 1)$ is at most $\pi(\sqrt x)^2 = O\big( \frac{x}{\log^2 x} \big)$. This also bounds the number of squares.

Let $\varepsilon > 0$. For $p \le \sqrt x$ we have $\frac xp \ge \sqrt x$. So for large $x$ all these numbers lie in the range where $\pi(y)$ differs from $\frac{y}{\log y}$ by at most $\varepsilon \frac{y}{\log y}$. We need the sum $S(x) = \sum_{p \le \sqrt x} \frac{1}{p \log(x/p)}$. With $u = \frac{\log p}{\log x} \le \frac12$ we have
$$ \frac{1}{\log(x/p)} = \frac{1}{\log x} \cdot \frac{1}{1 - u} , \qquad 1 \le \frac{1}{1 - u} \le 1 + 2u . $$
By @thm:ands-mertens $\sum_{p \le \sqrt x} \frac1p = \log \log \sqrt x + O(1) = \log \log x + O(1)$ and $\sum_{p \le \sqrt x} \frac{\log p}{p} = O(\log x)$. So
$$ S(x) = \frac{1}{\log x} \Big( \log \log x + O(1) + \frac{2}{\log x}\, O(\log x) \Big) = \frac{\log \log x}{\log x} + O\Big( \frac{1}{\log x} \Big) . $$
So $\pi_2(x)$ lies between $(1 - \varepsilon)\, x S(x)$ and $(1 + \varepsilon)\, x S(x)$, up to $O\big( \frac{x}{\log^2 x} \big)$. This holds for each $\varepsilon > 0$ and large $x$, and the claim follows.
:::

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $\pi_2(x)$ | 34 | 299 | 2 625 | 23 378 | 210 035 |
| $\frac{x \log \log x}{\log x}$ | 33.2 | 279.8 | 2 410.7 | 21 223.7 | 190 061.2 |

At $10^6$ the quotient is $1.105$. The next term is smaller only by the factor $\log \log x$, which is $2.6$ at $10^6$. So the products of two primes are more frequent than the primes, by the slow factor $\log \log x$. For products of $k$ primes see @exr:anpt-k-primes.

::: check chk:anpt-uses
1. About how many primes with exactly 100 digits are there?
2. Which limit does $\sqrt[n]{p_1 p_2 \cdots p_{\pi(n)}}$ have, the $n$th root of the product of the primes up to $n$?
3. Without the squares, does @eq:anpt-two-primes still hold? How many of the 210 035 products up to $10^6$ are squares?
:::
