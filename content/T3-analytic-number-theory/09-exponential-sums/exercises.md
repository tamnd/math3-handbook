---
title: Exercises
---

::: exercise exr:anex-root-of-unity {level=1}
Let $q \ge 2$. Find $|\sum_{n \le N} e(\frac nq)|$ as a function of $N$. For which $N$ is it 0? What is its largest value for even $q$?
:::

::: exercise exr:anex-distance-period {level=1}
Let $\gcd(a, q) = 1$. Show that $\sum_{n = 1}^q \lVert \frac{an}{q} \rVert$ is $\frac q4$ for even $q$ and $\frac{q^2 - 1}{4q}$ for odd $q$.
:::

::: exercise exr:anex-real {level=1}
Show that $S(a, b; q)$ is real and that $S(a, b; q) = S(b, a; q)$.
:::

::: exercise exr:anex-near-half {level=1}
Let $f'$ be monotone with $|f'(x) - \frac12| \le \frac14$ on $[a, b]$. Show that $|\sum_{n = a}^b e(f(n))| \le 1 + \sqrt2$. What are the possible sizes for $f' = \frac12$?
:::

::: exercise exr:anex-weyl-two {level=2}
Let $f(x) = \alpha x^2 + \beta x$, and let $\alpha$ and $\frac aq$ be as in @thm:anex-weyl. Show that $|\sum_{n \le N} e(f(n))|^2 \le 12 (\frac{N^2}{q} + N + q) \log 8q$.
:::

::: exercise exr:anex-squares-rate {level=2}
Let $S_k = \sum_{n \le N} e(kn^2\alpha)$, and let $\alpha$ and $\frac aq$ be as in @thm:anex-weyl.

1. Show that $\sum_{k \le H} |S_k|^2 = O_\varepsilon((HNq)^\varepsilon (\frac{HN^2}{q} + HN + q))$ for integers $H, N \ge 1$.
2. Let $\alpha = \sqrt2$ and $0 \le c < d \le 1$. Show that $(d - c) N + O_\varepsilon(N^{1/2 + \varepsilon})$ of the numbers $n \le N$ have $c \le \{n^2 \sqrt2\} < d$.
:::

::: exercise exr:anex-heilbronn {level=2}
Show that for all real $\alpha$, $N \ge 1$ and $\varepsilon > 0$ there is an $n \le N$ with $\lVert n^2\alpha \rVert = O_\varepsilon(N^{-1/2 + \varepsilon})$. Use @exr:anex-squares-rate and the Fourier series of $\max(0, 1 - K \lVert x \rVert)$.
:::

::: exercise exr:anex-difference-theorem {level=2}
For each integer $h \ge 1$ let the sequence $x_{n + h} - x_n$ be uniformly distributed modulo 1. Show that $x_n$ is uniformly distributed modulo 1.
:::

::: exercise exr:anex-zeta-block {level=2}
Show that $|\sum_{N < n \le 2N} n^{it}| \le 2.4 \sqrt t + 30.1 \frac{N}{\sqrt t}$ for $t \ge 1$. For which $N$ is this better than the trivial bound, up to constants, and for which $N$ is @thm:anex-kusmin-landau better?
:::

::: exercise exr:anex-mobius-sum {level=2}
Let $N$, $\alpha$ and $\frac aq$ be as in @thm:anex-vinogradov. Show with @lem:anex-vaughan-mobius and $U = V = \lfloor N^{1/3} \rfloor$ that
$$ \sum_{n \le N} \mu(n) e(n\alpha) = O\Big( \Big( \frac{N}{\sqrt q} + N^{5/6} + \sqrt{Nq} \Big) \log^3 N \Big) . $$
:::

::: exercise exr:anex-last-digit {level=2}
Let $\alpha$ be irrational. Show that the numbers $p\alpha$, for the primes $p$ with the last digit 3, are uniformly distributed modulo 1.
:::

::: exercise exr:anex-small-inverses {level=2}
Let $p$ be a prime and $1 \le M, N < p$. Show that $\frac{MN}{p} + O(p^{3/4} \log^2 p)$ pairs $(m, n)$ with $m \le M$ and $n \le N$ satisfy $mn \equiv 1 \pmod p$.
:::

::: exercise exr:anex-zeta-one {level=3}
Show that $\zeta(1 + it) = O\big( \frac{\log t}{\log\log t} \big)$ for $t \ge 3$.
:::

::: exercise exr:anex-piltz {level=3}
Let $\tau_3(n)$ be the number of $(a, b, c)$ with $abc = n$. Show that $\sum_{n \le x} \tau_3(n) = x P(\log x) + O(x^{3/5} \log x)$ for $x \ge 2$ with a polynomial $P$ of degree 2. Write $\tau_3 = \tau * \mathbf 1$ and use @thm:anex-divisor.
:::

::: exercise exr:anex-kloosterman-powers {level=3}
1. Let $\gcd(q, r) = 1$, $r \bar r \equiv 1 \pmod q$ and $q \bar q \equiv 1 \pmod r$. Show that $S(a, b; qr) = S(a \bar r, b \bar r; q) \, S(a \bar q, b \bar q; r)$.
2. Let $p$ be an odd prime, $p \nmid ab$ and $q = p^{2m}$ with $m \ge 1$. Show that $|S(a, b; q)| \le 2 \sqrt q$.
:::

::: exercise exr:anex-exponent-pairs {level=4 source=vandercorput1922}
Call $(\kappa, \lambda)$ an *exponent pair* if $\sum_{N < n \le 2N} e(f(n)) = O(D^\kappa N^\lambda)$ whenever $f'$ has the size $D \ge 1$ and $f$ is similar to a power.

1. Read van der Corput's paper of 1922. Which exponent does he prove in the divisor problem?
2. The two processes take $(\kappa, \lambda)$ to $\big( \frac{\kappa}{2\kappa + 2}, \frac{\kappa + \lambda + 1}{2\kappa + 2} \big)$ and to $(\lambda - \frac12, \kappa + \frac12)$. Explain the first formula with @eq:anex-difference-step.
3. Begin with $(0, 1)$. Which exponents for $\zeta(\frac12 + it)$ do you find?
:::

::: exercise exr:anex-discrepancy {level=2 compute=true}
For $\alpha = \frac{\sqrt5 - 1}{2}$, $\sqrt2$ and $\sqrt3$ find the largest difference between $d - c$ and the proportion of the primes $p \le 10^6$ with $c \le \{p\alpha\} < d$. Compare with the number of primes to the power $-\frac12$.
:::

::: exercise exr:anex-lean {level=2 lean=true}
Prove @lem:anex-geometric in Lean for the integers $0 \le n < N$.
:::

## Talk about it

- Explain to a friend with a drawing why the walk with the steps $e(n\alpha)$ stays in a disc.
- "The primes do not see the golden ratio." Which theorem says this?
- Project: play the partial sums of $e(n^2\alpha)$ as a film for $\alpha$ near $\frac13$. What do you see?
