---
title: "Points, slopes and quarter turns"
---

The unit circle has the radius 1, but the seat of the wheel moves on a circle with the radius 10. A ship seen from a lighthouse is at some distance and in some direction. In this section we describe any point of the plane by its distance from $O$ and an angle, and we use the same idea for the slope of a line.

## A point from a distance and an angle

::: proposition prop:uci-point (Coordinates from a distance and an angle)
Let $Q$ be a point at the distance $r > 0$ from $O$, on the terminal side of the angle $\theta$. Then
$$ Q = (r\cos\theta, r\sin\theta). $$
Conversely, if $Q = (x, y) \ne O$ and $\theta$ is an angle whose terminal side is the ray $OQ$, then $r = \sqrt{x^2 + y^2}$ and
$$ \cos\theta = \frac{x}{r}, \qquad \sin\theta = \frac{y}{r}, \qquad \tan\theta = \frac{y}{x} \quad \text{when } x \ne 0. $$
:::

::: proof
Let $Q = (x, y)$, and let $P = \left(\frac{x}{r}, \frac{y}{r}\right)$. The point $P$ lies on the ray $OQ$, because its coordinates are those of $Q$ multiplied by the positive number $\frac1r$. Its distance from $O$ is $\frac1r\sqrt{x^2 + y^2} = \frac{r}{r} = 1$ by the distance formula @eq:pyt-distance. So $P$ is the point where the ray $OQ$ meets the unit circle, that is, $P = P(\theta)$. This gives $\cos\theta = \frac{x}{r}$ and $\sin\theta = \frac{y}{r}$, so $x = r\cos\theta$ and $y = r\sin\theta$. For the tangent, $\frac{y/r}{x/r} = \frac{y}{x}$.
:::

In the proof, the triangles that $P$ and $Q$ make with the $x$-axis are similar, with the ratio $r$. This is the similarity of Chapter 1 in a new place. @fig:uci-point shows it for $Q = (-3, 4)$.

::: figure fig:uci-point {fig=s19-uci-point width=0.55}
The point $Q(-3, 4)$ is at the distance $r = 5$ from $O$. The ray $OQ$ meets the unit circle at $P\left(-\frac35, \frac45\right)$, so $\cos\theta = -\frac35$ and $\sin\theta = \frac45$.
:::

::: example ex:uci-point (Two directions)
(a) A boat is 8 km from a harbour $O$, in the direction $135^\circ$ from east, measured counterclockwise. With east as the positive $x$-axis, the boat is at $(8\cos 135^\circ, 8\sin 135^\circ) = \left(-4\sqrt2, 4\sqrt2\right) \approx (-5.66, 5.66)$, that is, about 5.66 km west and 5.66 km north of the harbour.

(b) For $Q = (-3, 4)$ we get $r = 5$, $\cos\theta = -\frac35$, $\sin\theta = \frac45$ and $\tan\theta = -\frac43$. The angle lies in the second quadrant. The acute angle with $\tan\theta' = \frac43$ is about $53.13^\circ$, so $\theta \approx 180^\circ - 53.13^\circ = 126.87^\circ$.
:::

Now we can answer the question of the chapter. The seat of @fig:uci-opening is at the distance 10 from the centre, on the terminal side of $\theta$. So it is $10\sin\theta$ above the centre, and $12 + 10\sin\theta$ above the ground, for every angle $\theta$. After $150^\circ$ the height is $12 + 10 \cdot \frac12 = 17$ m, and after $270^\circ$ it is $12 - 10 = 2$ m, the lowest point.

## The slope of a line

A line that is not horizontal crosses the $x$-axis. It makes an angle there with the positive direction of the $x$-axis.

::: definition def:uci-inclination (Angle of inclination)
The **angle of inclination** of a line is the angle $\alpha$ with $0^\circ \le \alpha < 180^\circ$ through which the positive direction of the $x$-axis must turn counterclockwise to become parallel to the line. A horizontal line has the angle of inclination $0^\circ$.
:::

::: proposition prop:uci-slope (Slope and inclination)
A line that is not vertical, with the angle of inclination $\alpha$, has the slope $m = \tan\alpha$. A vertical line has $\alpha = 90^\circ$ and no slope.
:::

::: proof
The parallel line through $O$ has the same slope and the same angle of inclination. Its terminal side for the angle $\alpha$ contains the point $P(\alpha) = (\cos\alpha, \sin\alpha)$, and the line also contains $O(0, 0)$. The slope through these two points is $\frac{\sin\alpha - 0}{\cos\alpha - 0} = \tan\alpha$, provided $\cos\alpha \ne 0$. For $0^\circ \le \alpha < 180^\circ$ the cosine is 0 only at $\alpha = 90^\circ$, and then the line is the $y$-axis, which is vertical.
:::

@fig:uci-incline shows two lines. The line $y = \frac{x}{2} + 1$ has the slope $\frac12$, so $\tan\alpha = \frac12$ and $\alpha \approx 26.57^\circ$. The line $y = -x + 3$ has the slope $-1$. The angle in $[0^\circ, 180^\circ)$ with the tangent $-1$ is $135^\circ$. A falling line has an obtuse angle of inclination.

::: figure fig:uci-incline {fig=s19-uci-incline width=0.75}
The angle of inclination of $y = \frac{x}{2} + 1$ is $\alpha \approx 26.57^\circ$, and that of $y = -x + 3$ is $135^\circ$.
:::

::: example ex:uci-road (A road sign)
A road sign says that a road climbs at $8\%$: it rises 8 m for each 100 m across. Its slope is $0.08$, so its angle of inclination is the acute angle with $\tan\alpha = 0.08$, about $4.57^\circ$. A road at $45^\circ$ would climb at $100\%$.
:::

## A quarter turn

::: proposition prop:uci-quarter (A quarter turn more)
For every angle $\theta$, $\cos(\theta + 90^\circ) = -\sin\theta$ and $\sin(\theta + 90^\circ) = \cos\theta$.
:::

::: proof
The quarter turn about $O$, counterclockwise, takes the terminal side of $\theta$ to the terminal side of $\theta + 90^\circ$. So it takes $P(\theta) = (\cos\theta, \sin\theta)$ to $P(\theta + 90^\circ)$. By @prop:mov-quarter-turn it takes $(x, y)$ to $(-y, x)$, so $P(\theta + 90^\circ) = (-\sin\theta, \cos\theta)$.
:::

The proposition gives a second proof of a fact from S14, Chapter 5: perpendicular lines have slopes with the product $-1$. If a line has the angle of inclination $\alpha$ with $0^\circ < \alpha < 90^\circ$, the perpendicular line has the angle $\alpha + 90^\circ$. Its slope is $\frac{\sin(\alpha + 90^\circ)}{\cos(\alpha + 90^\circ)} = \frac{\cos\alpha}{-\sin\alpha} = -\frac{1}{\tan\alpha}$.

::: pitfall pit:uci-arctan-quadrant (The calculator gives one angle)
For $Q = (-3, -4)$ we have $\tan\theta = \frac{-4}{-3} = \frac43$, and the inverse tangent button of a calculator gives about $53.13^\circ$. But $Q$ lies in the third quadrant, so $\theta \approx 180^\circ + 53.13^\circ = 233.13^\circ$. The value of the tangent cannot tell the two quadrants apart, because $\tan(180^\circ + \theta) = \tan\theta$. Look at the signs of $x$ and $y$ first.
:::

::: check chk:uci-coordinates
1. A point is at the distance 6 from $O$ on the terminal side of $240^\circ$. Find its coordinates.
2. For $Q = (5, -12)$, find $r$, $\sin\theta$, $\cos\theta$ and $\tan\theta$.
3. Find the angle of inclination of the line $y = -\sqrt3\,x + 2$.
:::
