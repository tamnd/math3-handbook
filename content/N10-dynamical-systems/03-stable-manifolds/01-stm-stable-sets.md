---
title: Stable sets of a fixed point
---

A saddle of a map attracts some points and repels others. The Hartman-Grobman theorem says which: near the saddle, a homeomorphism carries the points whose orbits tend to it onto the stable subspace of the derivative. This section names these sets for maps, shows how the global set is assembled from a local piece, and works out an example in which the stable set is a parabola.

## Stable and unstable sets

Throughout the chapter $f$ is a $C^1$ diffeomorphism from an open set $W \subseteq \mathbb{R}^n$ onto an open set, and $p \in W$ is a fixed point of $f$. As for flows (@def:lzn-stable-set), the *stable set* of $p$ is
$$ W^s(p) = \{ x : f^k(x) \text{ is defined for all } k \ge 0 \text{ and } f^k(x) \to p \} , $$
and the *unstable set* $W^u(p)$ is the stable set of $p$ for $f^{-1}$. For a neighbourhood $U$ of $p$, the *local stable set* $W^s_U(p)$ is the set of the points $x \in U$ with $f^k(x) \in U$ for all $k \ge 0$. The *local unstable set* $W^u_U(p)$ is the local stable set of $f^{-1}$.

Both sets are invariant: if $x \in W^s(p)$, then $f(x)$ and, when it is defined, $f^{-1}(x)$ lie in $W^s(p)$. For a hyperbolic linear map $A$, @prop:hgr-splitting says that $W^s(0) = E^s$ and $W^u(0) = E^u$. For a sink, $W^s(p)$ is the basin of attraction and contains a neighbourhood of $p$ (@prop:hgr-sink), and $W^u(p) = \{ p \}$.

The local set is the part that can be studied near $p$, and the global set is assembled from it. Write $f^{-k}(S)$ for the set of the points $x$ such that $f(x), \dots, f^k(x)$ are defined and $f^k(x) \in S$.

::: proposition prop:stm-global (Global from local)
Let $U$ be a neighbourhood of $p$ such that $f^k(x) \to p$ for every $x \in W^s_U(p)$. Then
$$ W^s(p) = \bigcup_{k \ge 0} f^{-k}\big( W^s_U(p) \big) , $$ {#eq:stm-global}
and the union is increasing. The same holds for $W^u(p)$, with $f^k$ in place of $f^{-k}$, when $f^{-k}(x) \to p$ for every $x \in W^u_U(p)$.
:::

::: proof
Let $x \in W^s(p)$. Since $f^k(x) \to p$ and $U$ is a neighbourhood of $p$, there is an $N$ with $f^k(x) \in U$ for all $k \ge N$, so $f^N(x) \in W^s_U(p)$. Conversely, if $f^N(x) \in W^s_U(p)$, then $f^{N + k}(x) \to p$ by the assumption on $U$, so $x \in W^s(p)$. The union is increasing because $f$ maps $W^s_U(p)$ into itself, so $f^{-k}(W^s_U(p)) \subseteq f^{-(k+1)}(W^s_U(p))$. The statement for $W^u(p)$ is the statement for $f^{-1}$.
:::

The assumption on $U$ cannot be dropped: if $U$ contains a second fixed point $q$, then $q \in W^s_U(p)$ but $q \notin W^s(p)$. For a hyperbolic fixed point, @thm:stm-unstable-manifold provides small neighbourhoods $U$ that satisfy it, on which the local sets are graphs. The global sets are then increasing unions of images of a graph. They can bend, fold and come back near $p$, as in @fig:stm-opening, so the global set need not be a graph over anything.

## A stable set that is a parabola

::: proposition prop:stm-parabola (A parabola as a stable set)
The map
$$ f(x, y) = \Big( \frac{x}{2}, \ 2y - \frac74 x^2 \Big) $$ {#eq:stm-parabola-map}
has a saddle at $0$, with the stable set $W^s(0) = \{ (x, y) : y = x^2 \}$ and the unstable set $W^u(0) = \{ (0, y) : y \in \mathbb{R} \}$.
:::

::: proof
The derivative at $0$ is $\operatorname{diag}(\frac12, 2)$, so $0$ is a saddle with $E^s$ the $x$-axis and $E^u$ the $y$-axis. Let $w(x, y) = y - x^2$. Then
$$ w(f(x, y)) = 2y - \frac74 x^2 - \frac14 x^2 = 2 (y - x^2) = 2 \, w(x, y) . $$ {#eq:stm-parabola-doubling}
If $w(x, y) \ne 0$, then $w(f^k(x, y)) = 2^k w(x, y)$ is unbounded, so $f^k(x, y)$ does not tend to $0$. If $w(x, y) = 0$, then $f^k(x, y) = (x/2^k, x^2/4^k) \to 0$. So $W^s(0)$ is the parabola. The inverse map is $f^{-1}(x, y) = (2x, \, \frac12 y + \frac72 x^2)$. Its first coordinate doubles, so a backward orbit can tend to $0$ only if $x = 0$, and on the $y$-axis $f^{-1}(0, y) = (0, y/2)$ tends to $0$.
:::

The function $w$ does more. The map $h(x, y) = (x, \, y - x^2)$ is a diffeomorphism of the plane, and @eq:stm-parabola-doubling says $h \circ f = A \circ h$ with $A = \operatorname{diag}(\frac12, 2)$. So $f$ is conjugate to its linear part on the whole plane, by a smooth map that carries the parabola onto $E^s$. The parabola is tangent to $E^s$ at $0$, as the stable manifold theorem will predict, but it is not $E^s$ (@fig:stm-parabola).

::: figure fig:stm-parabola {fig=n10-stm-parabola width=0.62}
Orbits of $f(x, y) = (x/2, \, 2y - \frac74 x^2)$. The points on the parabola $y = x^2$ (accent) move along it into the saddle at $0$. The points above and below it approach the $y$-axis, the unstable set, and the gap $y - x^2$ doubles at each step.
:::

In this example the stable set is a global smooth curve, given by a formula. In general neither is true. The next three sections prove that the local stable set of a hyperbolic fixed point is a smooth disc tangent to $E^s$. The global set is the union of its preimages, and @sec:stm-homoclinic shows how wild that union can be.

::: check chk:stm-stable-sets
1. For the map of @eq:stm-parabola-map, compute three steps of the orbits of $(2, 4)$ and of $(2, 3)$, and the values of $y - x^2$ along them.
2. Show that the stable set of a sink is open.
3. Let $f(x) = \frac12 x + \frac12 x^3$ on $\mathbb{R}$, a diffeomorphism. Find its fixed points and $W^s(0)$, $W^u(1)$ and $W^u(-1)$.
:::
