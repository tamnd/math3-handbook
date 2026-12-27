---
title: Exercises
---

::: exercise exr:dlth-reciprocal {level=1}
Let the data have the mean $\mu > 0$ and the variance $\sigma^2 > 0$. Find the limit laws of $\sqrt n \, (1/\bar X - 1/\mu)$ and of $\sqrt n \, (\ln \bar X - \ln \mu)$. What is special in the second law for exponential data?
:::

::: exercise exr:dlth-square {level=1}
Let the data have the mean $\mu$ and the variance $\sigma^2 > 0$. Find a limit law of $\bar X^2$ for $\mu = 0$ and for $\mu \ne 0$, with the right rate for each.
:::

::: exercise exr:dlth-log-odds {level=1}
Two independent groups have the sizes $n_1, n_2 \to \infty$ and the chances of success $p_1, p_2 \in (0, 1)$. Show that the variance of $\hat\beta$ in Section 6.1 is estimated by the sum of the inverse counts. Compute an interval for the odds ratio of the table.
:::

::: exercise exr:dlth-median-mean {level=1}
Find the limit law of the pair (median, mean) of a sample from $N(\mu, \sigma^2)$. Why is the median minus the mean nearly independent of the mean?
:::

::: exercise exr:dlth-gini {level=2}
Gini's mean difference is the mean of $\lvert X_i - X_j \rvert$ over all pairs $i < j$. Find its limit law for data with a finite variance. Compute the variance for the exponential law with the mean $1$.
:::

::: exercise exr:dlth-poisson-tests {level=2}
The sum of $40$ Poisson counts is $50$. Test the hypothesis that the mean is $1$ with the three statistics of @thm:dlth-wilks. Which data make $Q_n^W$ useless?
:::

::: exercise exr:dlth-invariance {level=2}
Let $\eta = g(\theta)$ with an increasing function $g$. Show that the interval for $\eta$ from $Q_n^L$ is the image of the one for $\theta$. For the counts of @exr:dlth-poisson-tests compute Wald's interval for the mean, directly and from the interval for its logarithm.
:::

::: exercise exr:dlth-symmetry {level=2}
In a table with $a$ rows and $a$ columns the hypothesis is $\pi_{ij} = \pi_{ji}$ for all $i, j$, with all chances positive. Find Pearson's statistic with the estimated chances and its number of degrees of freedom.
:::

::: exercise exr:dlth-two-variances {level=2}
Two independent samples of the size $n$ come from laws with the same variance and the same standardized fourth moment $\kappa = E(X - \mu)^4/\sigma^4 > 1$. Find the limit law of $\sqrt n \, \ln(S_1^2/S_2^2)$. A test takes the critical values for normal data. Find its size in the limit for $\kappa = 6$, the value of the Laplace law.
:::

::: exercise exr:dlth-quarter {level=2}
Let $Z \sim N(0, \mathbf{1}_2)$, and let $S$ be a closed sector with the corner $0$ and the angle $\alpha \in (0, \pi)$. Show that $\lvert Z \rvert^2 - d(Z, S)^2$ has the law with the weights @eq:dlth-weights. Find $\alpha$ for $S = I^{1/2} \{ h_1, h_2 \ge 0 \}$, and the critical value at $5$ percent for $\alpha = \frac\pi2$.
:::

::: exercise exr:dlth-kendall {level=3}
Let $(X_i, Y_i)$ be independent pairs with one law and continuous distribution functions $F$ and $G$ of $X_1$ and $Y_1$. Kendall's statistic $\hat\tau$ is the mean of $\operatorname{sgn} \big( (X_i - X_j)(Y_i - Y_j) \big)$ over all pairs $i < j$. Let $X_1$ and $Y_1$ be independent. Find the projection of $\hat\tau$, its exact variance and its limit law. What changes for $Y_1 = X_1$?
:::

::: exercise exr:dlth-equations {level=3}
Let $\gamma$ be a twice continuously differentiable map from a neighbourhood of $\theta_0$ to $\mathbb{R}^r$ with $\gamma(\theta_0) = 0$, whose derivative at $\theta_0$ has the rank $r$.

1. Show that the hypothesis $\gamma(\theta) = 0$ sets $r$ conditions in the sense of Section 6.6.
2. Let $\gamma'$ be a second such map with the same zeros near $\theta_0$. Show that Wald's statistics for $\gamma$ and $\gamma'$ differ by $o_P(1)$.
:::

::: exercise exr:dlth-boot-square {level=3}
Let the data have the mean $0$ and the variance $\sigma^2 > 0$, and let $W_n = \sqrt n \, \bar X$. Show that
$$ P^* \big( \bar X^{*2} < \bar X^2 \big) = \Phi \big( 2 \lvert W_n \rvert / \sigma \big) - \tfrac12 + o_P(1) . $$
Conclude that the bootstrap is not consistent for $\varphi(x) = x^2$. Which random variable has a bootstrap law that is right in the limit for $n \bar X^2$?
:::

::: exercise exr:dlth-degenerate {level=4}
Let $h(x, y) = \theta + \sum_{j=1}^m \lambda_j \, g_j(x) g_j(y)$ with $P g_j = 0$, $P g_j^2 = 1$ and $P g_i g_j = 0$ for $i \ne j$.

1. Show that $\zeta_1 = 0$ and $n (U_n - \theta) \Rightarrow \sum_j \lambda_j (Z_j^2 - 1)$ with independent standard normal $Z_j$.
2. Let $P$ have finitely many values. Show that each symmetric $h$ with $\zeta_1 = 0$ has this form.
3. Let the data be numbers of cells with the chances $\pi_1, \ldots, \pi_m > 0$, and let $h(x, y) = \mathbf{1}\{x = y\}/\pi_x - 1$. Express Pearson's statistic for known chances by $U_n$, and derive its limit law from part 1.
:::

::: exercise exr:dlth-sizes {level=2 compute=true}
Compute the exact size of the three tests of @exr:dlth-poisson-tests for the true mean $0.2$, the level $0.05$ and $n = 20$, $50$, $100$ and $200$. Which test is closest to its level?
:::

::: exercise exr:dlth-lean {level=2 lean=true}
Prove the delta method for one variable in Lean. The hypothesis `hT` replaces $r_n \to \infty$. Useful names are `sub_smul_dslope`, `continuousAt_dslope_same` and `TendstoInDistribution.continuous_comp_prodMk_of_tendstoInMeasure_const`.

```lean
open MeasureTheory Filter

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {μ : Measure Ω} [IsProbabilityMeasure μ] {ν : Measure Ω'} [IsProbabilityMeasure ν]
    (T : ℕ → Ω → ℝ) (Z : Ω' → ℝ) (r : ℕ → ℝ) (θ : ℝ) (φ : ℝ → ℝ)
    (hφ : Measurable φ) (hd : DifferentiableAt ℝ φ θ) (hm : ∀ n, AEMeasurable (T n) μ)
    (hT : TendstoInMeasure μ T atTop (fun _ => θ))
    (h : TendstoInDistribution (fun n ω => r n * (T n ω - θ)) atTop Z (fun _ => μ) ν) :
    TendstoInDistribution (fun n ω => r n * (φ (T n ω) - φ θ)) atTop
      (fun ω => Z ω * deriv φ θ) (fun _ => μ) ν := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:dlth-three-tests why three tests measure nearly the same distance.
- **Discuss.** A program prints a p-value from $\chi^2_1$ for a variance component. What do you do with it?
- **Project.** Take a correlation from data that you know. Compute the four intervals of @ex:dlth-three-intervals. Which one do you trust?
