---
title: Counting squares in a circle
---

The oldest way to find an area is to count the squares. A circle is harder than a rectangle, because its edge cuts many squares into pieces.

## Count the squares

Draw a circle with a radius of 5 cm on squares of 1 cm, as in @fig:disc-grid. Put the point of the compasses on a corner of a square. Then some squares lie all inside the circle, and some squares are cut by its edge.

::: figure fig:disc-grid {fig=s7-disc-grid width=0.6}
A circle with a radius of 5 cm on squares of 1 cm. There are 60 whole squares inside, 20 cut squares with more than half inside, and 8 cut squares with less than half inside.
:::

Count the dark squares first. These are the squares that lie all inside the circle. There are 60 of them, 15 in each quarter of the circle. So the area of the circle is more than $60\ \text{cm}^2$.

Now count the squares that the edge cuts. There are 28 of them, 7 in each quarter. If you add them all, you get $60 + 28 = 88$. The circle does not cover all of these cut squares, so its area is less than $88\ \text{cm}^2$.

The area is between 60 and 88 square centimetres. To get closer, look at each cut square. If more than half of it is inside the circle, count it as a whole square. If less than half is inside, do not count it. In @fig:disc-grid, 20 cut squares have more than half inside, and these are light. The area is about $60 + 20 = 80\ \text{cm}^2$.

::: example ex:disc-count-quarter (Count a quarter)
You do not have to count the whole circle. The circle has two lines of symmetry along the grid lines through its centre, so its four quarters are the same. Count one quarter and multiply by 4. In the top right quarter of @fig:disc-grid there are 15 whole squares and 5 light squares. That gives $4 \times (15 + 5) = 80$ squares again.
:::

Each square that we count may have a small piece outside the circle, and each square that we leave out may have a small piece inside. So 80 is only an estimate.

## Trap the circle between two squares

Put one square inside the circle and one square round it, as in @fig:disc-bounds. The area of the circle is between the areas of the two squares.

::: figure fig:disc-bounds {fig=s7-disc-bounds width=0.65}
(a) A square inside a circle of radius 5 cm, with its four corners on the circle. The dashed lines cut it into 4 triangles. (b) A square round the same circle.
:::

The square outside has sides as long as the diameter, $2 \times 5 = 10$ cm. Its area is $10 \times 10 = 100\ \text{cm}^2$. The square inside is turned, so it is harder. But the dashed lines cut it into 4 triangles. Each triangle has a base of 5 cm and a height of 5 cm, so its area is $5 \times 5 \div 2 = 12.5\ \text{cm}^2$ (Chapter 7). The 4 triangles make $4 \times 12.5 = 50\ \text{cm}^2$. So the area of the circle is between 50 and 100 square centimetres. The count of 80 is between them.

The same thing works for every circle. We call the square with sides as long as the radius the radius square. Its area is $r \times r$.

::: proposition prop:disc-trap (A circle between two squares)
The area of a circle with radius $r$ is more than 2 radius squares and less than 4 radius squares:
$$2 \times r \times r < \text{area of the circle} < 4 \times r \times r.$$
:::

::: proof (Why it works)
Draw two diameters at a right angle to each other. Their four ends are on the circle, and they are the corners of a square inside the circle. The diameters cut this square into 4 triangles. Each triangle has a base $r$ and a height $r$, because the two diameters meet at a right angle. So each triangle has an area of $r \times r \div 2$, and the square inside has an area of $4 \times r \times r \div 2 = 2 \times r \times r$. The circle covers this square and more, so its area is more than $2 \times r \times r$. The square outside has sides $2 \times r$, so its area is $2 \times r \times 2 \times r = 4 \times r \times r$. It covers the circle and its four corners too, so the circle has less area than $4 \times r \times r$.
:::

## How many radius squares?

The square round the circle is made of 4 radius squares, as in @fig:disc-radius-squares (a). The circle covers most of them, but not the 4 corners. How many radius squares does the circle cover?

::: figure fig:disc-radius-squares {fig=s7-disc-radius-squares width=0.85}
(a) The square round a circle is made of 4 radius squares. The grey corners are outside the circle. (b) The circle covers about 3.14 radius squares: 3 whole ones and a thin strip of a fourth.
:::

For the circle of radius 5 cm, the radius square is $5 \times 5 = 25\ \text{cm}^2$. The count gave about $80\ \text{cm}^2$, and $80 \div 25 = 3.2$. So the circle covers a little more than 3 radius squares. If you draw a bigger circle on the same squares, the count gets closer. A circle with a radius of 10 cm covers 316 squares by the rule of more than half. Its radius square is $100\ \text{cm}^2$, so it covers about $316 \div 100 = 3.16$ radius squares.

In Chapter 8 you found that the circumference is $\pi$ times the diameter, and $\pi$ is about 3.14. In Section 2 you see that the number here is the same $\pi$.

::: check chk:disc-count
1. A circle on squares of 1 cm covers 45 whole squares. There are 24 cut squares, and 12 of them have more than half inside. Estimate the area of the circle.
2. A circle has a radius of 4 cm. Between which two areas is its area?
3. Lan says that a circle with a radius of 6 cm has an area of $150\ \text{cm}^2$. Use @prop:disc-trap to show that she is wrong.
:::
