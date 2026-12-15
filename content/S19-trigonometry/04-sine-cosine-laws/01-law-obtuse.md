---
title: "Sine and cosine of an obtuse angle"
---

In Chapter 1 the sine of an angle was a ratio of two sides of a right triangle. A right triangle has no obtuse angle, so this definition stops at $90^\circ$. But a triangle can have an obtuse angle, and the laws of this chapter need its sine and its cosine. In this section we describe the ratios with coordinates, and then the same description works up to $180^\circ$.

## A point on the second side

Put an angle $\theta$ with its vertex at the origin $O$, and with one side along the positive $x$-axis. Turn the other side counterclockwise, so that it lies above the $x$-axis. Let $P = (x, y)$ be a point on this second side, at the distance $r = OP > 0$ from $O$.

::: definition def:law-obtuse (Sine, cosine and tangent up to $180^\circ$)
Let $0^\circ < \theta < 180^\circ$, and let $P = (x, y)$ be a point on the second side of $\theta$, as above, with $r = OP$. Then
$$ \sin \theta = \frac{y}{r}, \qquad \cos \theta = \frac{x}{r}, \qquad \tan \theta = \frac{y}{x} \quad \text{when } x \ne 0 . $$
:::

The values do not depend on the choice of $P$. Another point of the same side is $P' = (kx, ky)$ with $k > 0$, at the distance $kr$, and the factor $k$ cancels in each ratio.

For an acute angle, the definition gives the ratios of Chapter 1. Let $Q = (x, 0)$. The triangle $OQP$ has the right angle at $Q$ and the angle $\theta$ at $O$. Its side opposite $\theta$ is $y$, its side adjacent to $\theta$ is $x$, and its hypotenuse is $r$. So $\frac{y}{r}$, $\frac{x}{r}$ and $\frac{y}{x}$ are the sine, the cosine and the tangent of @def:rtt-trig.

For $\theta = 90^\circ$, the second side is the positive $y$-axis, and we may take $P = (0, 1)$. So $\sin 90^\circ = 1$ and $\cos 90^\circ = 0$, and the tangent of $90^\circ$ is not defined.

For an obtuse angle, $P$ lies to the left of the $y$-axis, so $x < 0$ (@fig:law-obtuse). The point is still above the $x$-axis, so $y > 0$.

::: figure fig:law-obtuse {fig=s19-law-obtuse width=0.6}
An obtuse angle $\theta$ and a point $P(x, y)$ on its second side, with $x < 0$. The mirror image $P'(-x, y)$ in the $y$-axis lies on the second side of the acute angle $180^\circ - \theta$.
:::

So for every angle between $0^\circ$ and $180^\circ$:

1. $\sin \theta > 0$;
2. $\cos \theta > 0$ for an acute angle, $\cos 90^\circ = 0$, and $\cos \theta < 0$ for an obtuse angle;
3. $\sin^2 \theta + \cos^2 \theta = 1$, since $x^2 + y^2 = r^2$ by the distance formula (@cor:pyt-distance).

## Supplementary angles

The mirror image in @fig:law-obtuse gives the values of an obtuse angle from the values of an acute angle.

::: proposition prop:law-supplement (Supplementary angles)
For $0^\circ < \theta < 180^\circ$,
$$ \sin(180^\circ - \theta) = \sin \theta, \qquad \cos(180^\circ - \theta) = -\cos \theta , $$
and $\tan(180^\circ - \theta) = -\tan \theta$ when $\theta \ne 90^\circ$.
:::

::: proof
Let $P = (x, y)$ be a point on the second side of $\theta$, and let $P' = (-x, y)$ be its mirror image in the $y$-axis. The reflection keeps lengths, so $OP' = OP = r$. It also keeps angles, and it exchanges the two halves of the $x$-axis. So the angle between $OP'$ and the positive $x$-axis equals the angle between $OP$ and the negative $x$-axis. The angle $\theta$ and this angle together make the straight angle on the $x$-axis, so this angle is $180^\circ - \theta$. Thus $P'$ lies on the second side of $180^\circ - \theta$, and
$$ \sin(180^\circ - \theta) = \frac{y}{r} = \sin \theta, \qquad \cos(180^\circ - \theta) = \frac{-x}{r} = -\cos \theta . $$
The tangent is the quotient of the two.
:::

::: example ex:law-exact (Exact values of obtuse angles)
By @prop:law-supplement and the values of Chapter 2:

| $\theta$ | $120^\circ$ | $135^\circ$ | $150^\circ$ |
| --- | --- | --- | --- |
| $\sin \theta$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\cos \theta$ | $-\frac12$ | $-\frac{\sqrt2}{2}$ | $-\frac{\sqrt3}{2}$ |
| $\tan \theta$ | $-\sqrt3$ | $-1$ | $-\frac{\sqrt3}{3}$ |

For example, $\sin 120^\circ = \sin 60^\circ$ and $\cos 120^\circ = -\cos 60^\circ$. A calculator in degree mode gives the same values: $\cos 120^\circ = -0.5$.
:::

## One sine, two angles

By @prop:law-supplement, the angles $30^\circ$ and $150^\circ$ have the same sine $\frac12$. In general, each value $s$ with $0 < s < 1$ is the sine of two angles between $0^\circ$ and $180^\circ$: an acute angle $\theta$ and the obtuse angle $180^\circ - \theta$. A calculator gives only the acute angle.

::: pitfall pit:law-one-sine (The sine does not fix the angle)
If $\sin B = 0.8$ in a triangle, then $B \approx 53.13^\circ$ or $B \approx 126.87^\circ$. Both are possible, until you check the other parts of the triangle. Section 4 shows when the second angle gives a second triangle.
:::

The cosine has no such problem.

::: proposition prop:law-cosine-fixes (The cosine fixes the angle)
If $0^\circ < \alpha < \beta < 180^\circ$, then $\cos \alpha > \cos \beta$. So two different angles between $0^\circ$ and $180^\circ$ have different cosines.
:::

::: proof
If both angles are acute, then $90^\circ - \alpha > 90^\circ - \beta$, so $\cos \alpha = \sin(90^\circ - \alpha) > \sin(90^\circ - \beta) = \cos \beta$ by @prop:rtt-complement and @prop:rtt-increasing. If $\alpha$ is acute and $\beta \ge 90^\circ$, then $\cos \alpha > 0 \ge \cos \beta$. If $\alpha \ge 90^\circ$, put $\alpha' = 180^\circ - \beta$ and $\beta' = 180^\circ - \alpha$. Then $0^\circ < \alpha' < \beta' \le 90^\circ$, and the first two cases give $\cos \alpha' > \cos \beta'$. By @prop:law-supplement this says $-\cos \beta > -\cos \alpha$, and $\cos \alpha > \cos \beta$.
:::

So when we know the cosine of an angle of a triangle, we know the angle. A negative cosine means an obtuse angle.

::: check chk:law-obtuse
1. Find $\sin 135^\circ$ and $\cos 150^\circ$ exactly.
2. Given $\sin 25^\circ \approx 0.4226$ and $\cos 25^\circ \approx 0.9063$, give $\sin 155^\circ$ and $\cos 155^\circ$.
3. Find all angles between $0^\circ$ and $180^\circ$ with $\sin \theta = \frac{\sqrt2}{2}$, and all with $\cos \theta = -\frac12$.
:::
