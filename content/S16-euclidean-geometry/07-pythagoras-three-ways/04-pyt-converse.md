---
title: The converse
---

The rope of the opening is a triangle with the sides 3, 4 and 5, and $3^2 + 4^2 = 5^2$. The theorem of Pythagoras does not say that its angle is right. The theorem goes from a right angle to an equation, and the rope needs the other direction, from the equation to a right angle. A statement and its converse are different statements (@pit:prf-converse-used), so we need a proof. Euclid gives it as Proposition 48 of Book I, right after the theorem [@heath1908].

::: theorem thm:pyt-converse (Converse of Pythagoras)
Let $ABC$ be a triangle with the sides $a = BC$, $b = CA$ and $c = AB$. If $a^2 + b^2 = c^2$, then the angle at $C$ is a right angle.
:::

The proof builds a second triangle that we know is right, and shows that it is a copy of the first (@fig:pyt-converse).

::: figure fig:pyt-converse {fig=s16-pyt-converse width=0.85}
(a) A triangle $ABC$ with $a^2 + b^2 = c^2$. (b) The right triangle $DEF$ with the legs $FE = a$ and $FD = b$. Its hypotenuse is $c$ by the theorem of Pythagoras, so the two triangles are congruent by SSS.
:::

::: proof
Draw a right angle with the vertex $F$ (Axiom 4), and on its arms choose the points $E$ and $D$ with $FE = a$ and $FD = b$ (Axiom 2), as in @fig:pyt-converse (b).

| Statement | Reason |
| --- | --- |
| 1. $DE^2 = a^2 + b^2$ | the theorem of Pythagoras (@thm:pyt-similar) in $\triangle DEF$, which has a right angle at $F$ |
| 2. $DE^2 = c^2$ | 1, and the given equation $a^2 + b^2 = c^2$ |
| 3. $DE = c$ | 2, and both lengths are positive |
| 4. $\triangle ABC \cong \triangle DEF$ | $BC = EF$, $CA = FD$, $AB = DE$, and SSS (@thm:cgr-sss) |
| 5. $\angle C = \angle F = 90^\circ$ | 4, matching angles of congruent triangles |
:::

The proof uses the theorem itself, in the triangle $DEF$. This is not circular: we use the theorem, which is proved, to prove a different statement, its converse.

::: example ex:pyt-rope (The rope and the builders)
The rope of @fig:pyt-opening has the sides 3, 4 and 5, and $9 + 16 = 25$, so by @thm:pyt-converse the angle opposite the side 5 is a right angle. A builder who checks the corner of a room marks 3 m on one wall and 4 m on the other. If the marks are 5 m apart, the corner is a right angle. If they are 5.1 m apart, the angle is larger than a right angle, as the next theorem shows. For a large building, the builder uses a multiple: 6 m, 8 m and 10 m, or 9 m, 12 m and 15 m.
:::

## Acute or obtuse

The theorem and its converse say: the angle at $C$ is right exactly when $c^2 = a^2 + b^2$. When the angle is not right, the size of $c^2$ tells us more. The proof drops a perpendicular from $A$ to the line $BC$, as in @fig:pyt-acute-obtuse.

::: theorem thm:pyt-acute-obtuse (Acute, right or obtuse)
In a triangle $ABC$ with the sides $a = BC$, $b = CA$ and $c = AB$:

(a) if $\angle C$ is acute, then $c^2 < a^2 + b^2$;

(b) if $\angle C$ is obtuse, then $c^2 > a^2 + b^2$.

So the angle at $C$ is acute, right or obtuse exactly when $c^2$ is less than, equal to or more than $a^2 + b^2$.
:::

::: figure fig:pyt-acute-obtuse {fig=s16-pyt-acute-obtuse width=0.95}
The foot $H$ of the perpendicular from $A$ to the line $BC$, with $x = CH$. (a) If $\angle C$ is acute, $H$ lies on the ray $CB$. (b) If $\angle C$ is obtuse, $H$ lies on the ray opposite to $CB$.
:::

::: proof
Let $H$ be the foot of the perpendicular from $A$ to the line $BC$, let $x = CH$ and $y = AH$. Since $\angle C$ is not a right angle, $H \ne C$, so $x > 0$. By the theorem of Pythagoras in the right triangle $ACH$, $b^2 = x^2 + y^2$.

(b) Let $\angle C$ be obtuse, as in @fig:pyt-acute-obtuse (b). If $H$ were on the ray $CB$, the triangle $ACH$ would have an obtuse angle at $C$ and a right angle at $H$, against the angle sum. So $H$ is on the ray opposite to $CB$, and $C$ lies between $H$ and $B$, so $HB = x + a$. In the right triangle $AHB$,
$$ c^2 = y^2 + (x + a)^2 = (x^2 + y^2) + a^2 + 2ax = a^2 + b^2 + 2ax > a^2 + b^2 . $$

(a) Let $\angle C$ be acute, as in @fig:pyt-acute-obtuse (a). If $H$ were on the ray opposite to $CB$, the angle $\angle ACH$ would form a linear pair with $\angle ACB$ and would be obtuse, which is impossible in the right triangle $ACH$. So $H$ is on the ray $CB$, and $HB = |a - x|$. If $H = B$ then $c = y$ and the formula below still holds. In the right triangle $AHB$,
$$ c^2 = y^2 + (a - x)^2 = (x^2 + y^2) + a^2 - 2ax = a^2 + b^2 - 2ax < a^2 + b^2 . $$

For the last sentence: the three cases for the angle exclude each other, and so do the three cases for the numbers. Each case of the angle gives one case of the numbers, by (a), by (b) and by @thm:pyt-similar, so each case of the numbers comes from exactly one case of the angle.
:::

The two formulas $c^2 = a^2 + b^2 \pm 2ax$ show how far $c^2$ is from $a^2 + b^2$. In S19 the length $x$ becomes $b$ times the cosine of the angle at $C$, and the formulas become one law for all triangles, the cosine rule.

::: example ex:pyt-classify (Which kind of triangle)
A triangle has the sides 7, 8 and 11. Only the largest side can be opposite a right or an obtuse angle (@thm:iso-larger-side), so compare $11^2 = 121$ with $7^2 + 8^2 = 113$. Since $121 > 113$, the angle opposite the side 11 is obtuse. A triangle with the sides 6, 7 and 9 has $81 < 36 + 49 = 85$, so its largest angle is acute, and the triangle is acute.
:::

::: pitfall pit:pyt-largest-side (Test the largest side)
To test whether a triangle is right, put the largest side in the place of $c$. The sides 5, 12 and 13 give $5^2 + 13^2 = 194 \ne 144 = 12^2$. This proves only that the angle opposite the side 12 is not right. In fact it is acute. The test with the largest side, $25 + 144 = 169 = 13^2$, shows that the triangle has a right angle opposite the side 13.
:::

::: check chk:pyt-converse
1. Which of these triples are the sides of a right triangle: 8, 15, 17; 6, 9, 11; 1.5, 2, 2.5; 1, 1, $\sqrt2$?
2. Classify the triangles with the sides 4, 5, 6 and 4, 5, 7 as acute or obtuse.
3. In the proof of @thm:pyt-converse, where does the given equation $a^2 + b^2 = c^2$ enter?
:::
