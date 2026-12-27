---
title: "A drift changes the odds"
---

Let $B$ be a Brownian motion from $0$ and $X_t = B_t - t/2$. By @eq:ctm-sup-drift with $\mu = -\frac12$ and $a = 1$,
$$ \mathbb{P}\Big( \sup_{t \ge 0} X_t \ge 1 \Big) = e^{-1} = 0.3679 . $$ {#eq:girs-opening}
P4 proves this with the exit probabilities of @prop:ctm-wald, by optional stopping for the martingale $e^{-2 \mu X_t}$. Without the drift the level is reached almost surely, by recurrence. On $[0, 1]$ the two answers are closer: $\mathbb{P}(\max_{s \le 1} B_s \ge 1) = 2 \, \mathbb{P}(B_1 > 1) = 2 \cdot 0.1587 = 0.3173$ by @cor:ctm-maximum, and the drift lowers this to $0.1803$ (@exr:girs-max-drift).

Here is another way to see @eq:girs-opening. At a fixed time $t$, the variable $X_t$ is normal with mean $-t/2$ and variance $t$, and the ratio of its density to the density of $B_t$ is
$$ \frac{e^{-(x + t/2)^2/(2t)}}{e^{-x^2/(2t)}} = e^{-x/2 - t/8} . $$
So $\mathbb{E} f(X_t) = \mathbb{E}[f(B_t) \, e^{-B_t/2 - t/8}]$: a drift is a change of weights on the paths of $B$. Section 7.3 proves that the same weight works for whole paths on $[0, t]$. Applied to the passage time $T_1$ of $B$ at the level $1$, it gives the weight $e^{-1/2 - T_1/8}$ on the paths that reach $1$, since $B_{T_1} = 1$. With the Laplace transform $\mathbb{E} e^{-\lambda T_1} = e^{-\sqrt{2 \lambda}}$ of @prop:ctm-first-passage at $\lambda = \frac18$,
$$ \mathbb{P}\Big( \sup_{t \ge 0} X_t \ge 1 \Big) = \mathbb{E} \, e^{-1/2 - T_1/8} = e^{-1/2} e^{-1/2} = e^{-1} . $$
@fig:girs-reweight shows the weights. A path that reaches $1$ late gets a small weight, and a path that never reaches it gets none.

::: figure fig:girs-reweight {fig=p6-girs-reweight width=0.95}
(a) Twenty paths of $B$ without drift on $[0, 20]$ and the level $1$. Each path that reaches $1$ is drawn darker and thicker the larger its weight $e^{-1/2 - T_1/8}$, and the paths that stay below $1$ are light grey. (b) The weight $e^{-1/2 - \tau/8}$ against the passage time $\tau$, from $e^{-1/2} = 0.6065$ at $\tau = 0$, with the passage times of the paths of (a) marked on the curve.
:::

::: example ex:girs-opening-weights (Two estimates of the same probability)
The package `examples/P6/girsanov` estimates $\mathbb{P}(\max_{s \le 20} X_s \ge 1)$ in two ways. The plain estimate draws $10000$ paths of $X$ on $2000$ steps of $[0, 20]$ and counts the paths that reach $1$. On each step from $x$ to $y$ below the level, it also decides with the probability $e^{-2 (1 - x)(1 - y)/h}$ of @eq:ctm-bridge whether the path crossed $1$ between the grid points, so the test is exact. It gives $0.3692$ with the standard error $0.0048$. The exact value on $[0, 20]$ is $0.3667$, and $e^{-1} = 0.3679$ for all times.

The weighted estimate draws $10000$ passage times $T_1 = 1/Z^2$ with standard normal $Z$ (@prop:ctm-first-passage), with no path at all, and averages $e^{-1/2 - T_1/8} \mathbf{1}\{T_1 \le 20\}$. It gives $0.3674$ with the standard error $0.0022$. Each weight is at most $0.6065$, while an indicator is $0$ or $1$, so the weights have the smaller variance. Without the bound $20$ the average is $0.3686$ (standard error $0.0021$), and with the bound $1$ it is $0.1789$ (standard error $0.0026$), against the exact $0.1803$.
:::

::: algorithm alg:girs-weights (The weight of a passage time)
The function `Weight` turns a standard normal $z$ into the passage time $a^2/z^2$ of $B$ at $a$ and returns its weight for the drift $\mu$.

```go file=examples/P6/girsanov/girsanov.go region=weights
tau := a * a / (z * z)
if tau > T {
    return 0
}
return math.Exp(mu*a - mu*mu*tau/2)
```
:::

The question of the chapter is how the law of a path changes when a drift is added, and which drifts can be added at all. For a constant drift $\theta$ the weight on $[0, t]$ is $e^{\theta B_t - \theta^2 t/2} = \mathcal{E}(\theta B)_t$, the exponential martingale of @prop:itof-exp-bm. For a drift that depends on the path, the weight is again a stochastic exponential, and the danger is that its mean is less than $1$.

::: check chk:girs-opening
1. Show that the weight of a drift $\theta$ at a fixed time, $e^{\theta x - \theta^2 t/2}$, integrates to $1$ against the density of $B_t$.
2. Why do the weights of @ex:girs-opening-weights need no path, while the plain estimate needs $2000$ steps on each path?
:::
