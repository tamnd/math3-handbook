---
title: "The law of cosines"
---

The law of sines needs an angle and its opposite side. In the lake of @fig:law-opening we know two sides and the angle between them, and no side is opposite a known angle. So the law of sines does not start. We need a law that connects the three sides with one angle.

## The theorem of Pythagoras with a correction

::: theorem thm:law-cosines (The law of cosines)
In every triangle $ABC$,
$$ c^2 = a^2 + b^2 - 2ab \cos C . $$ {#eq:law-cosines}
In the same way, $a^2 = b^2 + c^2 - 2bc \cos A$ and $b^2 = c^2 + a^2 - 2ca \cos B$.
:::

::: proof
Put the triangle in a coordinate plane with $C$ at the origin and $B = (a, 0)$ on the positive $x$-axis, and with $A$ above the $x$-axis (@fig:law-cosines). The angle $C$ has its vertex at the origin, one side along the positive $x$-axis, and the point $A$ on its second side at the distance $b$. So by @def:law-obtuse, $\cos C = \frac{x}{b}$ and $\sin C = \frac{y}{b}$ for $A = (x, y)$. That is, $A = (b \cos C, b \sin C)$. This holds for an acute, a right or an obtuse angle $C$. By the distance formula (@cor:pyt-distance),
$$ c^2 = (b \cos C - a)^2 + (b \sin C)^2 = b^2 \cos^2 C - 2ab \cos C + a^2 + b^2 \sin^2 C . $$
Since $\cos^2 C + \sin^2 C = 1$, this is $a^2 + b^2 - 2ab \cos C$.
:::

::: figure fig:law-cosines {fig=s19-law-cosines width=1}
The vertex $C$ at the origin and $B = (a, 0)$. The vertex $A$ is the point $(b \cos C, b \sin C)$. (a) For an acute angle $C$ its first coordinate is positive. (b) For an obtuse angle $C$ it is negative.
:::

The **law of cosines** contains the theorem of Pythagoras. If $C = 90^\circ$, then $\cos C = 0$ and $c^2 = a^2 + b^2$. For other angles the term $-2ab \cos C$ corrects the sum $a^2 + b^2$. If $C$ is acute, $\cos C > 0$, and $c^2$ is less than $a^2 + b^2$. If $C$ is obtuse, $\cos C < 0$, and $c^2$ is more than $a^2 + b^2$. This is the test of S16 for acute, right and obtuse triangles (@thm:pyt-acute-obtuse), now with an exact amount.

::: example ex:law-lake (Across the lake)
In @fig:law-opening, let $a = CB = 320$ m, $b = CA = 250$ m and $C = 72^\circ$. Then
$$ c^2 = 320^2 + 250^2 - 2 \cdot 320 \cdot 250 \cos 72^\circ \approx 102400 + 62500 - 49442.7 = 115457.3 , $$
so the distance across the lake is $c \approx 339.8$ m.
:::

## Angles from three sides

Solve @eq:law-cosines for $\cos C$:

::: corollary cor:law-cos-angle (The angles from the sides)
In every triangle $ABC$,
$$ \cos C = \frac{a^2 + b^2 - c^2}{2ab}, \qquad \cos A = \frac{b^2 + c^2 - a^2}{2bc}, \qquad \cos B = \frac{c^2 + a^2 - b^2}{2ca} . $$
:::

By @prop:law-cosine-fixes, the cosine fixes the angle. So the three sides fix the three angles, as the test SSS of S16 promised (@thm:cgr-sss). Now we can compute them.

::: example ex:law-sss (The triangle with the sides 4, 5 and 6)
Let $a = 4$, $b = 5$ and $c = 6$. Then
$$ \cos C = \frac{16 + 25 - 36}{40} = \frac18, \qquad \cos A = \frac{25 + 36 - 16}{60} = \frac34 . $$
So $C \approx 82.82^\circ$ and $A \approx 41.41^\circ$, and $B = 180^\circ - A - C \approx 55.77^\circ$. The largest angle is acute, so the triangle is acute. Look at the numbers: $C$ is twice $A$. @exr:law-double proves this.
:::

::: example ex:law-walk (A trip in one triangle)
In @ex:hgt-two-legs, a walker goes 10 km on the bearing $030^\circ$ to $T$, and then 6 km on the bearing $110^\circ$ to $E$. At $T$, the bearing back to the start $S$ is $210^\circ$ (@prop:hgt-back), and the bearing to $E$ is $110^\circ$. So the angle $STE$ is $210^\circ - 110^\circ = 100^\circ$. By the law of cosines,
$$ SE^2 = 10^2 + 6^2 - 2 \cdot 10 \cdot 6 \cos 100^\circ \approx 136 + 20.84 = 156.84 , $$
and $SE \approx 12.52$ km, as in Chapter 3. Here the cosine of the obtuse angle is negative, so the correction term adds to $136$.
:::

::: pitfall pit:law-order (Compute in the right order)
In $a^2 + b^2 - 2ab \cos C$, multiply before you subtract. A common error computes $(a^2 + b^2 - 2ab) \cos C$. Check with $C = 90^\circ$: the correct formula gives $a^2 + b^2$, and the wrong one gives 0.
:::

::: check chk:law-cosines
1. A triangle has $b = 5$, $c = 8$ and $A = 60^\circ$. Find $a$ exactly.
2. Find the largest angle of the triangle with the sides 7, 8 and 13.
3. Is the triangle with the sides 6, 9 and 11 acute, right or obtuse?
:::
