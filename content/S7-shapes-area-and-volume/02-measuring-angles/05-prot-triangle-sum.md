---
title: The angles of a triangle
---

Draw any triangle, large or small, thin or fat. Measure its three angles and add them. In this section you find out what you get, and why you always get it.

## Measure and add

Lan, Ben and Kim each draw a triangle and measure its angles.

| Child | Angles | Sum |
| --- | --- | --- |
| Lan | $40^\circ$, $62^\circ$, $76^\circ$ | $178^\circ$ |
| Ben | $90^\circ$, $35^\circ$, $56^\circ$ | $181^\circ$ |
| Kim | $105^\circ$, $30^\circ$, $45^\circ$ | $180^\circ$ |

The three triangles look different, but the three sums are close to $180^\circ$. Each reading can be off by a degree, so Lan and Ben may have made small errors. Is the sum always $180^\circ$? Measuring many triangles cannot tell us that for sure. We need a reason.

## Tear off the corners

Cut a triangle out of paper. Shade its three corners. Then tear off the three corners and put them side by side, with their tips at one point, as in @fig:prot-tear.

::: figure fig:prot-tear {fig=s7-prot-tear width=1}
(a) A paper triangle with corners of $50^\circ$, $60^\circ$ and $70^\circ$. (b) The three torn corners fit side by side on a straight line: $50^\circ + 70^\circ + 60^\circ = 180^\circ$.
:::

The three corners fit together on a straight line. They fill a straight angle, so they make $180^\circ$. Try it with a different triangle. You get a straight line every time. This is a good test, but it is not yet a reason. Next comes the reason.

## Why the sum is always 180 degrees

First we need one fact about parallel lines. Draw two parallel lines and a third line that crosses both, so that you see the letter Z. The two angles in the corners of the Z are equal. To see this, cut out the Z shape and turn it half a turn about the middle of its slanted stroke. The Z lands on itself, and each corner angle lands on the other one.

::: proposition prop:prot-triangle-sum (The angles of a triangle)
In every triangle, the three angles add up to $180^\circ$.
:::

::: proof (Why it works)
Take a triangle ABC, as in @fig:prot-parallel. Call its angles a at A, b at B and c at C. Draw the line through C parallel to the side AB. The side CA and the two parallel lines make a Z, so the angle between the new line and CA, on the left of C, is equal to a. In the same way, the side CB makes a second Z, so the angle on the right of C is equal to b. At C the three angles a, c and b lie side by side on the new straight line. By @prop:prot-on-a-line they add up to $180^\circ$. So $a + b + c = 180^\circ$. We used no sizes of this triangle, so the proof works for every triangle.
:::

::: figure fig:prot-parallel {fig=s7-prot-parallel width=0.6}
A triangle ABC with the line through C parallel to AB. Arrow marks show the two parallel lines. The angle a at A appears again at C on the left, and the angle b at B appears again at C on the right.
:::

::: example ex:prot-missing-triangle (The missing angle)
Two angles of a triangle are $48^\circ$ and $67^\circ$. Together they make $48 + 67 = 115$ degrees. So the third angle is $180 - 115 = 65$ degrees.
:::

::: example ex:prot-right-triangle (A triangle with a right angle)
One angle of a triangle is a right angle and a second is $34^\circ$. The other two angles make $180 - 90 = 90$ degrees together. So the third angle is $90 - 34 = 56$ degrees.
:::

::: pitfall pit:prot-two-obtuse (Two large angles do not fit)
Ben tries to draw a triangle with two obtuse angles, $100^\circ$ and $95^\circ$. He cannot do it: the two angles make $195^\circ$, more than all three angles together. A triangle has at most one right angle or obtuse angle. The other two angles are always acute.
:::

## Four sides and more

A four sided shape has four angles. Draw a line from one corner to the opposite corner, as in @fig:prot-polygons (a). This line is a diagonal. It cuts the shape into two triangles.

::: figure fig:prot-polygons {fig=s7-prot-polygons width=0.95}
(a) One diagonal cuts a four sided shape into two triangles, so its angles make $2 \times 180^\circ = 360^\circ$. (b) Two diagonals from one corner cut a five sided shape into three triangles, so its angles make $3 \times 180^\circ = 540^\circ$.
:::

::: proposition prop:prot-four-sides (The angles of a four sided shape)
In a four sided shape with no corner pointing inward, the four angles add up to $360^\circ$.
:::

::: proof (Why it works)
The diagonal cuts the shape into two triangles. The angles of the two triangles together make up the four angles of the shape: two angles of the shape are cut in two parts by the diagonal, and the parts belong to different triangles. Each triangle gives $180^\circ$, so the four angles make $180 + 180 = 360$ degrees.
:::

A rectangle checks the rule: it has four right angles, and $4 \times 90 = 360$. In the same way, a five sided shape is three triangles, so its angles make $3 \times 180 = 540$ degrees.

::: check chk:prot-triangle
1. Two angles of a triangle are $70^\circ$ and $50^\circ$. How large is the third angle?
2. Can a triangle have the angles $90^\circ$, $60^\circ$ and $40^\circ$? Say why.
3. Three angles of a four sided shape are $90^\circ$, $90^\circ$ and $70^\circ$. How large is the fourth?
:::
