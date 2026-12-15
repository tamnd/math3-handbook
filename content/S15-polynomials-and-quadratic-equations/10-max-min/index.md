---
title: "Highest and lowest: problems of maximum and minimum"
---

A farmer has 40 m of fence. She wants a rectangular pen for her goats along the wall of a barn. The wall forms one side of the pen, so the fence makes the other three sides (@fig:mm-opening). Which shape gives the goats the most space?

::: figure fig:mm-opening {fig=s15-mm-opening width=0.8}
A rectangular pen against a long wall. The fence of 40 m makes two sides of the width $x$ and one side of the length $40 - 2x$.
:::

Let the two sides at right angles to the wall have the width $x$ metres. Then the side parallel to the wall has the length $40 - 2x$ metres, and the area is $x(40 - 2x)$ square metres. A few tries:

| width $x$ (m) | 5 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|
| length $40 - 2x$ (m) | 30 | 24 | 20 | 16 | 10 |
| area (m$^2$) | 150 | 192 | 200 | 192 | 150 |

The area rises and falls again, and the table is symmetric about $x = 10$. The best width seems to be 10 m. But a table cannot show that no other width, such as 9.9 m or 10.3 m, gives more. In this chapter we prove such answers. The area is a quadratic function of $x$, and its largest value is at the vertex of its parabola.

::: note {for=teachers}
Section 1 defines the greatest and the least value of a function and finds them for every quadratic function from its vertex form. Sections 2 to 4 apply this to fences and areas, to a thrown ball and to a best price. Section 5 restricts $x$ to an interval, where the vertex can be outside the allowed values. Each problem has the same three steps: choose the variable and its allowed values, write the quantity as a quadratic function, and read the answer from the vertex. Students often give the place of the maximum when the question asks for the value, or the value when it asks for the place. Ask for both in every answer.
:::

## Goals

After this chapter you can:

1. find the greatest or the least value of a quadratic function, and the $x$ where it occurs;
2. prove that of all rectangles with a given perimeter the square has the largest area, and that the mean of two positive numbers is at least the square root of their product;
3. find the highest point and the time in the air of a thrown ball;
4. find the best price when the sales depend on the price;
5. find the greatest and the least value of a quadratic function on an interval.

## What you need

From Chapter 7 you need the completed square $a(x - h)^2 + k$ and the least value of a square (@prop:cs-least). From Chapter 8 you need the quadratic formula. From Chapter 9 you need the vertex $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$ of a parabola (@thm:par-vertex) and the axis halfway between the roots (@prop:par-factored-axis).
