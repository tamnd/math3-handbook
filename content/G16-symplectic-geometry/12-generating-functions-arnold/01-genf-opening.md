---
title: Mixing a square with a period
---

Take a square whose opposite sides are glued, that is, the torus $T^2$. We stir it for one unit of time. The motion keeps the area, and at the end it has not moved the center of mass. Must some point be back at its place?

## The two conditions

Let $\varphi_t$ be a motion of $T^2$ with $\varphi_0 = \mathrm{id}$. We follow the points in the plane. This gives maps $\tilde\varphi_t$ of $\mathbb{R}^2$ with $\tilde\varphi_0 = \mathrm{id}$ and $\tilde\varphi_t(z + k) = \tilde\varphi_t(z) + k$ for $k \in \mathbb{Z}^2$. The first condition is that $\varphi_t$ keeps the area. The second condition is that the mean of the displacement is zero,
$$ \int_{[0, 1]^2}\bigl( \tilde\varphi_1(z) - z \bigr)\,dz = 0 . $$ {#eq:genf-center}
A translation by $(\frac13, 0)$ satisfies the first condition and not the second one, and it has no fixed point. So the area does not suffice.

The flow of a function $H_t$ on $T^2$ satisfies both conditions. The mean of its velocity at each time is the integral of the derivatives of a periodic function, and this is zero (@prop:genf-lift). From now on we study such flows.

The condition @eq:genf-center says that the points cannot all move to the right. It does not say that one point stays. One point may move to the right, another one up, and a third one down and to the left. In the plane two coordinates must be zero at the same point.

## Why the usual theorems are silent

The theorem of Brouwer (@cor:exc-brouwer) needs a ball. For other spaces the Euler characteristic takes over: a closed manifold with $\chi \ne 0$ has no small motion without a fixed point. The torus has $\chi = 0$, and its translations are motions without fixed points. So a proof must use both the area and @eq:genf-center.

For small motions we know a proof. If a Hamiltonian flow on a closed manifold stays near the identity, then its fixed points are the critical points of a function on the manifold (@thm:lagr-small-fixed-points). A function on $T^2$ has a maximum and a minimum, and @sec:genf-conley-zehnder shows that it always has a third critical point. So a small motion has at least three fixed points. For a large motion there is no such function on $T^2$.

::: example ex:genf-two-shears (Two shears of any size)
Let $a, b > 0$. Move first $x$ by $a\sin 2\pi y$, and then $y$ by $-b\sin 2\pi x$:
$$ x_1 = x + a\sin 2\pi y , \qquad y_1 = y - b\sin 2\pi x_1 . $$ {#eq:genf-two-shears}
Each step is the flow of a function at the time $1$, namely of $-\frac{a}{2\pi}\cos 2\pi y$ and of $-\frac{b}{2\pi}\cos 2\pi x$. A point of the plane comes back exactly if $\sin 2\pi y = 0$ and then $\sin 2\pi x = 0$. So for all $a$ and $b$, however large, four points of the torus come back on a closed path in the plane: $(0, 0)$, $(\frac12, 0)$, $(0, \frac12)$ and $(\frac12, \frac12)$.
:::

Here we could solve for one coordinate after the other. In @fig:genf-mixing two more shears follow, with $\cos$ in the place of $\sin$. Now the equations are mixed, and we see no reason why they should have a solution. The program finds $14$ solutions for the amplitude $.4$ and only four for the amplitude $.1$. Can the last ones vanish as well?

## The idea

For two shears we can read the four points in another way. Take the function
$$ V(x', y) = -\frac1{2\pi}\bigl( a\cos 2\pi y + b\cos 2\pi x' \bigr) $$ {#eq:genf-two-shears-v}
of the *new* $x$ and the *old* $y$. Then @eq:genf-two-shears says that $x_1 - x = \partial_yV$ and $y_1 - y = -\partial_xV$ at the point $(x_1, y)$. So the fixed points are the critical points of a function on the torus, although the motion is large. This works because we mixed the old and the new coordinates.

One function of this kind does not describe every motion. But each motion is a product of small steps, and each small step has such a function. The proof adds these functions along paths with $N$ corners. The price is a larger space, the torus times a vector space.

::: check chk:genf-opening
1. Compute the mean displacement of the first shear in @eq:genf-two-shears and of the translation by $(\frac13, 0)$.
2. Find all fixed points on the torus of the first shear for $a = \frac12$ and for $a = 1$. Which of them return on a closed path in the plane?
3. Check @eq:genf-two-shears-v by differentiating.
:::
