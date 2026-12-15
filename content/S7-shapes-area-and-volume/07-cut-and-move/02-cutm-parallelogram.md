---
title: The area of a parallelogram
---

Kim turned bed A into a rectangle with one cut and one move. In this section you do the same with any parallelogram. Then you find a rule that gives its area at once.

## Cut and move

Draw a parallelogram on paper and cut it out. Its base is 6 cm and its height is 4 cm, as in @fig:cutm-para-cut (a). Draw the height from the top left corner, and cut along it. A triangle comes off the left end. Move it to the right end. It fits there, because the two slanted sides of a parallelogram are parallel and equal (Chapter 3). The shape in (b) is a rectangle.

::: figure fig:cutm-para-cut {fig=s7-cutm-para-cut width=0.95}
(a) A parallelogram with base 6 cm and height 4 cm, cut along a height. (b) The triangle moves from the left end (dashed) to the right end, and the shape is a rectangle.
:::

How long is the rectangle? The triangle came off the left and went on the right, so the bottom side is still 6 cm, the base of the parallelogram. How high is it? Its side is the cut, so it is 4 cm high, the height of the parallelogram. The rectangle has an area of $6 \times 4 = 24\ \text{cm}^2$. We did not lose or add any paper, so the parallelogram has the same area: $24\ \text{cm}^2$.

::: proposition prop:cutm-para (Area of a parallelogram)
The area of a parallelogram is its base times its height:
$$\text{area} = \text{base} \times \text{height}.$$
The height must be the height that goes with the base. Both lengths must be in the same unit.
:::

::: proof (Why it works)
Cut along a height from a top corner, as in @fig:cutm-para-cut. If the foot of the height lands on the base, you cut off a right triangle. Its slanted side is one side of the parallelogram. Move the triangle along the base, as far as the base is long. Its slanted side then lies on the opposite side of the parallelogram, because the two sides are parallel and equal. The pieces make a rectangle with the base as its length and the height as its width. Cutting and moving do not change the area, so the parallelogram has the area base times height. If the parallelogram leans so far that the foot of the height misses the base, @prop:cutm-same-base below still gives the rule.
:::

For a rectangle, the height is the side, so the rule is length times width again. A rectangle is a parallelogram that does not lean.

::: example ex:cutm-bed-a (Bed A again)
Bed A in @fig:cutm-opening has a base of 4 m. Its height is 3 m, because the bed covers 3 rows of squares. Its area is $4 \times 3 = 12\ \text{m}^2$, the same as Kim found with the scissors. The slanted side of bed A is longer than 3 m, but we do not need it.
:::

::: example ex:cutm-tile (A floor tile)
A tile has the shape of a parallelogram with a base of 20 cm and a height of 15 cm. Its area is $20 \times 15 = 300\ \text{cm}^2$. How many tiles cover $3\ \text{m}^2$? That is $30\,000\ \text{cm}^2$, so we need $30\,000 \div 300 = 100$ tiles, if no tile is cut.
:::

## Same base, same height

Look at @fig:cutm-para-same (a). Two parallel lines are 3 cm apart. Between them stand a rectangle and two parallelograms, each with a base of 4 cm on the lower line. Each one is $4 \times 3 = 12\ \text{cm}^2$, even the one that leans far.

::: figure fig:cutm-para-same {fig=s7-cutm-para-same width=0.95}
(a) Three parallelograms with the same base and the same height. (b) and (c) Why a parallelogram that leans far has the same area as the rectangle: take away two triangles that are the same.
:::

::: proposition prop:cutm-same-base (Same base, same height)
Two parallelograms with bases of the same length and the same height have the same area.
:::

::: proof (Why it works)
Put the two parallelograms on the same base AB, with their tops on the same line, as in @fig:cutm-para-same (b) and (c). One of them is the rectangle ABEF. The other one is the parallelogram ABCD, which leans to the right. Together they fill the shape ABCF. In (b), take the triangle AFD away from ABCF, and the parallelogram ABCD is left. In (c), take the triangle BEC away from ABCF, and the rectangle ABEF is left. The triangle BEC is the triangle AFD moved along by the length of AB, so they have the same area. Take the same area away from the same shape, and the same area is left. So ABCD and ABEF have the same area. This proof works however far the parallelogram leans.
:::

## The leaning frame

Make a frame from four sticks, 6 cm, 5 cm, 6 cm and 5 cm, with a pin at each corner so that it can lean. @fig:cutm-para-lean shows it three times. Upright, it is a rectangle with an area of $6 \times 5 = 30\ \text{cm}^2$. When it leans, the sides stay the same, but the height gets shorter. With a height of 4 cm, the area is $24\ \text{cm}^2$, and with a height of 3 cm, it is $18\ \text{cm}^2$.

::: figure fig:cutm-para-lean {fig=s7-cutm-para-lean width=0.95}
A frame with sides of 6 cm and 5 cm. (a) Upright, its area is 30 square centimetres. (b) and (c) When it leans, the height and the area get smaller.
:::

So the four sides of a parallelogram do not tell you its area. The [[perimeter]] of the frame stays 22 cm, but the area changes. When the frame lies almost flat, the area is almost zero.

::: pitfall pit:cutm-slant-times (Do not multiply the sides)
Ben finds the area of the frame in @fig:cutm-para-lean (b) as $6 \times 5 = 30\ \text{cm}^2$. But 5 cm is the slanted side, not the height. The area is $6 \times 4 = 24\ \text{cm}^2$. Multiply the base by the height, not by the other side.
:::

::: check chk:cutm-para
1. A parallelogram has a base of 8 cm and a height of 3.5 cm. Find its area.
2. A parallelogram has an area of $42\ \text{cm}^2$ and a base of 7 cm. Find its height.
3. In @fig:cutm-base-height, check that base AD times its height gives the same area as base AB times its height.
4. A frame like the one in @fig:cutm-para-lean has sides of 10 cm and 4 cm. What is the biggest area it can have?
:::
