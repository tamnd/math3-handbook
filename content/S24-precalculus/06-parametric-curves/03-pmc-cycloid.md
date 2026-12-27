---
title: "The cycloid"
---

Now we can answer the first question of the chapter. A wheel rolls along a straight line, and we follow one point of its rim.

::: definition def:pmc-cycloid (Cycloid)
A wheel of radius $r$ rolls without slipping along a line. The **cycloid** is the curve traced by a point on the rim of the wheel.
:::

"Without slipping" means that the wheel does not skid: the length of ground that the wheel has covered equals the length of rim that has touched it. This one condition fixes the whole curve.

## The equations

Put the line on the $x$-axis and let the wheel roll to the right, with the point $P$ at the origin $O$ at the start. Let $t$ be the angle, in radians, through which the wheel has turned. @fig:pmc-cycloid-derive shows the wheel at the angle $t = 2.2$.

::: theorem thm:pmc-cycloid (The equations of the cycloid)
After the wheel has turned through the angle $t$, the point is at
$$ x = r(t - \sin t), \qquad y = r(1 - \cos t). $$
:::

::: proof
Let $T$ be the point where the wheel touches the ground, and $C$ its centre. By @prop:rad-arc-sector, the arc $TP$ of the rim has the length $rt$. Since the wheel does not slip, $OT$ also has the length $rt$, so $T = (rt, 0)$ and $C = (rt, r)$.

At the start, the radius $CP$ points straight down, in the direction $(0, -1)$. Rolling to the right, the wheel turns clockwise, so after the angle $t$ the radius $CP$ points in the direction of $(0, -1)$ turned clockwise by $t$. That direction is $(-\sin t, -\cos t)$. Hence
$$ P = C + r(-\sin t, -\cos t) = (rt - r\sin t,\ r - r\cos t). $$
:::

::: figure fig:pmc-cycloid-derive {fig=s24-pmc-cycloid-derive width=0.85}
Deriving the cycloid with $r = 1$ and $t = 2.2$. The ground $OT$ and the arc $TP$ of the rim (both thick) have the same length $rt$. The point $P$ lies at the angle $t$ from the downward radius $CT$. It is at the horizontal distance $r\sin t$ to the left of $C$ and the height $r\cos t$ below it (here $\cos t < 0$, so $P$ is above $C$).
:::

The direction can be checked at a few angles. At $t = \frac{\pi}{2}$ the wheel has made a quarter turn, and $P$ is at the height $r$ on the left of the centre: the formula gives $\left(r\left(\frac{\pi}{2} - 1\right), r\right)$, which is $r$ to the left of $C = \left(\frac{\pi r}{2}, r\right)$. At $t = \pi$ it gives $(\pi r, 2r)$, the top of the wheel.

## The shape of an arch

As $t$ runs from 0 to $2\pi$, the point rises from the ground, reaches the top at $t = \pi$, and comes down again at $t = 2\pi$. So one arch of the cycloid has the width $2\pi r$, the circumference of the wheel, and the height $2r$, the diameter. The arches repeat: $x(t + 2\pi) = x(t) + 2\pi r$ and $y(t + 2\pi) = y(t)$. Between the arches the curve meets the ground in sharp points, called cusps, at $x = 0, \pm 2\pi r, \pm 4\pi r, \dots$.

::: example ex:pmc-reflector (The reflector)
For the bicycle wheel of the opening, $r = 0.35$ metres. Each arch is $2\pi \cdot 0.35 \approx 2.20$ metres wide and $0.70$ metres high. A quarter turn after the reflector touches the road, it is at
$$ \left(0.35\left(\frac{\pi}{2} - 1\right),\ 0.35\right) \approx (0.20,\ 0.35), $$
only 20 centimetres forward but already 35 centimetres up. The arch is steep near the road and flat near the top.
:::

The cycloid has two famous measurements. The area under one arch is $3\pi r^2$, three times the area of the wheel, and the length of one arch is $8r$, four times the diameter. They were found in the 1600s; N2 Multivariable Calculus finds both with integrals, the length in its Chapter 3 and the area in an exercise of its Chapter 13. The notes tell the story.

::: pitfall pit:pmc-radians (The angle $t$ is in radians, and it is not on the picture)
The rolling condition $OT = rt$ holds only when $t$ is in radians. And $t$ is the angle through which the wheel has turned, the angle at $C$ in @fig:pmc-cycloid-derive. It is not the angle of the ray from $O$ to $P$, and not an angle that you can read off the path.
:::

## Points inside and outside the rim

A reflector fixed on a spoke, at the distance $d$ from the centre, moves in the same way with $d$ in place of $r$ in the turning part. The centre is still at $(rt, r)$, so the point is at
$$ x = rt - d\sin t, \qquad y = r - d\cos t. $$
Such a curve is called a trochoid. @fig:pmc-trochoids shows the two kinds.

If $d < r$, the point is inside the rim. Its height $r - d\cos t$ stays between $r - d > 0$ and $r + d$, so it never touches the ground, and the path is a smooth wave. If $d > r$, the point is outside the rim, like the flange of a train wheel, which reaches below the top of the rail to keep the train on the track. At the bottom of each turn the point is below the ground, and the path has loops.

::: figure fig:pmc-trochoids {fig=s24-pmc-trochoids width=0.95}
Two trochoids with $r = 1$, for two turns of the wheel. (a) $d = \frac{1}{2}$: a point on a spoke draws a wave that never reaches the ground. (b) $d = \frac{3}{2}$: a point on the flange of a train wheel draws loops, and dips below the rail at the bottom of each turn.
:::

On each loop the point moves backward, against the motion of the train. To see this near $t = 0$, recall from @thm:nfo-sinc that $\sin t \approx t$ for small $t$. Then $x \approx rt - dt = (r - d)t$, which is negative for small $t > 0$ when $d > r$. So while the train moves forward, the lowest part of its flange moves backward. @sec:pmc-speed makes "moves backward" exact, with a velocity.

::: check chk:pmc-cycloid
1. A wheel of radius 2 has turned through $\frac{\pi}{2}$. Where is the point of the cycloid?
2. At which times is the point of the cycloid on the ground, and where?
3. A wheel of radius 0.3 metres rolls until the reflector, which started at the bottom, first reaches the top. How far has the wheel moved?
4. For which $t$ is the point of the cycloid at the height $r$, the height of the centre?
:::
