---
title: The length of the circle
---

N1 defined the sine and the cosine by power series (@def:sin, @def:cos), and the number $\pi$ as twice the first positive zero of the cosine (@def:pi). In school, $\pi$ is the ratio of the circumference of a circle to its diameter, and an angle in radians is a length of arc. N1 promised that the two views agree. With arc length we can now prove it.

::: proposition prop:circle-arc-length (Arc length on the unit circle)
For $0 \le \theta \le 2\pi$, the arc of the unit circle $\mathbf{c}(t) = (\cos t, \sin t)$, $0 \le t \le \theta$, from $(1, 0)$ to $(\cos\theta, \sin\theta)$ has length $\theta$. In particular, the unit circle has circumference $2\pi$.
:::

::: proof
By @thm:sin-cos-derivatives the velocity is $\mathbf{c}'(t) = (-\sin t, \cos t)$, and by @prop:sin-sq-add-cos-sq its norm is $\sqrt{\sin^2 t + \cos^2 t} = 1$. The curve is of class $C^1$, so @thm:arc-length-integral gives the length $\int_0^\theta 1 \, dt = \theta$. By @prop:elem-circle the map $t \mapsto \mathbf{c}(t)$ on $[0, 2\pi)$ meets each point of the unit circle exactly once. So for $\theta = 2\pi$ the curve runs once around the circle, and its length $2\pi$ is the circumference.
:::

::: lean prop:circle-arc-length
:::

So the curve $(\cos t, \sin t)$ already has unit speed: the parameter $t$ is the arc length from $(1, 0)$. The number $t$ of @prop:elem-circle is the angle in radians in the school sense, the length of the arc that it cuts from the unit circle, as in @fig:cur-circle-arc (a). The circle of radius $r$, $(r\cos t, r\sin t)$, has the speed $r$, so its arc for the angle $\theta$ has length $r\theta$ and its circumference is $2\pi r$. The ratio of the circumference to the diameter is $\pi$ for each circle.

The angle of A1 between two vectors (@def:angle) is a length too. If $\mathbf{u}$ and $\mathbf{v}$ are unit vectors in the plane at the angle $\theta \in [0, \pi]$, a rotation takes $\mathbf{u}$ to $(1, 0)$ and $\mathbf{v}$ to $(\cos\theta, \pm\sin\theta)$. So the shorter arc of the unit circle from $\mathbf{u}$ to $\mathbf{v}$ has length $\theta$.

::: figure fig:cur-circle-arc {fig=n2-circle-arc width=0.9}
(a) The arc of the unit circle from $(1, 0)$ to $(\cos 2, \sin 2)$ has length 2, the parameter of its end, with an inscribed polygon of 4 sides. (b) The regular hexagon and the regular 12-gon inscribed in the unit circle, with perimeters 6 and about 6.21. The perimeters of the inscribed regular $n$-gons increase to $2\pi \approx 6.28$.
:::

## Polygons in the circle

The definition of arc length by polygons now gives the method of Archimedes. The regular $n$-gon inscribed in the unit circle has the corners $\mathbf{c}(2\pi k/n)$, $k = 0, \dots, n$. Each side subtends the angle $2\pi/n$, so its length is
$$ \lVert \mathbf{c}(2\pi/n) - \mathbf{c}(0) \rVert = \sqrt{(1 - \cos(2\pi/n))^2 + \sin^2(2\pi/n)} = \sqrt{2 - 2\cos(2\pi/n)} = 2\sin(\pi/n) . $$
So the perimeter is $p_n = 2n\sin(\pi/n)$. By the definition of arc length, $p_n \le 2\pi$, and by the proof of @thm:arc-length-integral, $p_n$ tends to $2\pi$ as the mesh $2\pi/n$ tends to 0. N1 gave the same two facts from $\sin x < x$ and from $\sin x / x \to 1$.

Archimedes also used the polygons around the circle, whose perimeters are $2n\tan(\pi/n)$, and N1 proved $n\sin(\pi/n) < \pi < n\tan(\pi/n)$ (@prop:elem-sin-x-tan). The table gives the two bounds for $\pi$ from the $n$-gons that Archimedes used, from the hexagon to the 96-gon.

| $n$ | $n\sin(\pi/n)$ | $n\tan(\pi/n)$ |
| --- | --- | --- |
| 6 | 3.0000 | 3.4641 |
| 12 | 3.1058 | 3.2154 |
| 24 | 3.1326 | 3.1597 |
| 48 | 3.1394 | 3.1461 |
| 96 | 3.1410 | 3.1427 |

From the 96-gons Archimedes found $3\tfrac{10}{71} < \pi < 3\tfrac{1}{7}$, that is $3.1408 < \pi < 3.1429$. The gap shrinks by a factor of about 4 with each doubling of $n$, like the polygon error of @alg:arc-length.

::: check chk:cur-circle
1. What is the length of the arc of the circle of radius 3 from $(3, 0)$ to $(0, 3)$, counterclockwise?
2. The inscribed square of the unit circle has perimeter $p_4$. Compute $p_4$ and compare it with $2\pi$.
:::
