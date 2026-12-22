---
title: Exercises
---

::: exercise exr:gmm-resp-hand {level=1}
The mixture $\frac12 \mathcal{N}(0, 1) + \frac12 \mathcal{N}(2, 1)$ on the line has a point at $x = 1.5$. Find its two responsibilities. Show that for this mixture $\gamma_1(x) = 1 / (1 + e^{2x - 2})$.
:::

::: exercise exr:gmm-density-hand {level=1}
Find the value at $x = 1$ of the density of $0.3 \, \mathcal{N}(0, 1) + 0.7 \, \mathcal{N}(3, 4)$, where 4 is the variance. Which component has the larger responsibility for this point?
:::

::: exercise exr:gmm-params-hand {level=1}
Count the free parameters of a Gaussian mixture with $k$ components in $p$ dimensions when the covariances are (a) full, (b) diagonal, (c) of the form $\sigma_j^2 I$, and (d) full and equal for all components. Evaluate each count for $k = 3$ and $p = 4$, the case of the penguins.
:::

::: exercise exr:gmm-one-normal-bounded {level=2}
The defect of @thm:gmm-unbounded needs two components. Let $x_1, \dots, x_n \in \mathbb{R}^p$ have the mean $\bar x$ and the covariance $S$ with the divisor $n$.

1. Use @thm:gmm-m-step with $k = 1$ to show that when $S$ is positive definite, the log-likelihood of one normal law is at most $-\frac{n}{2} \big( \log\det(2\pi S) + p \big)$.
2. Show that when the points lie in a hyperplane, this log-likelihood has no upper bound.
:::

::: exercise exr:gmm-elbo-kl {level=2}
Let $Z$ have the law $q$ and put $Y = f(x, Z; \theta) / q(Z)$. Prove the inequality $F(q, \theta) \le \ell(\theta)$ of @prop:gmm-elbo by Jensen's inequality (@thm:jensen) applied to $\log Y$. What more does this route need for the case of equality?
:::

::: exercise exr:gmm-label-switching {level=2}
1. On the line, show that the parameters $(\pi, \mu, \sigma^2)$ and $(1 - \pi, \mu, \sigma^2)$ give the same density for every $\pi$. Is the model with $k = 2$ identifiable at such parameters?
2. Let $\theta$ be a fit with $k = 2$ and $\sigma$ the swap of the labels. Show that the average of $\theta$ and $\theta^\sigma$, taken entry by entry, gives a mixture of two equal components. For the fit of the waits in @sec:gmm-opening, find the mean and the variance of this component, and say why averaging fits across runs needs care.
:::

::: exercise exr:gmm-weights-lagrange {level=2}
Derive the weights of @eq:gmm-m-step with a [[lagrange-multiplier|Lagrange multiplier]]. Maximize $\sum_j N_j \log \pi_j$ under $\sum_j \pi_j = 1$, ignore the constraints $\pi_j \ge 0$, and then check that they hold. Why does the proof of @thm:gmm-m-step, which uses $\log u \le u - 1$, need no second-order check?
:::

::: exercise exr:gmm-fisher {level=3}
Let $\theta$ range over an open subset of $\mathbb{R}^d$ and let $f(x, z; \theta)$ be differentiable in $\theta$.

1. Prove Fisher's identity: the gradient of $\ell$ at $\theta'$ equals the gradient of $Q(\cdot \mid \theta')$ at $\theta'$.
2. Deduce that if $\theta'$ maximizes $Q(\cdot \mid \theta')$, then $\theta'$ is a critical point of $\ell$.
3. A generalized EM step takes one gradient step $\theta_{t+1} = \theta_t + s \nabla_\theta Q(\theta_t \mid \theta_t)$. What is this step in terms of $\ell$?
:::

::: exercise exr:gmm-m-step-calculus {level=3}
1. Derive @eq:gmm-m-step by setting the gradient of @eq:gmm-q-mixture to 0. Use $\partial \log\det\Sigma / \partial \Sigma = \Sigma^{-1}$ and write the trace term as a function of $P = \Sigma^{-1}$.
2. Let $S$ be positive semidefinite with eigenvectors $U$ and eigenvalues $\lambda_l$, and let $\varepsilon > 0$. Show that $\Sigma_\varepsilon = U \operatorname{diag}(\max(\lambda_l, \varepsilon)) U^{\mathsf T}$ minimizes $g(\Sigma) = \log\det\Sigma + \operatorname{tr}(\Sigma^{-1} S)$ over the $\Sigma$ with all eigenvalues at least $\varepsilon$. Hint: in terms of $P = \Sigma^{-1}$, $g$ is a convex function, and the constraint is $P \preceq \varepsilon^{-1} I$.
:::

::: exercise exr:gmm-hard-unequal {level=3}
Take the mixture with $\Sigma_j = \sigma^2 I$ and fixed weights $\pi_1, \dots, \pi_k > 0$, not all equal.

1. Show that part 1 of @thm:gmm-hard-limit still holds: the weights do not matter in the limit $\sigma \to 0$.
2. For $k = 2$ and a fixed $\sigma$, show that $\gamma_1(x) = \frac12$ on a hyperplane perpendicular to $\mu_2 - \mu_1$. Find how far it lies from the midpoint of the means, and toward which mean it moves.
:::

::: exercise exr:gmm-missing-factor {level=3}
In the setting of @thm:gmm-missing-normal, write the density of the observed data as $\prod_{i} f(x_i) \prod_{i \in O} f(y_i \mid x_i)$, where $f(x_i)$ is the normal density of $x_i$ and $f(y_i \mid x_i)$ the conditional one. Use the parameters $\mu_x$, $\sigma_{xx}$, $\alpha = \mu_y - \beta\mu_x$, $\beta$ and $\tau^2$.

1. Show that the two products have separate parameters, and maximize each.
2. Deduce that the limit of EM in @thm:gmm-missing-normal is the maximum likelihood estimate.
3. For Auto MPG, give $\hat\mu_y$ and the correlation of horsepower and weight in this estimate.
:::

::: exercise exr:gmm-dlr-rate {level=4 source=dempster1977}
Let $M$ be the EM map, $\theta_{t+1} = M(\theta_t)$, with a fixed point $\theta^*$ in the interior where all functions are twice differentiable. Let $I_c = -\nabla^2_\theta Q(\theta^* \mid \theta^*)$ and $I_o = -\nabla^2 \ell(\theta^*)$, both positive definite. Show that the derivative of $M$ at $\theta^*$ is $J = I - I_c^{-1} I_o$, and that its eigenvalues lie in $[0, 1)$. Interpret $I_c - I_o$ as the information that the latent variables hide.
:::

::: exercise exr:gmm-wu {level=4 source=wu1983}
Prove @thm:gmm-wu. First show that the M step map is closed: if $\theta_t \to \bar\theta$ and $\theta_{t+1} \to \tilde\theta$ along a subsequence, then $\tilde\theta$ maximizes $Q(\cdot \mid \bar\theta)$. Then use @thm:gmm-em-ascent and @exr:gmm-fisher.
:::

::: exercise exr:gmm-bic-faithful {level=2 compute=true}
Fit Gaussian mixtures with $k = 1, \dots, 5$ to the 221 measured eruptions of Old Faithful, each the best of 20 runs from `NewRng(1)` of the package `cluster`, with the floor $10^{-6}$. Print $\ell_k$ and BIC, and the weights and means for $k = 3$ and $k = 4$. Which component of the fit with $k = 2$ splits when $k$ grows to 3?
:::

::: exercise exr:gmm-waits-bic {level=2 compute=true}
Repeat @exr:gmm-bic-faithful for the 299 waits on the line, with $k = 1, \dots, 4$ and the rule of @alg:gmm-bic. Which $k$ has the least BIC? Print the weights, means and variances of the runs that the rule discards at $k = 4$, and explain them with @thm:gmm-unbounded. Then rerun EM from such a run with the floor $10^{-7}$, and compare its BIC with the least one.
:::

::: exercise exr:gmm-penguins-doubt {level=2 compute=true}
Fit the mixture with $k = 3$ to the standardized penguins as in @sec:gmm-hard, the best of 20 runs with `NewRng(1)`. Print the 8 birds with a largest responsibility below 0.9, with their species and their responsibilities. Then run k-means with $k = 3$ as in Chapter 7 and print the adjusted Rand index of the two clusterings.
:::

::: exercise exr:gmm-auto-rate {level=3 compute=true}
For Auto MPG with $x$ the weight and $y$ the horsepower, form the matrices $A$ and $C$ of the proof of @thm:gmm-missing-normal. Print $J = A^{-1} C$ and its eigenvalues, and compare them with $m / n$. Run @alg:gmm-em-missing from the mean imputation and print the error of $\beta$ after each step and the ratios of successive errors.
:::

::: exercise exr:gmm-lean-log {level=2 lean=true}
In Lean with Mathlib, prove $\log x \le x - 1$ for $x > 0$, the inequality behind Gibbs' inequality and the M step. Mathlib has it as `Real.log_le_sub_one_of_pos`. Give also a proof from $y + 1 \le e^y$, which is `Real.add_one_le_exp`, at $y = \log x$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

theorem gmm_log_le_sub_one (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 := by
  sorry
```
:::

::: lean exr:gmm-lean-log
:::

## Talk about it

- BIC picks four components for Old Faithful. Would you report four kinds of eruption to a geologist?
- The likelihood of a Gaussian mixture is unbounded, yet EM gives sensible fits. Is the maximum likelihood principle at fault, or the model of rounded data?
- A survey has 30 percent of one answer missing. When would you trust the EM estimate?
