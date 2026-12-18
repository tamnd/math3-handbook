---
title: The logistic map
---

The logistic map is the simplest nonlinear map of an interval, a parabola, and its dynamics already contains most of the phenomena of this volume. This section introduces it, finds where it comes from, and proves that its orbits are tame as long as $\mu \le 3$.

## From the logistic equation to the logistic map

The logistic equation @eq:ode-logistic of N1, $y' = r y (1 - y/K)$, describes a population that grows continuously towards the capacity $K$. Its solutions are monotone and tend to $K$. Euler's method with the step $h > 0$ replaces it by the recursion
$$ y_{n+1} = y_n + h r y_n \left( 1 - \frac{y_n}{K} \right) . $$
Put $\mu = 1 + hr$ and $x_n = \dfrac{hr}{\mu K} \, y_n$. A short computation gives
$$ x_{n+1} = \mu x_n (1 - x_n) . $$ {#eq:logi-euler}
So the Euler scheme is the logistic map with $\mu = 1 + hr$, in a rescaled variable. The capacity $y = K$ becomes the fixed point $x = hr/\mu = 1 - 1/\mu$. When the step $h$ is small, $\mu$ is close to $1$ and the scheme follows the solutions. When $hr > 2$ it settles into a lasting oscillation around the capacity, as the next section shows, although the equation it comes from never does. A population of insects that breed once a year is better described by the recursion than by the equation, and May proposed @eq:logi-euler as such a model [@may1976].

::: definition def:logi-logistic-map (The logistic map)
For $0 < \mu \le 4$, the **logistic map** is $f_\mu \colon [0, 1] \to [0, 1]$, $f_\mu(x) = \mu x (1 - x)$. The maps $f_\mu$ form the *logistic family*.
:::

The graph of $f_\mu$ is a parabola that opens downwards, with $f_\mu(0) = f_\mu(1) = 0$ and the maximum $f_\mu(\frac12) = \mu/4$. So $f_\mu$ maps $[0, 1]$ into itself exactly when $\mu \le 4$. It increases on $[0, \frac12]$ and decreases on $[\frac12, 1]$, its only critical point is $\frac12$, and it is symmetric: $f_\mu(1 - x) = f_\mu(x)$. Its derivative is $f_\mu'(x) = \mu (1 - 2x)$.

By @ex:orb-logistic-fixed the fixed points of $f_\mu$ are $0$ and $p_\mu = 1 - 1/\mu$, which lies in $(0, 1)$ for $\mu > 1$. The multipliers are $f_\mu'(0) = \mu$ and $f_\mu'(p_\mu) = 2 - \mu$. So $0$ attracts for $\mu < 1$ and repels for $\mu > 1$, and $p_\mu$ attracts for $1 < \mu < 3$ and repels for $\mu > 3$, by @thm:orb-attracting and @prop:orb-repelling. At $\mu = 1$ the two fixed points meet at $0$ and exchange their stability.

## Global behaviour for small growth rates

The derivative tells what happens near a fixed point. For $\mu \le 3$ we can say what happens to every orbit. The proof uses a fact about monotone maps.

::: lemma lem:logi-monotone (Orbits of an increasing map)
Let $g$ be a continuous nondecreasing map of an interval $[a, b]$ into itself. Then every orbit of $g$ is monotone and converges to a fixed point of $g$.
:::

::: proof
Let $x \in [a, b]$ with $g(x) \ge x$. Since $g$ is nondecreasing, $g^2(x) \ge g(x)$, and by induction $g^{n+1}(x) \ge g^n(x)$ for all $n$. The orbit increases, is bounded by $b$ and has a limit $L$, and $g(L) = L$ by continuity. The case $g(x) \le x$ is the same with the inequalities reversed.
:::

::: theorem thm:logi-global (The logistic map for small growth rates)
Let $0 < \mu \le 3$.

1. If $\mu \le 1$, then $f_\mu^n(x) \to 0$ for every $x \in [0, 1]$.
2. If $1 < \mu \le 3$, then $f_\mu^n(x) \to p_\mu$ for every $x \in (0, 1)$, while $0$ is fixed and $f_\mu(1) = 0$.
:::

::: proof
Write $f = f_\mu$ and $p = p_\mu$. For $x > 0$ we have
$$ f(x) - x = \mu x (p - x) , $$ {#eq:logi-above-diagonal}
so the graph lies above the diagonal on $(0, p)$ and below it to the right of $p$.

1. If $\mu \le 1$, then $p \le 0$, and @eq:logi-above-diagonal gives $f(x) < x$ for $x \in (0, 1]$. The orbit of $x$ decreases and is bounded below by $0$, so it converges, and its limit is a fixed point. The only fixed point in $[0, 1]$ is $0$.

2. Let $1 < \mu \le 2$, so that $0 < p \le \frac12$, and $f$ increases on $[0, p]$ and on $[p, \frac12]$. If $0 < x < p$, then $x < f(x) < f(p) = p$, so the orbit increases inside $(0, p)$, and its limit is a fixed point in $(0, p]$, which is $p$. If $p \le x \le \frac12$, then $p = f(p) \le f(x) \le x$, so the orbit decreases to a fixed point in $[p, \frac12]$, again $p$. If $\frac12 < x < 1$, then $f(x) = f(1 - x)$ lies in $(0, \mu/4] \subseteq (0, \frac12]$, and the orbit continues as in the first two cases.

   Let $2 < \mu \le 3$, so that $\frac12 < p \le \frac23$. Consider the interval $I = [\frac12, \mu/4]$, on which $f$ decreases. Its image is $[f(\mu/4), \mu/4]$, and
   $$ f\left( \frac{\mu}{4} \right) = \frac{\mu^2 (4 - \mu)}{16} \ge \frac12 , $$
   since $\varphi(\mu) = \mu^2 (4 - \mu)$ has $\varphi(2) = 8$, $\varphi(3) = 9$ and only one critical point in $[2, 3]$, a maximum at $\frac83$. So $f(I) \subseteq I$, and $g = f^2$ is a nondecreasing map of $I$ into itself. By @lem:logi-monotone, $g^n(x)$ converges to a fixed point of $g$ in $I$ for every $x \in I$. The fixed points of $f^2$ are $0$, $p$ and the points of the $2$-cycle of @ex:orb-logistic-two-cycle, which exists only for $\mu > 3$; at $\mu = 3$ its quadratic factor is $9x^2 - 12x + 4 = (3x - 2)^2$, with the root $p = \frac23$. So $g^n(x) \to p$ for $x \in I$, and then $f^{2n+1}(x) = g^n(f(x)) \to p$ as well.

   It remains to show that every orbit from $(0, 1)$ enters $I$. If $\frac{\mu}{4} < x < 1$, then $0 < f(x) < f(\mu/4) \le \frac{\mu}{4}$, since $f$ decreases on $[\frac12, 1]$, so $f(x)$ lies in $(0, \frac12)$ or in $I$. If $0 < x < \frac12$, the orbit increases as long as it stays in $(0, \frac12)$, by @eq:logi-above-diagonal. It cannot stay there for ever, since its limit would be a fixed point in $(0, \frac12]$. The first point $f(y)$ of the orbit with $f(y) \ge \frac12$ satisfies $f(y) \le f(\frac12) = \mu/4$, so it lies in $I$.
:::

@fig:logi-cobwebs shows cobwebs at four values of $\mu$. At $\mu = 2.5$ the orbit spirals into $p_\mu = 0.6$, as the theorem says. At $\mu = 3.2$ and $3.5$ the fixed point repels, and the orbit settles on a cycle of period $2$ or $4$. At $\mu = 3.9$ it settles on nothing.

::: figure fig:logi-cobwebs {fig=n10-logi-cobwebs panels=4 width=1.0}
Cobwebs of $f_\mu$ from $x_0 = 0.2$, with the diagonal (dashed). The first $30$ steps are thin and grey, and the cycle that the orbit settles on is drawn in the accent. (a) $\mu = 2.5$: the fixed point $0.6$. (b) $\mu = 3.2$: a cycle of period $2$. (c) $\mu = 3.5$: a cycle of period $4$. (d) $\mu = 3.9$: no cycle appears, and the first $40$ steps are drawn.
:::

At $\mu = 3$ the multiplier of $p_\mu$ is $-1$, and @thm:orb-attracting does not apply, but the theorem still gives convergence. It is slow: the distance to $p_\mu$ falls roughly like $1/\sqrt{n}$, as at the neutral fixed point of @ex:orb-neutral.

::: check chk:logi-family
1. For which steps $h$ does the Euler scheme of the logistic equation give a logistic map with an attracting fixed point at the capacity?
2. Find $p_\mu$ and its multiplier for $\mu = 2.5$ and for $\mu = 4$.
3. Why does the proof of @thm:logi-global for $2 < \mu \le 3$ work with $f^2$ on $I$, and not with $f$?
:::
