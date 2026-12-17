---
title: "Many names for one point"
---

In Cartesian coordinates each point has exactly one pair $(x, y)$. In polar coordinates this fails. A ship that is 5 km away at the angle $\frac{\pi}{9}$ is also 5 km away at the angle $\frac{\pi}{9} + 2\pi$, because a full turn of the radar beam brings it back to the same ray. This section lists all the polar names of a point, and allows a negative $r$.

## Full turns

By @def:plr-coordinates, the angle $\theta$ can be any angle whose terminal side is the ray $OP$. Adding $2\pi$ does not change the ray, so $(r, \theta)$ and $(r, \theta + 2\pi k)$ name the same point for every integer $k$. The pole is the extreme case: $(0, \theta)$ names it for every $\theta$.

## A negative radius

Polar equations are simpler if $r$ may also be negative. The idea is to face in the direction $\theta$ and walk the distance $|r|$ backwards.

::: definition def:plr-negative (Negative radius)
For $r < 0$, the pair $(r, \theta)$ names the point with the polar coordinates $(|r|, \theta + \pi)$. It lies at the distance $|r|$ from $O$, on the ray opposite to the ray at the angle $\theta$.
:::

The conversion formulas of @prop:plr-convert still hold. For $r < 0$ the point is
$$ \big(|r|\cos(\theta + \pi),\ |r|\sin(\theta + \pi)\big) = \big(-|r|\cos\theta,\ -|r|\sin\theta\big) = (r\cos\theta,\ r\sin\theta). $$
So from now on, every pair of real numbers $(r, \theta)$ names the point $(r\cos\theta, r\sin\theta)$, and the distance of that point from $O$ is $|r|$.

::: pitfall pit:plr-negative-direction (A negative radius points the other way)
The point named $\left(-2, \frac{\pi}{3}\right)$ is not in the direction $\frac{\pi}{3}$. It is in the opposite direction $\frac{4\pi}{3}$, in the third quadrant: $\left(-2\cos\frac{\pi}{3}, -2\sin\frac{\pi}{3}\right) = (-1, -\sqrt{3})$.
:::

Now we can list all the names of a point.

::: proposition prop:plr-names (All the names of a point)
Let $P \neq O$ be named $(r, \theta)$. The pairs that name $P$ are exactly
$$ (r,\ \theta + 2\pi k) \quad\text{and}\quad (-r,\ \theta + \pi + 2\pi k), \qquad k \text{ an integer}. $$
:::

::: proof
Both kinds name $P$: the first because $\cos$ and $\sin$ repeat after $2\pi$, the second because $-r\cos(\theta + \pi) = r\cos\theta$ and $-r\sin(\theta + \pi) = r\sin\theta$.

Conversely, let $(s, \varphi)$ name $P$. The distance from $O$ gives $|s| = |r|$, so $s = r$ or $s = -r$, and $s \neq 0$. If $s = r$, then $r\cos\varphi = r\cos\theta$ and $r\sin\varphi = r\sin\theta$. Divide by $r$: the angles $\varphi$ and $\theta$ have the same cosine and the same sine. As in @sec:argument, they then differ by an integer number of full turns, so $\varphi = \theta + 2\pi k$. If $s = -r$, then $\cos\varphi = -\cos\theta = \cos(\theta + \pi)$, and the same holds for the sine, so $\varphi = \theta + \pi + 2\pi k$.
:::

::: example ex:plr-names (Four names)
The point $P = (1, \sqrt{3})$ has $r = 2$ and $\theta = \frac{\pi}{3}$. Its names with $-2\pi \le \theta < 2\pi$ are
$$ \left(2, \tfrac{\pi}{3}\right), \quad \left(2, -\tfrac{5\pi}{3}\right), \quad \left(-2, \tfrac{4\pi}{3}\right), \quad \left(-2, -\tfrac{2\pi}{3}\right). $$
@fig:plr-names shows how the names with $r = -2$ reach $P$: face along the ray at $\frac{4\pi}{3}$ and walk backwards through $O$.
:::

::: figure fig:plr-names {fig=s24-plr-names width=0.4}
The point $P = (1, \sqrt{3})$ and two of its names. The name $\left(2, \frac{\pi}{3}\right)$ walks 2 forward along the ray at $\frac{\pi}{3}$. The name $\left(-2, \frac{4\pi}{3}\right)$ faces along the dashed ray at $\frac{4\pi}{3}$ and walks 2 backwards, through $O$, to the same point $P$.
:::

## Equations in $r$ and $\theta$

Since $x = r\cos\theta$, $y = r\sin\theta$ and $x^2 + y^2 = r^2$ hold for every name of a point, an equation in $x$ and $y$ can be rewritten in $r$ and $\theta$, and back. Because a point has many names, we need a rule for reading an equation in $r$ and $\theta$. The rule is that a point satisfies such an equation if at least one of its names satisfies it.

For example, the equation $r = 3$ describes the circle of radius 3 about $O$. The point $(-3, 0)$ has the name $(-3, 0)$, which does not satisfy $r = 3$, but it also has the name $(3, \pi)$, which does. So $(-3, 0)$ lies on the circle, as it should. The equation $r = -3$ describes the same circle, since $(r, \theta)$ satisfies $r = 3$ exactly when $(-r, \theta + \pi)$ satisfies $r = -3$.

The equation $\theta = \frac{\pi}{4}$ describes all the points $\left(r, \frac{\pi}{4}\right)$ with $r$ any real number. With a negative $r$ this is not only a ray: it is the whole line $y = x$ through $O$.

::: proposition prop:plr-circle-pole (A circle through the pole)
Let $a \neq 0$. The circle with the centre $(a, 0)$ and the radius $|a|$ is described by
$$ r = 2a\cos\theta. $$
In the same way, $r = 2b\sin\theta$ with $b \neq 0$ describes the circle with the centre $(0, b)$ and the radius $|b|$.
:::

::: proof
A point $(x, y)$ lies on the circle when $(x - a)^2 + y^2 = a^2$, that is, when $x^2 + y^2 = 2ax$. For any name $(r, \theta)$ of the point this reads $r^2 = 2ar\cos\theta$, or $r(r - 2a\cos\theta) = 0$.

If a point $P \neq O$ lies on the circle, every name of it has $r \neq 0$, so every name satisfies $r = 2a\cos\theta$. The pole lies on the circle, and its name $\left(0, \frac{\pi}{2}\right)$ satisfies $r = 2a\cos\theta$. Conversely, if a name of a point satisfies $r = 2a\cos\theta$, then it satisfies $r^2 = 2ar\cos\theta$, so the point lies on the circle. The second statement has the same proof with $y$ in place of $x$.
:::

::: check chk:plr-names
1. Give two more names of the point $\left(3, \frac{\pi}{4}\right)$, one of them with a negative $r$.
2. Find the Cartesian coordinates of the point named $\left(-4, \frac{\pi}{2}\right)$.
3. Write the equation $x^2 + y^2 = 6y$ in polar form, and say which curve it is.
4. The point $P$ is named $(-2, 0)$. Does it lie on the curve $r = 2$? On the curve $\theta = 0$?
:::
