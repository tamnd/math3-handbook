---
title: Oscillation
---

Continuity at a point says that the values of $f$ near the point are close to each other. The oscillation measures how far they stay apart. It turns the yes or no question of continuity into a number, and the sets where this number is large are closed.

## The oscillation at a point

N1 used the gap $M - m = \sup \{ |f(y) - f(z)| : y, z \in J \}$ between the supremum and the infimum of a bounded function on an interval $J$ (@lem:ri-oscillation). We call it the oscillation of $f$ on $J$, and write $\operatorname{osc}(f, J)$. A shorter interval gives a smaller or equal value.

::: definition def:leb-oscillation (Oscillation)
Let $f$ be bounded on $[a, b]$, and let $x \in [a, b]$. For $\delta > 0$ let $J_\delta = [a, b] \cap (x - \delta, x + \delta)$. The **oscillation** of $f$ at $x$ is
$$ \omega_f(x) = \lim_{\delta \to 0^+} \operatorname{osc}(f, J_\delta) = \inf_{\delta > 0} \operatorname{osc}(f, J_\delta) . $$ {#eq:leb-oscillation}
:::

::: lean def:leb-oscillation
:::

The limit exists because $\operatorname{osc}(f, J_\delta)$ decreases as $\delta$ decreases and is at least $0$.

::: proposition prop:leb-oscillation-continuity (Oscillation and continuity)
A bounded function $f$ on $[a, b]$ is continuous at $x$ if and only if $\omega_f(x) = 0$.
:::

::: proof
Let $f$ be continuous at $x$, and let $\varepsilon > 0$. Some $\delta > 0$ gives $|f(y) - f(x)| < \varepsilon$ for $y \in J_\delta$. Then $|f(y) - f(z)| < 2 \varepsilon$ for $y, z \in J_\delta$, so $\omega_f(x) \le 2 \varepsilon$. Conversely, if $\omega_f(x) = 0$ and $\varepsilon > 0$, some $\delta$ gives $\operatorname{osc}(f, J_\delta) < \varepsilon$. Since $x \in J_\delta$, this gives $|f(y) - f(x)| < \varepsilon$ for all $y \in J_\delta$.
:::

::: lean prop:leb-oscillation-continuity
:::

::: example ex:leb-oscillations (Oscillations)
1. Let $f$ have a jump at $x$: the one-sided limits $f(x^-)$ and $f(x^+)$ exist and differ, and $f(x)$ lies between them. Then $\omega_f(x) = |f(x^+) - f(x^-)|$, the size of the jump.
2. Let $f(x) = \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$. Each interval around $0$ contains points where $f = 1$ and points where $f = -1$. So $\omega_f(0) = 2$.
3. Thomae's function $T$ has $\omega_T(x) = T(x)$ at each point: the limit of $T$ at each point is $0$ (@prop:cont-thomae), so the values near $x$ other than $T(x)$ lie close to $0$.
4. Dirichlet's function has the oscillation $1$ at each point.
:::

@fig:leb-oscillation shows the first two cases.

::: figure fig:leb-oscillation {fig=n3-leb-oscillation width=0.9}
(a) A function with a jump of size $1$ at $x = 1$. On each interval $J_\delta$ around $1$, the values fill a band of height close to $1$, so the oscillation at $1$ is $1$. (b) The function $\sin(1/x)$ with the value $0$ at $0$. Each interval around $0$ contains the values $1$ and $-1$, so the oscillation at $0$ is $2$.
:::

## The sets of large oscillation

::: proposition prop:leb-oscillation-closed (Large oscillation is a closed condition)
Let $f$ be bounded on $[a, b]$ and let $\varepsilon > 0$. The set $D_\varepsilon = \{ x \in [a, b] : \omega_f(x) \ge \varepsilon \}$ is closed. The set $D$ of the points where $f$ is not continuous is the union of the sets $D_{1/n}$ for $n \ge 1$.
:::

::: proof
We show that the complement of $D_\varepsilon$ in $[a, b]$ is open in $[a, b]$. Let $\omega_f(x) < \varepsilon$, and choose $\delta > 0$ with $\operatorname{osc}(f, J_\delta) < \varepsilon$. Let $x' \in [a, b]$ with $|x' - x| < \delta / 2$. The interval of radius $\delta/2$ around $x'$ lies inside the interval of radius $\delta$ around $x$. So $\omega_{f}(x') \le \operatorname{osc}(f, J_\delta) < \varepsilon$, and $x' \notin D_\varepsilon$. So $D_\varepsilon$ is closed in $[a, b]$, and hence closed in $\mathbb{R}$. By @prop:leb-oscillation-continuity, $x \in D$ exactly when $\omega_f(x) > 0$, that is, when $\omega_f(x) \ge 1/n$ for some $n$.
:::

So the set of discontinuities of a bounded function is an $F_\sigma$ set (@def:baire-f-sigma). This agrees with @thm:baire-continuity-points, which shows that the points of continuity form a $G_\delta$ set. The sets $D_\varepsilon$ are closed and bounded, hence compact. Lebesgue's criterion uses this compactness.

::: check chk:leb-oscillation
1. Find $\omega_f(0)$ for $f(x) = \lfloor x \rfloor$ on $[-1, 1]$, and for $f(x) = x \sin(1/x)$ with $f(0) = 0$.
2. Let $f$ be the indicator function of $[0, \frac12]$ on $[0, 1]$. Find the sets $D_\varepsilon$ for $0 < \varepsilon \le 1$.
3. For Thomae's function on $[0, 1]$, describe $D_{1/3}$.
:::
