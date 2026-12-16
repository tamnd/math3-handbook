---
title: "Distance and direction"
---

A radar screen at a harbour shows a ship 5 km away, in the direction $20^\circ$ north of east. The screen does not give the ship two Cartesian coordinates. It gives a distance and a direction, because that is what a turning radar beam measures. S19 found the Cartesian coordinates of such a point in @prop:uci-point, and S23 described a complex number by its modulus and its argument. This section turns the distance and the direction into a system of coordinates of its own.

## Polar coordinates

::: definition def:plr-coordinates (Polar coordinates)
Fix the origin $O$, called the pole, and the positive $x$-axis, called the polar axis. A point $P \neq O$ has the **polar coordinates** $(r, \theta)$ if $r = OP$ and $\theta$ is an angle, in radians, whose terminal side is the ray $OP$. The pole has the polar coordinates $(0, \theta)$ for every $\theta$.
:::

The angle is measured from the polar axis, counterclockwise, as in S19; a negative angle turns clockwise. On paper we draw a polar grid instead of a square grid: circles about $O$ for the values of $r$, and rays from $O$ for the values of $\theta$. @fig:plr-grid shows one, with three points.

::: figure fig:plr-grid {fig=s24-plr-grid width=0.45}
A polar grid: circles of radius 1 to 5 about the pole $O$, and rays at the multiples of $\frac{\pi}{6}$. The point $A$ has the polar coordinates $\left(4, \frac{2\pi}{3}\right)$, the point $B = (-3, 4)$ has $r = 5$ and $\theta \approx 2.21$, and $C = (0, -2)$ has $r = 2$ and $\theta = -\frac{\pi}{2}$.
:::

The two kinds of coordinates are linked by the sine and the cosine.

::: proposition prop:plr-convert (From polar to Cartesian and back)
If $P$ has the polar coordinates $(r, \theta)$, then its Cartesian coordinates are
$$ x = r\cos\theta, \qquad y = r\sin\theta. $$
Conversely, if $P = (x, y) \neq O$, then $r = \sqrt{x^2 + y^2}$, and $\theta$ is any number with $\cos\theta = \frac{x}{r}$ and $\sin\theta = \frac{y}{r}$. One such number is the principal argument of the complex number $x + iy$.
:::

::: proof
For $P \neq O$ the first statement is @prop:uci-point. For $P = O$ we have $r = 0$, and both sides are 0 for every $\theta$. For the converse, @prop:uci-point gives $r = \sqrt{x^2 + y^2}$ and the two conditions on $\theta$. By @def:polar-argument, the numbers $\theta$ with $\cos\theta = \frac{x}{r}$ and $\sin\theta = \frac{y}{r}$ are exactly the arguments of $z = x + iy$, since $|z| = r$. The principal argument is one of them.
:::

So the polar coordinates of $P$ are the modulus and an argument of $x + iy$. To find $\theta$, use @prop:polar-arg-formula: find the quadrant first, then the arctangent.

::: example ex:plr-convert (Three conversions)
(a) The point $A$ with $r = 4$ and $\theta = \frac{2\pi}{3}$ has
$$ x = 4\cos\frac{2\pi}{3} = 4 \cdot \left(-\frac{1}{2}\right) = -2, \qquad y = 4\sin\frac{2\pi}{3} = 4 \cdot \frac{\sqrt{3}}{2} = 2\sqrt{3}. $$
(b) The point $B = (-3, 4)$ has $r = \sqrt{9 + 16} = 5$. It lies in the second quadrant, so $\theta = \arctan\left(-\frac{4}{3}\right) + \pi \approx -0.927 + 3.142 = 2.214$, about $126.9^\circ$.

(c) The point $C = (0, -2)$ lies on the negative $y$-axis, so $r = 2$ and $\theta = -\frac{\pi}{2}$. The angle $\frac{3\pi}{2}$ serves as well.
:::

::: pitfall pit:plr-arctan (The arctangent gives the wrong half)
The arctangent gives angles between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$ only, so $\theta = \arctan\frac{y}{x}$ is correct only for points to the right of the $y$-axis. For $B = (-3, 4)$ it gives $\theta \approx -0.927$, and the point with $r = 5$ and $\theta = -0.927$ is $(3, -4)$, the point opposite to $B$ across $O$. Always draw the point and find its quadrant first.
:::

## Distances

The midpoint of two points has no simple formula in $r$ and $\theta$, but their distance has one.

::: proposition prop:plr-distance (Distance in polar coordinates)
The points $P_1$ and $P_2$ with the polar coordinates $(r_1, \theta_1)$ and $(r_2, \theta_2)$ are at the distance $d$ with
$$ d^2 = r_1^2 + r_2^2 - 2r_1r_2\cos(\theta_1 - \theta_2). $$
:::

::: proof
By @prop:plr-convert and the distance formula,
$$ d^2 = (r_1\cos\theta_1 - r_2\cos\theta_2)^2 + (r_1\sin\theta_1 - r_2\sin\theta_2)^2. $$
Multiply out. The squares give $r_1^2(\cos^2\theta_1 + \sin^2\theta_1) = r_1^2$ and $r_2^2$ in the same way. The other terms give $-2r_1r_2(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2)$, and the bracket is $\cos(\theta_1 - \theta_2)$ by the addition formula.
:::

When $O$, $P_1$ and $P_2$ form a triangle, this is the [[law-of-cosines|law of cosines]] for it.

::: example ex:plr-radar (Two ships on a radar)
A radar shows one ship at $r = 5$ km, $\theta = \frac{\pi}{9}$ (that is, $20^\circ$), and another at $r = 3$ km, $\theta = \frac{4\pi}{9}$. The angle between the two directions is $\frac{3\pi}{9} = \frac{\pi}{3}$, so
$$ d^2 = 25 + 9 - 2 \cdot 5 \cdot 3 \cdot \cos\frac{\pi}{3} = 34 - 15 = 19, $$
and the ships are $\sqrt{19} \approx 4.36$ km apart.
:::

::: check chk:plr-coordinates
1. Find the Cartesian coordinates of the points with the polar coordinates $\left(2, \frac{\pi}{6}\right)$, $(3, \pi)$ and $\left(\sqrt{2}, -\frac{3\pi}{4}\right)$.
2. Find polar coordinates, with $-\pi < \theta \le \pi$, of the points $(1, -1)$, $(-\sqrt{3}, 1)$ and $(0, 5)$.
3. Find the distance between the points with the polar coordinates $\left(2, \frac{\pi}{6}\right)$ and $\left(2, \frac{5\pi}{6}\right)$.
:::
