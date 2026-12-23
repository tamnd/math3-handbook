---
title: Exercises
---

::: exercise exr:bkh-permutation {level=1}
Let $T$ be a permutation of a finite set. Find $\lim_N A_N f(x)$ for each point $x$.
:::

::: exercise exr:bkh-axis {level=1}
Let $U$ be the rotation of $\mathbb{R}^3$ by an angle $\varphi \in (0, 2\pi)$ about the axis through the unit vector $u$. Find $H^U$ and $Pf$, and compute $\lVert A_N f - Pf \rVert$.
:::

::: exercise exr:bkh-no-limit {level=1}
Find a number in $[0, 1)$ for which the share of the digit $1$ among the first $N$ binary digits has the lower limit $0$ and the upper limit $1$.
:::

::: exercise exr:bkh-third {level=1}
Find $\mathcal{I}$ and $\mathbb{E}[f \mid \mathcal{I}]$ for the rotation $R_{1/3}$. What is the result for $f = e_k$?
:::

::: exercise exr:bkh-lp {level=2}
Prove @cor:bkh-lp.
:::

::: exercise exr:bkh-zero {level=2}
Let $f \ge 0$ be integrable with $A_N f \to 0$ almost everywhere. Prove that $f = 0$ almost everywhere. Is it necessary that $f$ is integrable?
:::

::: exercise exr:bkh-next-term {level=2}
Let $f \in L^1(\mu)$. Prove that $\frac1n f(T^n x) \to 0$ for almost every $x$.
:::

::: exercise exr:bkh-infinite {level=2}
Let the system be ergodic and let $f \ge 0$ be measurable with $\int f \, d\mu = \infty$. Prove that $A_N f \to \infty$ almost everywhere.
:::

::: exercise exr:bkh-every-base {level=2}
Prove that almost every number is normal in all bases $b \ge 2$ at the same time.
:::

::: exercise exr:bkh-past {level=3}
Let $T$ be invertible and $f \in L^1(\mu)$. Prove that the averages of $f$ along $x, T^{-1}x, T^{-2}x, \dots$ have the same limit as $A_N f(x)$ for almost every $x$.
:::

::: exercise exr:bkh-transfer {level=3}
Let $g$ be measurable and let $f = g \circ T - g$ be integrable. Prove that $\int f \, d\mu = 0$. The function $g$ need not be integrable.
:::

::: exercise exr:bkh-differences {level=3}
Let $n_1 < n_2 < \dots$ be positive integers, $A \in \mathcal{B}$ and $\varepsilon > 0$. Prove that there are $i < j$ with $\mu(A \cap T^{-(n_j - n_i)}A) > \mu(A)^2 - \varepsilon$. Deduce @thm:bkh-khinchin.
:::

::: exercise exr:bkh-return-to-zero {level=3}
Let the system be ergodic, and let $f : X \to \mathbb{Z}$ be integrable with $\int f \, d\mu = 0$. Prove that for almost every $x$ the sum $S_n f(x)$ is $0$ for infinitely many $n$. Hint: let $A$ be the set where $S_n f \ne 0$ for all $n \ge 1$, and compare the sums at the times of the visits to $A$.
:::

::: exercise exr:bkh-zero-exponent {level=3}
Independent random matrices are equal to one of the two matrices with the rows $(2, 0), (0, \frac12)$ and $(0, 1), (1, 0)$, each with probability $\frac12$. Prove that the top Lyapunov exponent is $0$.
:::

::: exercise exr:bkh-no-rate {level=4 source=krengel1978}
Let $\alpha$ be irrational, and let $a_N > 0$ with $a_N \to 0$. Construct a continuous $f : \mathbb{T} \to \mathbb{C}$ with $\int f \, dm = 0$ and $\limsup_N \frac{1}{a_N} \lvert A_N f(x) \rvert = \infty$ at every $x$, for the rotation $R_\alpha$.
:::

::: exercise exr:bkh-wiener-wintner {level=4 source=wienerwintner1941}
Prove @thm:bkh-wiener-wintner for the doubling map. Hint: for $\lvert u_n \rvert \le 1$ and $1 \le H \le N$ show first that
$$ \Big\lvert \frac1N \sum_{n=0}^{N-1} u_n \Big\rvert^2 \le \frac{N + H}{N} \bigg( \frac1H + \frac2H \sum_{h=1}^{H-1} \Big\lvert \frac1N \sum_{n=0}^{N-h-1} u_{n+h} \overline{u_n} \Big\rvert \bigg) . $$
:::

::: exercise exr:bkh-fibonacci-run {level=2 compute=true}
Compute the top exponent of the matrices of @ex:bkh-fibonacci from $10^7$ steps, with a seed that @sec:bkh-computing does not use. Estimate the error without the use of the known value.
:::

::: exercise exr:bkh-lean {level=2 lean=true}
Prove in Lean with Mathlib that $\frac{a_n}{n}$ converges if $a_n \ge 0$ and $a_{m+n} \le a_m + a_n$ for all $m, n$.
:::

## Talk about it

A friend has tossed ten heads in a row. "The averages tend to $\frac12$," she says, "so tails must now come more often." What does the strong law say about the next tosses, and how does the average find its way back?
