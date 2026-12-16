---
title: "How fast does the point move?"
---

A parametric curve knows the time, so we can ask how fast the point moves and in which direction. In S9 the average speed was the distance divided by the time. For a point in the plane we keep the direction too, and divide the change of position by the time.

## Average velocity

Over the time from $t$ to $t + h$, the point moves from $P(t)$ to $P(t + h)$. Its average velocity is the vector
$$ \frac{P(t + h) - P(t)}{h} = \left(\frac{x(t + h) - x(t)}{h},\ \frac{y(t + h) - y(t)}{h}\right). $$
It points along the chord from $P(t)$ to $P(t + h)$, and its length is the length of the chord divided by the time.

::: definition def:pmc-velocity (Velocity and speed)
Suppose that, as $h$ comes close to 0, the two coordinates of the average velocity come close to the numbers $u$ and $v$. Then the vector $(u, v)$ is the velocity of the point at the time $t$, and its length $\sqrt{u^2 + v^2}$ is the speed.
:::

The words "comes close to" are used here as in @sec:new-from-old, where $\frac{\sin x}{x}$ came close to 1. N1 makes them exact. For now we compute: shrink $h$, simplify, and see which numbers remain.

## Motion on a circle

@fig:pmc-secant shows the average velocities of the point $x = \cos t$, $y = \sin t$ for three time steps. As $h$ shrinks, the chord turns toward the line that touches the circle, and the arrow settles down.

::: figure fig:pmc-secant {fig=s24-pmc-secant width=0.6}
Average velocities on the unit circle at $t = 0.6$, for $h = 1.2$, $0.6$ and $0.3$: each arrow is the chord from $P(t)$ to $P(t + h)$ divided by $h$. As $h$ shrinks they turn toward the velocity $(-\sin t, \cos t)$ (thick), which touches the circle.
:::

::: proposition prop:pmc-circle (Velocity on a circle)
The point $x = r\cos\omega t$, $y = r\sin\omega t$, with $r > 0$ and $\omega > 0$, has the velocity
$$ (-r\omega\sin\omega t,\ r\omega\cos\omega t) $$
at the time $t$. It is at right angles to the radius, and the speed is $r\omega$.
:::

::: proof
First let $r = \omega = 1$. By the addition formula,
$$ \frac{\cos(t + h) - \cos t}{h} = -\sin t \cdot \frac{\sin h}{h} - \cos t \cdot \frac{1 - \cos h}{h}. $$
As $h$ comes close to 0, $\frac{\sin h}{h}$ comes close to 1 by @thm:nfo-sinc. Also $1 - \cos h = 2\sin^2\frac{h}{2}$, so
$$ \frac{1 - \cos h}{h} = \sin\frac{h}{2} \cdot \frac{\sin(h/2)}{h/2}, $$
which comes close to $0 \cdot 1 = 0$. So the first coordinate comes close to $-\sin t$. In the same way
$$ \frac{\sin(t + h) - \sin t}{h} = \cos t \cdot \frac{\sin h}{h} - \sin t \cdot \frac{1 - \cos h}{h} $$
comes close to $\cos t$.

In general, put $s = \omega t$ and $k = \omega h$. Then
$$ \frac{r\cos(\omega(t + h)) - r\cos\omega t}{h} = r\omega \cdot \frac{\cos(s + k) - \cos s}{k}, $$
and $k$ comes close to 0 with $h$, so this comes close to $-r\omega\sin s$. The second coordinate is the same. The dot product of the velocity with the radius $(r\cos s, r\sin s)$ is $-r^2\omega\cos s\sin s + r^2\omega\sin s\cos s = 0$, and the length of the velocity is $r\omega\sqrt{\sin^2 s + \cos^2 s} = r\omega$.
:::

The speed $r\omega$ agrees with @prop:rad-speed, which found it from the length of an arc. Now we also know the direction: along the line that touches the circle, at right angles to the radius. A stone let go from a sling flies off along this line.

## A thrown ball

A ball is thrown from the ground with the speed $v$ at the angle $\alpha$ above the horizontal. Its velocity at the start is $(v\cos\alpha, v\sin\alpha)$. If we ignore the air, the horizontal motion keeps its speed, and gravity pulls the height down by $\frac{1}{2}gt^2$ in the time $t$, where $g \approx 9.8$ metres per second squared. So
$$ x = vt\cos\alpha, \qquad y = vt\sin\alpha - \tfrac{1}{2}gt^2. $$
These are the equations that Galileo found. @fig:pmc-projectile draws them for four angles.

::: proposition prop:pmc-projectile (The path of a thrown ball)
Let $0 < \alpha < 90^\circ$. The ball moves on the parabola
$$ y = x\tan\alpha - \frac{g}{2v^2\cos^2\alpha}\,x^2, $$
with the velocity $(v\cos\alpha,\ v\sin\alpha - gt)$ at the time $t$. It lands at the distance $R = \frac{v^2\sin 2\alpha}{g}$, which is largest for $\alpha = 45^\circ$, and rises to the height $H = \frac{v^2\sin^2\alpha}{2g}$.
:::

::: proof
Eliminate $t$: from the first equation $t = \frac{x}{v\cos\alpha}$, and substituting into the second gives the parabola. For the velocity, the first coordinate of the average velocity is $v\cos\alpha$ for every $h$. The second is
$$ \frac{v(t + h)\sin\alpha - \frac{1}{2}g(t + h)^2 - vt\sin\alpha + \frac{1}{2}gt^2}{h} = v\sin\alpha - gt - \tfrac{1}{2}gh, $$
which comes close to $v\sin\alpha - gt$. The ball lands when $y = t\left(v\sin\alpha - \frac{1}{2}gt\right) = 0$ with $t > 0$, at $t = \frac{2v\sin\alpha}{g}$. Then $x = \frac{2v^2\sin\alpha\cos\alpha}{g} = \frac{v^2\sin 2\alpha}{g}$, by the double-angle formula. This is largest when $\sin 2\alpha = 1$, that is, $\alpha = 45^\circ$. The ball is highest when the vertical part of the velocity is 0, at $t = \frac{v\sin\alpha}{g}$, halfway to the landing time, and there $y = \frac{v^2\sin^2\alpha}{g} - \frac{v^2\sin^2\alpha}{2g} = \frac{v^2\sin^2\alpha}{2g}$.
:::

::: figure fig:pmc-projectile {fig=s24-pmc-projectile width=0.85}
A ball thrown at 20 metres per second at the angles $30^\circ$, $45^\circ$, $60^\circ$ and $75^\circ$. The angle $45^\circ$ goes furthest, 40.8 metres. The angles $30^\circ$ and $60^\circ$ land at the same point, 35.3 metres away, because $\sin 60^\circ = \sin 120^\circ$.
:::

## The rolling wheel

Now the last question of the opening. Let a wheel of radius $r$ turn through the angle $t$ in the time $t$, so that its centre $(rt, r)$ moves to the right with the speed $r$. A point of the rim moves on the cycloid of @thm:pmc-cycloid.

::: theorem thm:pmc-wheel (The velocity of a point of a rolling wheel)
The point $x = r(t - \sin t)$, $y = r(1 - \cos t)$ has the velocity
$$ \big(r(1 - \cos t),\ r\sin t\big) $$
and the speed $2r\left|\sin\frac{t}{2}\right|$. The velocity is at right angles to the line from the point to the point of contact $T = (rt, 0)$, and the speed is the distance from the point to $T$.
:::

::: proof
The average velocity is
$$ \left(r - r\cdot\frac{\sin(t + h) - \sin t}{h},\ -r\cdot\frac{\cos(t + h) - \cos t}{h}\right). $$
By the proof of @prop:pmc-circle, the two quotients come close to $\cos t$ and $-\sin t$. So the velocity is $(r - r\cos t, r\sin t)$. Its squared length is
$$ r^2\left(1 - 2\cos t + \cos^2 t + \sin^2 t\right) = 2r^2(1 - \cos t) = 4r^2\sin^2\frac{t}{2}. $$
The vector from $T$ to the point is $(-r\sin t, r - r\cos t)$. Its dot product with the velocity is $-r^2\sin t(1 - \cos t) + r^2\sin t(1 - \cos t) = 0$, and its squared length is $r^2\sin^2 t + r^2(1 - \cos t)^2 = 2r^2(1 - \cos t)$, the same as for the velocity.
:::

The velocity of the point is the velocity $(r, 0)$ of the centre plus the velocity $(-r\cos t, r\sin t)$ of turning about the centre. At the top, $t = \pi$, the two are equal and add up: the speed is $2r$, twice the speed of the bicycle. At the bottom, $t = 0$, they cancel: the point that touches the road is at rest at that moment. The theorem says more. At each moment the wheel turns about its point of contact, as if it were pinned there. Every point moves at right angles to its line to $T$, with a speed in proportion to its distance from $T$. @fig:pmc-wheel-velocity shows this.

::: figure fig:pmc-wheel-velocity {fig=s24-pmc-wheel-velocity width=0.75}
The velocities of seven points of a rolling wheel, drawn at half scale, and the velocity of the centre. Each arrow is at right angles to the dashed line from the point of contact $T$, and its length is in proportion to the distance from $T$. The top moves twice as fast as the centre, and $T$ is at rest.
:::

So the answers to the opening questions are these. The reflector draws arches 2.2 metres wide and 0.7 metres high. Its speed changes all the time: it is 0 when the reflector touches the road and twice the speed of the bicycle at the top. In a photograph of a moving bicycle, the spokes at the top of the wheel are blurred, and the spokes near the road are sharp.

::: pitfall pit:pmc-average (An average velocity can hide the motion)
Over one whole turn of a circle, the point comes back to where it started, so its average velocity is the zero vector, although it moved the whole time. The average velocity over a long time says little about the motion at one moment. That is why we let $h$ come close to 0.
:::

::: check chk:pmc-speed
1. Find the average velocity of $x = 2t$, $y = t^2$ from $t = 1$ to $t = 3$.
2. Find the velocity of $x = 2t$, $y = t^2$ at the time $t$, and the speed at $t = 1$.
3. A ball is thrown at 30 metres per second at $30^\circ$. With $g = 9.8$, how far away does it land?
4. A bicycle rides at 5 metres per second. How fast does the reflector move when it is level with the centre of the wheel?
:::
