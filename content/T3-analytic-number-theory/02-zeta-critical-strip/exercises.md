---
title: Exercises
---

::: exercise exr:anzf-zeta-half {level=1}
The number $S = \sum_{n \ge 1} (-1)^{n + 1} n^{-1/2}$ is $(1 - \sqrt2) \, \zeta(\frac12)$ by @eq:gz-eta. For $j \ge 0$ put $a_j = (10 + j)^{-1/2}$, and let $\Delta a_j = a_j - a_{j + 1}$, $\Delta^2 a_j = \Delta a_j - \Delta a_{j + 1}$, and so on. All these differences are positive and decrease in $j$.

1. Show that $a_0 - a_1 + a_2 - \cdots = \frac12 a_0 + \frac12 (\Delta a_0 - \Delta a_1 + \Delta a_2 - \cdots)$.
2. Use this four times. Then find $S$ from the terms with $n \le 14$, with a bound for the error.
3. Find $\zeta(\frac12)$ to four decimal places.
:::

::: exercise exr:anzf-factor-line {level=1}
Show that $|X(\frac12 + it)| = 1$ for all real $t$. Use @eq:anzf-factor-symmetric.
:::

::: exercise exr:anzf-minus-one-line {level=1}
Find two positive numbers $c$ and $C$ such that for each $\varepsilon > 0$ and all large $t$ the quotient of $|\zeta(-1 + it)|$ and $t^{3/2}$ lies between $c - \varepsilon$ and $C + \varepsilon$.
:::

::: exercise exr:anzf-negative-odd {level=1}
Let $k \ge 1$. Use @thm:anzf-zeta-em with $N = 1$ and $K = k$ at $s = 1 - 2k$. Why is the remainder $0$? Deduce the value of $\zeta(1 - 2k)$, and compare it with @prop:gz-zeta-bernoulli.
:::

::: exercise exr:anzf-trivial-zeros {level=2}
Forget what you know about the zeros of $\zeta$ outside the critical strip. Use only @eq:anzf-log-derivative and the poles of $\frac{\Gamma'}{\Gamma}$ to find all zeros of $\zeta$ outside the strip, with their orders.
:::

::: exercise exr:anzf-theta-half {level=2}
Let $\theta_2(t) = \sum_{n \in \mathbb{Z}} e^{-\pi (n + 1/2)^2 t}$ for $t > 0$.

1. Write $\theta_2(\frac1t)$ as $\sqrt t$ times a sum over $n$ with real terms.
2. Show that $\theta(\frac t4) = \theta(t) + \theta_2(t)$.
3. Find the limit of $\sqrt t \, \theta_2(t)$ as $t \to 0$.
:::

::: exercise exr:anzf-pl-strip {level=2}
Let $f(s) = \exp(-i \exp(\pi i s))$.

1. Find $|f(\sigma + it)|$.
2. For which integers $k$ is $f$ bounded by $1$ on both lines $\sigma = k$ and $\sigma = k + 1$, but not bounded in the strip between them?
3. Which hypothesis of @thm:anzf-phragmen-lindelof fails for these strips?
:::

::: exercise exr:anzf-no-zero-six {level=2}
Prove without a computer that $\zeta$ has no nontrivial zero with $|\gamma_\rho| \le 6$. Use only the value of $B$ in @eq:anzf-b-value and @prop:anzf-zeros.
:::

::: exercise exr:anzf-b-value {level=2}
Find $B$ from @eq:anzf-log-derivative at $s = 0$ and the values in @prop:anzf-zeta-prime-zero. You may use $\Gamma'(1) = -\gamma$.
:::

::: exercise exr:anzf-divergent {level=2}
Show that $\sum_\rho \frac{1}{|\rho|}$ diverges. (Compare the growth of $\xi(\sigma)$ with the growth of a product with a convergent sum $\sum \frac{1}{|\rho|}$.)
:::

::: exercise exr:anzf-unbounded {level=3}
Show that $\zeta(\frac12 + it)$ is not bounded for $t \ge 1$.

1. Let $\sigma > 1$ and $S = \sup_{t \ge 1} |\zeta(\sigma + it)|$. For $k \ge 1$ apply @prop:anzf-mean-dirichlet to $\zeta(s)^k$, and show that $S = \zeta(\sigma)$ by letting $k \to \infty$.
2. Suppose that $\zeta(\frac12 + it)$ is bounded for $t \ge 1$. Use @thm:anzf-phragmen-lindelof in a half-strip and find a contradiction.
:::

::: exercise exr:anzf-three-lines {level=3}
Let $f$ be continuous and bounded for $a \le \sigma \le b$ and holomorphic inside. Let $M(\sigma)$ be the supremum of $|f|$ on the vertical line through $\sigma$. Prove Hadamard's three lines theorem: $M(\sigma)^{b - a} \le M(a)^{b - \sigma} M(b)^{\sigma - a}$ for $a < \sigma < b$.
:::

::: exercise exr:anzf-xi-derivative {level=3}
Show that all zeros of $\xi'$ lie in the open strip $0 < \sigma < 1$.
:::

::: exercise exr:anzf-fourth-moment {level=3}
Let $\sigma > 1$. Show that the mean of $|\zeta(\sigma + it)|^4$ over $1 \le t \le T$ tends to $\frac{\zeta(2\sigma)^4}{\zeta(4\sigma)}$ as $T \to \infty$.
:::

::: exercise exr:anzf-riemann-memoir {level=4 source=riemann1859}
Read Riemann's memoir of eight pages, in the original or in the translation in Edwards' book. List its statements about $\zeta$, $\xi$ and the number of primes. For each one say whether Riemann proves it, whether this chapter or N5 proves it, and where the rest is proved.
:::

::: exercise exr:anzf-siegel {level=4 source=siegel1932}
Read Siegel's account of Riemann's notes, or Chapter 7 of Edwards' book.

1. Which two formulas for $\zeta(s)$ does Siegel take from the notes?
2. Suppose that $\zeta(s) = \sum_{n \le m} n^{-s} + X(s) \sum_{n \le m} n^{s - 1} + r(s)$ with $m = \lfloor \sqrt{t/2\pi} \rfloor$ on the critical line. Show that this gives the sum in @eq:anzf-riemann-siegel, with an error of absolute value $|r(s)|$.
:::

::: exercise exr:anzf-compute {level=2 compute=true}
Compute $\zeta(\frac12 + 1000i)$ with an error that is proved to be below $5 \cdot 10^{-11}$, apart from rounding. For $K = 5$, $10$ and $20$ find the least $N$ for which @eq:anzf-em-bound proves this. Which of the three choices needs the least work?
:::

::: exercise exr:anzf-lean {level=2 lean=true}
Mathlib has the theorem `riemannZeta_eq_zero_iff_of_re_nonpos`: for $\operatorname{Re} s \le 0$, $\zeta(s) = 0$ exactly when $s = -2(n + 1)$ for a natural number $n$.

1. State and prove in Lean that the set of zeros with real part at most $0$ is the set of the numbers $-2(n + 1)$.
2. Show in Lean that every other zero has $0 < \operatorname{Re} s < 1$. The library also has `riemannZeta_ne_zero_of_one_le_re`.
:::

## Talk about it

- Explain to a friend why the functional equation gives the size of $\zeta$ at $\sigma = -1$ but not at $\sigma = \frac12$.
- Teach the proof of @prop:anzf-no-low-zero with ten coins and a purse. What are the coins, and why can the purse not hold two more large ones?
- Project: Compute $Z(t)$ up to $t = 1000$ and record each value of $|Z(t)|$ that is larger than all values before it. Compare the records with $t^{1/4}$ and with $\log t$, and look at $n^{-it}$ for $n = 2, 3, 5$ at these points.
