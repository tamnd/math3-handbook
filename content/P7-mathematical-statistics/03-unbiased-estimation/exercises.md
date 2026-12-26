---
title: Exercises
---

::: exercise exr:unbi-poisson-square {level=1}
Find the best unbiased estimator of $\lambda^2$ from $n$ independent Poisson counts with the mean $\lambda$.
:::

::: exercise exr:unbi-exponential-information {level=1}
Compute the information of $n$ independent values with the density $\frac1\beta e^{-x/\beta}$, $x > 0$, about the mean $\beta$ and about the rate $\frac1\beta$. Which of the two has an unbiased estimator that reaches the bound?
:::

::: exercise exr:unbi-normal-information {level=1}
Find the information matrix of $N(\mu, \sigma^2)$ in the parameters $(\mu, \sigma)$ and in $(\mu, \sigma^2)$. What is the bound for $\sigma^2$ from $n$ values? Does $S^2$ reach it?
:::

::: exercise exr:unbi-root {level=1}
Show that $\sqrt p$ has no unbiased estimator from $n$ tosses of a coin with the chance $p \in (0, 1)$.
:::

::: exercise exr:unbi-exponential-of-mean {level=2}
Let $X_1, \ldots, X_n$ be independent with the law $N(\theta, 1)$. Find the best unbiased estimator of $e^\theta$. Show that its variance is $e^{2\theta}(e^{1/n} - 1)$, above the bound $\frac1n e^{2\theta}$ for every $n$. Does @thm:unbi-hcr give a better bound?
:::

::: exercise exr:unbi-groups {level=2}
Ten items are defective independently, each with the chance $p$. A test of the whole group tells only if at least one is defective. Find the information about $p$ in the number of defective items and in the result of the test. Which share is left for $p = 0.01$ and $p = 0.2$?
:::

::: exercise exr:unbi-product {level=2}
Let $X$ and $Y$ be independent with the laws $N(\alpha, 1)$ and $N(\beta, 1)$. Find the bound for an unbiased estimator of $\alpha\beta$, and the variance of the best one.
:::

::: exercise exr:unbi-equality-family {level=2}
Let $\Theta$ be an open interval and let the model satisfy the information conditions with $I > 0$. Let $T$ be a real statistic that is not almost surely constant, with $E_\theta T^2$ bounded near each $\theta$, and let $T$ reach the bound @eq:unbi-cramer-rao at each $\theta \in \Theta$. Show that $p_\theta(x) = e^{a(\theta) T(x) - b(\theta)} p_{\theta_0}(x)$ for $\mu$-almost every $x$.
:::

::: exercise exr:unbi-location {level=2}
Let $f > 0$ be a continuously differentiable density on $\mathbb{R}$ with $J = \int f'^2/f < \infty$. Show that the densities $f(x - \theta)$, $\theta \in \mathbb{R}$, satisfy the information conditions with $I(\theta) = J$. Compute $J$ for the logistic law with the distribution function $\frac{1}{1 + e^{-x}}$.
:::

::: exercise exr:unbi-gini {level=2}
Compute the variance of Gini's mean difference for $n$ independent values that are uniform on $(0, 1)$. What does it estimate?
:::

::: exercise exr:unbi-same-information {level=3}
Let the model satisfy the information conditions, and let $T$ be a statistic with $I_T(\theta) = I(\theta)$ for every $\theta$.

1. Let $\Theta$ be connected. Show that $T$ is sufficient. Hint: integrate the score along a path.
2. Find a model with $\Theta = (0, 1) \cup (2, 3)$ and such a $T$ that is not sufficient.
:::

::: exercise exr:unbi-van-trees-vector {level=3}
Let the model satisfy the information conditions on $\Theta \subseteq \mathbb{R}^k$. Let $w = u^2$ be a prior density, where $u \ge 0$ is continuously differentiable on $\mathbb{R}^k$ and $0$ outside a compact subset of $\Theta$. Let $\psi \colon \Theta \to \mathbb{R}$ be continuously differentiable. Let $J = 4 \int \nabla u \nabla u^{\mathsf T} \, d\theta$, $M = \int I w \, d\theta + J$ and $a = \int w \nabla \psi \, d\theta$. Show that $M$ is invertible, and that $\int E_\theta (T - \psi(\theta))^2 w(\theta) \, d\theta \ge a^{\mathsf T} M^{-1} a$ for every real statistic $T$.
:::

::: exercise exr:unbi-hcr-constant {level=4 source=chapmanrobbins1951}
Let $B_n = \sup_{0 < u < 1} \frac{u^2}{(1 - u)^{-n} - 1}$. Show that $n^2 B_n \to \max_{x > 0} \frac{x^2}{e^x - 1} = 0.6476\ldots$, and that the maximum is at the positive root of $x = 2(1 - e^{-x})$.
:::

::: exercise exr:unbi-negative-chance {level=2 compute=true}
With `NegativeChance` of `examples/P7/bounds`, tabulate the chance @eq:unbi-negative for six batches of five values against $\sigma_A^2/\sigma^2$. For which ratio is it below $0.05$? Compare with fifteen batches of two values.
:::

::: exercise exr:unbi-lean {level=2 lean=true}
Prove in Lean the algebra of @thm:unbi-zero-covariance. In an inner product space let $d$ be orthogonal to a subspace $Z$. Then no vector $d + u$ with $u \in Z$ is shorter than $d$. A useful name is `norm_add_sq_real`.

```lean
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] (Z : Submodule ℝ H)
    (d : H) (hd : ∀ u ∈ Z, inner ℝ d u = 0) (u : H) (hu : u ∈ Z) :
    ‖d‖ ≤ ‖d + u‖ := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:unbi-score-projection why an unknown scale makes the estimate of a shape worse.
- **Discuss.** A program reports a batch variance of $-12$. What do you write in the report?
- **Project.** Measure five things of one kind, each four times. Estimate both variance components.
