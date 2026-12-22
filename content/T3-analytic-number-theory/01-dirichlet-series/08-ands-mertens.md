---
title: The theorems of Mertens
---

The product $\frac12 \cdot \frac23 \cdot \frac45 \cdot \frac67 = 0.2286$ is the part of the integers that no prime up to 7 divides. How small is this product for all primes up to $x$? And how fast does the sum of $\frac1p$ grow?

| $x$ | $\sum_{p \le x} \frac{\log p}{p} - \log x$ | $\sum_{p \le x} \frac1p$ | $\sum_{p \le x} \frac1p - \log \log x$ | $e^\gamma \log x \prod_{p \le x} (1 - \frac1p)$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $-1.23570$ | 1.80282 | 0.27564 | 0.98686 |
| $10^3$ | $-1.29825$ | 2.19808 | 0.26544 | 0.99613 |
| $10^4$ | $-1.31948$ | 2.48306 | 0.26273 | 0.99877 |
| $10^6$ | $-1.33193$ | 2.88733 | 0.26154 | 0.99996 |

The sum of $\frac1p$ over the 78 498 primes below one million is not even 3, but it grows like $\log \log x$. The other columns seem to have limits.

::: theorem thm:ands-mertens (Theorems of Mertens)
For $x \ge 2$
$$ \sum_{n \le x} \frac{\Lambda(n)}{n} = \log x + O(1) , \qquad \sum_{p \le x} \frac{\log p}{p} = \log x + O(1) . $$ {#eq:ands-mertens-first}
There is a constant $B$ with
$$ \sum_{p \le x} \frac1p = \log \log x + B + O\Big( \frac{1}{\log x} \Big) , $$ {#eq:ands-mertens-second}
and
$$ \prod_{p \le x} \Big( 1 - \frac1p \Big) = \frac{e^{-\gamma}}{\log x} \Big( 1 + O\Big( \frac{1}{\log x} \Big) \Big) . $$ {#eq:ands-mertens-third}
:::

These are **Mertens' theorems**, from 1874. All constants in the error terms can be computed. We compute $\log \lfloor x \rfloor !$ in two ways, and partial summation then removes the factor $\log p$. The constant $e^{-\gamma}$ needs $\zeta(s)$ near $s = 1$.

::: proof
**The first formula.** By @ex:arf-mangoldt-inversion $\log n = \sum_{d \mid n} \Lambda(d)$. Add over $n \le x$. The number $d$ divides $\lfloor \frac xd \rfloor$ of these $n$, so
$$ \log \lfloor x \rfloor ! = \sum_{d \le x} \Lambda(d) \Big\lfloor \frac xd \Big\rfloor = x \sum_{d \le x} \frac{\Lambda(d)}{d} + O(\psi(x)) . $$ {#eq:ands-factorial-lambda}
A prime $p \le x$ contributes $\log p$ to $\psi(x)$ for each power $p^k \le x$, at most $\log x$ in all. So $\psi(x) \le \pi(x) \log x \le 4x$ by @ex:ands-theta-pi. The left side is $x \log x + O(x)$ by @prop:ands-basic-sums. Divide by $x$.

The two sums in @eq:ands-mertens-first differ by the prime powers $p^k$ with $k \ge 2$. They contribute at most $\sum_p \frac{\log p}{p(p - 1)}$, and this series converges.

**The sum of the reciprocals.** Let $L(x) = \sum_{p \le x} \frac{\log p}{p} = \log x + r(x)$, where $\lvert r(x) \rvert \le C$ for $x \ge 2$. Use partial summation with $a_n = \frac{\log n}{n}$ at the primes and 0 elsewhere, with $f(t) = \frac{1}{\log t}$ and $m = 2$:
$$ \sum_{p \le x} \frac1p = \frac{L(x)}{\log x} + \int_2^x \frac{L(t)}{t \log^2 t}\, dt = 1 + \frac{r(x)}{\log x} + \int_2^x \frac{dt}{t \log t} + \int_2^x \frac{r(t)}{t \log^2 t}\, dt . $$ {#eq:ands-mertens-parts}
The first integral is $\log \log x - \log \log 2$. The second converges for $x \to \infty$, since $\int \frac{dt}{t \log^2 t} = -\frac{1}{\log t}$, and the part after $x$ is at most $\frac{C}{\log x}$. This proves @eq:ands-mertens-second with $B = 1 - \log \log 2 + \int_2^\infty \frac{r(t)}{t \log^2 t}\, dt$.

**The product.** Let $c = \sum_p \big( -\log(1 - \frac1p) - \frac1p \big)$. The term of $p$ is $\sum_{k \ge 2} \frac{1}{k p^k}$, which lies between 0 and $\frac{1}{p^2}$. So the series converges, and the part with $p > x$ is $O(\frac1x)$. Then
$$ \sum_{p \le x} \log \Big( 1 - \frac1p \Big) = -\sum_{p \le x} \frac1p - c + O\Big( \frac1x \Big) = -\log \log x - B - c + O\Big( \frac{1}{\log x} \Big) . $$
@lem:ands-mertens-constant says that $B + c = \gamma$. The exponential function gives @eq:ands-mertens-third.
:::

::: lemma lem:ands-mertens-constant (The constant)
$$ B = \gamma + \sum_p \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) . $$ {#eq:ands-mertens-constant}
:::

Euler's constant comes from the integers, in $H(x) = \log x + \gamma + O(\frac1x)$, and $B$ comes from the primes. To compare them, note that $P(e^u) = \sum_{p \le e^u} \frac1p$ behaves like $\log u + B$, and $H(u)$ like $\log u + \gamma$. We take the mean of both functions with the weight $\delta e^{-\delta u}$.

::: proof
Let $0 < \delta < 1$ and $P(x) = \sum_{p \le x} \frac1p$. Partial summation with $a_n = \frac1n$ at the primes and $f(t) = t^{-\delta}$, and then the substitution $t = e^u$, give
$$ \sum_p \frac{1}{p^{1 + \delta}} = \delta \int_1^\infty \frac{P(t)}{t^{1 + \delta}}\, dt = \delta \int_0^\infty P(e^u)\, e^{-\delta u}\, du . $$ {#eq:ands-mean-p}
The boundary term $P(x) x^{-\delta}$ tends to 0 because $P(x) \le H(x)$. In the same way, with $a_n = \frac1n$ for all $n$ and $f(u) = e^{-\delta u}$,
$$ -\log(1 - e^{-\delta}) = \sum_{n = 1}^\infty \frac{e^{-\delta n}}{n} = \delta \int_0^\infty H(u)\, e^{-\delta u}\, du , $$ {#eq:ands-mean-h}
with $H(u) = 0$ for $u < 1$. Let $\rho(u) = P(e^u) - H(u) - (B - \gamma)$. For $u \ge 1$ we have $e^u \ge 2$, so @eq:ands-mertens-second and @eq:ands-harmonic give $\lvert \rho(u) \rvert \le \frac Cu$. For $0 \le u \le 1$ the function $\rho$ is bounded, and we may take the same $C$ as its bound. Now $\delta \int_0^\infty e^{-\delta u}\, du = 1$, so the difference of the two integrals is
$$ \sum_p \frac{1}{p^{1 + \delta}} + \log(1 - e^{-\delta}) = B - \gamma + \delta \int_0^\infty \rho(u)\, e^{-\delta u}\, du . $$ {#eq:ands-compare-means}
We cut the last integral at $1$ and at $\frac1\delta$. The last term is at most
$$ C\delta \Big( 1 + \int_1^{1/\delta} \frac{du}{u} + \delta \int_{1/\delta}^\infty e^{-\delta u}\, du \Big) \le C \delta \Big( 2 + \log \frac1\delta \Big) $$
in absolute value, and this tends to 0 for $\delta \to 0$.

By @eq:ands-log-zeta the sum on the left side is $\log \zeta(1 + \delta) - \sum_p \sum_{k \ge 2} \frac{1}{k p^{k(1 + \delta)}}$. The term of $p$ in the double sum is between 0 and $\frac{1}{p^2}$ for all $\delta \ge 0$. By the test of Weierstrass (@prop:nsp-m-test) the sum is continuous in $\delta$, and it tends to $c$, its value at $\delta = 0$. Finally $\delta\, \zeta(1 + \delta) \to 1$ and $\frac{1 - e^{-\delta}}{\delta} \to 1$, so the logarithms of these two numbers tend to 0. Their sum is $\log \zeta(1 + \delta) + \log(1 - e^{-\delta})$.
So the left side of @eq:ands-compare-means tends to $-c$, and the right side to $B - \gamma$. This is $B = \gamma - c$.
:::

@fig:ands-mertens shows how fast the sum of $\frac1p$ comes to its limit.

::: figure fig:ands-mertens {fig=t3-ands-mertens width=0.85}
The difference $\sum_{p \le x} \frac1p - \log \log x$ for $2 \le x \le 10^6$, on a logarithmic axis. It jumps up at each prime and falls between the primes. The dashed line is $B = 0.26149\ldots$
:::

For $2 \le x \le 10^7$ our computation finds an error between 0 and $\frac{0.53}{\log x}$. Chapter 3 will show that it is much smaller for large $x$.

## The smallest values of φ

The number $\frac{\varphi(n)}{n} = \prod_{p \mid n} (1 - \frac1p)$ is small when $n$ has many small prime factors. The best numbers are the products $N$ of the first primes. Compute $\frac{\varphi(N)}{N} \log \log N$ for them.

| $N$ | $\frac{\varphi(N)}{N}$ | $\frac{\varphi(N)}{N} \log \log N$ |
| --- | --- | --- |
| $2 \cdot 3 \cdot 5 = 30$ | 0.26667 | 0.32643 |
| $2 \cdot 3 \cdots 17 = 510\,510$ | 0.18053 | 0.46502 |
| $2 \cdot 3 \cdots 59$ | 0.13378 | 0.52067 |

::: proposition prop:ands-phi-minimal (The smallest size of φ)
$$ \liminf_{n \to \infty} \frac{\varphi(n) \log \log n}{n} = e^{-\gamma} = 0.56145\ldots $$
:::

::: proof
Let $n$ be large. At most $\frac{\log n}{\log \log n}$ primes $p > \log n$ divide $n$, since their product is at most $n$. For them
$$ \prod_{p \mid n,\ p > \log n} \Big( 1 - \frac1p \Big) \ge \Big( 1 - \frac{1}{\log n} \Big)^{\log n/\log \log n} \to 1 . $$
The primes $p \le \log n$ that divide $n$ are some of all primes up to $\log n$. So by @eq:ands-mertens-third
$$ \frac{\varphi(n)}{n} \ge (1 + o(1)) \prod_{p \le \log n} \Big( 1 - \frac1p \Big) = (1 + o(1))\, \frac{e^{-\gamma}}{\log \log n} . $$
This shows that the lower limit is at least $e^{-\gamma}$.

For the other direction let $N$ be the product of all primes $p \le y$. Then $\frac{\varphi(N)}{N} = \frac{e^{-\gamma}}{\log y} (1 + o(1))$ and $\log N = \theta(y)$. We have $\theta(y) \le \psi(y) \le 4y$. The primes above $\sqrt y$ and @thm:cheb-bounds give $\theta(y) \ge \big( \pi(y) - \sqrt y \big) \log \sqrt y \ge \frac y7$ for all large $y$. So $\log \log N = \log y + O(1)$, and $\frac{\varphi(N) \log \log N}{N} \to e^{-\gamma}$ for $y \to \infty$.
:::

::: pitfall pit:ands-phi
This is a lower limit, not a bound for each $n$. The inequality $\varphi(n) \ge e^{-\gamma} \frac{n}{\log \log n}$ is false for all the numbers in the table. It is true with $e^{-\gamma} - \varepsilon$ in place of $e^{-\gamma}$, for every $\varepsilon > 0$ and all $n \ge n_0(\varepsilon)$.
:::

::: check chk:ands-mertens
1. Estimate the sum of $\frac1p$ over all primes $p \le 10^{100}$.
2. Find the limit of $\sum_{x < p \le x^2} \frac1p$ for $x \to \infty$.
3. Which part of the integers has no prime factor between $10^3$ and $10^6$? Use @eq:ands-mertens-third.
:::
