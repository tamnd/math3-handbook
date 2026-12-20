---
title: Exercises
---

::: exercise exr:asc-equicontinuous-or-not {level=1}
Decide at which points each family is equicontinuous, and whether it is uniformly equicontinuous.

1. The functions $f_n(x) = x^n$ on $[0, \tfrac12]$ for $n \ge 1$.
2. The functions $f_n(x) = \sin(nx)$ on $[0, \pi]$ for $n \ge 1$. Use the values of $f_n$ at $x$, $x \pm \frac{\pi}{2n}$ and $x \pm \frac{\pi}{n}$.
3. The functions $f_n(x) = \arctan(nx)$ on $\mathbb{R}$ for $n \ge 1$.
:::

::: exercise exr:asc-lipschitz-bound {level=1}
1. Show that the functions $f_c(x) = \sqrt{x + c}$ on $[0, \infty)$ for $c \ge 1$ have one Lipschitz constant, and find the least one.
2. Show that $|\sqrt{u} - \sqrt{v}| \le \sqrt{|u - v|}$ for $u, v \ge 0$. Deduce that the functions $\sqrt{x + c}$ on $[0, 1]$ for $c > 0$ form a uniformly equicontinuous family, although they have no common Lipschitz constant.
3. Find a Lipschitz constant for all polynomials $p(x) = \sum_{k = 0}^{d} a_k x^k$ on $[0, 1]$ with $|a_k| \le 1$.
:::

::: exercise exr:asc-sin-nx {level=1}
1. Show that $\int_0^{2\pi} (\sin nx - \sin mx)^2 \, dx = 2\pi$ for integers $n \ne m$ with $n, m \ge 1$.
2. Deduce that $\lVert \sin nx - \sin mx \rVert_\infty \ge 1$ on $[0, 2\pi]$ for $n \ne m$, and that no subsequence of $(\sin nx)$ converges uniformly.
3. Show that the set $\{ \sin nx : n \ge 1 \}$ is closed and bounded in $C[0, 2\pi]$, but not compact.
:::

::: exercise exr:asc-convergent-equicontinuous {level=2}
1. Let $K$ be a compact metric space, and let $f_n \to f$ uniformly in $C(K)$. Show directly that $\{ f_n : n \ge 1 \}$ is uniformly equicontinuous. Take $N$ with $\lVert f_n - f \rVert_\infty < \varepsilon/3$ for $n \ge N$, and treat $f_1, \dots, f_{N-1}$ and $f$ separately.
2. Give a second proof with @thm:asc-arzela-ascoli, using the set $\{ f \} \cup \{ f_n : n \ge 1 \}$.
3. Show that the functions $f_n(x) = \max(0, 1 - n|x - \tfrac1n|)$ on $[0, 1]$ converge to $0$ at each point but not uniformly, and are not equicontinuous at $0$.
:::

::: exercise exr:asc-unit-ball {level=2}
Let $B$ be the closed unit ball of $C[0, 1]$.

1. Let $f_n$ be the tent of height $1$ on $[\frac{1}{n+1}, \frac1n]$, zero outside this interval. Show that $\lVert f_n - f_m \rVert_\infty = 1$ for $n \ne m$. Conclude that $B$ is not compact.
2. Show that $B$ is not equicontinuous at $0$, and find the points where it is equicontinuous.
3. Show that the set of the $f \in B$ with $f(0) = 0$ and $|f(x) - f(y)| \le |x - y|$ is compact.
:::

::: exercise exr:asc-sqrt-solutions {level=2}
Let $y \colon \mathbb{R} \to \mathbb{R}$ be a solution of $y' = \sqrt{|y|}$ with $y(0) = 0$.

1. Show that $y(s) \le y(t)$ for $s \le t$, and that the set $Z = \{ t : y(t) = 0 \}$ is a closed interval that contains $0$.
2. On an interval where $y > 0$, show that $(2\sqrt{y})' = 1$. On an interval where $y < 0$, show that $(2\sqrt{-y})' = -1$.
3. Deduce that $y$ is one of the functions @eq:asc-sqrt-solutions, where $c_1 = -\infty$ or $c_2 = +\infty$ is allowed.
:::

::: exercise exr:asc-euler-compute {level=2 compute=true}
Use the package `examples/N3/peano` or your own program.

1. For $y' = \sqrt{|y|}$ on $[0, 2]$ with $y(0) = 10^{-k}$ and $k = 2, 4, 6, 8, 10, 12$, compute the Euler polygons with $m = 10 \cdot 2^l$ steps for $l = 0, 4, 11$. Compare the end values with the end value $(1 + 10^{-k/2})^2$ of the solution.
2. For a fixed $m$, the end values decrease as $k$ grows. Explain this from the first steps of the polygon.
3. Which solution of $y' = \sqrt{|y|}$, $y(0) = 0$ is the limit of the solutions from $y(0) = 10^{-k}$ as $k \to \infty$?
:::

::: exercise exr:asc-pointwise-uniform {level=2}
Let $K$ be a compact metric space, and let $(f_n)$ be an equicontinuous sequence in $C(K)$.

1. Suppose that $f_n \to f$ at each point of $K$. Show directly from the definition that $f$ is continuous.
2. Show that the hypothesis of equicontinuity in @lem:asc-dense-convergence cannot be dropped, with the tents of @exr:asc-convergent-equicontinuous.
3. Show that the functions $f_n(x) = \arctan(x - n)$ on $\mathbb{R}$ form a uniformly equicontinuous sequence that converges at each point, but not uniformly on $\mathbb{R}$.
4. Suppose that $(f_n)$ is bounded at each point, and that each uniformly convergent subsequence has the same limit $f$. Show that $f_n \to f$ uniformly on $K$.
:::

::: exercise exr:asc-lean {level=2 lean=true}
In Lean with Mathlib, the family $F \colon \iota \to (\beta \to \alpha)$ is uniformly equicontinuous when `UniformEquicontinuous F` holds.

1. State and prove that a family of functions $\mathbb{R} \to \mathbb{R}$ with one Lipschitz constant $K$ is uniformly equicontinuous. Use `LipschitzWith.uniformEquicontinuous`.
2. Apply it to the constant family $n \mapsto \sin$, with `Real.lipschitzWith_sin`.
3. Find the statement of `BoundedContinuousFunction.arzela_ascoli`, and compare its hypotheses with those of @thm:asc-arzela-ascoli.
:::

::: lean exr:asc-lean
:::

::: exercise exr:asc-total-boundedness {level=3}
This exercise gives a second proof that a bounded equicontinuous set $A \subseteq C(K)$ is totally bounded. Let $|f| \le C$ for $f \in A$, and let $\varepsilon > 0$.

1. Take $\delta$ from @thm:asc-uniform-equicontinuity for $\varepsilon$, and a finite $\delta$-net $\{ d_1, \dots, d_p \}$ of $K$. To $f \in A$ assign the integers $j_i = \lfloor f(d_i)/\varepsilon \rfloor$. Show that only finitely many tuples $(j_1, \dots, j_p)$ occur.
2. Show that two functions of $A$ with the same tuple have distance less than $3\varepsilon$.
3. Conclude that $A$ is totally bounded, and that it is relatively compact.
:::

::: exercise exr:asc-tonelli {level=3}
Let $f$, $R$, $M$ and $h$ be as in @thm:asc-peano. For $m \ge 1$ put $\tau = h/m$, and define $y_m$ on $J = [a, a + h]$ by $y_m(t) = y_0$ for $t \le a + \tau$ and
$$ y_m(t) = y_0 + \int_a^{t - \tau} f(s, y_m(s)) \, ds \qquad (a + \tau \le t \le a + h) . $$

1. Show that this defines $y_m$ step by step on the intervals $[a + j\tau, a + (j + 1)\tau]$, with $|y_m(t) - y_0| \le M (t - a)$ and slopes at most $M$.
2. Show that a subsequence of $(y_m)$ converges uniformly on $J$ to a solution of $y' = f(t, y)$, $y(a) = y_0$.
3. Show that for $y' = \sqrt{|y|}$, $y(0) = 0$ each $y_m$ is $0$. Which solution is the limit?
:::

::: exercise exr:asc-volterra-compact {level=3}
Let $(Vf)(x) = \int_0^x f(t) \, dt$ on $C[0, 1]$.

1. Show that $V$ maps the closed unit ball to a set of functions with the Lipschitz constant $1$ and the value $0$ at $0$. Conclude that $V$ is compact.
2. Show that $\lVert V^n \rVert = 1/n!$.
3. Show that $V$ is not of finite rank, and that $V$ is a limit in the operator norm of finite rank operators. Let $L_m g$ be the polygon that agrees with $g$ at the points $j/m$, and compare $L_m V$ with $V$.
:::

::: exercise exr:asc-lp-compact {level=3}
Let $1 \le p < \infty$.

1. Let $A \subseteq \ell^p$ be bounded, and suppose that for each $\varepsilon > 0$ there is an $N$ with $\sum_{n > N} |x_n|^p < \varepsilon^p$ for all $x \in A$. Show that $A$ is totally bounded. Conclude that $A$ is relatively compact.
2. Show the converse: a relatively compact set $A \subseteq \ell^p$ has this property.
3. Decide whether the set of the $x \in \ell^2$ with $\sum_n n x_n^2 \le 1$ is compact in $\ell^2$.
:::

::: exercise exr:asc-no-inverse {level=3}
Let $T$ be the integral operator on $C[0, 1]$ with the kernel $k(x, y) = \min(x, y) - xy$, as in @fig:asc-integral-operator.

1. Show that $u = Tf$ is twice differentiable with $-u'' = f$ and $u(0) = u(1) = 0$. Deduce that $T$ is injective.
2. Compute $T f_n$ for $f_n(x) = \sin(n \pi x)$.
3. Let $g = Tf$. Find functions $g_n = T(f + f_n)$ with $\lVert g_n - g \rVert_\infty \to 0$ while $\lVert (f + f_n) - f \rVert_\infty = 1$. Explain why no bounded map $g \mapsto f$ solves $Tf = g$ on the range of $T$.
:::

::: exercise exr:asc-peano-rn {level=4 source=teschl2012}
Let $f \colon R \to \mathbb{R}^n$ be continuous on $R = [a, a + \alpha] \times \overline{B}(y_0, r)$, where $\overline{B}(y_0, r)$ is the closed ball of $\mathbb{R}^n$, and let $|f| \le M$ on $R$.

1. Define the Euler polygons as in @eq:asc-euler-step with values in $\mathbb{R}^n$, and show that they stay in the ball for $t \le a + h$ with $h = \min(\alpha, r/M)$.
2. Prove that the problem $y' = f(t, y)$, $y(a) = y_0$ has a solution on $[a, a + h]$. Use @thm:asc-arzela-ascoli with values in $\mathbb{R}^n$.
3. Suppose that $f$ is continuous and bounded on $[a, b] \times \mathbb{R}^n$. Show that a solution exists on all of $[a, b]$.
:::

::: exercise exr:asc-compact-range {level=4 source=dieudonne1960}
Let $X$ and $Y$ be compact metric spaces, and let $C(X, Y)$ be the set of continuous maps $X \to Y$ with the distance $d(f, g) = \max_x d_Y(f(x), g(x))$.

1. Show that $C(X, Y)$ is a complete metric space.
2. Show that a set $A \subseteq C(X, Y)$ is relatively compact exactly when it is equicontinuous. Adapt the diagonal argument: a sequence in the compact space $Y$ has a convergent subsequence.
3. Show that the set of the maps $f \colon [0, 1] \to [0, 1]$ with $|f(x) - f(y)| \le |x - y|$ is compact, and that a continuous function on it attains its largest value.
:::
