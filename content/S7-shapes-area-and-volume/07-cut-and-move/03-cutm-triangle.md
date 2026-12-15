---
title: The area of a triangle
---

A triangle does not turn into a rectangle with one cut. But two triangles that are the same make a parallelogram, and you know the area of a parallelogram. So a triangle is half of a parallelogram.

## Two triangles make a parallelogram

Cut two triangles from paper that are the same. Fold a sheet in two and cut through both layers, and you get two that fit on each other. Put one on the table: it is the triangle ABC in @fig:cutm-tri-double (a), with base 5 cm and height 3 cm. Turn the other one a half turn, and put it against the side BC. The two triangles make a parallelogram, as in (b).

::: figure fig:cutm-tri-double {fig=s7-cutm-tri-double width=0.95}
(a) A triangle with base 5 cm and height 3 cm. (b) A copy of it, turned a half turn about M, the middle of BC, makes a parallelogram with it.
:::

The parallelogram has the same base as the triangle, 5 cm, and the same height, 3 cm. Its area is $5 \times 3 = 15\ \text{cm}^2$. It is made of two triangles that are the same, so each triangle is half of it: $15 \div 2 = 7.5\ \text{cm}^2$.

::: proposition prop:cutm-triangle (Area of a triangle)
The area of a triangle is its base times its height, divided by 2:
$$\text{area} = \text{base} \times \text{height} \div 2.$$
The height must go with the base. You can choose any side as the base.
:::

::: proof (Why it works)
Turn a copy of the triangle a half turn about the middle of one side that is not the base, as in @fig:cutm-tri-double. The copy fits on that side, because the half turn takes each end of the side to the other end. The new shape has two pairs of opposite sides that are the same lengths and parallel, so it is a parallelogram. Its base is the base of the triangle, and its height is the height of the triangle. By @prop:cutm-para, its area is base times height. It is made of two triangles with the same area, so one triangle is base times height divided by 2.
:::

## Half of a rectangle

There is a second way to see the rule. In @fig:cutm-tri-right (a), a diagonal cuts a rectangle 6 cm by 4 cm into two right triangles that are the same. Each one is half the rectangle: $6 \times 4 \div 2 = 12\ \text{cm}^2$. The base of the right triangle is 6 cm and the height is 4 cm.

::: figure fig:cutm-tri-right {fig=s7-cutm-tri-right width=0.95}
(a) A right triangle is half of a rectangle. (b) Any triangle with its whole base on the bottom of a rectangle and its top corner on the top side is half of the rectangle.
:::

In (b), the triangle has the whole bottom of the rectangle as its base, and its top corner touches the top side. The height cuts the rectangle into two smaller rectangles. In each one, the triangle covers one half (the shaded piece) and leaves the other half (the white piece with the same number). So the triangle is again half the rectangle, $12\ \text{cm}^2$.

## When the height is outside

In an obtuse triangle, the height can fall outside the triangle. The rule still works. Look at @fig:cutm-tri-obtuse (a). The base AB is 4 cm. The height from C meets the line of the base at H, outside the triangle, and it is 3 cm.

::: figure fig:cutm-tri-obtuse {fig=s7-cutm-tri-obtuse width=0.95}
(a) An obtuse triangle ABC with base 4 cm and the height of 3 cm outside it. (b) The triangle ABC is the big right triangle AHC with the small right triangle BHC taken away.
:::

In (b), the big right triangle AHC has a base of 7 cm and a height of 3 cm. Its area is $7 \times 3 \div 2 = 10.5\ \text{cm}^2$. The small right triangle BHC has a base of 3 cm and a height of 3 cm, so its area is $3 \times 3 \div 2 = 4.5\ \text{cm}^2$. Take it away: $10.5 - 4.5 = 6\ \text{cm}^2$. The rule gives the same answer: $4 \times 3 \div 2 = 6\ \text{cm}^2$.

::: example ex:cutm-bed-b (Bed B)
Bed B in @fig:cutm-opening is a triangle with a base of 4 m and a height of 3 m. Its area is $4 \times 3 \div 2 = 6\ \text{m}^2$. So it needs 6 bags of compost.
:::

::: example ex:cutm-missing-height (Find the height)
A triangle has an area of $24\ \text{cm}^2$ and a base of 8 cm. What is its height? Base times height is twice the area, so $8 \times \text{height} = 48$, and the height is $48 \div 8 = 6$ cm.
:::

## Same base, same height

Look at @fig:cutm-tri-same. The three triangles have the same base of 4 cm. Their top corners are on a line parallel to the base, 3 cm above it. So they all have the same height, and each one has the area $4 \times 3 \div 2 = 6\ \text{cm}^2$. The third one leans far, and its height is outside it, but its area is still $6\ \text{cm}^2$.

::: figure fig:cutm-tri-same {fig=s7-cutm-tri-same width=0.95}
Three triangles with the same base and the same height. Each one has an area of 6 square centimetres.
:::

::: pitfall pit:cutm-half (Do not forget to divide by 2)
Lan finds the area of bed B as $4 \times 3 = 12\ \text{m}^2$. That is the area of the parallelogram made of two copies of the bed. The triangle is half of it, $6\ \text{m}^2$. A quick test: a triangle in a rectangle with the same base and height covers less than the rectangle, so its area must be smaller.
:::

::: check chk:cutm-triangle
1. Find the area of a triangle with a base of 9 cm and a height of 4 cm.
2. A right triangle has sides of 6 cm, 8 cm and 10 cm. The right angle is between the sides of 6 cm and 8 cm. Find its area.
3. In @fig:cutm-tri-same, move the top corner of the first triangle 5 cm further to the left on the dotted line. What is the area now?
4. A triangle has an area of $15\ \text{m}^2$ and a height of 5 m. Find its base.
:::
