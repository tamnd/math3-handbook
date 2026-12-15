---
title: The triangle inequality
---

In S12, Chapter 3, you built triangles from three sticks, and you found that sticks of 3 cm, 4 cm and 8 cm do not close up into a triangle. The rule is that each side must be shorter than the other two together. S12 called this rule the triangle inequality and checked it with a ruler and a compass. Now we prove it from the axioms.

::: theorem thm:iso-triangle-inequality (The triangle inequality)
In each triangle $ABC$,
$$ AB + BC > AC. $$ {#eq:iso-triangle-inequality}
The same holds for each side: the sum of any two sides is greater than the third.
:::

The proof extends the side $AB$ beyond $B$, as in @fig:iso-triangle-inequality.

::: figure fig:iso-triangle-inequality {fig=s16-iso-triangle-inequality width=0.6}
Extend $AB$ beyond $B$ to $D$ with $BD = BC$. Then $AD = AB + BC$, the triangle $BCD$ is isosceles, and in $\triangle ACD$ the angle at $C$ is larger than the angle at $D$.
:::

::: proof
On the ray opposite to $BA$ choose the point $D$ with $BD = BC$ (Axiom 2), as in @fig:iso-triangle-inequality. Then $B$ is between $A$ and $D$, so $AD = AB + BD = AB + BC$.

| Statement | Reason |
| --- | --- |
| 1. $\angle BCD = \angle BDC$ | $BC = BD$, and @thm:cgr-base-angles in $\triangle BCD$ |
| 2. $B$ is in the interior of $\angle ACD$ | $B$ is between $A$ and $D$ |
| 3. $\angle ACD = \angle ACB + \angle BCD > \angle BCD$ | 2, and Axiom 4 (c) |
| 4. $\angle ACD > \angle ADC$ | 3 and 1, since $\angle ADC = \angle BDC$ |
| 5. $AD > AC$ | 4, and @thm:iso-larger-side (b) in $\triangle ACD$ |
| 6. $AB + BC > AC$ | 5, since $AD = AB + BC$ |

The names of the vertices are arbitrary, so the same proof works for each side.
:::

The inequality is strict because $A$, $B$ and $C$ are not collinear. For three collinear points, $AB + BC = AC$ when $B$ is between $A$ and $C$, as in Chapter 1. Together, for any three points,
$$ AB + BC \ge AC, $$
with equality exactly when $B$ is on the segment $AC$. The shortest way from $A$ to $C$ through a point $B$ is the way with $B$ on the straight segment.

::: corollary cor:iso-difference (A side is more than the difference of the others)
In each triangle, $|AB - BC| < AC < AB + BC$.
:::

::: proof
The right inequality is @eq:iso-triangle-inequality. For the left one, apply the theorem to the other two sides: $AC + BC > AB$ gives $AB - BC < AC$, and $AC + AB > BC$ gives $BC - AB < AC$. These two say $|AB - BC| < AC$.
:::

::: example ex:iso-which-triangles (Which three lengths make a triangle?)
It is enough to compare the longest length with the sum of the other two.

(a) 3, 4 and 8: $3 + 4 = 7 < 8$, so there is no such triangle.

(b) 5, 5 and 9: $5 + 5 = 10 > 9$, so the triangle exists. It is isosceles, and thin.

(c) 2, 3 and 5: $2 + 3 = 5$, not more than 5. The three points would be collinear, so there is no triangle.
:::

Why is it enough to check the longest length? If $c$ is the longest of $a$, $b$, $c$, then $a + c > b$ and $b + c > a$ hold at once, so only $a + b > c$ can fail. That the check is also sufficient, so that a triangle with the sides $a$, $b$, $c$ exists when $a + b > c$, needs the axiom of Chapter 11 that two circles meet.

::: example ex:iso-third-side (The possible third sides)
Two sides of a triangle are 4 cm and 9 cm. By @cor:iso-difference, the third side $x$ satisfies $9 - 4 < x < 9 + 4$, that is $5 < x < 13$. If the triangle is also isosceles, $x$ is 4 or 9, and only $x = 9$ is between 5 and 13. So the third side is 9 cm.
:::

::: example ex:iso-road-crossing (A path across a road)
Two villages $A$ and $B$ lie on different sides of a straight road $\ell$. A path goes from $A$ to a point $X$ of the road and then on to $B$. Which $X$ makes the path $AX + XB$ shortest? By Axiom 3 (b) the segment $AB$ meets $\ell$ at a point $X_0$, and $AX_0 + X_0B = AB$. For any other point $X$ of $\ell$, the points $A$, $X$, $B$ are not collinear, since the line $AB$ meets $\ell$ only at $X_0$. So $AX + XB > AB$ by the triangle inequality. The best point is $X_0$, where the straight segment $AB$ crosses the road. When $A$ and $B$ are on the same side of $\ell$ the question is harder; @exr:iso-heron-reflection solves it.
:::

::: pitfall pit:iso-straight-line-proof (A proof that the straight line is shortest)
"The segment $AC$ is the shortest path from $A$ to $C$, so $AB + BC > AC$." This argument uses what it must prove. The statement that a straight segment is shorter than a path with a corner is the triangle inequality. A proof must reach it from the axioms, as above.
:::

::: check chk:iso-triangle-inequality
1. Is there a triangle with the sides 6, 7 and 12? With 6, 7 and 13?
2. Two sides of a triangle are 7 and 3. Which whole numbers can the third side be?
3. Points $A$, $B$, $C$ have $AB = 4$, $BC = 6$ and $AC = 10$. What can you say about them?
:::
