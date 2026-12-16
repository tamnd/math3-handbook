---
title: Leaving every compact set
---

A maximal interval $(\omega_-, \omega_+)$ can end for two reasons. The solution can go to infinity, as $1/(1 - t)$ does at $t = 1$. Or the graph can run into the boundary of $U$, as a solution of $y' = -t/y$ on the half plane $y > 0$ does when it reaches $y = 0$. This section proves that there is no third reason. A maximal solution can not stop in the middle of $U$: its graph leaves every compact set of $U$, and it does not come back.

## The theorem

For a compact set $K \subseteq U$ and $\delta > 0$, let $K_\delta$ be the set of the points $(s, \mathbf{y})$ with $|s - t| \le \delta$ and $\lVert \mathbf{y} - \mathbf{x} \rVert \le \delta$ for some $(t, \mathbf{x}) \in K$. The function $(t, \mathbf{x}) \mapsto \max(|t|, \lVert \mathbf{x} \rVert)$ is a norm on $\mathbb{R} \times \mathbb{R}^n$, and $K_\delta$ is the set of the points at distance at most $\delta$ from $K$ for this norm. The complement of $U$ is closed and disjoint from $K$, so its distance from $K$ is positive (@cor:mcont-nearest-point). So $K_\delta \subseteq U$ for a small $\delta > 0$. The set $K_\delta$ is closed and bounded, so it is compact.

::: theorem thm:exu-blowup (A maximal solution leaves every compact set)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on $U$, and let $\mathbf{x}$ be a maximal solution on $(\omega_-, \omega_+)$. Then for each compact set $K \subseteq U$ there is a $t_K < \omega_+$ such that $(t, \mathbf{x}(t)) \notin K$ for all $t \in (t_K, \omega_+)$. The same holds at $\omega_-$.
:::

::: proof
If $\omega_+ = \infty$, take $t_K$ larger than all times of the points of $K$. Let $\omega_+ < \infty$. Choose $\delta > 0$ with $K_\delta \subseteq U$, let $M > 0$ be a bound for $\lVert \mathbf{f} \rVert$ on $K_\delta$, and let $h = \min(\delta, \delta/M)$.

For each point $(s, \boldsymbol{\xi}) \in K$, the box $[s - \delta, s + \delta] \times \bar B(\boldsymbol{\xi}, \delta)$ lies in $K_\delta$. So @thm:exu-picard-lindelof, with $a = r = \delta$ and the bound $M$, gives a solution through $(s, \boldsymbol{\xi})$ on $[s - h, s + h]$. The length $h$ is the same for all points of $K$.

Suppose that the statement is false. Then there are times $t$ arbitrarily close to $\omega_+$ with $(t, \mathbf{x}(t)) \in K$. Take one with $t > \omega_+ - h$. The solution $\mathbf{y}$ through $(t, \mathbf{x}(t))$ on $[t - h, t + h]$ agrees with $\mathbf{x}$ at $t$. By @lem:exu-gluing they glue to a solution on $(\omega_-, \omega_+) \cup [t, t + h]$, and $t + h > \omega_+$. This contradicts the maximality of $\mathbf{x}$. The end $\omega_-$ is the same, with the solutions on $[s - h, s]$.
:::

The proof shows more than the statement: a solution that is in $K$ at the time $t$ lives at least until $t + h$, with an $h$ that depends only on $K$. @fig:exu-maximal shows the two ways to leave. In panel (a) the domain is a half plane and the graph runs into its edge. In panel (b) the domain is the whole plane and the solution goes to infinity.

::: figure fig:exu-maximal {fig=n4-exu-maximal panels=2 cols=2 width=1.0}
(a) The maximal solution $y = \sqrt{4 - t^2}$ of $y' = -t/y$ on the half plane $y > 0$, with $y(0) = 2$. Its maximal interval is $(-2, 2)$. It leaves the compact rectangle $K$ (dashed) and runs into the edge $y = 0$ of the domain, where the right side is not defined. (b) The maximal solution $y = \tan t$ of $y' = 1 + y^2$ with $y(0) = 0$, on $(-\pi/2, \pi/2)$. It leaves each compact set of the plane by going to infinity, with the asymptotes $t = \pm\pi/2$ (dashed).
:::

## Blow-up on a strip

When $U$ is a strip $J \times \mathbb{R}^n$, the only boundary that a solution can reach in finite time is at infinity.

::: corollary cor:exu-blowup-strip (Blow-up on a strip)
Let $U = (\alpha, \beta) \times \mathbb{R}^n$ with $-\infty \le \alpha < \beta \le \infty$, and let $\mathbf{x}$ be a maximal solution on $(\omega_-, \omega_+)$. If $\omega_+ < \beta$, then $\lVert \mathbf{x}(t) \rVert \to \infty$ as $t \to \omega_+$. If $\omega_- > \alpha$, then $\lVert \mathbf{x}(t) \rVert \to \infty$ as $t \to \omega_-$.
:::

::: proof
Let $\omega_+ < \beta$, let $t_0 \in (\omega_-, \omega_+)$, and let $R > 0$. The set $K = [t_0, \omega_+] \times \bar B(\mathbf{0}, R)$ is compact, and it lies in $U$ since $\alpha < t_0$ and $\omega_+ < \beta$. By @thm:exu-blowup, $(t, \mathbf{x}(t)) \notin K$ for $t$ close to $\omega_+$. For these $t$ the time lies in $[t_0, \omega_+]$, so $\lVert \mathbf{x}(t) \rVert > R$.
:::

So the solution does more than become unbounded: its norm tends to infinity. When $\omega_+ < \infty$ and $\lVert \mathbf{x}(t) \rVert \to \infty$ as $t \to \omega_+$, we say that the solution blows up in finite time, and we call this a **finite-time blow-up**. For $y' = y^2$ with $y(0) = c > 0$ the blow-up time is $1/c$. A larger initial value blows up sooner, as @fig:exu-opening shows.

::: example ex:exu-cubic-damping (A blow-up in the past)
The equation $x' = -x^3$ on $U = \mathbb{R}^2$ has the solutions $x = x_0/\sqrt{1 + 2x_0^2 t}$ with $x(0) = x_0 \ne 0$. The maximal interval is $(-1/(2x_0^2), \infty)$. Forward in time the solution decays to $0$, and backward it blows up at $t = -1/(2x_0^2)$. The phase line of Chapter 1 sees only the decay: it shows the arrows toward $0$, and not the time that a solution needs.
:::

::: example ex:exu-riccati-blowup (The running example blows up)
We show the claim of Chapter 1 that the solutions of $y' = y^2 - t$ which leave the antifunnel through $\beta(t) = \sqrt{t + 1}$ go to infinity in finite time.

First, a solution that reaches a point $(t_1, b)$ with $b \ge 1$ and $b^2 \ge 2t_1 + 4$ blows up before $t_1 + 2/b$. While $y \ge b$ and $t_1 \le t \le t_1 + 2/b$, we have $t \le t_1 + 2 \le b^2/2 \le y^2/2$, so $y' \ge y^2/2 > 0$. So $y$ increases and stays above $b$ on this interval, and $(1/y)' = -y'/y^2 \le -\tfrac12$. Then $1/y(t) \le 1/b - (t - t_1)/2$, and the right side is $0$ at $t_1 + 2/b$. A positive solution can not reach this time, so $\omega_+ \le t_1 + 2/b$, and by @cor:exu-blowup-strip $y \to \infty$.

Now let a solution cross $\beta$ upward at a time $t_0$. By @prop:foe-fences it stays above $\beta$, so $y \ge \sqrt{t + 1}$ and $y' = y^2 - t \ge 1$ for $t \ge t_0$. If $\omega_+ < \infty$ we are done by @cor:exu-blowup-strip. Otherwise $y(t) \ge t - t_0$ for all $t \ge t_0$, and for large $t$ this gives $y(t) \ge 1$ and $y(t)^2 \ge (t - t_0)^2 \ge 2t + 4$. By the first part the solution blows up, so $\omega_+ < \infty$ in both cases.
:::

## Global existence

The theorem turns the question of global existence into a question of bounds. A solution that stays bounded on a strip can not leave the compact sets, so it exists as long as the strip does. The simplest bound is a growth condition on $\mathbf{f}$.

::: proposition prop:exu-linear-growth (Fields of linear growth)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on $U = (\alpha, \beta) \times \mathbb{R}^n$, and let there be continuous functions $a, b \ge 0$ on $(\alpha, \beta)$ with
$$ \lVert \mathbf{f}(t, \mathbf{x}) \rVert \le a(t) + b(t) \lVert \mathbf{x} \rVert \qquad \text{for all } (t, \mathbf{x}) \in U . $$ {#eq:exu-linear-growth}
Then every maximal solution exists on all of $(\alpha, \beta)$.
:::

::: proof
Let $\mathbf{x}$ be a maximal solution on $(\omega_-, \omega_+)$ with $\mathbf{x}(t_0) = \mathbf{x}_0$, and suppose $\omega_+ < \beta$. On the compact interval $[t_0, \omega_+]$ the functions $a$ and $b$ have maxima $A$ and $B$. For $t_0 \le t < \omega_+$ the integral equation gives
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}_0 \rVert + \int_{t_0}^t \big( A + B \lVert \mathbf{x}(s) \rVert \big) \, ds \le \lVert \mathbf{x}_0 \rVert + A(\omega_+ - t_0) + B \int_{t_0}^t \lVert \mathbf{x}(s) \rVert \, ds . $$
For each $c \in (t_0, \omega_+)$, Grönwall's inequality on $[t_0, c]$ gives $\lVert \mathbf{x}(t) \rVert \le \big( \lVert \mathbf{x}_0 \rVert + A(\omega_+ - t_0) \big) e^{B(\omega_+ - t_0)}$. The bound does not depend on $c$, so $\mathbf{x}$ is bounded on $[t_0, \omega_+)$. This contradicts @cor:exu-blowup-strip. The end $\omega_-$ is the same.
:::

The linear systems $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ satisfy @eq:exu-linear-growth with $a = \lVert \mathbf{b} \rVert$ and $b = \lVert A \rVert$, so their solutions exist on the whole interval of the coefficients. So does each field with a bounded derivative $D_{\mathbf{x}}\mathbf{f}$, such as the pendulum, since then $\lVert \mathbf{f}(t, \mathbf{x}) \rVert \le \lVert \mathbf{f}(t, \mathbf{0}) \rVert + L \lVert \mathbf{x} \rVert$. A growth faster than linear may or may not blow up: $x' = x^2$ blows up and $x' = -x^3$ does not, forward in time. Bounds that come from the equation itself, such as a conserved energy, are often better than bounds on $\mathbf{f}$. @sec:exu-time-change gives an example.

::: check chk:exu-blowup
1. Does each solution of $x' = x \cos x + \sin t$ exist on all of $\mathbb{R}$?
2. Find the maximal interval of the solution of $y' = y^3$ with $y(0) = 1$, and the limit of $y$ at its right end.
3. A maximal solution on the strip $\mathbb{R} \times \mathbb{R}^n$ is bounded on $[0, \omega_+)$. What can you say about $\omega_+$?
:::
