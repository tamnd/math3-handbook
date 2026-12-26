---
title: Path-connected sets
---

A set looks connected when we can walk from each of its points to each other point without leaving it. This section makes the walk a continuous map, and compares the result with connectedness.

## Paths

::: definition def:mcon-path (Path)
A **path** in a metric space $X$ is a continuous map $\gamma \colon [0, 1] \to X$. It joins its start $\gamma(0)$ to its end $\gamma(1)$.
:::

::: lean def:mcon-path
:::

::: definition def:mcon-path-connected (Path-connected space)
A metric space $X$ is **path-connected** when any two of its points are joined by a path in $X$. A subset is path-connected when it is so with the subspace metric.
:::

::: lean def:mcon-path-connected
:::

We can reverse paths and put them one after the other. If $\gamma$ joins $x$ to $y$, then $t \mapsto \gamma(1 - t)$ joins $y$ to $x$. If $\delta$ joins $y$ to $z$, the map
$$ (\gamma \ast \delta)(t) = \begin{cases} \gamma(2t) , & 0 \le t \le \tfrac12 , \\ \delta(2t - 1) , & \tfrac12 \le t \le 1 , \end{cases} $$
joins $x$ to $z$. It is continuous on the two closed halves, and the two formulas agree at $t = \tfrac12$, so it is continuous by @exr:mcont-pasting. So "a path joins $x$ to $y$" is an equivalence relation, and its classes are the [path components]{.idx} of $X$.

Each segment of $\mathbb{R}^n$ is a path, so each ball of $\mathbb{R}^n$ is path-connected, and so is $\mathbb{R}^n$. The circle is path-connected: two points $(\cos s, \sin s)$ and $(\cos t, \sin t)$ are joined by $u \mapsto (\cos((1-u)s + ut), \sin((1-u)s + ut))$. A continuous image of a path-connected space is path-connected, since $f \circ \gamma$ is a path when $\gamma$ is one.

::: theorem thm:mcon-path-connected (Path-connected spaces are connected)
Each path-connected metric space is connected.
:::

::: proof
Let $X$ be path-connected and not empty, and fix $p \in X$. For each $x \in X$ choose a path $\gamma_x$ from $p$ to $x$. Its image $\gamma_x([0, 1])$ is connected by @thm:mcon-intervals and @thm:mcon-image, and it contains $p$ and $x$. So $X$ is the union of these images, which have the common point $p$, and it is connected by @prop:mcon-unions.
:::

::: lean thm:mcon-path-connected
:::

## The topologist's sine curve

The converse of @thm:mcon-path-connected fails. The standard example uses the graph of $\sin(1/x)$, which swings between $-1$ and $1$ faster and faster as $x \to 0$ (@fig:mcon-sine-curve).

::: proposition prop:mcon-sine-curve (The topologist's sine curve)
Let $G = \{ (x, \sin(1/x)) : 0 < x \le 1 \}$ and $J = \{ 0 \} \times [-1, 1]$ in $\mathbb{R}^2$. The **topologist's sine curve** $S = G \cup J$ is connected and not path-connected. No path in $S$ joins a point of $J$ to a point of $G$.
:::

::: proof
*Connected.* The graph $G$ is connected by @ex:mcon-images. Each point $(0, y)$ of $J$ is a limit of points of $G$. Take $\theta \in [-\pi/2, \pi/2]$ with $\sin \theta = y$, and $x_k = 1/(\theta + 2\pi k)$ for $k \ge 1$. Then $(x_k, \sin(1/x_k)) = (x_k, y) \to (0, y)$. So $G \subseteq S \subseteq \overline{G}$, and $S$ is connected by @prop:mcon-closure.

*Not path-connected.* Suppose that $\gamma = (x, y) \colon [0, 1] \to S$ is a path with $\gamma(0) \in J$ and $\gamma(1) \in G$. The set $\gamma^{-1}(J)$ is closed, since $J$ is closed and $\gamma$ is continuous. So it contains its supremum $t_0$, and $t_0 < 1$. For $t > t_0$ the point $\gamma(t)$ lies in $G$, so $x(t) > 0$, while $x(t_0) = 0$.

Since $\gamma$ is continuous at $t_0$, there is a $\delta > 0$ such that $\lVert \gamma(t) - \gamma(t_0) \rVert < 1$ for $t \in [t_0, t_1]$, where $t_1 = \min(t_0 + \delta, 1)$. Then $x(t_1) > 0$. For a large $k$ the two numbers
$$ a = \frac{1}{\pi/2 + 2\pi k} , \qquad b = \frac{1}{3\pi/2 + 2\pi k} $$
lie in $(0, x(t_1))$. By @thm:intermediate-value for $x$ on $[t_0, t_1]$ there are times $s, s'$ in this interval with $x(s) = a$ and $x(s') = b$. The points $\gamma(s)$ and $\gamma(s')$ lie in $G$, so $y(s) = \sin(1/a) = 1$ and $y(s') = \sin(1/b) = -1$. Then
$$ 2 = \lvert y(s) - y(s') \rvert \le \lvert y(s) - y(t_0) \rvert + \lvert y(t_0) - y(s') \rvert < 1 + 1 , $$
which is false. So no such path exists.
:::

::: figure fig:mcon-sine-curve {fig=n3-mcon-sine-curve width=0.8}
The topologist's sine curve. The graph of $\sin(1/x)$ for $0 < x \le 1$ swings between $-1$ and $1$ ever faster near the $y$-axis. The segment $J$ on the axis lies in the closure of the graph. The set is connected, but no path goes from the segment to the graph.
:::

The proof shows more. The path components of $S$ are $G$ and $J$, since each of them is path-connected. So a connected set can have two path components, and the path components need not be closed: $G$ is not.

## Open sets of $\mathbb{R}^n$

For open sets of $\mathbb{R}^n$ the two notions agree, and the paths have a simple form, as in @fig:mcon-open-path. A [polygonal path]{.idx} is a path made of finitely many segments, one after the other.

::: theorem thm:mcon-open-path-connected (Open connected sets of $\mathbb{R}^n$) {lean="none: this library has only that U is path-connected, not the polygonal path"}
Let $U \subseteq \mathbb{R}^n$ be open and connected. Then any two points of $U$ are joined by a polygonal path in $U$. In particular, $U$ is path-connected.
:::

::: proof
Assume that $U$ is not empty, and fix $p \in U$. Let $W$ be the set of points of $U$ that are joined to $p$ by a polygonal path in $U$. Then $p \in W$. Let $q \in U$, and take $r > 0$ with $B(q, r) \subseteq U$. For each $z \in B(q, r)$, the segment from $q$ to $z$ lies in $B(q, r)$, as @sec:mcon-images showed.

*$W$ is open.* If $q \in W$, then each $z \in B(q, r)$ is joined to $p$ by a polygonal path to $q$ followed by the segment from $q$ to $z$. So $B(q, r) \subseteq W$.

*$U \setminus W$ is open.* If $q \notin W$ and some $z \in B(q, r)$ were in $W$, then a polygonal path from $p$ to $z$ followed by the segment from $z$ to $q$ would put $q$ in $W$. So $B(q, r) \subseteq U \setminus W$.

So $W$ is open and closed in $U$, and not empty. Since $U$ is connected, $W = U$ by @prop:mcon-two-values.
:::

::: figure fig:mcon-open-path {fig=n3-mcon-open-path width=0.5}
An open connected set $U$ in the shape of the letter C, and a polygonal path in it from $a$ to $b$. Each corner has a small disc about it inside $U$, as in the proof of @thm:mcon-open-path-connected.
:::

The theorem needs $U$ to be open. The topologist's sine curve is connected and closed, and it is not path-connected. In the other direction the theorem is a tool: to show that an open set of $\mathbb{R}^n$ is connected, it is enough to join its points by paths.

Complex analysis calls an open connected set a [domain]{.idx}. N5 integrates along polygonal paths in domains of the complex plane.

::: check chk:mcon-paths
1. Show that the plane without the closed ray $\{ (x, 0) : x \ge 0 \}$ is path-connected.
2. Is the set $\mathbb{Q}^2$ path-connected? Is the set $(\mathbb{Q} \times \mathbb{R}) \cup (\mathbb{R} \times \mathbb{Q})$ path-connected?
3. In the proof of @prop:mcon-sine-curve, why is $\gamma(t_0)$ a point of $J$?
:::

## Path-connected sets in R^n {#sec:mcon-link-n2 link=N2}

N2, Chapter 2 took the other order. It defined paths and [[path-connected]] sets of $\mathbb{R}^n$ first (@def:path-connected), and proved the intermediate value theorem on them (@prop:path-connected-ivt) by composing with a path and using N1. Connected sets appeared only in a remark (@rem:top-connected). @exr:top-open-connected was the proof of @thm:mcon-open-path-connected, and @exr:top-sine-curve was the topologist's sine curve.

The order of this chapter fits metric spaces better. Connectedness uses only the open sets, so it is a topological property and it applies in spaces with no segments, such as $\mathbb{Q}_p$. The intermediate value theorem then needs no paths (@cor:mcon-ivt). A [[convex-set]] of N2 contains the segment between any two of its points, so it is path-connected, and so it is connected. Each ball of $\mathbb{R}^n$ is such a set, and this was the step of @thm:mcon-open-path-connected that used the segment from the centre.
