---
title: Motion with no force
---

Let $S$ be a surface in $\mathbb{R}^3$, and let a particle of mass $1$ move on $S$ with the position $\gamma(t)$. By Newton's law the acceleration $\gamma''(t)$ is the total force. If there is no friction, and the only force is the one that holds the particle on $S$, then $\gamma''(t)$ is normal to $S$ at $\gamma(t)$. This says that the tangential part of $\gamma''$ is $0$.

By @prop:lcc-submanifold the tangential part of $\gamma''$ is $D_t \gamma'$, for the Levi-Civita connection of the metric that $\mathbb{R}^3$ induces on $S$. So the condition is
$$ D_t \gamma' = 0 . $$ {#eq:rgeo-no-force}
The surface and its outer space have gone from the equation, and only the metric is left.

You can read off one consequence at once. We have $\frac{d}{dt} |\gamma'|^2 = 2 \langle \gamma'', \gamma' \rangle = 0$, because $\gamma''$ is normal and $\gamma'$ is tangent. So the speed is constant.

On the unit sphere $\gamma(t) = (\cos t, \sin t, 0)$ has $\gamma'' = -\gamma$, which is normal to the sphere. So the bead moves on a great circle. The circle of latitude $c(t) = (\cos t, \sin t, 1)/\sqrt{2}$ has $c'' = -(\cos t, \sin t, 0)/\sqrt{2}$. The vector $(\cos t, \sin t, -1)$ is tangent to the sphere at $c(t)$, and its product with $c''$ is $-1/\sqrt{2}$. So $c''$ is not normal, and a force is needed to stay on this circle.

Is the path of the bead the shortest one between its points? On the sphere it is the shortest one as long as it is not longer than $\pi$. After that, the other way around the same great circle is shorter. So the answer must be "for a short time". Three questions lead through the chapter.

1. Which paths start at a point $p$, and how do they depend on the start?
2. When is such a path the shortest curve between its ends?
3. How do you find a path from $p$ to $q$?

::: check chk:rgeo-opening
1. A particle moves on a circular cylinder with no force along the surface. What is $\gamma''$ on a path that goes straight up?
2. The curve $c(t) = \gamma(2t)$ is a path of the same bead at double speed. Does $c$ satisfy @eq:rgeo-no-force? What about $\gamma(t^2)$?
3. Why does no force act along the equator, but one along each other circle of latitude?
:::
