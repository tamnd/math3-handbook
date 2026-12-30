---
title: Mixtures of proposals
---

A proposal can be good in one region and fail in another. This section mixes proposals in two ways. A defensive mixture adds a little of $\pi$ itself, so the weights stay bounded. Multiple importance sampling draws from several proposals and weighs each point against all of them.

## Defensive mixtures

In this section $\pi$ is a normalized density that we can sample, as in the rare event problems of @sec:imps-tilting.

::: definition def:imps-defensive-mixture (Defensive mixture) {lean="none: Mathlib has no name for this density"}
Let $q$ be a proposal and $a \in (0, 1)$. The **defensive mixture** is the density $q_a = a\pi + (1 - a) q$. One draws from it by drawing from $\pi$ with the probability $a$ and from $q$ otherwise.
:::

The weight is $w_a = \pi/q_a$, and $q_a > 0$ wherever $\pi > 0$, whatever $q$ is. The idea and the name come from Hesterberg [@hesterberg1995].

```go file=examples/C13/impsamp/impsamp.go region=defensive
for range n {
    var x float64
    if r.Float64() < a {
        x = pi.Draw(r)
    } else {
        x = q.Draw(r)
    }
    p := pi.Pdf(x)
    acc.Add(p / (a*p + (1-a)*q.Pdf(x)) * f(x))
}
```

::: proposition prop:imps-defensive (The defensive mixture bounds the weights) {lean="none: the bound is a pointwise inequality and MeasureTheory.integral_mono; the statement is not in Mathlib"}
Let $\pi(f^2) < \infty$, and let $\hat{\theta}_{n,a}$ be the estimator of @def:imps-estimator with the proposal $q_a$.

1. $w_a \le 1/a$, and $\operatorname{Var} \hat{\theta}_{n,a} \le \pi(f^2)/(an)$.
2. If $q > 0$ wherever $\pi > 0$, then $\operatorname{Var} \hat{\theta}_{n,a} \le \mathbb{E}_q (wf)^2 / ((1 - a) n)$, with $w = \pi/q$.
:::

::: proof
1. $q_a \ge a\pi$, so $w_a \le 1/a$ where $\pi > 0$. By @eq:imps-variance, $n \operatorname{Var} \hat{\theta}_{n,a} \le \mathbb{E}_{q_a}(w_a f)^2 = \int w_a f^2 \pi \, d\lambda \le \pi(f^2)/a$.
2. $q_a \ge (1 - a) q$, so $w_a \le w/(1 - a)$. Then $\mathbb{E}_{q_a}(w_a f)^2 = \int w_a f^2 \pi \, d\lambda \le \frac{1}{1 - a} \int w f^2 \pi \, d\lambda = \frac{1}{1 - a} \mathbb{E}_q (wf)^2$.
:::

So the mixture costs at most the factor $1/a$ against crude Monte Carlo, and at most $1/(1 - a)$ against $q$ by itself. It can never be much worse than the better of the two.

Here is a proposal with tails that are too light. Let $\pi = \mathcal{N}(0, 1)$, $f(x) = x^2$, so $\pi(f) = 1$ and $\pi(f^2) = 3$, and let $q = \mathcal{N}(0, 0.4)$. By @exr:imps-normal-weights, $\mathbb{E}_q (wf)^2 = \infty$. Five runs with $n = 10^4$ and the seeds $(2026, 20)$ to $(2026, 24)$ gave:

| seed | $q$ only | standard error | $q_{0.1}$ | standard error |
| --- | --- | --- | --- | --- |
| 20 | $1.7759$ | $0.7188$ | $1.0354$ | $0.0455$ |
| 21 | $1.0246$ | $0.0979$ | $1.0105$ | $0.0435$ |
| 22 | $1.0294$ | $0.1057$ | $1.0361$ | $0.0418$ |
| 23 | $0.8437$ | $0.0388$ | $0.9698$ | $0.0394$ |
| 24 | $0.8444$ | $0.0357$ | $1.0235$ | $0.0393$ |

With $q$ only, the runs 23 and 24 lie 4 reported standard errors below 1, and the run 20 has one huge weight. This is @pit:imps-small-error-bar: most runs miss the rare large weights, and their error bars are too small. With $a = 0.1$, part 1 bounds the standard deviation by $\sqrt{3 \cdot 10/10^4} = 0.0548$. Its exact value, by quadrature, is $\sqrt{17.50312/10^4} = 0.04184$, and all five runs lie within one standard error of 1. @fig:imps-mixture shows how the mixture caps the weights.

::: figure fig:imps-mixture {fig=c13-imps-mixture width=1.0 panels=2}
The defensive mixture for $\pi = \mathcal{N}(0, 1)$ and $q = \mathcal{N}(0, 0.4)$. (a) The densities $\pi$ (dashed), $q$ (thin) and $q_{0.1}$ (thick). (b) The weights $\pi/q$ and $\pi/q_{0.1}$ on a log scale. The first grows like $e^{3x^2/4}$, and the second stays below the dotted line $1/a = 10$.
:::

## Multiple importance sampling

Let $q_1, \ldots, q_J$ be proposals. For each $j$, draw $n_j \ge 1$ points $X_{j1}, \ldots, X_{jn_j}$ from $q_j$, with all draws independent.

::: definition def:imps-multiple-importance-sampling (Multiple importance sampling) {lean="none: Mathlib has no name for this estimator"}
Let $\beta_1, \ldots, \beta_J \ge 0$ be functions with $\sum_j \beta_j = 1$ wherever $f\pi \ne 0$, and with $\beta_j = 0$ wherever $q_j = 0$. The **multiple importance sampling** estimator is

$$ \hat{\theta} = \sum_{j=1}^{J} \frac{1}{n_j} \sum_{k=1}^{n_j} \frac{\beta_j(X_{jk}) f(X_{jk}) \pi(X_{jk})}{q_j(X_{jk})} . $$

The choice $\beta_j = n_j q_j / \sum_l n_l q_l$ is the **balance heuristic**.
:::

The two conditions say that the proposals together cover the target, and that each proposal is asked only about the region it visits. One proposal by itself need not cover $\pi$.

::: proposition prop:imps-mis-unbiased (Multiple importance sampling is unbiased) {lean="none: linearity is MeasureTheory.integral_finset_sum; the statement is not in Mathlib"}
If $f\pi$ is integrable, then $\mathbb{E} \hat{\theta} = \pi(f)$.
:::

::: proof
The functions $\beta_j f\pi/q_j$ are 0 where $q_j = 0$, and $\lvert \beta_j f\pi \rvert \le \lvert f\pi \rvert$. So for each $j$ and $k$,

$$ \mathbb{E} \frac{\beta_j(X_{jk}) f(X_{jk}) \pi(X_{jk})}{q_j(X_{jk})} = \int_{\{q_j > 0\}} \beta_j f \pi \, d\lambda = \int \beta_j f \pi \, d\lambda . $$

The inner mean over $k$ has this mean too. Add over $j$: $\mathbb{E} \hat{\theta} = \int \big( \sum_j \beta_j \big) f\pi \, d\lambda = \int f \pi \, d\lambda$, since $\sum_j \beta_j = 1$ wherever $f\pi \ne 0$.
:::

With the balance heuristic, each draw adds $f\pi/\sum_l n_l q_l$, whatever proposal it came from:

```go file=examples/C13/impsamp/impsamp.go region=balance
for j, q := range qs {
    for range ns[j] {
        x := q.Draw(r)
        d := 0.0
        for k, qk := range qs {
            d += float64(ns[k]) * qk.Pdf(x)
        }
        sum += g(x) / d
    }
}
```

Here $g = f\pi$. This is plain importance sampling from the mixture $\sum_l (n_l/n) q_l$, with the counts fixed. Veach proved that no other choice of the $\beta_j$ is much better.

::: theorem thm:imps-balance-heuristic (Veach's bound for the balance heuristic) {lean="none: the theorem is not in Mathlib"}
Let $\hat{\theta}$ use any functions $\beta_j$ as in @def:imps-multiple-importance-sampling, and let $\hat{\theta}_{\mathrm{bal}}$ use the balance heuristic, with the same $n_j$. Then

$$ \operatorname{Var} \hat{\theta}_{\mathrm{bal}} \le \operatorname{Var} \hat{\theta} + \Big( \frac{1}{\min_j n_j} - \frac{1}{\sum_j n_j} \Big) \pi(f)^2 . $$
:::

We state this without proof [@veach1997, Theorem 9.2], [@veach1995]. The extra term does not depend on the proposals. It matters little when the relative variance $\operatorname{Var} \hat{\theta}/\pi(f)^2$ is large next to $1/\min_j n_j$, which is the case for a hard integral. For $\pi(f) = \int x^2 \varphi(x) \, dx = 1$ with the two proposals $\mathcal{N}(\mp 1.5, 1)$ and 20 draws each, $10^4$ runs with the seeds $(2026, 1000 + s)$ gave the mean $0.99925 \pm 0.00069$ and the standard deviation $0.0686$ per run. One proposal by itself with 40 draws has the exact variance $203.5793/40$ and the standard deviation $2.2560$, since it covers only one of the two humps of $x^2 \varphi(x)$ well.

::: check chk:imps-mixtures

1. Why can the defensive mixture not help when $\pi$ is known only up to a constant and cannot be sampled?
2. Show that the balance heuristic satisfies the two conditions of @def:imps-multiple-importance-sampling.
3. With $J = 1$, what is the multiple importance sampling estimator, and what does @thm:imps-balance-heuristic say?
:::
