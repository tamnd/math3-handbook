---
title: Exercises
---

::: exercise exr:mcin-exp-interval {level=1}
A sample of $n = 100$ uniform points $U_i$ gives the values $e^{U_i}$ with the mean $1.7254$ and the sample standard deviation $s_n = 0.4776$. Give the 95% interval for $\int_0^1 e^x \, dx$. Does it contain $e - 1$?
:::

::: exercise exr:mcin-quarter-variance {level=1}
Let $p$ be the area of the quarter disc and $Y$ the indicator of @sec:mcin-opening. Show that $\operatorname{Var} Y = p(1 - p)$ and that $\operatorname{Var}(4\bar{Y}_n) = 16 p(1 - p)/n$. Which $n$ gives the root mean square error $10^{-4}$ for $4\bar{Y}_n$?
:::

::: exercise exr:mcin-halve {level=1}
A run with $n$ samples gives an interval of half width $w$. About how many samples give the half width $w/2$? How many give one more correct digit?
:::

::: exercise exr:mcin-chebyshev-n {level=1}
Use @eq:mcin-chebyshev to find $n$ for $\varepsilon = 0.01$, $\delta = 0.05$ and $\sigma = 1$. Compare it with $z^2\sigma^2/\varepsilon^2$.
:::

::: exercise exr:mcin-hoeffding-clt {level=2}
Let $f$ be an indicator and $\varepsilon = 0.01$. Find the $n$ of @eq:mcin-hoeffding and the value $z^2/(4\varepsilon^2)$ of the central limit theorem for $\delta = 0.05$ and for $\delta = 10^{-6}$, with $z = \Phi^{-1}(1 - \delta/2)$. Show that their ratio is $2\ln(2/\delta)/z^2$. Use $1 - \Phi(x) \le \frac{1}{2} e^{-x^2/2}$ for $x \ge 0$ to show that the ratio is at least 1.
:::

::: exercise exr:mcin-sample-variance {level=2}
Let $\pi(f^2) < \infty$. Show that $\mathbb{E} s_n^2 = \sigma^2$. Find the bias of $\frac{n-1}{n} s_n^2$.
:::

::: exercise exr:mcin-power-singularity {level=2}
Let $f(x) = x^{-a}$ on $(0, 1]$ with $\frac{1}{2} \le a < 1$, and $\pi$ uniform. Show that $\pi(f) = 1/(1 - a)$ and $\pi(f^2) = \infty$. Show that $\mathbb{P}(f(X) > t) = t^{-1/a}$ for $t \ge 1$, and that $\mathbb{P}(\max_{i \le n} f(X_i) > n^a) \to 1 - e^{-1}$. Explain the error of order $n^{a-1}$ that the table of @sec:mcin-crude shows for $a = 3/4$.
:::

::: exercise exr:mcin-mom-levels {level=2}
Let $\delta \in (0, 1)$, $k = \lceil 8\ln(1/\delta) \rceil$ and $n = km$. Show that the median of means misses by more than $2\sigma\sqrt{(8\ln(1/\delta) + 1)/n}$ with probability at most $\delta$. For $n = 1000$, $\sigma = 1$ and $\delta = 10^{-3}$, find $k$, $m = \lfloor n/k \rfloor$ and the radius.
:::

::: exercise exr:mcin-hit-or-miss {level=2}
Let $p$ be the area of the quarter disc. The hit-or-miss estimator uses two uniform numbers per sample and the indicator of @sec:mcin-opening. The mean value estimator uses one uniform $U$ and the value $\sqrt{1 - U^2}$. Show that both are unbiased. Find both variances and both work-normalized variances, with the work counted in uniform numbers. Which wins, and by what factor in uniform numbers?
:::

::: exercise exr:mcin-relative-error {level=2}
Prove @eq:mcin-relative-error. Then show that $\mathbb{P}(\text{no hit}) \ge 1 - np$, so a run with $n \le 1/(10p)$ has no hit with probability at least $0.9$. Compute this probability for $p = 10^{-6}$ and $n = 10^5$.
:::

::: exercise exr:mcin-one-dimension {level=2}
Let $d = 1$.

1. Show that the tents of @thm:mcin-bakhvalov-lower give the bound $1/(16n)$.
2. Let $x_1, \dots, x_n$ be the nodes of a rule, and let $g(x)$ be the distance from $x$ to the nearest node. Show that $g \in F_1$ and $\int_0^1 g \ge 1/(4n)$, so $e(Q, F_1) \ge 1/(4n)$.
3. Show that the midpoint rule with the nodes $(2i - 1)/(2n)$ and the weights $1/n$ has $e(Q, F_1) \le 1/(4n)$.
:::

::: exercise exr:mcin-t3-coverage {level=2 compute=true}
Draw the Student law $t_3$ as $Z/\sqrt{(G_1^2 + G_2^2 + G_3^2)/3}$ from four standard normal numbers. Use `Welford` and `Interval` of examples/C13/mcint to estimate the coverage of the 95% interval for the mean 0 at $n = 10$, $100$ and $1000$, with at least $2 \cdot 10^4$ seeded runs each. Which of @thm:mcin-clt-interval and @prop:mcin-berry-esseen apply?
:::

::: exercise exr:mcin-midpoint-lipschitz {level=3}
Show that the product midpoint rule with $k^d$ nodes has $e(Q, F_d) \le 1/(2k)$. Then let $F_d'$ be the class of $f$ with $\lvert f(x) - f(y) \rvert \le \sum_j \lvert x_j - y_j \rvert$. Show that $e(Q, F_d') \le d/(4k)$.
:::

::: exercise exr:mcin-stratified-one {level=3}
Let $d = 1$, and let $X_i$ be uniform on $[(i - 1)/n, i/n]$, independent for $i = 1, \dots, n$. Show that $Q(f) = \frac{1}{n} \sum_i f(X_i)$ is exact on constants and unbiased, and that its root mean square error is at most $n^{-3/2}/\sqrt{12}$ for every $f \in F_1$.
:::

::: exercise exr:mcin-randomized-lower {level=3 source=novak2016}
Let $Q$ be a randomized rule with $n$ nodes as in @def:mcin-randomized-rule. Show that

$$ e_{\mathrm{ran}}(Q, F_d) \ge \frac{n^{-1/2 - 1/d}}{(d + 1) \, 2^{d + 3 + 1/d}} . $$

Use the grid of @thm:mcin-bakhvalov-lower, a tent on every cube, and independent random signs on the tents.
:::

::: exercise exr:mcin-lean-variance {level=2 lean=true}
Prove in Lean that the mean of $n$ independent variables with the variance $s$ has the variance $s/n$. Use `ProbabilityTheory.IndepFun.variance_sum` and `ProbabilityTheory.variance_const_mul`.

```lean
open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)]
    (n : ℕ) (hn : 0 < n) (Y : ℕ → Ω → ℝ) (s : ℝ) (hL : ∀ i, MemLp (Y i) 2)
    (hind : Pairwise fun i j => IndepFun (Y i) (Y j)) (hvar : ∀ i, variance (Y i) volume = s) :
    variance (fun ω => (1 / (n : ℝ)) * ∑ i ∈ Finset.range n, Y i ω) volume = s / n := by
  sorry
```
:::

## Talk about it

- Tell a friend why the Monte Carlo error does not depend on the dimension, and why this does not make Monte Carlo good in one dimension. Use the table of @sec:mcin-opening.
- A colleague reports "$\theta = 0.4213$, 95% confidence" after one run. What is missing, and what does the $0.95$ mean?
- Which do you trust more: an interval from @thm:mcin-clt-interval or a radius from @prop:mcin-median-of-means? When would you report both?
- *Teach it.* Draw @fig:mcin-bumps at a blackboard. Explain why the rule sees only zeros, and why a grid twice as fine as the number of nodes leaves half its cells empty.
- Project: For the quarter disc, run the plain rule with $n_0 = 2, 5, 10, 30$ and $\varepsilon = 0.05$. Plot the coverage against $n_0$, and find the smallest $n_0$ with a coverage above $0.93$.
