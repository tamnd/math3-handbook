---
title: Counting primes
---

::: definition def:cheb-prime-counting (The prime-counting function)
For real $x$, the **prime-counting function** $\pi(x)$ is the number of primes $p \leq x$.
:::

::: lean def:cheb-prime-counting
:::

So $\pi(10) = 4$ and $\pi(100) = 25$. Here $\pi$ is not the number $3.14159\ldots$; the context always tells the two apart. A sieve computes $\pi(x)$ for $x$ up to about $10^{10}$ on a laptop. Larger values need cleverer methods, which count the primes without listing them.

| $x$ | 10 | $10^2$ | $10^3$ | $10^4$ | $10^6$ | $10^9$ | $10^{12}$ |
| ---- | --- | --- | ---- | ---- | ----- | -------- | ----------- |
| $\pi(x)$ | 4 | 25 | 168 | 1229 | 78498 | 50847534 | 37607912018 |
| $x/\pi(x)$ | 2.5 | 4.0 | 6.0 | 8.1 | 12.7 | 19.7 | 26.6 |

The last row grows by about $6.9$ each time $x$ gains a factor of 1000, and by $6.9/3 \approx 2.3$ for each factor of 10. Since $\log 10 = 2.30\ldots$, this says that $x/\pi(x)$ is close to $\log x$, so that $\pi(x)$ is close to $x/\log x$.

## The guesses of Gauss and Legendre

Gauss counted the primes in blocks of 1000 numbers, from tables that reached three million. In a letter of 1849 he recalled that around 1792, at fifteen, he had found their density near $x$ to be about $1/\log x$. @fig:cheb-gauss-table repeats his count up to $100000$.

::: figure fig:cheb-gauss-table {fig=t1-cheb-gauss-table width=0.85}
The number of primes in each block of 1000 numbers up to 100000 (dots), and the density $1000/\log x$ (curve). The first block has 168 primes, the hundredth 87.
:::

Legendre published the guess $\pi(x) \approx x/(A \log x + B)$ in 1798, and in 1808 he gave $A = 1$ and $B = -1.08366$ [@legendre1798; @legendre1808]. Neither could prove that $\pi(x) \log x / x$ even stays bounded. Chebyshev proved this in 1852, by the elementary method of this chapter [@chebyshev1852].

## Chebyshev's functions

Counting each prime with the weight $\log p$ makes the sums easier to handle.

::: definition def:cheb-theta-psi (Chebyshev's functions)
For real $x > 0$ the **Chebyshev functions** are
$$
\theta(x) = \sum_{p \leq x} \log p, \qquad \psi(x) = \sum_{n \leq x} \Lambda(n) = \sum_{p^k \leq x} \log p ,
$$
where $p$ runs over the primes and $\Lambda$ is the von Mangoldt function of Chapter 5.
:::

::: lean def:cheb-theta-psi
:::

So $\theta(x)$ is the logarithm of the product of the primes up to $x$, and $\psi(x)$ is the logarithm of the least common multiple of $1, 2, \dots, \lfloor x \rfloor$ (@exr:cheb-lcm). For example $\theta(10) = \log 210$ and $\psi(10) = \log 2520$. The prime powers $p^k$ with $k \geq 2$ add little: since $p^k \leq x$ forces $p \leq \sqrt x$,
$$
\psi(x) = \theta(x) + \theta(x^{1/2}) + \theta(x^{1/3}) + \cdots ,
$$
a finite sum, since $\theta(y) = 0$ for $y < 2$. The functions $\pi$ and $\theta$ control each other. Each prime $p \leq x$ has $\log p \leq \log x$, so $\theta(x) \leq \pi(x) \log x$. The other direction is in @sec:cheb-bounds.

## Gaps between primes

On average the primes near $x$ are $\log x$ apart. Some gaps are much longer. By @prop:pc-prime-gaps of F1, the numbers $n! + 2, \dots, n! + n$ are all composite, so there are gaps of every length. That construction places its runs far out. The first run of 13 composites starts at 114, not near $14!$, and the first gap of length at least 100 follows the prime 370261. In the other direction, @sec:cheb-bertrand shows that the gap after a prime $p$ is always less than $p$.

::: check chk:cheb-counting
1. Compute $\pi(50)$, $\theta(12)$ and $\psi(12)$.
2. Use @prop:pc-prime-gaps to find five consecutive composite numbers, and then find the least run of five.
3. Why is $\psi(x) - \theta(x) \leq \sqrt x \log x$ for $x \geq 1$?
:::
