---
title: Transversals
---

The plane enters the theory through one fact: an orbit that crosses a segment twice cuts the plane in two, and it cannot cross back. This section proves that fact with the Jordan curve theorem. The tool is a short segment that the field crosses everywhere in the same direction.

## Segments that the field crosses

::: definition def:pbt-transversal (Transversal)
Let $\mathbf{p} \in W$ and let $\mathbf{v} \in \mathbb{R}^2$ be a unit vector. The open segment $L = \{ \mathbf{p} + s \mathbf{v} : a < s < b \}$ with $a < b$ is a **transversal** if its closure $\bar L$ lies in $W$ and $\mathbf{f}(\mathbf{x})$ is not parallel to $\mathbf{v}$ at any $\mathbf{x} \in \bar L$. In particular $\mathbf{f}$ has no zero on $\bar L$.
:::

::: lean def:pbt-transversal
:::

Let $\mathbf{n}$ be a unit normal of $\mathbf{v}$. The function $\mathbf{n} \cdot \mathbf{f}$ is continuous and has no zero on the segment $\bar L$, which is connected, so it has one sign there. We choose $\mathbf{n}$ with $\mathbf{n} \cdot \mathbf{f} > 0$ on $\bar L$, and call the open half plane $\{ \mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) > 0 \}$ the *plus side* of $L$ and the other one the *minus side*. Along a solution, $\frac{d}{dt} \, \mathbf{n} \cdot (\mathbf{x}(t) - \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\mathbf{x}(t))$, which is positive when $\mathbf{x}(t) \in \bar L$. So every orbit that meets $L$ crosses it from the minus side to the plus side.

Each point $\mathbf{z}$ that is not an equilibrium lies on a transversal. Take $\mathbf{n} = \mathbf{f}(\mathbf{z}) / \lVert \mathbf{f}(\mathbf{z}) \rVert$ and $\mathbf{v}$ perpendicular to it. Then $\mathbf{n} \cdot \mathbf{f}(\mathbf{z}) > 0$, and by continuity $\mathbf{n} \cdot \mathbf{f} > 0$ on the closed segment $\{ \mathbf{z} + s \mathbf{v} : |s| \le \delta \}$ for a small $\delta > 0$.

## Flow boxes

Near a point of a transversal the flow looks like a family of parallel lines, all crossing $L$ in the same direction.

::: lemma lem:pbt-flow-box (Flow box)
Let $L = \{ \mathbf{p} + s \mathbf{v} : a < s < b \}$ be a transversal and $a < s_0 < b$. The map $\Psi(s, u) = \varphi_u(\mathbf{p} + s \mathbf{v})$ is a diffeomorphism of class $C^1$ from a rectangle $R = (s_0 - \delta, s_0 + \delta) \times (-\delta, \delta)$ onto an open neighbourhood $U$ of $\mathbf{q}_0 = \mathbf{p} + s_0 \mathbf{v}$, for each small enough $\delta > 0$. It maps the segment $u = 0$ of $R$ into $L$ and the half $u > 0$ of $R$ into the plus side of $L$. It maps the vertical lines of $R$ onto pieces of orbits, run in the direction of increasing $u$. Moreover:

1. The times at which a solution meets $L$ are isolated: each such time has a neighbourhood that contains no other.
2. If $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}_0$ for times $t_k \to \infty$, there are times $t_k' \to \infty$ with $\varphi_{t_k'}(\boldsymbol{\xi}) \in L$ and $\varphi_{t_k'}(\boldsymbol{\xi}) \to \mathbf{q}_0$.
:::

::: proof
The flow is of class $C^1$ on its open domain (@thm:dep-differentiable), so $\Psi$ is of class $C^1$ near $(s_0, 0)$. Its partial derivatives at $(s_0, 0)$ are $\partial_s \Psi = \mathbf{v}$ and $\partial_u \Psi = \mathbf{f}(\mathbf{q}_0)$, which are linearly independent since $L$ is a transversal. The inverse function theorem (@thm:inverse-function) gives a neighbourhood of $(s_0, 0)$, which contains a small rectangle $R$, on which $\Psi$ is a diffeomorphism onto an open set. We also take $\delta$ so small that $\Psi(s, u)$ lies on the plus side of $L$ exactly when $u > 0$; this holds since $\frac{\partial}{\partial u} \mathbf{n} \cdot (\Psi(s, u) - \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\Psi(s, u)) > 0$ near $(s_0, 0)$ and the function vanishes at $u = 0$. The statements about the lines hold by the definition of $\Psi$ and the flow property.

For 1, let $\varphi_{t_0}(\boldsymbol{\xi}) \in L$. The function $g(t) = \mathbf{n} \cdot (\varphi_t(\boldsymbol{\xi}) - \mathbf{p})$ vanishes at $t_0$ and $g'(t_0) = \mathbf{n} \cdot \mathbf{f}(\varphi_{t_0}(\boldsymbol{\xi})) > 0$. So $g \ne 0$ on a punctured neighbourhood of $t_0$, and no other crossing of the line through $L$ occurs there.

For 2, $\mathbf{x}_k = \varphi_{t_k}(\boldsymbol{\xi})$ lies in $U$ for large $k$. Write $\mathbf{x}_k = \Psi(s_k, u_k)$, with $(s_k, u_k) \to (s_0, 0)$ since $\Psi^{-1}$ is continuous. Then $\varphi_{-u_k}(\mathbf{x}_k) = \mathbf{p} + s_k \mathbf{v} \in L$, and we take $t_k' = t_k - u_k$.
:::

@fig:pbt-transversal shows a flow box of the van der Pol system and the crossings of one orbit with a transversal. The crossings in panel (b) move outwards in order, and the next section proves that this always happens.

::: figure fig:pbt-transversal {fig=n4-pbt-transversal panels=2 width=1.0}
Transversals of the van der Pol system @eq:pbt-van-der-pol with $\mu = 0.2$. (a) A flow box at $\mathbf{z} = (1, 1)$: the segment $L$ (accent) is perpendicular to $\mathbf{f}(\mathbf{z}) = (1, -1)$, and the field (arrows) and the nearby orbits cross it in the same direction. (b) The orbit from $(0.3, 0)$ crosses the positive $x$ axis at $\mathbf{q}_1, \mathbf{q}_2, \dots$ with $x = 0.548, 0.941, 1.409, 1.759$, in increasing order.
:::

## Crossings are monotone

A transversal $L$ is ordered by its parameter $s$. We say that $\mathbf{q}_2$ lies *between* $\mathbf{q}_1$ and $\mathbf{q}_3$ on $L$ if its parameter lies strictly between theirs. Two times at which a solution meets $L$ are *consecutive* if the solution does not meet $L$ between them.

::: theorem thm:pbt-monotone (Monotone crossings)
Let a solution $\mathbf{x}(t)$ meet a transversal $L$ at the consecutive times $t_1 < t_2 < t_3$, at the points $\mathbf{q}_i = \mathbf{x}(t_i)$. Then either $\mathbf{q}_1 = \mathbf{q}_2 = \mathbf{q}_3$, and the solution is periodic, or $\mathbf{q}_2$ lies between $\mathbf{q}_1$ and $\mathbf{q}_3$ on $L$.
:::

::: proof
If $\mathbf{q}_1 = \mathbf{q}_2$, the solution is periodic and $t_2 - t_1$ is a multiple of its period $T$. The time $t_1 + T$ is a crossing in $(t_1, t_2]$, so it is $t_2$. In the same way $t_3 = t_2 + T$, and $\mathbf{q}_3 = \mathbf{q}_2$.

Let $\mathbf{q}_1 \ne \mathbf{q}_2$, with the parameters $s_1 < s_2$; the case $s_1 > s_2$ is the same with $\mathbf{v}$ replaced by $-\mathbf{v}$. The arc $\mathbf{x}([t_1, t_2])$ has no double point. If $\mathbf{x}(\sigma) = \mathbf{x}(\sigma')$ with $t_1 \le \sigma < \sigma' \le t_2$, the solution would be periodic with a period $T \le t_2 - t_1$, and as above $t_2 = t_1 + T$ and $\mathbf{q}_2 = \mathbf{q}_1$. The arc meets $\bar L$ only at its ends, since the times are consecutive. So the arc together with the segment $[\mathbf{q}_1, \mathbf{q}_2]$ of $L$ is a simple closed curve $C$, as in @fig:pbt-jordan. By the Jordan curve theorem (@thm:jordan-curve), $\mathbb{R}^2 \setminus C$ consists of two open connected sets, and $C$ is the boundary of each.

*The two sides of the segment.* Let $\mathbf{m}$ be a point of the open segment $(\mathbf{q}_1, \mathbf{q}_2)$, and let $B$ be a disc about $\mathbf{m}$ that does not meet the compact arc. Then $B \setminus C$ is the union of two open half discs, one on each side of $L$, and each lies in one component. Both components meet $B$, since $\mathbf{m}$ lies on the boundary of each. So the two half discs lie in different components. Half discs about nearby points of the segment overlap, so the component that contains the plus half disc is the same for all $\mathbf{m}$. Call it $D$, and call the other component $E$.

*Near the ends.* Take a flow box $\Psi$ of @lem:pbt-flow-box at $\mathbf{q}_2$, so small that $s_1 < s_2 - \delta$ and that the arc $\mathbf{x}([t_1, t_2 - \delta])$ does not meet $U$. In the coordinates $(s, u)$ the curve $C$ meets the box in the vertical piece $\{ s = s_2, u \le 0 \}$, which is the end of the arc, and in the horizontal piece $\{ u = 0, s \le s_2 \}$. The rest of the box is the open quadrant $\{ s < s_2, u < 0 \}$ and a connected set that contains the plus side of the segment, so it lies in $D$. This set contains $\{ s = s_2, u > 0 \}$, so $\mathbf{x}(t) \in D$ for $t$ slightly larger than $t_2$. In the same way, at $\mathbf{q}_1$ the curve $C$ meets a small box in $\{ s = s_1, u \ge 0 \}$ and $\{ u = 0, s \ge s_1 \}$. The open quadrant $\{ s > s_1, u > 0 \}$ lies in $D$, and the rest of the box, which contains the minus side of the segment, lies in $E$. In particular the points of $L$ with a parameter slightly below $s_1$ lie in $E$, and so does $\mathbf{x}(t)$ for $t$ slightly below $t_1$.

*The solution stays in $D$.* Suppose $\mathbf{x}(t) \notin D$ for some $t > t_2$, and let $t^*$ be the smallest time after $t_2$ with $\mathbf{x}(t^*) \in C$. It exists since $\mathbf{x}(t) \in D$ for $t$ slightly larger than $t_2$ and $D$ is open with boundary $C$. If $\mathbf{x}(t^*)$ lies on the arc, then $\mathbf{x}(t^*) = \mathbf{x}(\sigma)$ with $\sigma \in [t_1, t_2]$, and $\mathbf{x}(t^* - r) = \mathbf{x}(\sigma - r)$ for all $r$. For small $r > 0$ the left side is not on $C$, so $\sigma - r \notin [t_1, t_2]$, and $\sigma = t_1$. So in all cases $\mathbf{x}(t^*)$ lies on the segment $[\mathbf{q}_1, \mathbf{q}_2]$, and it is not $\mathbf{q}_2$, which lies on the arc with $\sigma = t_2$. Shortly before $t^*$ the solution is on the minus side of $L$. If $\mathbf{x}(t^*)$ lies in the open segment, the points on its minus side near it are in $E$. If $\mathbf{x}(t^*) = \mathbf{q}_1$, then $\mathbf{x}(t^* - r) = \mathbf{x}(t_1 - r) \in E$ for small $r > 0$. Both contradict $\mathbf{x}(t) \in D$ for $t_2 < t < t^*$. So $\mathbf{x}(t) \in D$ for all $t > t_2$.

*The third crossing.* The point $\mathbf{q}_3$ lies in $D \cap L$. The set $L \setminus [\mathbf{q}_1, \mathbf{q}_2]$ consists of the two open intervals with the parameters $s < s_1$ and $s > s_2$. Each is connected and does not meet $C$, so it lies in one component. The first contains points of $E$, so it lies in $E$. Hence $s_3 > s_2$.
:::

::: figure fig:pbt-jordan {fig=n4-pbt-jordan width=0.7}
The proof of @thm:pbt-monotone for the van der Pol system with $\mu = 0.3$ and the transversal $L$ on the positive $x$ axis. The arc from $\mathbf{q}_1$ to $\mathbf{q}_2$ and the segment $[\mathbf{q}_1, \mathbf{q}_2]$ form the closed curve $C$. The inside $E$ of $C$ is shaded. The field crosses the segment downward, out of $E$ into the outer component $D$, so the orbit after $\mathbf{q}_2$ stays in $D$, and the next crossing $\mathbf{q}_3$ lies beyond $\mathbf{q}_2$.
:::

The order of the crossing times and the order on $L$ agree in this sense: the crossing points of a solution that is not periodic form a strictly monotone sequence on $L$. A periodic orbit meets $L$ in one point only, since its crossing points repeat with the period and are monotone.

::: proposition prop:pbt-one-crossing (Limit sets meet a transversal once)
Let $L$ be a transversal.

1. A periodic orbit meets $L$ in at most one point.
2. If the solution of $\boldsymbol{\xi}$ exists for $t \ge 0$, then $\omega(\boldsymbol{\xi})$ meets $L$ in at most one point.
:::

::: proof
1. Let the periodic solution meet $L$. The crossing times form a set that is invariant under the shift by the period $T$. It is discrete by @lem:pbt-flow-box, so a period contains finitely many of them, and the crossing points repeat with period $T$. By @thm:pbt-monotone the sequence of crossing points is monotone or constant. A monotone sequence that repeats is constant.

2. Let $\mathbf{y}_1 \ne \mathbf{y}_2$ be points of $\omega(\boldsymbol{\xi}) \cap L$. By @lem:pbt-flow-box the solution meets $L$ at arbitrarily late times near $\mathbf{y}_1$ and near $\mathbf{y}_2$. The crossing times are isolated, so they form an increasing sequence $t_1 < t_2 < \cdots$ with $t_k \to \infty$. By @thm:pbt-monotone the parameters $s_k$ of the crossing points are monotone, so they converge in $[a, b]$, and every subsequence has the same limit. But one subsequence of the crossing points tends to $\mathbf{y}_1$ and another to $\mathbf{y}_2$, a contradiction.
:::

::: check chk:pbt-transversals
1. Is the segment $\{ (s, 0) : 0 < s < 2 \}$ a transversal for $x' = y$, $y' = -x + y$? For $x' = x$, $y' = y$?
2. Through which points of the plane is there no transversal?
3. In the proof of @thm:pbt-monotone, why does the solution not meet the arc again after $t_2$?
:::
