---
title: Exercises
---

::: exercise exr:arch-sqrt3 {level=1}
Show by squaring that $265/153 < \sqrt3 < 1351/780$. Then show that the two bounds differ by exactly $1/39780$.
:::

::: exercise exr:arch-pi-width {level=1}
Write $3\tfrac{10}{71}$ and $3\tfrac17$ as decimals to six places. Show that the interval between them has the length $1/497$, and that $3.14159$ lies in it.
:::

::: exercise exr:arch-unit-segment {level=1}
For the segment of $y = x^2$ under the line $y = 1$, find the area by an integral and the area of the triangle with vertices $(-1, 1)$, $(1, 1)$ and $(0, 0)$. Then show that each of the two triangles of the next round in @ex:arch-segment-unit has the area $\frac18$.
:::

::: exercise exr:arch-finite-sum {level=1}
Check $a + \frac{a}{4} + \frac{a}{16} + \frac13 \cdot \frac{a}{16} = \frac43 a$. Then prove @eq:arch-finite-sum in a second way: multiply the finite sum $\sum_{k=0}^n 4^{-k}$ by $1 - \frac14$.
:::

::: exercise exr:arch-sphere-surface {level=1}
Show that a sphere of radius $r$ has two thirds of the volume of its cylinder, and two thirds of the surface of the cylinder with its bases. Then show that the curved surface of the cylinder, without the bases, equals the surface of the sphere.
:::

::: exercise exr:arch-doubling-bisector {level=2}
Prove the two recurrences of @prop:arch-doubling from @eq:arch-bisector, with no half-angle formula. Use $\cot(\pi/n) = n/P_n$ and $\csc(\pi/n) = n/p_n$, and the rule $\csc^2 - \cot^2 = 1$ at the angle $\pi/n$.
:::

::: exercise exr:arch-p96 {level=2}
Compute, with a program or a calculator. Start from $P_6 = 2\sqrt3$ and $p_6 = 3$, and apply @prop:arch-doubling four times. Give $P_{96}$ and $p_{96}$ to six decimals, and the width $P_{96} - p_{96}$.
:::

::: exercise exr:arch-lever-integrals {level=2}
Take the parabola $y = 1 - x^2$ and the chord from $A = (-1, 0)$ to $C = (1, 0)$. Find the points $F$, $K$ and $H$ of Method Proposition 1, the slices $s(x)$ and $t(x)$, and the distance of each slice from $K$. Show that the slices balance, and that the moments are equal as two integrals. Deduce the area of the segment.
:::

::: exercise exr:arch-spiral-60 {level=2}
Take the spiral $r = \theta/\pi$. Trisect the angle of $60^\circ$ with it, as in @prop:arch-spiral-trisect: find $OQ$, the radius of the circle and the angle of $R$. Then explain why ruler and compass cannot find the point where this circle meets the spiral.
:::

::: exercise exr:arch-neusis-exists {level=2}
Let a circle have centre $O$ and radius $r$, and let $0 < \angle AOE < 135^\circ$ with $x = \angle AOE / 3$. Put $C$ on the ray $OD$ opposite to $E$ with $OC = 2r\cos x$. Show that a line through $C$ meets the circle at $B$ and $A$, with $B$ between $C$ and $A$ and $BC = r$. What goes wrong at $135^\circ$?
:::

::: exercise exr:arch-parabola-cone {level=2}
Take the cone with $\tan\alpha = \frac34$ and the point $P$ at the distance $s = 5$ from the apex. Cut the cone by the plane through $P$ parallel to a generator, as in @prop:arch-symptoms with $\varphi = \alpha$. Find $\ell$ directly from the equation of the cone, with no use of @eq:arch-symptom. Then find the ordinates at $x = 5$.
:::

::: exercise exr:arch-hyperbola {level=2}
Put $\ell = 2b^2/a$ and $d = 2a$ in the symptom of the hyperbola, $y^2 = \ell x + \frac{\ell}{d}x^2$. Show that the shift $X = x + a$ gives $X^2/a^2 - y^2/b^2 = 1$.
:::

::: exercise exr:arch-fact3 {level=3}
Prove fact 3 of @thm:arch-circle-area: for each $e > 0$ there are an inscribed and a circumscribed regular polygon whose areas differ from $C$ by less than $e$. Start from the squares and double the number of sides. For both kinds of polygon, show that each doubling takes away more than half of the gap between the polygon and the circle. Then use @lem:eucl-x1.
:::

::: exercise exr:arch-convergence {level=3}
Let $\theta = \pi/n$. Show that $P_n - p_n = n\tan\theta\,(1 - \cos\theta)$. For $n \ge 6$, show that $P_n - p_n \le \pi^3/(\sqrt3\,n^2) < 18/n^2$. Deduce that $P_n$ and $p_n$ tend to $\pi$.
:::

::: exercise exr:arch-multitude {level=4 source=netzsaitotchernetska2001}
Read, open. Read Netz, Saito and Tchernetska [@netzsaitotchernetska2001, pp. 25-26] and Method Proposition 14 in Heath's translation [@heath1912, from p. 43]. Write what the argument needs from the phrase "equal in multitude". Then write what a modern reader might add, and which of these additions the text supports.
:::

## Talk about it

1. Archimedes says that the lever "has given a sort of indication" and no proof. A computer that evaluates an integral to twenty decimals also gives an indication. What would turn either one into a proof?
2. Heath writes that all authorities give the three names to Apollonius, but the word for ellipse stands three times in the manuscripts of Archimedes, who lived earlier. Heath decides that the word does not belong there. What would you want to see before you agree with him, and how should a history book state such a fact?
3. Before 1906 no one could read the Method. What would we believe about how Archimedes found his results if the palimpsest had stayed lost?
