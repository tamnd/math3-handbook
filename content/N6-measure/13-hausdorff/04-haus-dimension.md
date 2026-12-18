---
title: Hausdorff dimension
---

For the Cantor set, the cover by $C_k$ gives $\mathcal{H}^s_\delta(C) \le (2 \cdot 3^{-s})^k$ with $\delta = 3^{-k}$. @fig:haus-jump draws these bounds against $s$. As $k$ grows they rise to $\infty$ to the left of $\log 2/\log 3$ and fall to $0$ to the right of it. The next theorem shows that every set behaves in this way.

::: figure fig:haus-jump {fig=n6-haus-jump width=0.8}
The bounds $(2 \cdot 3^{-s})^k$ for $\mathcal{H}^s(C)$, against $s \in [0, 1]$, for $k = 1, 2, 4, 8, 16$, cut off at height $3$. All pass through $(s_0, 1)$ with $s_0 = \log 2/\log 3 \approx 0.6309$ (dashed).
:::

::: theorem thm:haus-jump (The jump)
Let $E \subseteq X$ and $0 \le s < t$. If $\mathcal{H}^s(E) < \infty$, then $\mathcal{H}^t(E) = 0$. So if $\mathcal{H}^t(E) > 0$, then $\mathcal{H}^s(E) = \infty$.
:::

::: proof
For a δ-cover $\{U_j\}$ of $E$, $\sum_j (\operatorname{diam} U_j)^t \le \delta^{t - s} \sum_j (\operatorname{diam} U_j)^s$. So $\mathcal{H}^t_\delta(E) \le \delta^{t - s} \mathcal{H}^s_\delta(E) \le \delta^{t - s} \mathcal{H}^s(E)$, which tends to $0$ with $\delta$.
:::

So $s \mapsto \mathcal{H}^s(E)$ is $\infty$ up to some point and $0$ after it. Only at that point can it take a value in $(0, \infty)$.

::: definition def:haus-dimension (Hausdorff dimension)
The **Hausdorff dimension** of $E \subseteq X$ is
$$ \dim_H E = \sup\{ s \ge 0 : \mathcal{H}^s(E) = \infty \} = \inf\{ s \ge 0 : \mathcal{H}^s(E) = 0 \} , $$
with $\sup \varnothing = 0$ and $\inf \varnothing = \infty$.
:::

The two formulas agree by @thm:haus-jump. At $s = \dim_H E$ itself, $\mathcal{H}^s(E)$ can be $0$, $\infty$ or a number in between. If $0 < \mathcal{H}^s(E) < \infty$, then $\dim_H E = s$.

::: proposition prop:haus-countable-stability
Let $E, F, E_1, E_2, \dots \subseteq X$.

1. If $E \subseteq F$, then $\dim_H E \le \dim_H F$.
2. $\dim_H \bigcup_i E_i = \sup_i \dim_H E_i$.
3. A countable set has Hausdorff dimension $0$.
4. If $f : E \to Y$ is Lipschitz with constant $L$, then $\dim_H f(E) \le \dim_H E$.
:::

::: proof
(1) $\mathcal{H}^s$ is monotone. (2) The inequality $\ge$ follows from (1). If $s > \sup_i \dim_H E_i$, then $\mathcal{H}^s(E_i) = 0$ for each $i$, so $\mathcal{H}^s(\bigcup_i E_i) \le \sum_i \mathcal{H}^s(E_i) = 0$. (3) A point has $\mathcal{H}^0 = 1$ and so dimension $0$; use (2). (4) If $s > \dim_H E$, then $\mathcal{H}^s(f(E)) \le L^s \mathcal{H}^s(E) = 0$ by @prop:haus-lipschitz.
:::

::: example ex:haus-dimension-examples
1. In $\mathbb{R}^n$, $\dim_H E \le n$ for every $E$. Indeed $\mathbb{R}^n$ is a countable union of unit cubes, each with $\mathcal{H}^n = \kappa_n < \infty$ (@prop:haus-lebesgue-line), so $\mathcal{H}^t(\mathbb{R}^n) = 0$ for $t > n$. A nonempty open set contains a cube $Q'$ with $\mathcal{H}^n(Q') = \kappa_n m_n(Q') > 0$, so its dimension is $n$.
2. Let $\gamma : [a, b] \to \mathbb{R}^n$ have a continuous derivative and not be constant. By the mean value inequality, $\gamma$ is Lipschitz, so $\dim_H \gamma([a, b]) \le 1$. Take a unit vector $v$ with $t \mapsto \gamma(t) \cdot v$ not constant. The map $p(x) = x \cdot v$ is Lipschitz with $L = 1$, and $p(\gamma([a, b]))$ is an interval of positive length. So $0 < m(p(\gamma([a,b]))) \le \mathcal{H}^1(\gamma([a, b]))$, and the curve has dimension $1$.
3. The sets $\mathbb{Q}$, $\mathbb{Q}^n$ and the algebraic numbers are countable, so they have dimension $0$.
:::

::: check chk:haus-dimension
1. If $\mathcal{H}^1(E) = 5$, what are $\mathcal{H}^{1/2}(E)$, $\mathcal{H}^2(E)$ and $\dim_H E$?
2. Find $\dim_H \big( ([0, 1] \times \{0\}) \cup \mathbb{Q}^2 \big)$ in $\mathbb{R}^2$.
3. Give a Lipschitz map that lowers the dimension of the unit square.
:::
