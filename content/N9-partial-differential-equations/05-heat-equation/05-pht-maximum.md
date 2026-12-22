---
title: The maximum principle
---

## Where the largest value is

A plate has the shape $U$. At its edge and at the start its temperature is at most $M$, and it has no source of heat. Can a point inside ever be hotter than $M$? No: at a hottest point inside, $\Delta u \le 0$, so the temperature does not rise there. We make this precise. The place of the boundary is taken by a part of the boundary in space and time, where the data are given.

::: definition def:pht-cylinder (Space-time cylinder)
Let $U \subset \mathbb{R}^n$ be open and bounded, and let $T > 0$. The **space-time cylinder** over $U$ is the set $U_T = U \times (0, T]$. Its closure is $\overline U \times [0, T]$.
:::

::: definition def:pht-parabolic-boundary (Parabolic boundary)
The **parabolic boundary** of $U_T$ is
$$ \Gamma_T = \overline{U_T} \setminus U_T = \big( \overline U \times \{0\} \big) \cup \big( \partial U \times [0, T] \big) . $$ {#eq:pht-parabolic-boundary}
:::

So the top $U \times \{T\}$ belongs to $U_T$, not to $\Gamma_T$. This is the last moment, and there the equation still holds. @fig:pht-boundary shows the two sets for an interval $U$.

::: figure fig:pht-boundary {fig=n9-pht-boundary width=0.7}
The space-time cylinder $U_T$ over the interval $U = (0, 1)$, with $T = 1$. The parabolic boundary $\Gamma_T$ is the thick line: the bottom and the two sides. The open top, dashed, belongs to $U_T$. At a largest value $P$ inside the cylinder $u_t = 0$, and at a largest value $Q$ on the top $u_t \ge 0$.
:::

::: theorem thm:pht-maximum (Weak maximum principle)
Let $U$ be bounded and open, and let $u$ be continuous on $\overline{U_T}$. Suppose that $u_t$, $u_{x_i}$ and $u_{x_i x_j}$ exist and are continuous on $U_T$, where $u_t$ on the top $t = T$ is the derivative from the left. If $u_t \le \Delta u$ on $U_T$, then
$$ \max_{\overline{U_T}} u = \max_{\Gamma_T} u . $$ {#eq:pht-maximum}
If $u_t \ge \Delta u$, the same holds with the minimum in place of the maximum.
:::

::: proof
Both maxima exist, since $\overline{U_T}$ and $\Gamma_T$ are compact. The plan: make the inequality strict with a small change of $u$, look at a largest point, and undo the change.

Let $\varepsilon > 0$ and $v(x, t) = u(x, t) - \varepsilon t$. Then $v_t - \Delta v = u_t - \Delta u - \varepsilon < 0$ on $U_T$. Suppose that $v$ has its maximum over $\overline{U_T}$ at a point $(x_0, t_0) \in U_T$. The function $v(\cdot, t_0)$ has a maximum over the open set $U$ at $x_0$, so each $v_{x_i x_i}(x_0, t_0) \le 0$, and $\Delta v(x_0, t_0) \le 0$. For $t < t_0$ we have $v(x_0, t) \le v(x_0, t_0)$, so the difference quotients from the left are $\ge 0$, and $v_t(x_0, t_0) \ge 0$. Together $v_t - \Delta v \ge 0$ at this point, a contradiction.

So $v$ takes its maximum on $\Gamma_T$. On $\overline{U_T}$ we get
$$ u \le v + \varepsilon T \le \max_{\Gamma_T} v + \varepsilon T \le \max_{\Gamma_T} u + \varepsilon T . $$
Let $\varepsilon \to 0$. This gives $\le$ in @eq:pht-maximum, and $\ge$ is clear. For the minimum use $-u$.
:::

The proof uses the past only: it needs the difference quotients from the left. The future is not known, and it plays no part.

::: corollary cor:pht-uniqueness-bounded (Uniqueness and stability on a bounded set)
Let $u_1, u_2$ have the regularity of @thm:pht-maximum. Suppose that $\partial_t u_i = \Delta u_i + f_i$ on $U_T$, and that $u_i = g_i$ on $\Gamma_T$, with $|f_1 - f_2| \le F$.

1. $\displaystyle \max_{\overline{U_T}} |u_1 - u_2| \le \max_{\Gamma_T} |g_1 - g_2| + T F$.
2. If $f_1 = f_2$ and $g_1 = g_2$, then $u_1 = u_2$.
3. If $f_1 \le f_2$ and $g_1 \le g_2$, then $u_1 \le u_2$.
:::

::: proof
Let $w = u_1 - u_2$, so $w_t - \Delta w = f_1 - f_2$. The function $w - Ft$ satisfies $(w - Ft)_t - \Delta (w - Ft) \le 0$. By the theorem $w - Ft \le \max_{\Gamma_T} (w - Ft) \le \max_{\Gamma_T} |g_1 - g_2|$, so $w \le \max_{\Gamma_T} |g_1 - g_2| + TF$. The same holds for $-w$, which gives part 1. Part 2 is the case $F = 0$ with equal data. In part 3, $w_t \le \Delta w$ and $w \le 0$ on $\Gamma_T$, so $w \le 0$ everywhere.
:::

So the initial and boundary value problem has at most one solution, and a small error in the data gives an error that is not larger. The existence of a solution for a general $U$ needs other tools, and Chapter 11 gives them. Part 3 is the most useful in practice, because we can compare an unknown solution with one that we know.

::: example ex:pht-rod (A rod between two cold ends)
A rod $0 < x < 1$ has the start $g$ with $0 \le g \le M$ and $g(0) = g(1) = 0$, and its ends stay at $0$. How fast does it cool? The function
$$ w(x, t) = \sqrt2 \, M e^{-\pi^2 t/4} \cos\Big( \frac\pi2 \Big( x - \frac12 \Big) \Big) $$
solves $w_t = w_{xx}$. On $[0, 1]$ the angle is at most $\frac\pi4$, so the cosine is at least $\frac{1}{\sqrt2}$. So $w \ge M \ge g$ at $t = 0$, and $w \ge 0$ at the ends. By part 3, $0 \le u \le w \le \sqrt2 \, M e^{-\pi^2 t/4}$ for every solution $u$. For $M = 1$ the rod is colder than $0.01$ everywhere for $t \ge 2.01$, and we did not have to solve the equation.

The true rate is better. The start $\sin \pi x$ gives $e^{-\pi^2 t} \sin \pi x$, with the exponent $\pi^2$ in place of $\frac{\pi^2}{4}$. A slower comparison function was the price for a positive value at the ends.
:::

## The strong form

The weak form allows that a largest value on $\Gamma_T$ is also taken inside. The strong form says when this can happen. We state it and do not prove it here. A proof is in [@evans2010, Section 2.3], with a mean value property over sets of space-time that @exr:pht-mean-value prepares.

*Strong maximum principle.* Let $U$ be bounded, open and connected, let $u$ be as in @thm:pht-maximum, and let $u_t = \Delta u$ on $U_T$. If $u$ takes its maximum over $\overline{U_T}$ at a point $(x_0, t_0) \in U_T$, then $u$ is constant on $\overline U \times [0, t_0]$.

For harmonic functions an inner maximum makes the function constant on the whole set (@thm:plp-strong-maximum). Here it is constant only up to the time $t_0$. After $t_0$ the temperature at the edge may fall. Louis Nirenberg proved the statement in 1953 for a large class of parabolic equations [@nirenberg1953].

The strong form shows the infinite speed again. Let the start be $\ge 0$ and let the edge be at $0$. Then $u \ge 0$ by the weak form. If $u(x_0, t_0) = 0$ at one point of $U_T$, this is an inner minimum, and $u = 0$ up to the time $t_0$. So a start that is not $0$ makes every point of $U$ warm at each time $t > 0$.

::: check chk:pht-maximum
1. The function $u(x, t) = 1 - x^2 - 2t$ solves $u_t = u_{xx}$. Find its maximum and its minimum over $[-1, 1] \times [0, 1]$, and the points of $\Gamma_T$ where they are taken.
2. Suppose that $u$ is continuous on $\overline{U_T}$, but that $u_t = \Delta u$ holds only for $0 < t < T$. Is @eq:pht-maximum still true?
3. Let $u_t = u_{xx} + 1$ on $(0, 1) \times (0, T]$ with $u = 0$ on $\Gamma_T$. Show that $u \le \frac{x(1 - x)}{2}$ for all $t$.
:::
