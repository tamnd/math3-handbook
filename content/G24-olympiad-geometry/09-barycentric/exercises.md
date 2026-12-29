---
title: Exercises
---

Before you compute, write the triple of each point with colons, and normalize only for distances and circles. Test each answer on the triangle $14$, $15$, $13$.

::: exercise exr:bry-ten-points {level=1}
Write the coordinates of ten points. They are the midpoints $M_a$, $M_b$, $M_c$ of the sides and the feet of the three altitudes. Then come the touch points $D$ and $D'$ on $BC$ of the incircle and of the excircle opposite $A$, and the excentres $I_b$ and $I_c$.
:::

::: exercise exr:bry-regions {level=1}
Which two of $(2 : -1 : 1)$, $(1 : 1 : -3)$, $(-1 : -1 : 3)$ are the same point? Normalize each triple and find its region in @fig:bry-areas (b).
:::

::: exercise exr:bry-midline {level=1}
Show that the line through $M_b$ and $M_c$ is $x = y + z$. Show that it is parallel to $BC$, and find where it meets the median from $A$.
:::

::: exercise exr:bry-incentre-distance {level=1}
Show with @thm:bry-distance that $\lvert AI \rvert^2 = bc(s - a)/s$.
:::

::: exercise exr:bry-euler-line {level=2}
Show that $O$, $G$, $H$ are collinear: the row of $O$ in the determinant is $\sigma (1, 1, 1)$ minus the row of $H$, where $\sigma = S_A S_B + S_B S_C + S_C S_A$.
:::

::: exercise exr:bry-nagel-line {level=2}
Show that $N_a = 3G - 2I$ for the normalized triples. If you have read Chapter 6, compare with @thm:hmt-nagel-line.
:::

::: exercise exr:bry-bisector-length {level=2}
The bisector from $A$ meets $BC$ at $(0 : b : c)$. Find its length with @thm:bry-distance, and compare with @cor:lgt-bisector.
:::

::: exercise exr:bry-euler-formula {level=2}
Find the power of $I$ with respect to the circumcircle. Use $abc = 4RK$ and $K = rs$ to get $\lvert OI \rvert^2 = R^2 - 2Rr$ (@thm:tcc-euler-relation).
:::

::: exercise exr:bry-incircle-touch {level=2}
Put $x = 0$ in the equation of the incircle. Show that the result is $\bigl( (s - b) y - (s - c) z \bigr)^2 = 0$, so the incircle meets $BC$ only at $D$.
:::

::: exercise exr:bry-excircle {level=2}
Show that the excircle opposite $A$ has the powers $s^2$, $(s - c)^2$, $(s - b)^2$ at $A$, $B$, $C$.
:::

::: exercise exr:bry-line-oi {level=3}
Let $ABC$ be a triangle that is not equilateral. Show that the line $OI$ is $\sum bc(b - c)(s - a)\, x = 0$, the sum over the three cyclic shifts. What is it for $b = c$?
:::

::: exercise exr:bry-bic-circle {level=3}
Show that the circle through $B$, $C$, $I$ has the powers $(bc, 0, 0)$. Show that $I_a$ is on it, and compare with @cor:tcc-incentre-excentre.
:::

::: exercise exr:bry-touch-area {level=3}
Show that the triangle $DEF$ of the touch points of the incircle has the area $\tfrac{r}{2R}\, K$.
:::

::: exercise exr:bry-symmedian-squares {level=3}
Let $d_a$, $d_b$, $d_c$ be the signed distances of a point $P$ from $BC$, $CA$, $AB$, positive on the side of the triangle. Show that $a d_a + b d_b + c d_c = 2K$ for every $P$. Then show that $d_a^2 + d_b^2 + d_c^2$ is least exactly at the symmedian point, with the value $4K^2/(a^2 + b^2 + c^2)$.
:::

::: exercise exr:bry-newton-line {level=3}
Prove @thm:cev-newton-line by coordinates. Take three of the four lines as the side lines of $ABC$, and the fourth as $px + qy + rz = 0$.
:::

::: exercise exr:bry-imo1991 {level=4 source=imo1991}
(IMO 1991, Problem 1 [@imo1991].) Let $I$ be the incentre of the triangle $ABC$. The bisectors of the angles $A$, $B$, $C$ meet the opposite sides at $A'$, $B'$, $C'$. Prove that
$$ \frac14 < \frac{\lvert AI \rvert \cdot \lvert BI \rvert \cdot \lvert CI \rvert}{\lvert AA' \rvert \cdot \lvert BB' \rvert \cdot \lvert CC' \rvert} \le \frac{8}{27} . $$
:::

## Talk about it

- In @ex:bry-imo2013 the synthetic proof found a point $Z$ that the coordinates never saw. Which proof would you write in a competition, and why?
- The sign of a coordinate tells the side of a line. Find a problem of this chapter where a sign decided a case.
- Which of the centres in @prop:bry-centres would you use as a vertex of a new reference triangle, and when?
