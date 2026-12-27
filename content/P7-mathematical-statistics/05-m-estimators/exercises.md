---
title: Exercises
---

::: exercise exr:mzes-three-zeros {level=1}
Find the mean, the median and the trimmed mean at the level $\alpha = \frac15$ of the data $1, 2, 4, 5, 18$. Write each one as the zero of a sum $\sum_i w_i \, \psi(x_i - \theta)$. In which case do the weights $w_i$ depend on the data? What changes if $18$ becomes $180$?
:::

::: exercise exr:mzes-variance-influence {level=1}
Find the influence function of the variance at a law with the mean $\mu$ and the variance $\sigma^2$. What is its gross error sensitivity?
:::

::: exercise exr:mzes-gamma-shape {level=1}
A gamma law with the shape $a$ and the mean $\mu$ has the variance $\mu^2/a$. The moment estimator of $(\mu, a)$ solves the equations for $\psi = \big( x - \mu, \, a (x - \mu)^2 - \mu^2 \big)$. Show that $\sqrt n \, (\hat a_n - a) \Rightarrow N(0, 2 a (a + 1))$. The third and the fourth central moment for $\mu = a$ are $2a$ and $3a^2 + 6a$.
:::

::: exercise exr:mzes-runaway {level=1}
Let $\Theta = [0, \infty)$, let $X$ be $1$ or $-1$ with the chance $\frac12$ each, and let $m_\theta(x) = -\frac{\theta}{1 + \theta^2} + \frac{x \theta}{1 + \theta}$. Show that $P_n m_\theta$ converges uniformly to $P m_\theta$, which has exactly one maximum point. Let $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - \frac1n \lvert \bar X \rvert$. Show that $P(\hat\theta_n \ge n - 1) \to \frac12$.
:::

::: exercise exr:mzes-mean-variance {level=2}
Let $P$ have a finite fourth moment and the variance $\sigma^2 > 0$. Find the limit law of the pair (mean, variance) of the sample with @thm:mzes-asymptotic-normal. When does it agree with the law $N(0, I^{-1})$ that the normal model gives?
:::

::: exercise exr:mzes-uniform {level=2}
Let $p_\theta = \frac1\theta$ on $(0, \theta]$ and $0$ elsewhere, with $\Theta = [a, b]$ and $0 < a < \theta_0 < b$.

1. Show with @thm:mzes-wald that the maximum likelihood estimator is consistent.
2. Which classical conditions fail? Find the limit law of $n (\theta_0 - \hat\theta_n)$.
:::

::: exercise exr:mzes-expectile {level=2}
Let $0 < \tau < 1$. The $\tau$-expectile of a law is the lowest point $e$ of the mean of $\lvert \tau - \mathbf{1}\{x < \theta\} \rvert \, (x - \theta)^2$. Let the law have a finite variance $\sigma^2 > 0$ and no mass at $e$. Find the limit law of the expectile of the sample. Compute $e$ and the variance of this law for $\tau = 0.9$ and $N(0, 1)$.
:::

::: exercise exr:mzes-mom-breakdown {level=2}
Find the breakdown point of the median of means with $K$ blocks of the size $b$. What is it for $n = 1008$ and $K = 56$?
:::

::: exercise exr:mzes-overdispersion {level=2}
In a Poisson regression let the mean be right, but let $\operatorname{Var}(y \mid x) = \phi \, E(y \mid x)$ with a constant $\phi > 0$. Assume the classical conditions. Show that the right covariance matrix is $\phi$ times the usual one. Estimate $\phi$ for @ex:mzes-breaks, and compare the new standard error with the sandwich.
:::

::: exercise exr:mzes-two-starts {level=2}
1. Two starts have errors that are $O_P(1/\sqrt n)$. Show that under the classical conditions their one-step estimators differ by $o_P(1/\sqrt n)$.
2. Let also $\lvert \dot\psi_\theta(x) - \dot\psi_{\theta'}(x) \rvert \le L(x) \lvert \theta - \theta' \rvert$ near $\theta_0$ with $P L < \infty$. Show that a start with an error $o_P(n^{-1/4})$ is good enough.
:::

::: exercise exr:mzes-random-design {level=3}
Let the pairs $(z_i, e_i)$ be independent with one law, and $y_i = z_i^{\mathsf T} \beta_0 + e_i$. Given $z$, let $e$ have a density $f(u \mid z) \le C$ that is continuous at $u = 0$, and the median $0$. Let $Q = E z z^{\mathsf T}$ be finite and $J = E f(0 \mid z) \, z z^{\mathsf T}$ be invertible. Find the limit law of the estimator with the least sum of absolute errors.
:::

::: exercise exr:mzes-median-bias {level=3}
Let $0 < \varepsilon < \frac12$, and let $\mathcal{Q}$ be the set of all laws $(1 - \varepsilon) \Phi + \varepsilon G$ with any law $G$. Let $b = \Phi^{-1} \big( \frac{1}{2(1 - \varepsilon)} \big)$.

1. Show that each median of each law in $\mathcal{Q}$ lies in $[-b, b]$, and that $b$ is reached.
2. Let $T$ be a map from laws to numbers that moves with the data: if $X$ has the law $F$ and $X + s$ the law $F_s$, then $T(F_s) = T(F) + s$. Show that $\sup_{F \in \mathcal{Q}} \lvert T(F) \rvert \ge b$. Hint: find one law that is $(1 - \varepsilon) N(b, 1) + \varepsilon G_1$ and also $(1 - \varepsilon) N(-b, 1) + \varepsilon G_2$.
:::

::: exercise exr:mzes-huber-scale {level=3}
Let $X_i = \theta_0 + Y_i$ with independent $Y_i$ of one law that is symmetric about $0$. Let $\psi(u) = \max(-k, \min(k, u))$, and let $\hat\sigma_n > 0$ be any estimator with $\hat\sigma_n - \sigma_0 = O_P(1/\sqrt n)$ for a number $\sigma_0 > 0$. Let $P(\lvert Y_1 \rvert = k \sigma_0) = 0$ and $p = P(\lvert Y_1 \rvert < k \sigma_0) > 0$. Show that zeros $\hat\theta_n$ of $\sum_i \psi \big( (X_i - \theta)/\hat\sigma_n \big)$ have the same limit law as for the known scale $\sigma_0$:
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \big( 0, \, E \min(Y_1^2, k^2 \sigma_0^2) / p^2 \big) . $$
Where do you use the symmetry?
:::

::: exercise exr:mzes-mean-tail {level=4 source=catoni2012}
Let $n \ge 1$, $\sigma > 0$ and $0 < \delta \le \frac12 \ln 2$.

1. Find a law with the mean $0$ and the variance $\sigma^2$ such that $\lvert \bar X \rvert \ge \sigma / \sqrt{2 n \delta}$ with a chance of at least $\delta$.
2. Show that for $\delta \to 0$ the factor $2$ can be replaced by a factor that goes to $1$ and does not depend on $n$.
3. Conclude that no constant $C$ gives $P \big( \lvert \bar X - \mu \rvert \le C \sigma \sqrt{\ln(1/\delta)/n} \big) \ge 1 - \delta$ for all laws with a finite variance, all $n$ and all small $\delta$.
:::

::: exercise exr:mzes-coverage {level=2 compute=true}
Simulate the data of @ex:mzes-gamma with $\theta_0 = 1$ for $n = 20$, $50$ and $200$. How often does the usual interval $\bar X \pm 1.96 \, \bar X / \sqrt n$ contain $\theta_0$, and how often the interval with the sandwich?
:::

::: exercise exr:mzes-lean {level=2 lean=true}
Prove @thm:mzes-argmax in Lean for exact highest points. Useful names are `tendstoInMeasure_iff_dist` and `measure_mono`.

```lean
example {Ω Θ : Type*} [MeasurableSpace Ω] [PseudoMetricSpace Θ] {μ : Measure Ω}
    (M : Θ → ℝ) (Mn : ℕ → Ω → Θ → ℝ) (θ₀ : Θ) (est : ℕ → Ω → Θ) (Δ : ℕ → Ω → ℝ)
    (hΔ : ∀ n ω θ, |Mn n ω θ - M θ| ≤ Δ n ω)
    (hlim : TendstoInMeasure μ Δ atTop (fun _ => 0))
    (hsep : ∀ ε > 0, ∃ η > 0, ∀ θ, ε ≤ dist θ θ₀ → M θ ≤ M θ₀ - η)
    (hest : ∀ n ω, Mn n ω θ₀ ≤ Mn n ω (est n ω)) :
    TendstoInMeasure μ est atTop (fun _ => θ₀) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:mzes-argmax why a separated maximum is enough.
- **Discuss.** Two of $66$ measured values lie far from the rest. When may you leave them out, and what must you tell the reader?
- **Project.** Take a data set with a skew law, for example incomes. Compute the mean, the median and Huber's estimate with their standard errors. What does each one estimate?
