---
title: Chebyshev's bounds
---

The upper bound for $\pi(x)$ needs an upper bound for $\theta(x)$, the logarithm of the product of the primes up to $x$. For an integer $n \geq 1$, this product is the **primorial** $n\# = \prod_{p \leq n} p$. So $10\# = 210$ and $\theta(n) = \log n\#$.

::: proposition prop:cheb-primorial (Erdős's bound for the primorial)
For every $n \geq 1$, $n\# < 4^n$. Equivalently, $\theta(x) < x \log 4$ for every real $x \geq 1$.
:::

::: proof
Induction on $n$. For $n = 1$ and $n = 2$, $1 < 4$ and $2 < 16$. Let $n \geq 3$. If $n$ is even, $n$ is not prime, and $n\# = (n - 1)\# < 4^{n - 1} < 4^n$. If $n = 2m + 1$ is odd, each prime $p$ with $m + 1 < p \leq 2m + 1$ divides $(2m + 1)!$ but not $m!\,(m + 1)!$. So the product of these primes divides
$$
M = \binom{2m + 1}{m} = \frac{(2m + 1)!}{m!\,(m + 1)!} .
$$
The two equal terms $\binom{2m + 1}{m}$ and $\binom{2m + 1}{m + 1}$ of row $2m + 1$ add up to at most $2^{2m + 1}$, so $M \leq 4^m$. By induction, $(m + 1)\# < 4^{m + 1}$. So $n\# \leq (m + 1)\#\, M < 4^{m + 1} 4^m = 4^n$. For real $x$, apply this to $n = \lfloor x \rfloor$.
:::

::: lean prop:cheb-primorial
:::

@fig:cheb-primorial compares $\theta(n)$ with the bound. The bound is off by a factor of about $\log 4 = 1.386$. The largest value of $\theta(n)/n$ for $n \leq 1000$ is $0.970$, at $n = 887$.

::: figure fig:cheb-primorial {fig=t1-cheb-primorial width=0.85}
The function $\theta(n)$ for $n \leq 1000$ (staircase), the line $y = n$ (dashed) and the bound $y = n \log 4$ of @prop:cheb-primorial.
:::

## The bounds

Now both directions follow. We state them for integers. The constants are not the best possible, and the next remark gives better ones.

::: theorem thm:cheb-bounds (Chebyshev's bounds)
For every integer $n \geq 2$,
$$
\frac{\log 2}{2} \cdot \frac{n}{\log n} \leq \pi(n) < 4 \cdot \frac{n}{\log n} .
$$
:::

::: proof
Lower bound. Let $N = \binom{2m}{m}$ with $m \geq 1$. By @prop:cheb-central-primes (1), $N$ is a product of $\pi(2m)$ prime powers, each at most $2m$. So $N \leq (2m)^{\pi(2m)}$. With @prop:cheb-central-bounds,
$$
\pi(2m) \geq \frac{\log N}{\log 2m} \geq \frac{2m \log 2 - \log 2m}{\log 2m} \geq \frac{m \log 2}{\log 2m} ,
$$
where the last step uses $2^m \geq 2m$. This is the claim for even $n = 2m$. For odd $n = 2m + 1$, we have $\pi(n) \geq \pi(2m)$ and $\log 2m < \log n$, so it suffices that $(2m \log 2 - \log 2m) \geq (m + 1/2) \log 2$. This is $2^m/(2m) \geq \sqrt 2$, true for $m \geq 4$. The odd $n \leq 7$ have $\pi(3) = 2$, $\pi(5) = 3$ and $\pi(7) = 4$, all above the bound.

Upper bound. At most $\sqrt n$ primes are at most $\sqrt n$. Each prime $p$ with $\sqrt n < p \leq n$ has $\log p > \frac12 \log n$, so there are fewer than $2\theta(n)/\log n$ of them. With @prop:cheb-primorial,
$$
\pi(n) < \sqrt n + \frac{2 \theta(n)}{\log n} < \sqrt n + 2 \log 4 \cdot \frac{n}{\log n} .
$$
Since $\log y \leq y/e$ for $y > 0$, with $y = \sqrt n$ we get $\log n \leq (2/e) \sqrt n$, that is $\sqrt n \leq (2/e)\, n/\log n$. So $\pi(n) < (2 \log 4 + 2/e)\, n/\log n$, and $2 \log 4 + 2/e = 3.508\ldots < 4$.
:::

The lower constant $\frac12 \log 2 = 0.3466$ is reached at $n = 2$. These are Chebyshev's bounds in their simplest form. They show that $\pi(n)$ has the order of $n/\log n$: the ratio $\pi(n) \log n / n$ stays between two positive constants.

::: remark rem:cheb-chebyshev-constants
Chebyshev used $\frac{(30n)!\, n!}{(15n)!\, (10n)!\, (6n)!}$ in place of $\binom{2n}{n}$, and proved that $0.92129\, x < \psi(x) < 1.10555\, x$ for all large $x$ [@chebyshev1852]. In an earlier memoir he showed that if $\pi(x) \log x / x$ tends to a limit, the limit is 1.
:::

## The prime number theorem

The table of @sec:cheb-counting suggests that the ratio has a limit.

::: remark rem:cheb-pnt
The **prime number theorem** states that
$$
\lim_{x \to \infty} \frac{\pi(x)}{x / \log x} = 1 .
$$
Equivalent forms are $\theta(x)/x \to 1$ and $\psi(x)/x \to 1$ (@exr:cheb-theta-pi). Another is $\pi(x)/\operatorname{li}(x) \to 1$, where $\operatorname{li}(x) = \int_2^x dt/\log t$ is the logarithmic integral, which adds up Gauss's density $1/\log t$. Hadamard and de la Vallée Poussin proved it independently in 1896, with the Riemann zeta function as a function of a complex variable [@hadamard1896; @vallee1896]. Selberg and Erdős found elementary proofs in 1949. T3 proves the theorem.
:::

By Chapter 5, the statement $M(x)/x \to 0$ for the Mertens function is also equivalent to the prime number theorem. The theorem says nothing about the gap after a given prime. @sec:cheb-bertrand bounds that gap with the central binomial coefficient.

::: check chk:cheb-bounds
1. Check @thm:cheb-bounds for $n = 100$ and $n = 1000$.
2. Show that $\binom{2m + 1}{m} \leq 4^m$ directly for $m = 1, 2, 3$.
3. Why does the upper bound of @thm:cheb-bounds imply that the primes have density 0, that is, $\pi(n)/n \to 0$?
:::
