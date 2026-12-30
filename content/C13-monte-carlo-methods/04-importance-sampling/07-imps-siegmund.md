---
title: Siegmund's algorithm
---

An insurer starts with the capital $u$, and its losses form a random walk with a negative drift. Ruin is the event that the walk ever climbs above $u$. Its probability falls like $e^{-\gamma u}$, so crude Monte Carlo fails for large $u$, and it also needs paths of unbounded length. Siegmund's estimator solves both problems, and its relative error stays bounded for all $u$ [@siegmund1976].

## The walk and its tilt

Let $X, X_1, X_2, \ldots$ be i.i.d. with $\mathbb{E} X < 0$, $\mathbb{P}(X > 0) > 0$ and $X \le b$ for a constant $b > 0$. Let $S_0 = 0$, $S_n = X_1 + \cdots + X_n$, and for $u > 0$ let

$$ \tau = \inf\{ n \ge 1 : S_n > u \} , \qquad \psi(u) = \mathbb{P}(\tau < \infty) = \mathbb{P}\Big( \sup_n S_n > u \Big) . $$

The time $\tau$ is a [[stopping-time|stopping time]] (@def:mart-stopping-time), with the value $\infty$ when the walk never passes $u$.

Since $X \le b$, the cumulant generating function $\Lambda(\theta) = \log \mathbb{E} e^{\theta X}$ is finite for $\theta \ge 0$. It is convex with $\Lambda(0) = 0$ and the right derivative $\Lambda'(0) = \mathbb{E} X < 0$, and $\Lambda(\theta) \to \infty$ as $\theta \to \infty$, since $\mathbb{P}(X > 0) > 0$. For $0 < \theta \le 1$ the quotient $(e^{\theta X} - 1)/\theta$ is at most the integrable $e^{X} - 1$, and it decreases to $X$ as $\theta \downarrow 0$, since $\theta \mapsto e^{\theta x}$ is convex. By monotone convergence, $(\mathbb{E} e^{\theta X} - 1)/\theta \to \mathbb{E} X < 0$. Hence $\Lambda(\theta_1) < 0$ for some $\theta_1 > 0$. By dominated convergence, with the bound $e^{\theta X} \le e^{Tb}$ for $0 \le \theta \le T$, $\Lambda$ is continuous on $[0, \infty)$, so it has a zero in $(\theta_1, \infty)$. A zero $\gamma'$ in $(0, \theta_1)$ is not possible: convexity on $[0, \theta_1]$ would give $0 = \Lambda(\gamma') \le (\gamma'/\theta_1) \Lambda(\theta_1) < 0$. Two zeros $\gamma_1 < \gamma_2$ in $(\theta_1, \infty)$ are not possible either: convexity on $[\theta_1, \gamma_2]$ would give $\Lambda(\gamma_1) < 0$. So there is exactly one $\gamma > 0$ with

$$ \Lambda(\gamma) = 0 , \quad \text{that is} \quad \mathbb{E} e^{\gamma X} = 1 . $$ {#eq:imps-cramer-root}

We call $\gamma$ the *Cramér root*. It plays the role of $R$ in @prop:ldev-lundberg, for the steps $Z_i = Y_i - cT_i$ of that model. Let $\tilde{\mathbb{P}}$ be a probability under which the $X_i$ are i.i.d. with the tilted law $e^{\gamma x} \mathbb{P}(X \in dx)$ of @def:ldev-tilted. Since $\Lambda(\gamma) = 0$, this is a probability. Its mean $\Lambda'(\gamma)$ is positive: $\Lambda'$ is strictly increasing on $(0, \infty)$ by part 4 of @prop:ldev-tilted-mean, and its mean value on $[0, \gamma]$ is $(\Lambda(\gamma) - \Lambda(0))/\gamma = 0$.

::: definition def:imps-siegmund-estimator (Siegmund's estimator) {lean="none: Mathlib has no name for this estimator"}
Run the walk under $\tilde{\mathbb{P}}$ until the time $\tau$, and return $R = e^{-\gamma S_\tau}$. The mean of $N$ independent copies of $R$ is **Siegmund's estimator** of $\psi(u)$.
:::

```go file=examples/C13/impsamp/impsamp.go region=siegmund
s := 0.0
for s <= u {
    s += tilted()
}
return math.Exp(-gamma * s)
```

Under $\tilde{\mathbb{P}}$ the walk drifts up, so the loop ends. Under the original law it would run forever with probability $1 - \psi(u)$.

::: theorem thm:imps-siegmund (Siegmund's estimator has bounded relative error) {lean="none: the change of law is MeasureTheory.integral_toReal_rnDeriv_mul; the theorem is not in Mathlib"}
Under the assumptions above, for every $u > 0$:

1. $\tau < \infty$ $\tilde{\mathbb{P}}$-almost surely, and $\tilde{\mathbb{E}} R = \psi(u)$.
2. $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$, and $e^{-\gamma(u + b)} \le \psi(u) \le e^{-\gamma u}$.
3. $\operatorname{Var}_{\tilde{\mathbb{P}}}(R)/\psi(u)^2 \le e^{2\gamma b} - 1$.

So the family $R = R_u$, $u > 0$, has bounded relative error.
:::

::: proof
*Plan.* On each event $\{\tau = n\}$ the change of law is the tilt of @prop:ldev-tilted-mean with $n$ steps. The overshoot $S_\tau - u$ lies in $(0, b]$, and this gives all the bounds.

*Part 1.* Under $\tilde{\mathbb{P}}$ the $X_i$ have the finite positive mean $\Lambda'(\gamma)$. By the strong law, $S_n/n \to \Lambda'(\gamma) > 0$ almost surely, so $S_n \to \infty$ and $\tau < \infty$ almost surely. The event $\{\tau = n\}$ depends only on $X_1, \ldots, X_n$. The joint law of $X_1, \ldots, X_n$ under $\tilde{\mathbb{P}}$ is the one of part 2 of @prop:ldev-tilted-mean with $\theta = \gamma$ and $\Lambda(\gamma) = 0$. So part 3 gives

$$ \mathbb{P}(\tau = n) = \tilde{\mathbb{E}}\big[ e^{-\gamma S_n} \mathbf{1}\{\tau = n\} \big] = \tilde{\mathbb{E}}\big[ R \, \mathbf{1}\{\tau = n\} \big] . $$

Add over $n \ge 1$. By monotone convergence, $\psi(u) = \tilde{\mathbb{E}}[R \, \mathbf{1}\{\tau < \infty\}] = \tilde{\mathbb{E}} R$.

*Part 2.* At the time $\tau$, $S_\tau > u$. Also $S_{\tau - 1} \le u$, either because $\tau - 1 \ge 1$ is before the first passage or because $S_0 = 0 < u$. So $u < S_\tau \le u + X_\tau \le u + b$, and

$$ e^{-\gamma(u + b)} \le R < e^{-\gamma u} . $$

Take the mean under $\tilde{\mathbb{P}}$, and use part 1: $e^{-\gamma(u + b)} \le \psi(u) \le e^{-\gamma u}$. Square and take the mean: $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$.

*Part 3.* $\operatorname{Var}(R)/\psi(u)^2 = \tilde{\mathbb{E}} R^2/\psi(u)^2 - 1 \le e^{-2\gamma u}/e^{-2\gamma(u + b)} - 1 = e^{2\gamma b} - 1$.
:::

The upper bound $\psi(u) \le e^{-\gamma u}$ is Lundberg's inequality again, here as a side result. @exr:imps-lundberg proves it a third way, with the [[martingale|martingale]] $e^{\gamma S_n}$ and @thm:mart-optional-stopping, the [[optional-stopping-theorem|optional stopping theorem]].

## A worked example

Let $X$ be uniform on $[-1.2, 1]$, so $\mathbb{E} X = -0.1$ and $b = 1$. Then @eq:imps-cramer-root reads $(e^{\gamma} - e^{-1.2\gamma})/(2.2\gamma) = 1$, and bisection gives $\gamma = 0.500839$. The tilted law has the density proportional to $e^{\gamma x}$ on $[-1.2, 1]$ and the mean $0.098032$, and the program draws from it by inversion. The bound of part 3 is $e^{2\gamma} - 1 = 1.7228$. With $N = 10^5$ runs and the seed $(2026, 9)$:

| $u$ | estimate | standard error | relative sd of $R$ | $e^{-\gamma(u+1)}$ | $e^{-\gamma u}$ | mean of $\tau$ |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $7.013698 \cdot 10^{-2}$ | $2.47 \cdot 10^{-5}$ | $0.1115$ | $4.9537 \cdot 10^{-2}$ | $8.1741 \cdot 10^{-2}$ | $54.5$ |
| 10 | $5.733892 \cdot 10^{-3}$ | $2.02 \cdot 10^{-6}$ | $0.1112$ | $4.0492 \cdot 10^{-3}$ | $6.6816 \cdot 10^{-3}$ | $105.5$ |
| 20 | $3.831709 \cdot 10^{-5}$ | $1.35 \cdot 10^{-8}$ | $0.1115$ | $2.7055 \cdot 10^{-5}$ | $4.4644 \cdot 10^{-5}$ | $207.5$ |
| 50 | $1.142357 \cdot 10^{-11}$ | $4.02 \cdot 10^{-15}$ | $0.1114$ | $8.0705 \cdot 10^{-12}$ | $1.3317 \cdot 10^{-11}$ | $513.6$ |

The relative standard deviation of one copy of $R$ is $0.111$ for every $u$, far below the bound $\sqrt{1.7228} = 1.31$. The estimates lie between the two bounds of part 2. The mean of $\tau$ is a little above $u/0.098$, the time for the tilted drift to cover $u$. So the cost of one run grows only linearly in $u$.

For comparison, crude Monte Carlo ran $10^5$ walks of $1500$ steps with the seed $(2026, 10)$ at $u = 5$. It gave $6.962 \cdot 10^{-2}$ with the standard error $8.05 \cdot 10^{-4}$, which is 33 times the error of Siegmund's estimator. Also, 93 percent of its walks ran all 1500 steps, against 54.5 steps on average for a tilted walk. It also has a bias, since a walk may pass $u$ after step $1500$. At $u = 50$ it would need about $9 \cdot 10^{10}$ walks for one hit. @fig:imps-siegmund shows paths of both kinds for $u = 10$.

::: figure fig:imps-siegmund {fig=c13-imps-siegmund width=0.85}
Paths of the walk with increments uniform on $[-1.2, 1]$, with $u = 10$ (dashed line). Thin gray lines: five paths under the original law, which drift down at the rate $0.1$ and do not reach $u$. Dark lines: five paths under the tilted law, which drift up at the rate $0.098$ and stop when they pass $u$.
:::

::: check chk:imps-siegmund

1. For a step $X$ with $\mathbb{P}(X = 1) = 1/3$ and $\mathbb{P}(X = -1) = 2/3$, find $\gamma$ and $\psi(u)$ for an integer $u \ge 0$.
2. Why does Siegmund's estimator need no cut of the path length, while crude Monte Carlo does?
3. What does part 3 of @thm:imps-siegmund give when $X \le b$ with $b$ small?
:::
