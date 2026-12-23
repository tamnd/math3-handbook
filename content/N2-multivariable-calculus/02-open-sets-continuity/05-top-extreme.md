---
title: Extreme values and uniform continuity
---

The extreme value theorem of N1 (@thm:extreme-value) says that a continuous function on a closed bounded interval has a largest and a smallest value. In $\mathbb{R}^n$ the closed bounded interval becomes a compact set, and the proof goes through sequences in the same way.

::: theorem thm:extreme-value-rn (Extreme value theorem in $\mathbb{R}^n$)
Let $K \subseteq \mathbb{R}^n$ be compact and not empty, and let $f \colon K \to \mathbb{R}$ be continuous. Then there are points $\mathbf{p}, \mathbf{q} \in K$ with $f(\mathbf{p}) \le f(\mathbf{x}) \le f(\mathbf{q})$ for all $\mathbf{x} \in K$.
:::

::: proof
First, $f$ is bounded above on $K$. If not, there are points $\mathbf{x}_k \in K$ with $f(\mathbf{x}_k) > k$. Since $K$ is compact, a subsequence $\mathbf{x}_{k_j}$ converges to some $\mathbf{x} \in K$. By continuity $f(\mathbf{x}_{k_j}) \to f(\mathbf{x})$, but $f(\mathbf{x}_{k_j}) > k_j \to \infty$, a contradiction.

Let $M = \sup_{K} f$. For each $k$ there is an $\mathbf{x}_k \in K$ with $f(\mathbf{x}_k) > M - 1/k$. A subsequence converges to some $\mathbf{q} \in K$, and then $f(\mathbf{q}) = \lim f(\mathbf{x}_{k_j}) \ge M$. So $f(\mathbf{q}) = M$. Apply this to $-f$ to get $\mathbf{p}$.
:::

::: lean thm:extreme-value-rn
:::

::: example ex:top-extreme-sphere (Extreme values on the unit sphere)
Let $S = \{\mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} \rVert = 1\}$, the unit sphere. It is closed by @prop:top-preimages and bounded, so it is compact by @thm:heine-borel. Each continuous $f \colon S \to \mathbb{R}$ has a largest and a smallest value on $S$. The closed unit ball $\overline{B}(\mathbf{0}, 1)$ is compact too. So for an $m \times n$ matrix $A$, the function $\mathbf{x} \mapsto \lVert A\mathbf{x} \rVert$ has a largest value on it. This value is the operator norm $\lVert A \rVert$ of Chapter 1, and the theorem shows that the supremum in its definition is attained.

@exr:rn-norms-compact of Chapter 1 uses the sphere in the same way: a norm $\nu$ is continuous, so it has a smallest value on $S$, and this value is positive. This gives a second proof that all norms on $\mathbb{R}^n$ are equivalent (@thm:norms-equivalent).
:::

The two conditions in @thm:extreme-value-rn are both needed. @fig:top-compact-not shows what goes wrong without one of them.

::: figure fig:top-compact-not {fig=n2-compact-not width=0.9}
Two continuous functions with no largest value. (a) On the closed strip $\{(x, y) : x \ge 0, \ 0 \le y \le 1\}$, which is not bounded, the function $x / (1 + x)$ takes the values $1/2, 2/3, 3/4, 4/5$ at the marked points. Its values come close to 1 far to the right, but never reach 1. (b) On the open unit disc, which is not closed, the function $f(x, y) = x$ takes values close to 1 near the point $(1, 0)$ of the boundary, but that point is not in the disc.
:::

## Uniform continuity

The definition of uniform continuity in N1 (@def:uniformly-continuous) carries over with norms. A function $\mathbf{f} \colon D \to \mathbb{R}^m$ is uniformly continuous on $D$ if for each $\varepsilon > 0$ there is one $\delta > 0$ such that $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert < \varepsilon$ for all $\mathbf{x}, \mathbf{y} \in D$ with $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$. The difference from continuity is that $\delta$ depends on $\varepsilon$ but not on the point. Linear maps are uniformly continuous, since $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} - \mathbf{y} \rVert$.

::: theorem thm:uniform-continuity-rn (Heine-Cantor theorem in $\mathbb{R}^n$)
A continuous function $\mathbf{f} \colon K \to \mathbb{R}^m$ on a compact set $K \subseteq \mathbb{R}^n$ is uniformly continuous on $K$.
:::

::: proof
Suppose not. Then there is an $\varepsilon > 0$ such that for each $k$ there are points $\mathbf{x}_k, \mathbf{y}_k \in K$ with $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert < 1/k$ and $\lVert \mathbf{f}(\mathbf{x}_k) - \mathbf{f}(\mathbf{y}_k) \rVert \ge \varepsilon$. A subsequence $\mathbf{x}_{k_j}$ converges to some $\mathbf{a} \in K$. Then $\mathbf{y}_{k_j} \to \mathbf{a}$ too, since $\lVert \mathbf{y}_{k_j} - \mathbf{a} \rVert \le 1/k_j + \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert$. By continuity at $\mathbf{a}$, both $\mathbf{f}(\mathbf{x}_{k_j})$ and $\mathbf{f}(\mathbf{y}_{k_j})$ tend to $\mathbf{f}(\mathbf{a})$, so their distance tends to 0. This contradicts the bound $\ge \varepsilon$.
:::

::: lean thm:uniform-continuity-rn
:::

This is the same proof as for @thm:heine-cantor in N1. The theorem is used in Chapter 10 to prove that continuous functions on a closed box are integrable.

::: example ex:top-xy-not-uniform (A continuous function that is not uniformly continuous)
Let $f(x, y) = xy$ on $\mathbb{R}^2$. It is continuous, as a polynomial. Take $\mathbf{x}_k = (k, 0)$ and $\mathbf{y}_k = (k, 1/k)$. Then $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert = 1/k \to 0$, but $f(\mathbf{y}_k) - f(\mathbf{x}_k) = 1$ for each $k$. So no $\delta$ works for $\varepsilon = 1$, and $f$ is not uniformly continuous on $\mathbb{R}^2$. On each closed ball $\overline{B}(\mathbf{0}, R)$ it is uniformly continuous, by @thm:uniform-continuity-rn.
:::

::: check chk:top-extreme
1. Does $f(x, y) = x^2 + y^2$ have a largest value on the closed square $[0, 1]^2$? On the open square $(0, 1)^2$?
2. Is $f(x, y) = \sin(x + y)$ uniformly continuous on $\mathbb{R}^2$? Use $|\sin s - \sin t| \le |s - t|$.
:::
