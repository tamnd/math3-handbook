---
title: Path-connected sets
---

The intermediate value theorem of N1 (@thm:intermediate-value) says that a continuous function on an interval takes each value between two of its values. In $\mathbb{R}^n$ the interval becomes a set in which each two points can be joined by a curve.

::: definition def:path-connected (Path and path-connected set)
A **path** in a set $A \subseteq \mathbb{R}^n$ is a continuous map $\boldsymbol{\gamma} \colon [0, 1] \to A$. It joins its start $\boldsymbol{\gamma}(0)$ to its end $\boldsymbol{\gamma}(1)$. The set $A$ is **path-connected** if each two points of $A$ are joined by a path in $A$.
:::

::: lean def:path-connected
:::

The segment from $\mathbf{a}$ to $\mathbf{b}$ is the path $\boldsymbol{\gamma}(t) = (1 - t)\mathbf{a} + t\mathbf{b}$, which is continuous by @prop:top-continuity-rules. A set $A$ is a **convex set** if it contains the segment between each two of its points. Convex sets are path-connected. Each ball is convex: if $\mathbf{a}, \mathbf{b} \in B(\mathbf{c}, r)$ and $0 \le t \le 1$, then
$$ \lVert (1 - t)\mathbf{a} + t\mathbf{b} - \mathbf{c} \rVert \le (1 - t)\lVert \mathbf{a} - \mathbf{c} \rVert + t \lVert \mathbf{b} - \mathbf{c} \rVert < r . $$
Boxes, half spaces and $\mathbb{R}^n$ are convex too. The annulus $\{1 < \lVert \mathbf{x} \rVert < 2\}$ in $\mathbb{R}^2$ is not convex, but it is path-connected: go along a ray to the circle of radius $3/2$, then along the circle, then along a ray, as in @fig:top-path-connected (a). For $n \ge 2$ the set $\mathbb{R}^n \setminus \{\mathbf{0}\}$ is path-connected in the same way. For $n = 1$ it is $(-\infty, 0) \cup (0, \infty)$, and it is not, by the next proposition.

::: figure fig:top-path-connected {fig=n2-path-connected width=0.85}
(a) A path-connected set in the plane, an annulus, with a path that joins two of its points around the hole. (b) The set $\{(x, y) : |x| \ge 1\}$ of two closed half planes is not path-connected. A path from a point with $x \le -1$ to a point with $x \ge 1$ must cross the strip $|x| < 1$.
:::

::: proposition prop:path-connected-ivt (Intermediate values on path-connected sets)
Let $A \subseteq \mathbb{R}^n$ be path-connected and let $f \colon A \to \mathbb{R}$ be continuous. If $\mathbf{a}, \mathbf{b} \in A$ and $c$ is a number between $f(\mathbf{a})$ and $f(\mathbf{b})$, then $f(\mathbf{x}) = c$ for some $\mathbf{x} \in A$.
:::

::: proof
Let $\boldsymbol{\gamma}$ be a path in $A$ from $\mathbf{a}$ to $\mathbf{b}$. The function $g = f \circ \boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}$ is continuous by @prop:top-continuity-rules, with $g(0) = f(\mathbf{a})$ and $g(1) = f(\mathbf{b})$. By @thm:intermediate-value there is a $t \in [0, 1]$ with $g(t) = c$. Take $\mathbf{x} = \boldsymbol{\gamma}(t)$.
:::

::: lean prop:path-connected-ivt
:::

The proposition proves that a set is not path-connected. On the set $A = \{(x, y) : |x| \ge 1\}$ of @fig:top-path-connected (b), the function $f(x, y) = x$ takes the values $-1$ and $1$ but not the value 0. So $A$ is not path-connected. In the same way, the set $\{(x, y) : xy \ne 0\}$, the plane with the two axes removed, is not path-connected: $f(x, y) = xy$ takes the values $\pm 1$ but not 0.

::: example ex:top-sphere-antipodal (Temperatures on a circle)
Let $f$ be a continuous function on the unit circle $S^1 \subseteq \mathbb{R}^2$, such as the temperature along the equator. Then there is a point $\mathbf{x}$ with $f(\mathbf{x}) = f(-\mathbf{x})$. Let $g(\mathbf{x}) = f(\mathbf{x}) - f(-\mathbf{x})$. Then $g(-\mathbf{x}) = -g(\mathbf{x})$, so for each point $\mathbf{x}_0$ the values $g(\mathbf{x}_0)$ and $g(-\mathbf{x}_0)$ have opposite signs or are 0. The circle is path-connected, so $g$ has a zero by @prop:path-connected-ivt.
:::

::: remark rem:top-connected (Connected sets)
A set $A$ is [connected]{.idx} if it is not the union of two disjoint nonempty sets, each of them open relative to $A$. Each path-connected set is connected, and for open sets of $\mathbb{R}^n$ the two notions agree (@exr:top-open-connected). Most books on topology start with connectedness, since it uses only open sets. In this book paths are enough.
:::

::: check chk:top-connected
1. Is the set $\{(x, y) : y > x^2\}$ convex? Is it path-connected?
2. Is the set $\{(x, y) : x^2 - y^2 \ne 0\}$ path-connected? Use the function $x^2 - y^2$.
:::
