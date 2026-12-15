---
title: "The unit circle"
---

In Chapter 1 the sine of an acute angle came from a right triangle, and the ratio did not depend on the size of the triangle. So we may take the triangle with the hypotenuse 1. Then the sine is the opposite side and the cosine is the adjacent side. If the hypotenuse is a radius of a circle with the centre $O$, these two sides are the coordinates of the end of the radius. This idea works for every angle.

## The definition

::: definition def:uci-unit-circle (Unit circle)
The **unit circle** is the circle with the centre $O(0, 0)$ and the radius 1. By the distance formula @eq:pyt-distance, it is the set of points $(x, y)$ with $x^2 + y^2 = 1$.
:::

The terminal side of an angle $\theta$ in standard position is a ray from $O$. It meets the unit circle at exactly one point, which we call $P(\theta)$.

::: definition def:uci-sin-cos (Sine, cosine and tangent of any angle)
Let $P(\theta) = (x, y)$ be the point where the terminal side of the angle $\theta$ meets the unit circle. Then
$$ \cos\theta = x, \qquad \sin\theta = y, \qquad \tan\theta = \frac{y}{x} \quad \text{when } x \ne 0. $$
So $P(\theta) = (\cos\theta, \sin\theta)$. When $x = 0$, the tangent of $\theta$ is not defined.
:::

The **cosine** of $\theta$ is the first coordinate of $P(\theta)$, and the **sine** is the second. The **tangent** is their quotient, $\tan\theta = \frac{\sin\theta}{\cos\theta}$. @fig:uci-unit-circle shows the point for $\theta = 140^\circ$. Its first coordinate is negative, so $\cos 140^\circ < 0$, and its second coordinate is positive, so $\sin 140^\circ > 0$.

::: figure fig:uci-unit-circle {fig=s19-uci-unit-circle width=0.55}
The point $P(\theta)$ on the unit circle for $\theta = 140^\circ$. Its coordinates are $\cos\theta$ and $\sin\theta$.
:::

## The old definition and the new one

A new definition must agree with the old one where both apply. For an acute angle it does.

::: proposition prop:uci-agree (Agreement with the right triangle)
Let $0^\circ < \theta < 90^\circ$. Then $\sin\theta$, $\cos\theta$ and $\tan\theta$ of @def:uci-sin-cos are the ratios of @def:rtt-trig for the acute angle $\theta$.
:::

::: proof
The point $P(\theta) = (x, y)$ lies in the first quadrant, so $x > 0$ and $y > 0$. Let $Q = (x, 0)$. The triangle $OQP$ has a right angle at $Q$, the hypotenuse $OP = 1$, and the angle $\theta$ at $O$. Its side opposite $\theta$ is $QP = y$, and its side adjacent to $\theta$ is $OQ = x$. By Chapter 1, the sine of $\theta$ is $\frac{y}{1} = y$, the cosine is $\frac{x}{1} = x$, and the tangent is $\frac{y}{x}$. These are the values of @def:uci-sin-cos.
:::

For angles between $0^\circ$ and $180^\circ$, the definition also agrees with the one of Chapter 4, which used the coordinates of a point on the terminal side in the same way. So from now on there is one sine, one cosine and one tangent, defined for all angles. A calculator computes these values for every angle: try $\sin 140^\circ \approx 0.643$ and $\cos 140^\circ \approx -0.766$.

## Values on the axes and between them

The four quadrantal angles give points on the axes, and we can read their values from the picture:

| $\theta$ | $0^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ |
|---|---|---|---|---|
| $P(\theta)$ | $(1, 0)$ | $(0, 1)$ | $(-1, 0)$ | $(0, -1)$ |
| $\cos\theta$ | 1 | 0 | $-1$ | 0 |
| $\sin\theta$ | 0 | 1 | 0 | $-1$ |
| $\tan\theta$ | 0 | not defined | 0 | not defined |

::: proposition prop:uci-bounds (Bounds and periods)
For every angle $\theta$:

(a) $-1 \le \sin\theta \le 1$ and $-1 \le \cos\theta \le 1$;

(b) $\sin(\theta + k \cdot 360^\circ) = \sin\theta$ and $\cos(\theta + k \cdot 360^\circ) = \cos\theta$ for every integer $k$, and the same holds for the tangent where it is defined.
:::

::: proof
(a) The point $(\cos\theta, \sin\theta)$ lies on the unit circle, so $\cos^2\theta + \sin^2\theta = 1$. A square is never negative, so $\sin^2\theta \le 1$, and $-1 \le \sin\theta \le 1$. The same argument works for the cosine.

(b) The angles $\theta$ and $\theta + k \cdot 360^\circ$ are coterminal by @prop:uci-coterminal. They have the same terminal side, so they give the same point $P$ and the same coordinates.
:::

The equation $\cos^2\theta + \sin^2\theta = 1$ in the proof holds for every angle. Chapter 8 starts from it.

## Signs in the four quadrants

The sign of $\cos\theta$ is the sign of the first coordinate of $P(\theta)$, and the sign of $\sin\theta$ is the sign of the second. The tangent is positive when the two coordinates have the same sign. @fig:uci-signs collects the signs.

::: figure fig:uci-signs {fig=s19-uci-signs width=0.5}
The signs of the sine, the cosine and the tangent in the four quadrants. In the first quadrant all three are positive. In each of the other quadrants exactly one is positive.
:::

::: example ex:uci-signs (Reading signs)
(a) $250^\circ$ lies in the third quadrant, so $\sin 250^\circ < 0$, $\cos 250^\circ < 0$ and $\tan 250^\circ > 0$.

(b) If $\sin\theta > 0$ and $\tan\theta < 0$, then $\theta$ lies in the second quadrant: the sine is positive in the first two quadrants, and of these, the tangent is negative only in the second.
:::

::: example ex:uci-wheel (The height of the seat)
Put the centre $C$ of the wheel of @fig:uci-opening at the origin, with the seat $A$ on the positive $x$-axis. The wheel has the radius 10, so the seat moves on the circle with the radius 10. After a turn through $\theta$ the seat is on the terminal side of $\theta$, at the distance 10 from $C$. In Section 4 we prove that it is at the point $(10\cos\theta, 10\sin\theta)$. So its height above the ground is $12 + 10\sin\theta$. For $\theta = 210^\circ$ a calculator gives $\sin 210^\circ = -0.5$ and the height $12 - 5 = 7$ m.
:::

::: pitfall pit:uci-tan-ninety (The tangent of 90 degrees)
$P(90^\circ) = (0, 1)$, and the quotient $\frac{1}{0}$ has no value. So $\tan 90^\circ$ does not exist, and neither does $\tan 270^\circ$ or the tangent of any angle coterminal with them. A calculator shows an error for $\tan 90$. It does not mean that the tangent is "infinite": it has no value there.
:::

::: check chk:uci-unit-circle
1. Find $\sin\theta$, $\cos\theta$ and $\tan\theta$ for $\theta = 180^\circ$, $-90^\circ$ and $450^\circ$.
2. Which quadrant: $\cos\theta < 0$ and $\tan\theta > 0$?
3. The point $\left(-\frac{5}{13}, -\frac{12}{13}\right)$ is $P(\theta)$. Check that it lies on the unit circle, and find $\sin\theta$, $\cos\theta$ and $\tan\theta$.
:::
