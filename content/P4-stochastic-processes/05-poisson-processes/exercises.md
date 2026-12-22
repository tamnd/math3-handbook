---
title: Exercises
---

::: exercise exr:ppp-clarke-three {level=1}
Model Clarke's $576$ counts as independent $\operatorname{Poisson}(0.9323)$ variables. Find the expected number of squares with $3$ hits, and its standard deviation. How many standard deviations is the observed number $35$ from the mean?
:::

::: exercise exr:ppp-quake-month {level=1}
Let large earthquakes form a Poisson process with the rate $15.2$ a year. Find the probability of none in a month, the probability of none in $90$ days, and the mean gap in days.
:::

::: exercise exr:ppp-sum {level=1}
Let $(N_t)$ and $(N'_t)$ be independent Poisson processes on the line with the rates $\lambda$ and $\lambda'$. Show from the definition that $(N_t + N'_t)$ is one with the rate $\lambda + \lambda'$. Given $N_1 + N'_1 = n$, what is the law of $N_1$?
:::

::: exercise exr:ppp-conditional {level=2}
A converse of @prop:ppp-conditional. Let $\kappa$ be finite, and given $\kappa$ let the $\kappa$ points be independent with the law $\mu$. Let $0 < p = \mu(A) < 1$, $q = 1 - p$ and $H(x) = \mathbb{E}[(1 - x)^\kappa]$ for $x \in [0, 1]$.

1. Show that $\mathbb{E}[(1 - x)^{N(A)} (1 - y)^{N(A^c)}] = H(px + qy)$.
2. Let $N(A)$ and $N(A^c)$ be independent. Show that $H(u + v) = H(u) H(v)$ for $u \in [0, p]$ and $v \in [0, q]$. Deduce that $\kappa$ has a Poisson law.
:::

::: exercise exr:ppp-thinning {level=2}
Prove @prop:ppp-thinning from the counts, for the process built in the proof of @thm:ppp-existence. First let $\Lambda(S) < \infty$, and show that the pairs $(X_i, \varepsilon_i)$ are independent with one law on $S \times \{0, 1\}$.
:::

::: exercise exr:ppp-polar {level=2}
Let $N$ be homogeneous of rate $\lambda$ on $\mathbb{R}^2$.

1. Show that the distances from the origin have the intensity $2 \pi \lambda r \, dr$, and that the angles are independent uniform marks on $[0, 2\pi)$.
2. Use this to sample the points in a disc in the order of their distances.
3. In $\mathbb{R}^3$, find the law and the mean of the distance to the nearest point.
:::

::: exercise exr:ppp-time-change {level=2}
Prove part 1 of @prop:ppp-time-change. Use $g(y) = \min\{t : m(t) \ge y\}$ for $0 < y < m(\infty)$. Then find the law of the first point $T_1$.
:::

::: exercise exr:ppp-compound-sum {level=2}
Let $(X_t)$ be a compound Poisson process with $\mathbb{E}[\xi_1^2] < \infty$.

1. Show with @thm:ppp-campbell that $\operatorname{Cov}(X_s, X_t) = \lambda \min(s, t) \, \mathbb{E}[\xi_1^2]$.
2. Find the mean and the variance of $X_t$ again, by conditioning on $N_t$.
3. For the claims of @ex:ppp-ruin, find the mean and the standard deviation of the total of a year, and the correlation of $X_6$ and $X_{12}$.
:::

::: exercise exr:ppp-largest {level=2}
Claims with the distribution function $F$ come at the rate $\lambda$. Show that the largest claim up to the time $t$ is at most $y \ge 0$ with the probability $\exp(-\lambda t (1 - F(y)))$. For the claims of @ex:ppp-ruin, find the median of the largest claim of a year.
:::

::: exercise exr:ppp-gamma {level=2}
For the process $(X_t)$ of @ex:ppp-gamma let $\varphi_t(u) = \mathbb{E}[e^{iuX_t}]$, $t > 0$.

1. Show that $\varphi_t'(u) = \frac{it}{1 - iu} \varphi_t(u)$ and $\varphi_t(0) = 1$.
2. Show that the characteristic function of $\operatorname{Gamma}(t, 1)$ solves the same equation. Deduce the law of $X_t$.
:::

::: exercise exr:ppp-coal-year {level=2 compute=true}
Fit a two-level rate to the coal data whose change is at the start of a year $1852, \ldots, 1962$. Use @eq:ppp-profile. Give the best year, the two rates and the gain over a constant rate, and compare with @ex:ppp-coal. List the years with a gain within $2$ of the best.
:::

::: exercise exr:ppp-existence {level=3}
Build each Poisson point process on $\mathbb{R}$ from the homogeneous one on $[0, \infty)$: find a measurable $g \colon [0, \Lambda(\mathbb{R})) \to \mathbb{R}$ that sends Lebesgue measure to the σ-finite measure $\Lambda$. Use quantile functions (P1, @thm:quantile-transform) on pieces of finite mass.
:::

::: exercise exr:ppp-lines {level=3}
For $p \in \mathbb{R}$ and $\theta \in [0, \pi)$ let $\ell(p, \theta)$ be the line $\{x : x_1 \cos\theta + x_2 \sin\theta = p\}$. Let the pairs $(p, \theta)$ form a Poisson point process with the intensity $\lambda \, dp \, d\theta$.

1. Find the law of the number of lines that meet a disc of radius $r$ at the origin.
2. Show with @thm:ppp-mapping that the law of the lines does not change under translations.
3. Show that the number of lines that cross a segment of length $L$ has the law $\operatorname{Poisson}(2 \lambda L)$.
:::

::: exercise exr:ppp-size-bias {level=3}
Let $N$ be a Poisson point process with $\Lambda(S) < \infty$, let $B$ be a Borel set and $g \colon S \times \mathbb{N} \to [0, \infty)$ measurable.

1. Extend part 1 of @thm:ppp-campbell to $\mathbb{E}\big[\sum_i g(X_i, N(B))\big] = \int \mathbb{E}\big[g(x, N(B) + \mathbf{1}_B(x))\big] \, \Lambda(dx)$.
2. Take a hit on London at random. Show that the model predicts $1 + \lambda \approx 1.93$ hits in its square, in the sense of the ratio $\mathbb{E}[N(B)^2] / \mathbb{E}[N(B)]$. Compare with Clarke's table. The last class is one square, and the total of $537$ hits tells its count.
:::

::: exercise exr:ppp-lundberg {level=3}
Let the claims have any law on $(0, \infty)$ with the mean $\mu$, and let $c > \lambda \mu$. Suppose that $\lambda (\mathbb{E}[e^{R \xi_1}] - 1) = cR$ for some $R > 0$.

1. Show that there is at most one such $R$.
2. Show that the probability of ruin is at most $e^{-Ru}$.
3. Find $R$ for claims that are all equal to $1$, with $\lambda = 1$ and $c = 1.25$. Compare the bound for $u = 5$ with @ex:ppp-ruin.
:::

::: exercise exr:ppp-kingman {level=4 source=kingman1993}
Kingman's book treats Poisson processes on general spaces. Let $(S, \mathcal{S})$ be a measurable space and $\Lambda$ a σ-finite measure on it. Define a Poisson process by the counts @eq:ppp-counts and the two properties of @def:ppp-poisson, with $\mathcal{S}$ in place of $\mathcal{B}(S)$.

1. Which steps of the proof of @thm:ppp-existence hold with no change?
2. Let the diagonal $\{(x, y) : x = y\}$ belong to $\mathcal{S} \otimes \mathcal{S}$, and let $\Lambda$ have no atoms $\{x\}$. Show that the points of the process from Steps 1 and 2 are distinct almost surely.
3. Let $\mathcal{S}$ hold the countable subsets of $\mathbb{R}$ and their complements. Show that the diagonal is not in $\mathcal{S} \otimes \mathcal{S}$.
:::

::: exercise exr:ppp-horse-kicks {level=4 source=bortkiewicz1898}
Bortkiewicz gives the deaths by horse kicks in the Prussian army, by corps and year. For ten corps over $20$ years, which are $200$ corps-years, the numbers with $0, 1, 2, 3, 4$ deaths are $109, 65, 22, 3, 1$.

1. Compare with the Poisson law of the same mean.
2. Suppose that the corps $j$ has its own rate $r_j$ a year, and that a corps-year is drawn at random. Show that the variance of its count is the mean plus the variance of the rates.
3. What does the sample variance say about the spread of the rates?
4. Read the source, and find the totals of the corps. Which theorem of this chapter gives their law, and what do they add to part 3?
:::

::: exercise exr:ppp-lean-sum {level=2 lean=true}
Mathlib has the convolution of two Poisson laws as `ProbabilityTheory.poissonMeasure_conv_poissonMeasure`. Prove @lem:ppp-poisson-sum for two variables.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {X Y : Ω → ℕ} (a b : NNReal) (hX : Measurable X) (hY : Measurable Y)
    (hXY : IndepFun X Y P) (ha : P.map X = poissonMeasure a)
    (hb : P.map Y = poissonMeasure b) :
    P.map (X + Y) = poissonMeasure (a + b) := by
  sorry
```
:::
