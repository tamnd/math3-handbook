---
title: Cut the corner
---

Let $E$ be a sector in the plane, the points between two rays from $0$ with the angle $\theta$, where $0 < \theta < 180°$. Is there a set with a shorter boundary that differs from $E$ only near $0$? Mark the points $a$ and $b$ on the two rays at the distance $t$ from $0$, and remove the triangle with the vertices $0$, $a$ and $b$. The boundary loses two segments of length $t$ and gains the segment from $a$ to $b$, as in @fig:mnsr-opening. This segment has the length $2t \sin \frac\theta2$. So the cut saves the length
$$ s(\theta) \, t = 2t \Big( 1 - \sin \frac\theta2 \Big) > 0 . $$ {#eq:mnsr-saved}

| $\theta$ | $30°$ | $60°$ | $90°$ | $120°$ | $150°$ | $179°$ |
| --- | --- | --- | --- | --- | --- | --- |
| $s(\theta)$ | $1.48236$ | $1.00000$ | $0.58579$ | $0.26795$ | $0.06815$ | $0.00008$ |

The gain is small for a wide angle, but it is never $0$. If the angle of $E$ is larger than $180°$, we fill the corner instead: the complement is a sector with the angle $360° - \theta$. So a set with a corner on its boundary does not have the least perimeter, even if we allow only changes in a small disc.

*An edge in space.* The set $E \times \mathbb{R}$ is a wedge. A cut along the whole edge changes the set far away. So we cut only a prism of length $\ell$ along the edge. This saves $\ell \, s(\theta) \, t$, and it costs the two end triangles of the prism, which have the area $\frac12 t^2 \sin \theta$ each. The cut is a gain as soon as
$$ \ell > t \, \frac{\sin \theta}{s(\theta)} . $$ {#eq:mnsr-prism}
For $\theta = 90°$ the bound is $1.70711 \, t$. We see a pattern here: the product with a line inherits the defect of the corner, at the price of two caps.

::: example ex:mnsr-cross (Two repairs of a cross)
Let $E = \{ x_1 x_2 > 0 \}$. Its boundary is a cross of two lines, and in the unit disc it has the length $4$. The point $0$ is a corner of four sectors with the angle $90°$. We can cut off the two corners of $E$. Then the boundary in the disc consists of the segments from $(1, 0)$ to $(0, 1)$ and from $(-1, 0)$ to $(0, -1)$. Or we fill the two corners of the complement, with the segments from $(-1, 0)$ to $(0, 1)$ and from $(1, 0)$ to $(0, -1)$. Both sets have boundaries of the length $2\sqrt2 = 2.82843$ in the disc. The first repair separates the two parts of $E$, and the second joins them (@fig:mnsr-cross). So a repair is possible, but it is not unique.
:::

::: example ex:mnsr-double-cone (A double cone in space)
Let $a, h > 0$, and let $E = \{ x \in \mathbb{R}^3 : h \sqrt{x_1^2 + x_2^2} < a |x_3| \}$ be the double cone over the two circles of radius $a$ at the heights $\pm h$. Remove from $E$ the part with $|x_3| \le h$. The boundary loses the side of the two cones, and it gains two discs. The side has the area $2\pi a \sqrt{a^2 + h^2}$, and the discs have the area $2\pi a^2$, which is less. The change is bounded. So the vertex is no obstacle for a competitor, for any choice of $a$ and $h$. For $a = h = 1$ the areas are $8.88577$ and $6.28319$.
:::

*Does each singular cone fail in this way?* In this chapter we look at sets of least perimeter in $\mathbb{R}^n$, and the question decides how smooth their boundaries are. If we magnify the boundary at a point, we see a cone in the limit. If the cone is a half-space, then the boundary is smooth near the point. If it is not, then the cone has least perimeter too, and it is singular. So *one* singular cone of least perimeter is the source of all singular points. We show that $\mathbb{R}^2$ and $\mathbb{R}^3$ have none. We also show that a first singular cone in $\mathbb{R}^N$ bounds the dimension of the singular set in all higher dimensions. Chapter 12 finds the number $N$.

::: figure fig:mnsr-cross {fig=n20-mnsr-cross width=0.95}
(a) The cross $\{ x_1 x_2 > 0 \}$ in the unit disc. (b) The corners of the set are cut. (c) The corners of the complement are filled. The boundary in the disc has the length $4$ in (a) and $2.83$ in (b) and (c).
:::

::: check chk:mnsr-opening
1. For which angle does the cut save half of the length $2t$?
2. The cut in @eq:mnsr-saved uses equal distances on both rays. Take the distances $t$ and $t'$ instead. Which inequality shows that the cut still saves something?
3. Why do we not use an infinite cut along the edge of the wedge?
:::
