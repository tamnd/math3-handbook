---
title: A twist
---

Let $S^1 = \mathbb{R}/\mathbb{Z}$, and let $A = S^1 \times [0, 1]$ be the annulus. We put it into the plane by $(\theta, t) \mapsto (t + 1)e^{2\pi i\theta}$, so $t = 0$ is the inner circle. The map
$$ T \colon A \to A, \qquad T(\theta, t) = (\theta + t,\ t) $$ {#eq:mcgs-model-twist}
is a homeomorphism. It fixes each point with $t = 0$, and also each point with $t = 1$, because $\theta + 1 = \theta$ in $S^1$. The segment $\{ \theta \} \times [0, 1]$ goes to a spiral. From the inner circle outwards the angle grows, so the spiral turns left. If you walk along it from the outside to the inside, you also turn left: the angle falls while you walk towards the centre. So "turn left" describes $T$, and it does not matter from which side you come.

::: example ex:mcgs-winding (Nothing undoes the twist)
Suppose that a continuous family of maps $f_s \colon A \to A$ leads from $f_0 = \mathrm{id}$ to $f_1 = T$, and that each $f_s$ fixes all boundary points. Follow the segment $\{ 0 \} \times [0, 1]$. Its image under $f_s$ is a path from $(0, 0)$ to $(0, 1)$. Along such a path the angle grows by an integer $n_s$. This integer depends continuously on $s$, so it is constant. But $n_0 = 0$ and $n_1 = 1$, a contradiction.

If the points of the outer circle may move, the family $f_s(\theta, t) = (\theta + st, t)$ undoes the twist. So the condition on the boundary matters.
:::

In the same way $T^k$ has the integer $k$, and no two powers of $T$ can be moved into each other. In Section 10.3 we show that the integer decides everything on the annulus. On a closed surface we have no boundary to hold fixed. There the surface around the annulus takes its role: a twist in a small annulus of the surface can be seen by a curve that crosses the annulus. For this we need a good way to compare curves.

::: check chk:mcgs-opening
1. What does $T^{-1}$ do to a segment that comes from the outer circle?
2. Let $R(\theta, t) = (-\theta, t)$ be a reflection of the annulus. Compute $RTR^{-1}$.
3. Which integer belongs to the map $(\theta, t) \mapsto (\theta + 3t^2, t)$?
:::
