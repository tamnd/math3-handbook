---
title: Exercises
---

::: exercise exr:cgla-bounded-shift {level=1}
Let $P_n = N(0, 1)$ and $Q_n = N(a_n, 1)$. Show that $Q_n$ is contiguous to $P_n$ if and only if the sequence $a_n$ is bounded.
:::

::: exercise exr:cgla-total-variation {level=1}
Let $d_{TV}(P_n, Q_n) \to 0$. Show that the sequences are mutually contiguous. Is the converse true?
:::

::: exercise exr:cgla-mean-limit {level=1}
Let $dQ_n/dP_n \Rightarrow V$ under $P_n$. For each $c \in [0, 1]$ give sequences with $E V = 1 - c$. Show also that $Q_n(dQ_n/dP_n > K) \to 1 - E[V \, \mathbf{1}\{V \le K\}]$ for every $K > 0$ with $P(V = K) = 0$. Where $p_n = 0$, the ratio counts as larger than $K$.
:::

::: exercise exr:cgla-poisson-zeros {level=1}
The data are Poisson counts with the mean $\lambda$. We test $\lambda = \lambda_0$ against $\lambda > \lambda_0$ with the mean of the data, or with the share of zeros. Find both slopes and the quotient of their squares for $\lambda_0 = 1$.
:::

::: exercise exr:cgla-rare-heads {level=2}
Under $P_n$ a coin has the chance $\frac an$ of heads, under $Q_n$ the chance $\frac bn$, with $a, b \ge 0$. We toss it $n$ times. Find the limit law of $dQ_n/dP_n$ under $P_n$. For which $a$ and $b$ is $Q_n$ contiguous to $P_n$, and for which is $P_n$ contiguous to $Q_n$?
:::

::: exercise exr:cgla-independent {level=2}
Let $Q_n$ be contiguous to $P_n$. Under $P_n$ let $X_n \Rightarrow X$ in $\mathbb{R}^m$, and let $X_n$ be independent of $dQ_n/dP_n$. Show that $X_n \Rightarrow X$ under $Q_n$. What does this say about the sample variance in @ex:cgla-normal-shift?
:::

::: exercise exr:cgla-location {level=2}
Let the density $f$ on $\mathbb{R}$ be absolutely continuous on bounded intervals, with $I = \int f'^2/f \, dx < \infty$ over $\{f > 0\}$. Show that the model $f(x - \theta)$ is differentiable in quadratic mean at each $\theta$, with the score $-f'/f$ at $\theta = 0$. Hint: show first that $\sqrt f$ is the integral of $f'/(2 \sqrt f)$.
:::

::: exercise exr:cgla-triangle {level=2}
Let $f(x) = 1 - \lvert x \rvert$ on $(-1, 1)$, and $0$ elsewhere, and let $P_\theta$ have the density $f(x - \theta)$.

1. Show that the model is not differentiable in quadratic mean at $\theta = 0$.
2. Show that $H^2(P_t, P_0) \ge \frac14 t^2 \ln \frac1t$ for $0 < t < 1$. What follows for samples of the size $n$ with $t = h/\sqrt n$?
:::

::: exercise exr:cgla-logistic-median {level=2}
For logistic data a test of $\theta = 0$ rejects for large values of the sample median. Find $\mu'(0)/\tau(0)$ in @lem:cgla-sample-sizes. How many times as many data as Wilcoxon's signed-rank test does it need for small $\theta$?
:::

::: exercise exr:cgla-four-cells {level=2}
We test with Pearson's statistic, at the level $5$ percent, that four cells have equal chances. The true chances are $\frac14 + d_i/\sqrt n$ with $\sum_i d_i = 0$. Find the limit of the power as a chance for a noncentral $\chi^2$ law. Compute it for $d = \frac12 (1, 1, -1, -1)$ by computer.
:::

::: exercise exr:cgla-regression {level=3}
Let $Y_i = \beta x_i + e_i$ for $i \le n$, with known numbers $x_i$ and independent errors $e_i$ with the density $f$. Let the model $f(x - t)$ be differentiable in quadratic mean at $t = 0$, with the score $s$ and the information $I$. Let $\frac1n \sum_i x_i^2 \to v > 0$ and $\frac1n \max_i x_i^2 \to 0$. Let $P_n$ and $Q_n$ be the laws of the data for $\beta_0$ and for $\beta_0 + h/\sqrt n$. Show that under $P_n$
$$ \ln \frac{dQ_n}{dP_n} = h \Delta_n - \tfrac12 h^2 v I + o_P(1) , \qquad \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n x_i \, s(e_i) \Rightarrow N(0, v I) . $$
:::

::: exercise exr:cgla-jump {level=3}
Let $f(x) = 0$ for $x < 0$ and $f(x) = e^{g(x)}$ for $x \ge 0$, where $g$ has a bounded continuous derivative on $[0, \infty)$. Let $a = f(0)$. The data have the density $f(x - \theta)$. Show that the experiments $(P^n_{h/n} : h \in \mathbb{R})$ converge to the experiment of one observation $h + Z$, where $Z$ is exponential with the mean $\frac1a$.
:::

::: exercise exr:cgla-best-scores {level=3}
Of $N$ data, $m$ have the density $f(x)$ and $n$ have the density $f(x - h/\sqrt N)$, with $\frac mN \to \nu \in (0, 1)$. Let $f$ satisfy the conditions of @exr:cgla-location. A test rejects for large values of the sum of the scores $a(R)$ over the second sample, with $a(i) = E \varphi(U_{(i)})$ as in @thm:dlth-rank. Find the limit of its power. For which $\varphi$ is it largest? Name these scores for normal, logistic and Laplace data.
:::

::: exercise exr:cgla-exponential-kernel {level=4}
In @prop:cgla-uniform let $T_n$ be real statistics with $T_n \Rightarrow L_h$ under $\theta_0 - \frac hn$.

1. Let this hold for every $h \ge 0$. Show that there is one kernel $\kappa$ with $L_h(B) = E \kappa(h + Z, B)$ for all $h \ge 0$.
2. Let it hold for every $h \in \mathbb{R}$. Show that there is one kernel for all $h \in \mathbb{R}$. For $h < 0$ the laws are not contiguous to those for $h = 0$.
:::

::: exercise exr:cgla-weights {level=2 compute=true}
Find the power of Wilcoxon's signed-rank test for $n = 10$, $20$, $40$ values from $N(h/\sqrt n, 1)$ with $h = 1$ and $h = 2$. Take the least critical value with a size of at most $5$ percent. Use $100{,}000$ samples from $N(0, 1)$ with weights, and give estimated standard errors. Compare with the limit.
:::

::: exercise exr:cgla-lean {level=2 lean=true}
Prove $1 \Leftrightarrow 4$ of @thm:cgla-first-lemma for real statistics in Lean.

```lean
open MeasureTheory Filter Topology

example {Ω : ℕ → Type*} [∀ n, MeasurableSpace (Ω n)] (P Q : ∀ n, Measure (Ω n)) :
    (∀ A : ∀ n, Set (Ω n), (∀ n, MeasurableSet (A n)) →
      Tendsto (fun n => P n (A n)) atTop (𝓝 0) →
      Tendsto (fun n => Q n (A n)) atTop (𝓝 0)) ↔
    (∀ T : ∀ n, Ω n → ℝ, (∀ n, Measurable (T n)) →
      (∀ ε > 0, Tendsto (fun n => P n {ω | ε < |T n ω|}) atTop (𝓝 0)) →
      ∀ ε > 0, Tendsto (fun n => Q n {ω | ε < |T n ω|}) atTop (𝓝 0)) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:cgla-coin why we compare tests at $\frac12 + h/\sqrt n$.
- **Discuss.** A test has the asymptotic power $1$. What would you ask?
- **Project.** Choose a density and compute the slopes of the tests in @thm:cgla-wilcoxon. Which one comes closest to $\sqrt I$?
