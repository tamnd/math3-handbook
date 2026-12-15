---
title: The area of a trapezoid
---

A trapezoid has a pair of parallel sides. In this book we call them the two bases of the trapezoid. Its height is the distance between them, at a right angle. The trick of the triangle works for the trapezoid too: two copies make a parallelogram.

## Two trapezoids make a parallelogram

Look at @fig:cutm-trap-double (a). The trapezoid ABCD has parallel sides of 7 cm and 3 cm, and its height is 4 cm. Cut two of them from paper. Turn the copy a half turn and put it against the slanted side BC, as in (b). The two trapezoids make a parallelogram.

::: figure fig:cutm-trap-double {fig=s7-cutm-trap-double width=0.95}
(a) A trapezoid with parallel sides 7 cm and 3 cm and height 4 cm. (b) A copy, turned a half turn about M, makes a parallelogram with it.
:::

Along the bottom of the parallelogram are the long side of the first trapezoid and the short side of the copy: $7 + 3 = 10$ cm. Along the top are the short side and the long side: $3 + 7 = 10$ cm. The height is still 4 cm. So the parallelogram is $10 \times 4 = 40\ \text{cm}^2$, and the trapezoid is half of it: $40 \div 2 = 20\ \text{cm}^2$.

::: proposition prop:cutm-trapezoid (Area of a trapezoid)
A trapezoid has parallel sides $a$ and $b$, and its height $h$ is the distance between them. Its area is the sum of the parallel sides, times the height, divided by 2:
$$\text{area} = (a + b) \times h \div 2.$$
:::

::: proof (Why it works)
Turn a copy of the trapezoid a half turn about the middle of a slanted side, as in @fig:cutm-trap-double. The copy fits on that side. The base of the new shape is $a + b$, and so is its top. Its top and bottom are parallel and the same length, so it is a parallelogram with base $a + b$ and height $h$. By @prop:cutm-para, its area is $(a + b) \times h$. It is made of two trapezoids with the same area, so each one has the area $(a + b) \times h \div 2$.
:::

A parallelogram is a trapezoid too, with $a$ and $b$ the same length. Then the rule gives $(a + a) \times h \div 2 = a \times h$, the rule for a parallelogram. A triangle is like a trapezoid whose top side has shrunk to a point, so $b = 0$. Then the rule gives $a \times h \div 2$, the rule for a triangle. One rule holds all three.

## Two more ways

You can check the rule with other cuts. In @fig:cutm-trap-split (a), the diagonal DB cuts the trapezoid into two triangles. Both have the height 4 cm, because their bases lie on the two parallel sides. The lower one has a base of 7 cm, and the upper one has a base of 3 cm. The area is $7 \times 4 \div 2 + 3 \times 4 \div 2 = 14 + 6 = 20\ \text{cm}^2$.

::: figure fig:cutm-trap-split {fig=s7-cutm-trap-split width=0.95}
(a) A diagonal cuts the trapezoid into two triangles. (b) Cut it halfway up, turn the top piece and put it at the right end: the pieces make a parallelogram 10 cm long and 2 cm high.
:::

In (b), cut the trapezoid halfway up, 2 cm above the base. Turn the top piece a half turn about the right end of the cut. It fits on the right end of the bottom piece. The new shape is a parallelogram with a base of $7 + 3 = 10$ cm and a height of 2 cm, half the old height. Its area is $10 \times 2 = 20\ \text{cm}^2$. This way needs only one trapezoid, and it shows the rule as $(a + b) \times (h \div 2)$.

::: example ex:cutm-bed-c (Bed C)
Bed C in @fig:cutm-opening has parallel sides of 5 m and 3 m, and a height of 3 m. Its area is $(5 + 3) \times 3 \div 2 = 8 \times 3 \div 2 = 12\ \text{m}^2$. So the three beds need $12 + 6 + 12 = 30$ bags of compost.
:::

::: example ex:cutm-field (A field)
A field is a trapezoid with parallel sides of 120 m and 80 m. They are 50 m apart. Its area is $(120 + 80) \times 50 \div 2 = 200 \times 50 \div 2 = 5000\ \text{m}^2$. That is half a hectare, because $1\ \text{ha} = 10\,000\ \text{m}^2$ (Chapter 6).
:::

::: pitfall pit:cutm-trap-sides (Use the parallel sides)
In the rule, $a$ and $b$ are the two parallel sides, and $h$ is the distance between them. Do not use the slanted sides. If the trapezoid lies on its side, turn the page so that the parallel sides go across, and then find the height.
:::

::: check chk:cutm-trapezoid
1. A trapezoid has parallel sides of 6 cm and 10 cm and a height of 5 cm. Find its area.
2. Check your answer to question 1: cut the trapezoid along a diagonal into two triangles, and add their areas.
3. A trapezoid has an area of $36\ \text{cm}^2$ and a height of 4 cm. One parallel side is 7 cm. How long is the other?
:::
