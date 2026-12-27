---
title: Series of functions and the M-test
---

The series $\sum_{k \ge 1} x^k/k^2$ converges at each $x \in [-1, 1]$ by @thm:comparison-test, since $|x^k/k^2| \le 1/k^2$ and $\sum 1/k^2$ converges (@prop:p-series). Its sum is a function on $[-1, 1]$. Is it continuous? Each partial sum is a polynomial, so the question is whether the partial sums converge uniformly.

::: definition def:fs-series-of-functions (Series of functions)
Let $u_k : D \to \mathbb{R}$ for $k \ge 1$. The **series of functions** $\sum_{k \ge 1} u_k$ is the sequence of its partial sums $s_n = u_1 + \cdots + u_n$. It converges pointwise, or uniformly, on $D$ when $(s_n)$ does, and its sum is the limit $f = \lim s_n$, written $f(x) = \sum_{k=1}^\infty u_k(x)$.
:::

::: lean def:fs-series-of-functions
:::

This repeats @def:series-converges at each point, and it adds uniform convergence. The Cauchy criterion of @prop:uniform-cauchy turns into a test that needs only a series of numbers.

::: theorem thm:weierstrass-m-test (Weierstrass M-test)
Let $u_k : D \to \mathbb{R}$, and let $M_k$ be numbers with
$$ |u_k(x)| \le M_k \quad\text{for all } x \in D \text{ and all } k , \qquad \sum_{k=1}^\infty M_k \text{ convergent} . $$
Then $\sum u_k$ converges uniformly on $D$, it converges absolutely at each $x \in D$, and its sum $f$ satisfies
$$ |f(x) - s_n(x)| \le \sum_{k = n+1}^\infty M_k \quad\text{for all } x \in D . $$ {#eq:fs-m-tail}
:::

::: proof
For $m > n$ and $x \in D$,
$$ |s_m(x) - s_n(x)| = \left| \sum_{k=n+1}^m u_k(x) \right| \le \sum_{k=n+1}^m M_k . $$
Let $\varepsilon > 0$. By @prop:ser-cauchy there is an $N$ with $\sum_{k=n+1}^m M_k < \varepsilon$ for all $m > n \ge N$. So the partial sums satisfy @eq:fs-uniform-cauchy, and they converge uniformly by @prop:uniform-cauchy. Absolute convergence at each $x$ is @thm:comparison-test for $|u_k(x)| \le M_k$. For @eq:fs-m-tail, let $m \to \infty$ in the display above and use @prop:limit-preserves-le.
:::

::: lean thm:weierstrass-m-test
:::

The letter M stands for a majorant, a bound from above. With the theorems of the last two sections, the M-test gives the properties of the sum from the properties of the terms.

::: corollary cor:fs-termwise (Continuity, integrals and derivatives of a series)
Let $u_k$ be continuous on $[a, b]$, with $|u_k| \le M_k$ on $[a, b]$ and $\sum M_k$ convergent. Then:

1. The sum $f = \sum u_k$ is continuous on $[a, b]$, and $\int_a^b f = \sum_{k=1}^\infty \int_a^b u_k$.
2. If moreover each $u_k$ has a continuous derivative on $[a, b]$, and $|u_k'| \le M_k'$ on $[a, b]$ with $\sum M_k'$ convergent, then $f$ is differentiable and $f'(x) = \sum_{k=1}^\infty u_k'(x)$ for $x \in [a, b]$.
:::

::: proof
Each partial sum $s_n$ is continuous by @thm:continuity-algebra, and $s_n \to f$ uniformly by @thm:weierstrass-m-test. Part 1 follows from @thm:uniform-limit-continuous and @thm:uniform-limit-integral, since $\int_a^b s_n = \sum_{k=1}^n \int_a^b u_k$ by the linearity of the integral. For part 2, the series $\sum u_k'$ converges uniformly by the M-test, so $s_n' = \sum_{k \le n} u_k'$ converges uniformly, and $(s_n(a))$ converges. @thm:uniform-limit-derivative gives the rest.
:::

::: lean cor:fs-termwise
:::

::: example ex:fs-m-test (Using the M-test)
1. $\sum_{k \ge 1} x^k/k^2$ on $[-1, 1]$, with $M_k = 1/k^2$. The sum $f$ is continuous on $[-1, 1]$. Since $\dfrac{1}{k^2} < \dfrac{1}{k(k-1)} = \dfrac{1}{k - 1} - \dfrac1k$ for $k \ge 2$, the tail in @eq:fs-m-tail telescopes:
$$ \lVert f - s_n \rVert_{[-1, 1]} \le \sum_{k=n+1}^\infty \frac{1}{k^2} < \sum_{k=n+1}^\infty \left( \frac{1}{k - 1} - \frac1k \right) = \frac1n . $$
@fig:fs-m-test shows the partial sums and the errors.
2. The geometric series $\sum_{k \ge 0} x^k$ on $[-r, r]$ with $0 < r < 1$, with $M_k = r^k$. It converges uniformly there. By part 2 of @cor:fs-termwise with $M_k' = k r^{k-1}$, which has a convergent sum by the ratio test (@thm:ratio-test), we may differentiate term by term: $\sum_{k \ge 1} k x^{k-1} = 1/(1 - x)^2$ for $|x| \le r$, and so for all $|x| < 1$.
3. The same geometric series does not converge uniformly on $(-1, 1)$. Its partial sums satisfy $s_n(x) - \dfrac{1}{1 - x} = -\dfrac{x^n}{1 - x}$. For fixed $n$, as $x \to 1^-$ the numerator tends to 1 and the denominator to 0, so $s_n - 1/(1 - x)$ is not bounded on $(-1, 1)$ for any $n$. By @prop:fs-uniform-norm the convergence is not uniform.
:::

::: figure fig:fs-m-test {fig=n1-m-test width=1}
(a) The partial sums $s_1$, $s_2$ and $s_4$ of $\sum_{k \ge 1} x^k/k^2$ on $[-1, 1]$ and the sum $f$ (solid grey). They agree well near 0 and spread apart near $x = 1$. (b) The uniform errors $\lVert f - s_n \rVert$ for $n = 1, \dots, 10$ (full dots), each below the bound $1/n$ of the M-test (hollow dots). The largest error is at $x = 1$, where all terms are positive.
:::

The M-test is sufficient, not necessary. The series $\sum_{k \ge 1} (-1)^{k+1} x^k/k$ converges uniformly on $[0, 1]$: for each $x$ it is an alternating series with decreasing terms, so by @thm:alternating-series-test its tail after $n$ terms is at most $x^{n+1}/(n+1) \le 1/(n+1)$. But the best $M_k$ is $\sup_{[0, 1]} x^k/k = 1/k$, and $\sum 1/k$ diverges, so the M-test does not apply.

::: pitfall pit:fs-m-test-bound
The bound $M_k$ must hold for all $x \in D$ with the same number. On $(-1, 1)$ we have $|x^k| \le |x|^k$, and $\sum |x|^k$ converges for each $x$; but $|x|^k$ is not a number $M_k$, it depends on $x$. The best constant bound is $M_k = \sup_{(-1, 1)} |x^k| = 1$, and $\sum 1$ diverges. Part 3 of @ex:fs-m-test shows that the conclusion fails.
:::

::: check chk:fs-m-test
1. Prove that $\sum_{k \ge 1} \dfrac{1}{k^2 + x^2}$ converges uniformly on $\mathbb{R}$, and that its sum is continuous.
2. Give a bound for the error of the partial sum $s_{10}$ of $\sum_{k \ge 1} x^k/k^2$ on $[-1, 1]$.
3. Does the M-test apply to $\sum_{k \ge 1} x^k/k$ on $[-\tfrac12, \tfrac12]$? On $[-1, 1]$?
:::
