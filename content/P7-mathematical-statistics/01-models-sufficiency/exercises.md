---
title: Exercises
---

::: exercise exr:smod-uniform-likelihood {level=1}
Write the density of a sample of size $n$ from the uniform law on $(0, \theta)$, $\theta > 0$. Find a sufficient statistic with one component, and draw the likelihood function for the sample $0.5$, $2$, $1.2$.
:::

::: exercise exr:smod-beta {level=1}
Write the beta laws on $(0, 1)$, with densities in proportion to $x^{a-1} (1 - x)^{b-1}$ for $a, b > 0$, as an exponential family. Give $\eta$, $T$, $h$, $A$ and $\Xi$, and find $E \ln X$ as a derivative.
:::

::: exercise exr:smod-exponential-split {level=1}
Let $X_1$ and $X_2$ be independent exponential variables with the same rate $b$. Show that given $X_1 + X_2 = s$ the variable $X_1$ has the uniform law on $(0, s)$. How do you make a new pair from the sum?
:::

::: exercise exr:smod-geometric {level=1}
The geometric law has $P(x) = p (1 - p)^x$ for $x = 0, 1, 2, \ldots$ and $0 < p < 1$. Write it as an exponential family with $T(x) = x$. Find the mean and the variance from $A$.
:::

::: exercise exr:smod-one-to-one {level=2}
1. Let $T$ be sufficient, and let $f$ be a one-to-one measurable map with a measurable image and a measurable inverse. Show that $f(T)$ is sufficient.
2. Show that a constant statistic is sufficient if and only if all laws of the model are equal.
:::

::: exercise exr:smod-three-normals {level=2}
Show that for a sample from $N(\theta, 1)$ with $\theta \in \{0, 1, 2\}$ the sum is minimal sufficient. Is it complete?
:::

::: exercise exr:smod-uniform-max {level=2}
Show that the maximum of a sample from the uniform law on $(0, \theta)$, $\theta > 0$, is a complete statistic.
:::

::: exercise exr:smod-shifted {level=2}
A sample of size $n \ge 2$ has the density $b e^{-b(x - a)}$ for $x > a$, with unknown $a \in \mathbb{R}$ and $b > 0$. Show that $X_{(1)}$ and $\sum_i (X_i - X_{(1)})$ are independent.
:::

::: exercise exr:smod-bounded-only {level=2}
For $0 < \theta < 1$ let $P_\theta(X = -1) = \theta$ and $P_\theta(X = x) = (1 - \theta)^2 \theta^x$ for $x = 0, 1, 2, \ldots$ Show that $X$ is boundedly complete and not complete.
:::

::: exercise exr:smod-space-shapes {level=3}
Let $\mu$ be Lebesgue measure on $\mathbb{R}$ and $T(x) = x$. Find functions $h > 0$ for which $\Xi$ is $[-1, 1]$, $(-1, 1]$ and $\{0\}$.
:::

::: exercise exr:smod-double-exponential {level=3}
Let a sample come from the density $\frac12 e^{-\lvert x - \theta \rvert}$, $\theta \in \mathbb{R}$. Show that the ordered sample is minimal sufficient.
:::

::: exercise exr:smod-subfamily {level=3}
On $\{0, 1, 2, 3\}$ let $P_1 = (\frac12, \frac12, 0, 0)$, $P_2 = (\frac13, \frac23, 0, 0)$ and $P_3 = (0, 0, \frac12, \frac12)$. Show that $T(x) = x$ is sufficient for $\{P_1, P_2, P_3\}$ and minimal sufficient for $\{P_1, P_2\}$, but not minimal sufficient for all three laws. Which hypothesis of @thm:smod-minimal-ratio fails? Find a minimal sufficient statistic.
:::

::: exercise exr:smod-koopman {level=4 source=barndorffnielsenpedersen1968}
Let $\mathcal{P}$ be a family of laws with positive densities $p_P$ on an open interval $I$, each with a continuous derivative, and let $P_0 \in \mathcal{P}$. For some $n \ge 2$ let $T \colon I^n \to \mathbb{R}$ be continuous, such that for each $P$ the ratio $\prod_i p_P(x_i)/p_{P_0}(x_i)$ is a function of $T(x)$ at every $x \in I^n$. Put $q_P = \ln(p_P/p_{P_0})$.

1. Show that no continuous real function on an open disc is one-to-one.
2. Show that $q_P'(x) \, q_R'(y) = q_P'(y) \, q_R'(x)$ for all $P, R \in \mathcal{P}$ and $x, y \in I$.
3. Deduce that $\mathcal{P}$ is an exponential family with one statistic.
:::

::: exercise exr:smod-fit-compute {level=2 compute=true}
Make $100{,}000$ new sets of ten counts with the sum $36$ by @alg:smod-resample. Find the $p$-value of the test of fit that rejects for a large variance of the ten counts of @eq:smod-counts. What do you conclude?
:::

::: exercise exr:smod-lean {level=2 lean=true}
Let $\mathcal{X}$ be finite. Then $T$ is sufficient if $P_\theta(x) = P_\theta(T = T(x)) \, \kappa(T(x), x)$ with one $\kappa$ for all $\theta$. Prove in Lean that a one-to-one function of $T$ is sufficient too. A useful name is `Function.Injective.eq_iff`.

```lean
example {Θ X 𝒯 𝒱 : Type*} [Fintype X] [DecidableEq 𝒯] [DecidableEq 𝒱]
    (P : Θ → X → ℝ) (T : X → 𝒯) (f : 𝒯 → 𝒱) (hf : Function.Injective f)
    (h : ∃ κ : 𝒯 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with T y = T x, P θ y) * κ (T x) x) :
    ∃ κ : 𝒱 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with f (T y) = f (T x), P θ y) * κ (f (T x)) x := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Use ten tosses and a pack of cards to explain what a sufficient statistic keeps and what it throws away.
- **Discuss.** A laboratory stores only the mean and the variance of each series of measurements. For which models is nothing lost? What can no longer be checked?
- **Project.** Choose a table of counts from a newspaper or a report. Test with @alg:smod-resample if a Poisson law with one rate fits, once with the variance and once with a statistic of your own.
