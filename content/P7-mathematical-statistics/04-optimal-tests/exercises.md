---
title: Exercises
---

::: exercise exr:umpt-four-points {level=1}
The law $P$ gives the points $1, 2, 3, 4$ the chances $0.05, 0.15, 0.3, 0.5$, and $Q$ gives them $0.3, 0.3, 0.3, 0.1$. Find the best test of $P$ against $Q$ with the size $0.1$, and its power.
:::

::: exercise exr:umpt-double-time {level=1}
Two machines have $3$ and $12$ failures. The second one ran twice as long. Compute the p-value for "the first machine is not better" against "the first machine has the smaller rate".
:::

::: exercise exr:umpt-uniform-errors {level=1}
Let $P$ be the uniform law on $(0, 1)$ and $Q$ the uniform law on $(h, 1 + h)$ with $0 < h < 1$. Find the least sum of the two errors for one observation and for $n$ independent ones.
:::

::: exercise exr:umpt-normal-affinity {level=1}
Show that the affinity of $N(0, 1)$ and $N(h, 1)$ is $e^{-h^2/8}$. Compute $H^2$ for $h = 0.5$, $1$ and $2$.
:::

::: exercise exr:umpt-ignore {level=2}
Show that the test $\phi = \alpha$, which ignores the data, is unbiased in every testing problem. Show that for one toss of a coin and $p = \frac12$ against $p \ne \frac12$, $0 < p < 1$, it is the only unbiased test with the size $\alpha$.
:::

::: exercise exr:umpt-exponential-cuts {level=2}
One observation $X$ has the density $\lambda e^{-\lambda x}$, $x > 0$. Find the equations for the cuts of the UMPU test of $\lambda = 1$ against $\lambda \ne 1$. Solve them for $\alpha = 0.05$ with a computer, and compare the two tails.
:::

::: exercise exr:umpt-cauchy {level=2}
Let $X$ have the density $\frac{1}{\pi (1 + (x - \theta)^2)}$. Show that for $0 < \alpha < 1$ no test of $\theta = 0$ against $\theta > 0$ is UMP.
:::

::: exercise exr:umpt-mcnemar {level=2}
Each of $n$ pairs gives two answers, yes or no. The four chances $p_{11}, p_{10}, p_{01}, p_{00}$ are positive, and $X_{11}, X_{10}, X_{01}, X_{00}$ are the counts. Show that the UMPU test of $p_{10} = p_{01}$ uses only $X_{10}$, given $X_{10} + X_{01}$. This is McNemar's test with exact chances [@mcnemar1947]. What does it say for $X_{10} = 5$, $X_{01} = 15$ and $\alpha = 0.05$?
:::

::: exercise exr:umpt-rate-ratio {level=2}
Give a confidence interval with the level $0.95$ for the ratio $\lambda_1/\lambda_2$ of two Poisson rates from two one-sided tests with the size $0.025$ without a draw. Compute it for $10$ and $22$ failures in equal times.
:::

::: exercise exr:umpt-t-length {level=2}
Find a formula for the mean length of the t interval with the level $0.95$ for $n$ values from $N(m, \sigma^2)$. Compute it for $n = 5$ and $n = 20$, and compare with the interval for a known $\sigma$.
:::

::: exercise exr:umpt-correlation {level=3}
Let $(X_i, Y_i)$, $i \le n$, $n \ge 3$, be independent normal pairs with unknown means, variances and correlation $\varrho \in (-1, 1)$. Show that the test that rejects for a large $\lvert r \rvert$, where $r$ is the correlation of the sample, is UMPU for $\varrho = 0$ against $\varrho \ne 0$.
:::

::: exercise exr:umpt-two-samples {level=3}
Let $X_1, \ldots, X_m$ and $Y_1, \ldots, Y_n$ be independent normal samples, $m, n \ge 2$, with the parameters $(\mu, \sigma^2)$ and $(\nu, \tau^2)$. The group consists of all maps $x_i \mapsto c x_i + a$, $y_j \mapsto c y_j + b$ with $c > 0$.

1. Find a maximal invariant for the data, outside the null set where all $x_i$ are equal.
2. Find one for the sufficient statistic $(\bar X, \bar Y, S_X, S_Y)$ with the two sums of squares, and the UMP invariant test of $\sigma \le \tau$ against $\sigma > \tau$ based on this statistic.
:::

::: exercise exr:umpt-stein-slow {level=3}
Let $0 < D(P \Vert Q) < \infty$, let $\ln \frac pq$ be not $P$-almost surely constant, and let $0 < \alpha_n < 1$ with $\alpha_n \to 0$. Show that $-\frac1n \ln \beta_n(\alpha_n) \to D(P \Vert Q)$ if and only if $\frac1n \ln \alpha_n \to 0$. Hint: for one direction study $\int p^{1 - s} q^s \, d\mu$ near $s = 0$. For the other one use the law with a density in proportion to $p^{1 - s} q^s$.
:::

::: exercise exr:umpt-hunt-stein {level=4 source=orbanz2024}
Let $G = \mathbb{R}$ act on $\mathbb{R}^n$ by $x \mapsto x + h \mathbf{1}$, $n \ge 2$. Let all laws $P_\theta$, $\theta \in \Theta_0 \cup \Theta_1$, have densities for Lebesgue measure, and let the shifts map each of the sets $\{P_\theta : \theta \in \Theta_i\}$ onto itself. For a test $\phi$ let $\phi_N(x) = \frac{1}{2N} \int_{-N}^N \phi(x + s \mathbf{1}) \, ds$.

1. Show that a subsequence of $\phi_N$ converges to a test $\phi'$ in the sense that $\int \phi_N f \, dx \to \int \phi' f \, dx$ for every integrable $f$.
2. Show that $\phi'$ can be changed on a null set such that $\phi'(x + h \mathbf{1}) = \phi'(x)$ for all $x$ and $h$.
3. Show that $\phi'$ has at most the size of $\phi$ on $\Theta_0$, and at least its least power on $\Theta_1$.
:::

::: exercise exr:umpt-fisher-size {level=2 compute=true}
Two groups have $20$ patients each and the same chance $p$ of success. With the package `examples/P7/umptest`, compute the chance that Fisher's test without the draw rejects at $\alpha = 0.05$, against a larger chance in the first group. How large is it at most, as a function of $p$?
:::

::: exercise exr:umpt-lean {level=2 lean=true}
Prove in Lean part 1 of @thm:umpt-generalized for a finite sample space. Useful names are `Finset.sum_nonneg` and `Finset.sum_comm`.

```lean
example {X ι : Type*} [Fintype X] [Fintype ι] (f₀ : X → ℝ) (f : ι → X → ℝ) (k : ι → ℝ)
    (φ ψ : X → ℝ) (hψ : ∀ x, 0 ≤ ψ x ∧ ψ x ≤ 1)
    (h1 : ∀ x, ∑ i, k i * f i x < f₀ x → φ x = 1)
    (h0 : ∀ x, f₀ x < ∑ i, k i * f i x → φ x = 0)
    (hc : ∀ i, ∑ x, φ x * f i x = ∑ x, ψ x * f i x) :
    ∑ x, ψ x * f₀ x ≤ ∑ x, φ x * f₀ x := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:umpt-slices why a test may treat the sum of two counts as fixed.
- **Discuss.** A new drug does not differ significantly from an old one. Does this show that the two are equal?
- **Project.** Take a table with four cells from a news report or a paper. Compute the three two-sided p-values. Which one was used?
