---
title: "Solving any triangle"
---

To solve a triangle is to find its three sides and its three angles from the parts that we know. Chapter 1 solved right triangles. Now we can solve every triangle. The congruence tests of S16 tell us which three parts fix a triangle, and the two laws compute the other parts.

## Four cases

| Known parts | Test of S16 | First step | Then |
| --- | --- | --- | --- |
| three sides (SSS) | @thm:cgr-sss | law of cosines for one angle | law of cosines for a second angle |
| two sides and the angle between them (SAS) | @def:cgr-axiom-sas | law of cosines for the third side | law of cosines for a second angle |
| two angles and a side (ASA or AAS) | @thm:cgr-asa, @thm:pll-aas | angle sum for the third angle | law of sines for the two sides |
| two sides and an angle opposite one of them (SSA) | none | law of sines for a second angle | zero, one or two triangles |

In every case the third angle comes from the angle sum $A + B + C = 180^\circ$. Use the given numbers, not rounded results, when you can. Then the errors do not grow from step to step.

The law of sines gives an angle by its sine, and @pit:law-one-sine applies: the angle can be acute or obtuse. The law of cosines gives an angle by its cosine, and this fixes it (@prop:law-cosine-fixes). So in the cases SSS and SAS, use the law of cosines for the angles. If you use the law of sines there, use it only for an angle opposite a side that is not the longest. Such an angle is acute, since a triangle has at most one angle that is not acute (@cor:pll-one-obtuse) and it is opposite the longest side (@thm:iso-larger-side).

::: example ex:law-sas (Two sides and the angle between them)
Solve the triangle with $b = 8$, $c = 5$ and $A = 110^\circ$.

By the law of cosines, $a^2 = 64 + 25 - 80 \cos 110^\circ \approx 89 + 27.36 = 116.36$, so $a \approx 10.79$. The side $c = 5$ is not the longest, so $C$ is acute, and the law of sines gives $\sin C = \frac{5 \sin 110^\circ}{10.79} \approx 0.4355$, so $C \approx 25.82^\circ$. Then $B \approx 180^\circ - 110^\circ - 25.82^\circ = 44.18^\circ$.
:::

## Two sides and an angle opposite one of them

There is no congruence test SSA, and the reason is in @fig:law-ssa. Let the angle $A$ and the sides $b = CA$ and $a = CB$ be given. Draw the angle $A$ and mark $C$ on one side at the distance $b$ from $A$. The point $B$ lies on the other side of the angle and at the distance $a$ from $C$. So $B$ lies on the circle with the centre $C$ and the radius $a$. This circle can meet the side of the angle at two points, at one point or at none.

::: figure fig:law-ssa {fig=s19-law-ssa width=0.9}
The angle $A = 30^\circ$ with $b = CA = 10$ and $a = 6$. The height from $C$ is 5. The circle with the centre $C$ and the radius 6 meets the other side of the angle at $B_1$ and at $B_2$, so two triangles have these parts.
:::

::: proposition prop:law-ssa (The ambiguous case)
Let the angle $A$ and the sides $a$ and $b$ be given, and let $h = b \sin A$.

1. If $A$ is acute: there is no triangle when $a < h$, one right triangle when $a = h$, two triangles when $h < a < b$, and one triangle when $a \ge b$.
2. If $A$ is right or obtuse: there is one triangle when $a > b$, and none when $a \le b$.
:::

::: proof
Let the second side of the angle be the ray from $A$ along the positive $x$-axis, with $A$ at the origin. Then $C = (b \cos A, b \sin A) = (p, h)$ with $p = b \cos A$, as in the proof of @thm:law-cosines. A point $B = (x, 0)$ has $CB = a$ when $(x - p)^2 + h^2 = a^2$. The triangle exists when $x > 0$, since $B$ must lie on the ray and differ from $A$.

If $a < h$, the equation has no solution. If $a = h$, it has the one solution $x = p$, and the angle at $B$ is a right angle. If $a > h$, it has the two solutions $x = p \pm k$ with $k = \sqrt{a^2 - h^2}$. The larger is positive when $p + k > 0$, and the smaller is positive when $p - k > 0$.

Let $A$ be acute, so $p > 0$, and let $a > h$. Then $p + k > 0$, so there is at least one triangle. Further, $p - k > 0$ means $k < p$, that is, $a^2 - h^2 < p^2$, or $a^2 < p^2 + h^2 = b^2$. So the second solution gives a second triangle exactly when $a < b$.

Let $A$ be right or obtuse, so $p \le 0$. Then $p - k < 0$, and $p + k > 0$ means $k > -p \ge 0$, that is, $a^2 - h^2 > p^2$, or $a > b$.
:::

The name **ambiguous case** for SSA comes from these two triangles. In the case of two triangles, the angles at $B_1$ and $B_2$ are supplementary: the triangle $CB_1B_2$ is isosceles, so its base angles are equal, and the angle $AB_1C$ is supplementary to one of them. This is the pair of angles with one sine from Section 1.

::: example ex:law-two (Two triangles)
Solve the triangle with $A = 30^\circ$, $b = 10$ and $a = 6$ (@fig:law-ssa).

Here $h = 10 \sin 30^\circ = 5$, and $5 < 6 < 10$, so there are two triangles. By the law of sines, $\sin B = \frac{10 \sin 30^\circ}{6} = \frac56$. So $B \approx 56.44^\circ$ or $B \approx 123.56^\circ$.

In the first triangle, $C \approx 180^\circ - 30^\circ - 56.44^\circ = 93.56^\circ$, and $c = \frac{6 \sin 93.56^\circ}{\sin 30^\circ} \approx 11.98$. In the second, $C \approx 26.44^\circ$, and $c \approx 5.34$.
:::

::: example ex:law-one (Only one triangle)
Solve the triangle with $A = 30^\circ$, $b = 10$ and $a = 12$.

Now $a \ge b$, so there is one triangle. The law of sines gives $\sin B = \frac{10 \cdot \frac12}{12} = \frac{5}{12}$, so $B \approx 24.62^\circ$ or $B \approx 155.38^\circ$. The second value is impossible, since $30^\circ + 155.38^\circ > 180^\circ$. So $B \approx 24.62^\circ$, $C \approx 125.38^\circ$ and $c = \frac{12 \sin 125.38^\circ}{\sin 30^\circ} \approx 19.57$.
:::

::: pitfall pit:law-ssa-calculator (The calculator shows one angle)
In the case SSA, the calculator gives only the acute angle $B$. Always test the obtuse angle $180^\circ - B$ too: it gives a second triangle when $A + (180^\circ - B) < 180^\circ$, that is, when $B > A$. If $\sin B > 1$, there is no triangle at all.
:::

::: check chk:law-solving
1. How many triangles have $A = 50^\circ$, $b = 10$ and $a = 8$? And with $a = 7$?
2. Solve the triangle with $a = 7$, $b = 8$ and $c = 9$.
3. Solve the triangle with $A = 120^\circ$, $a = 14$ and $b = 10$.
:::
