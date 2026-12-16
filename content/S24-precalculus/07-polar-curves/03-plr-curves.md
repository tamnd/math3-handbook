---
title: "Circles, spirals and hearts"
---

A graph $y = f(x)$ gives a height for each $x$. A polar equation $r = f(\theta)$ gives a distance for each direction, and it draws curves that are hard to describe with $x$ and $y$.

## Polar curves

::: definition def:plr-curve (Polar curve)
Let $f$ be a function defined on a set $D$ of real numbers. The **polar curve** $r = f(\theta)$ is the set of the points named $\big(f(\theta), \theta\big)$ with $\theta$ in $D$.
:::

So a point lies on the curve when one of its names satisfies the equation, as in @sec:plr-negative-radius. By @prop:plr-convert, the point named $\big(f(\theta), \theta\big)$ is
$$ x = f(\theta)\cos\theta, \qquad y = f(\theta)\sin\theta. $$
So a polar curve is also a parametric curve in the sense of @def:pmc-curve, with the angle $\theta$ as its parameter, and it has a direction: the direction in which $\theta$ grows.

To plot a polar curve, make a table of $\theta$ and $r$, and plot each point along its ray. Rows with a negative $r$ go on the opposite ray.

::: example ex:plr-limacon (A curve with an inner loop)
Plot $r = 1 + 2\cos\theta$ for $0 \le \theta \le 2\pi$. The table is
$$ \begin{array}{c|cccccccccc} \theta & 0 & \frac{\pi}{3} & \frac{\pi}{2} & \frac{2\pi}{3} & \frac{5\pi}{6} & \pi & \frac{7\pi}{6} & \frac{4\pi}{3} & \frac{3\pi}{2} & \frac{5\pi}{3} \\ \hline r & 3 & 2 & 1 & 0 & -0.73 & -1 & -0.73 & 0 & 1 & 2 \end{array} $$
For $\frac{2\pi}{3} < \theta < \frac{4\pi}{3}$ the radius is negative, so these points lie on the opposite rays, which point to the right. At $\theta = \pi$ the name $(-1, \pi)$ gives the Cartesian point $(1, 0)$. So while $\theta$ runs through the left half of the directions, the point draws a small loop on the right, inside the big one. @fig:plr-limacon shows the curve, called a limaçon, from the French word for a snail.
:::

::: figure fig:plr-limacon {fig=s24-plr-limacon width=0.45}
The limaçon $r = 1 + 2\cos\theta$. The outer loop comes from $r \ge 0$. The inner loop (darker) comes from $\frac{2\pi}{3} < \theta < \frac{4\pi}{3}$, where $r < 0$: the point $(-1, \pi)$ of the table lies at $(1, 0)$, on the right of the pole.
:::

::: pitfall pit:plr-skip-negative (Do not drop the negative rows)
A common mistake is to plot the row $(-1, \pi)$ at the distance 1 on the ray at $\pi$, or to leave it out. Either way the inner loop of @fig:plr-limacon is lost or drawn on the wrong side. A negative $r$ always sends the point through the pole to the opposite ray.
:::

## Circles and lines

The simplest polar curves are the ones with a constant. The curve $r = a$ is the circle of radius $|a|$ about $O$, and the curve $\theta = \alpha$ is the line through $O$ at the angle $\alpha$, as in @sec:plr-negative-radius. By @prop:plr-circle-pole, $r = 2a\cos\theta$ and $r = 2b\sin\theta$ are circles through the pole. A line that misses the pole has an equation too.

::: proposition prop:plr-line (A line in polar form)
Let $\ell$ be a line that does not pass through $O$, and let $N$ be the foot of the perpendicular from $O$ to $\ell$, with the polar coordinates $(d, \alpha)$, $d > 0$. Then $\ell$ is the curve
$$ r\cos(\theta - \alpha) = d. $$
:::

::: proof
Let $\mathbf{u} = (\cos\alpha, \sin\alpha)$, so that $N = d\,\mathbf{u}$. A point $P$ lies on $\ell$ exactly when $P = N$ or the vector $\overrightarrow{NP}$ is perpendicular to $\overrightarrow{ON}$. By @cor:dot-perpendicular this means $(P - N) \cdot \mathbf{u} = 0$, that is, $P \cdot \mathbf{u} = N \cdot \mathbf{u} = d$. For $P = (x, y)$ this reads $x\cos\alpha + y\sin\alpha = d$. With any name $(r, \theta)$ of $P$,
$$ x\cos\alpha + y\sin\alpha = r(\cos\theta\cos\alpha + \sin\theta\sin\alpha) = r\cos(\theta - \alpha), $$
by the addition formula. So $P$ lies on $\ell$ exactly when its names satisfy $r\cos(\theta - \alpha) = d$.
:::

For $\alpha = 0$ the line is $x = d$, and its equation is $r\cos\theta = d$, or $r = \frac{d}{\cos\theta}$. As $\theta$ comes close to $\frac{\pi}{2}$, the point runs off along the line, and $r$ grows without bound. @fig:plr-circles-lines shows the circles and a line.

::: figure fig:plr-circles-lines {fig=s24-plr-circles-lines width=0.8}
(a) The circle $r = 2$ about the pole and the circles $r = 2\cos\theta$ and $r = 2\sin\theta$ through it. (b) The line $r\cos\left(\theta - \frac{\pi}{3}\right) = 2$. The foot $N$ of the perpendicular from $O$ has the polar coordinates $\left(2, \frac{\pi}{3}\right)$, and every point $P$ of the line has $r\cos\left(\theta - \frac{\pi}{3}\right) = ON = 2$.
:::

## Turning a curve

Replacing $\theta$ by $\theta - \beta$ in an equation turns its curve.

::: proposition prop:plr-turn (Turning a polar curve)
The curve $r = f(\theta - \beta)$ is the curve $r = f(\theta)$ turned about the pole through the angle $\beta$.
:::

::: proof
The turn about $O$ through $\beta$ keeps distances from $O$ and adds $\beta$ to directions, so it takes the point named $(s, \varphi)$ to the point named $(s, \varphi + \beta)$. This holds for $s < 0$ as well, by @def:plr-negative. The curve $r = f(\theta)$ consists of the points named $\big(f(\varphi), \varphi\big)$. Their images are the points named $\big(f(\varphi), \varphi + \beta\big)$. Write $\theta = \varphi + \beta$: these are the points named $\big(f(\theta - \beta), \theta\big)$, which form the curve $r = f(\theta - \beta)$.
:::

For example, $\sin\theta = \cos\left(\theta - \frac{\pi}{2}\right)$, so the circle $r = 2\sin\theta$ is the circle $r = 2\cos\theta$ turned through a quarter turn, as in @fig:plr-circles-lines.

## The Archimedean spiral

::: definition def:plr-spiral (Archimedean spiral)
Let $a > 0$. The **Archimedean spiral** is the polar curve $r = a\theta$ with $\theta \ge 0$.
:::

As $\theta$ grows, the point turns about the pole at a steady rate and moves away from it at a steady rate. Archimedes defined the curve by this motion. Its turns are evenly spaced, as @fig:plr-spiral shows.

::: proposition prop:plr-spiral-gaps (Equal gaps)
On every ray from the pole, the points of the Archimedean spiral $r = a\theta$ follow each other at the distance $2\pi a$.
:::

::: proof
Take the ray at the angle $\alpha$ with $0 \le \alpha < 2\pi$, and a point $P \neq O$ on it. The names of $P$ with a positive radius are $(OP, \alpha + 2\pi k)$. A point named $(a\theta, \theta)$ with $\theta > 0$ has a positive radius $a\theta$, so it lies on the ray only if $\theta = \alpha + 2\pi k$ for some integer $k \ge 0$. Hence the points of the spiral on the ray are at the distances
$$ a\alpha, \quad a\alpha + 2\pi a, \quad a\alpha + 4\pi a, \quad \dots $$
from $O$, and two neighbours are $2\pi a$ apart.
:::

::: figure fig:plr-spiral {fig=s24-plr-spiral width=0.45}
The Archimedean spiral $r = \frac{\theta}{2\pi}$ for $0 \le \theta \le 6\pi$. On the ray at $\frac{\pi}{4}$ its points are at the distances $\frac{1}{8}$, $1\frac{1}{8}$ and $2\frac{1}{8}$, one apart.
:::

::: example ex:plr-record (The groove of a record)
Now we can answer the question of the opening. Seen from above with the pole at the centre, the groove is a piece of an Archimedean spiral, up to a mirror image. The record turns $33\frac{1}{3}$ times a minute, so in 20 minutes it makes about $666.7$ turns. In that time the groove moves in from 146 mm to 60 mm, so by @prop:plr-spiral-gaps the gap between its turns is
$$ 2\pi a = \frac{146 - 60}{666.7} \approx 0.129 \text{ mm}. $$
So $a \approx 0.0205$ mm per radian. Each turn is close to a circle, and the radii of the turns run evenly from 60 to 146 mm, with the average 103 mm. So the groove is about $666.7 \cdot 2\pi \cdot 103 \approx 431\,000$ mm long, about 431 metres. N1 computes such lengths exactly.
:::

## The cardioid

::: definition def:plr-cardioid (Cardioid)
Let $a > 0$. The **cardioid** is the polar curve $r = a(1 + \cos\theta)$.
:::

The radius is never negative: it falls from $2a$ at $\theta = 0$ to $a$ at $\theta = \frac{\pi}{2}$ and to 0 at $\theta = \pi$, and it grows again. Since $\cos(-\theta) = \cos\theta$, the point named $(r, -\theta)$, the mirror image of $(r, \theta)$ in the $x$-axis, lies on the curve whenever $(r, \theta)$ does. So the curve is symmetric in the $x$-axis. It has a sharp point at the pole and the shape of a heart, in Greek *kardia*, as @fig:plr-cardioid shows.

You met this curve in @exr:pmc-cardioid. A wheel of radius 1 rolls around a fixed wheel of radius 1, and a point $P$ of its rim starts at $Q = (1, 0)$. You showed there that after the turn $t$, the point $P$ is at the distance $2(1 - \cos t)$ from $Q$, in the direction $t$. So, with the pole moved to $Q$, the path of $P$ is the polar curve $r = 2(1 - \cos\theta)$. Since $1 - \cos\theta = 1 + \cos(\theta - \pi)$, @prop:plr-turn shows that this is the cardioid $r = 2(1 + \cos\theta)$ turned through a half turn.

::: figure fig:plr-cardioid {fig=s24-plr-cardioid width=0.85}
(a) The cardioid $r = 1 + \cos\theta$ with the points of the table for $\theta = 0, \frac{\pi}{4}, \frac{\pi}{2}, \dots$. (b) The wheel of radius 1 rolling around the fixed wheel draws the cardioid $r = 2(1 - \cos\theta)$ about the pole $Q = (1, 0)$. The point $P$ is at the distance $2(1 - \cos t)$ from $Q$, in the direction $t$.
:::

::: check chk:plr-curves
1. Write $r = 4\cos\theta$ in Cartesian form, and find the centre and the radius of the circle.
2. For the spiral $r = 3\theta$, $\theta \ge 0$, find the gap between the turns and the first point where it crosses the positive $y$-axis.
3. Find the Cartesian coordinates of the points of $r = 2(1 + \cos\theta)$ at $\theta = \frac{\pi}{3}$ and $\theta = \frac{2\pi}{3}$.
4. Which point of the line $r\cos\left(\theta - \frac{\pi}{4}\right) = 2$ is nearest to the pole? Write the line in Cartesian form.
:::
