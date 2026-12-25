---
title: Backward in time
---

You find a body with the temperature $0$ everywhere. Its surface was always kept at $0$. Could it have been warm an hour ago? The past of a heat flow does not depend continuously on the present (@ex:pht-backward). Small errors now are large errors then. But the question is about uniqueness, and here the answer is good.

::: definition def:pne-backward (Backward uniqueness)
A problem of evolution has **backward uniqueness** if two of its solutions on $[0, T]$ that agree at the time $T$ agree at all times $0 \le t \le T$.
:::

::: lean def:pne-backward
:::

::: theorem thm:pne-backward (Backward uniqueness for heat) {lean="none: needs the log-convexity of the L2 norm along the heat flow on a bounded domain with the Green identity, which Mathlib does not have"}
Let $U$ be bounded with a smooth boundary, let $T > 0$, and let $u_1$ and $u_2$ be of class $C^2$ on $\bar U \times [0, T]$. Let $\partial_t u_1 - \Delta u_1 = \partial_t u_2 - \Delta u_2$ in $U \times [0, T]$ and $u_1 = u_2$ on $\partial U \times [0, T]$. If $u_1 = u_2$ at $t = T$, then $u_1 = u_2$ on $\bar U \times [0, T]$.
:::

::: proof
The plan: for the difference $w = u_1 - u_2$ let $y(t) = \int_U w(x, t)^2 \, dx$. We show that $\log y$ is convex where $y > 0$. A convex function cannot fall to $-\infty$ in a finite time.

*Step 1: two derivatives.* We have $w_t = \Delta w$ in $U$ and $w = 0$ on $\partial U$ for all $t$, so also $w_t = 0$ on $\partial U$. By @eq:pne-heat-energy
$$ y' = 2 \int_U w \, \Delta w \, dx = -2 \int_U |\nabla w|^2 \, dx . $$ {#eq:pne-first-derivative}
The function $w$ is of class $C^2$ on $\bar U \times [0, T]$, so the last integral has a continuous derivative, and @eq:pne-by-ut gives
$$ y'' = 4 \int_U w_t \, \Delta w \, dx = 4 \int_U (\Delta w)^2 \, dx . $$ {#eq:pne-second-derivative}

*Step 2: convexity.* By the first form of $y'$ and the Cauchy-Schwarz inequality,
$$ (y')^2 = 4 \Big( \int_U w \, \Delta w \, dx \Big)^2 \le 4 \int_U w^2 \, dx \int_U (\Delta w)^2 \, dx = y \, y'' . $$ {#eq:pne-log-convex}
So on each interval where $y > 0$ the function $L = \log y$ has $L'' = \frac{y y'' - (y')^2}{y^2} \ge 0$.

*Step 3: the first zero.* Suppose that $y(t_1) > 0$ for some $t_1 \in [0, T)$. The set of zeros of $y$ in $[t_1, T]$ is closed, and it contains $T$. Let $t_2 > t_1$ be its smallest element. On $[t_1, t_2)$ we have $y > 0$, so $L$ is convex there and lies above its tangent at $t_1$:
$$ \log y(t) \ge \log y(t_1) + \frac{y'(t_1)}{y(t_1)} (t - t_1) , \qquad t_1 \le t < t_2 . $$ {#eq:pne-tangent}
As $t \to t_2$ the right side has a finite limit. But $y(t) \to y(t_2) = 0$, so the left side tends to $-\infty$. This is a contradiction. So $y = 0$ on $[0, T]$, and $w = 0$.
:::

The proof uses $\partial_\nu w$ on the boundary and $\nabla w_t$ in $U$, and this is why we ask for class $C^2$ up to $\partial U$ and up to $t = 0$. If the class is only given for $t > 0$, with continuity at $t = 0$, apply the theorem on $[\varepsilon, T]$.

The tangent @eq:pne-tangent says more than uniqueness. By @eq:pne-first-derivative its slope at $t_1 = 0$ is $-2Q$, where $Q = D(w) / \lVert w \rVert^2$ is the Rayleigh quotient of the start. So a heat flow does not die faster than $e^{-Qt}$:
$$ e^{-Qt} \, \lVert w(\cdot, 0) \rVert \le \lVert w(\cdot, t) \rVert \le e^{-\lambda_1 t} \, \lVert w(\cdot, 0) \rVert . $$ {#eq:pne-two-sided}
Since $L' = -2 D(w)/\lVert w \rVert^2$ increases, the Rayleigh quotient falls in time (@fig:pne-log-convex).

::: figure fig:pne-log-convex {fig=n9-pne-log-convex width=0.8}
The logarithm of $\lVert u(\cdot, t) \rVert$ for three solutions of the heat equation on $(0, 1)$ with the values $0$ at the ends. Each start has the norm $1$: $\sqrt2 \sin \pi x$, $\sqrt2 \sin 3\pi x$, and the mixture $\sqrt2 \, (0.1 \sin \pi x + \sqrt{0.99} \sin 3\pi x)$. The slopes of the lines are $-\pi^2$ and $-9\pi^2$.
:::

Convexity also puts $L$ below its chord from $t = 0$ to $t = T$, that is
$$ \lVert w(\cdot, t) \rVert \le \lVert w(\cdot, 0) \rVert^{1 - t/T} \, \lVert w(\cdot, T) \rVert^{t/T} . $$ {#eq:pne-interpolation}
Suppose that we know a bound $\lVert w(\cdot, 0) \rVert \le M$ and measure the present with an error $\lVert w(\cdot, T) \rVert \le \delta$. Then the past at the time $t > 0$ is known up to $M^{1 - t/T} \delta^{t/T}$. This tends to $0$ with $\delta$, but slowly for small $t$, and at $t = 0$ it gives nothing. So the backward problem becomes stable, in a weak sense, as soon as we know how hot the body can have been. This does not contradict @ex:pht-backward: a short wave that is small now and was huge then breaks the bound $M$.

::: check chk:pne-backward
1. Let $w = e^{-\pi^2 t} \sin \pi x$ on $(0, 1)$. Compute $y$, $y'$ and $y''$, and check @eq:pne-log-convex.
2. Does the proof work with $\partial_\nu u_1 = \partial_\nu u_2$ in place of $u_1 = u_2$ on $\partial U$?
3. Let $M = 1$, $T = 1$ and $\delta = 10^{-6}$. How well is the past known at $t = \frac12$ and at $t = \frac{1}{10}$?
:::
