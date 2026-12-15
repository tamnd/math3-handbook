---
title: Bigger circles
---

One pizza of 30 cm has more area than two pizzas of 20 cm. In this section you see why. You find out what happens to the area when the radius gets 2 or 3 times as long.

## Twice the radius

Look at @fig:disc-double. It shows circles with radii of 1 cm, 2 cm and 3 cm on squares of 1 cm. Each circle sits in a square round it.

::: figure fig:disc-double {fig=s7-disc-double width=0.75}
Circles with radii of 1 cm, 2 cm and 3 cm on squares of 1 cm. The squares round them hold 4, 16 and 36 small squares.
:::

When the radius doubles from 1 cm to 2 cm, the square round the circle grows from 4 small squares to 16, because it is twice as long and twice as wide. The circle grows in the same way: its area goes from $3.14\ \text{cm}^2$ to $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$, which is 4 times as much. When the radius is 3 times as long, the area is $3.14 \times 3 \times 3 = 28.26\ \text{cm}^2$, which is 9 times as much.

::: proposition prop:disc-scale (Bigger radius, bigger area)
If the radius of a circle is multiplied by a number $k$, the area is multiplied by $k \times k$. Twice the radius gives 4 times the area, and 3 times the radius gives 9 times the area.
:::

::: proof (Why it works)
The circle with radius $r$ has the area $3.14 \times r \times r$. The circle with radius $k \times r$ has the area $3.14 \times (k \times r) \times (k \times r)$. We can multiply the factors in any order, so this is $k \times k \times (3.14 \times r \times r)$. That is $k \times k$ times the area of the first circle.
:::

Now the pizzas make sense. The big pizza has a radius of 15 cm, which is 1.5 times the radius of a small one. So its area is $1.5 \times 1.5 = 2.25$ times as much. That is more than 2 small pizzas.

## Circumference and area

The circumference of a circle is $2 \times 3.14 \times r$ (Chapter 8), and its area is $3.14 \times r \times r$. Both grow when the radius grows, but not in the same way. The table shows some circles.

| radius | circumference | area |
|---|---|---|
| 1 cm | 6.28 cm | 3.14 cm$^2$ |
| 2 cm | 12.56 cm | 12.56 cm$^2$ |
| 3 cm | 18.84 cm | 28.26 cm$^2$ |
| 4 cm | 25.12 cm | 50.24 cm$^2$ |
| 10 cm | 62.8 cm | 314 cm$^2$ |

When the radius doubles from 2 cm to 4 cm, the circumference doubles, from 12.56 cm to 25.12 cm. The area grows 4 times, from $12.56\ \text{cm}^2$ to $50.24\ \text{cm}^2$. A circumference is a length, so it grows like the radius. An area grows like a radius square.

::: pitfall pit:disc-units (A length and an area are not the same kind of thing)
For a radius of 2 cm, the table shows 12.56 twice. This does not mean that the circumference and the area are equal. One is 12.56 cm, a length, and the other is $12.56\ \text{cm}^2$, an area. If you measure in millimetres, the two numbers are no longer the same.
:::

## The most area for a fence

Ben has 62.8 m of fence for a pen for his goats. What shape gives the goats the most grass? Look at @fig:disc-same-fence.

::: figure fig:disc-same-fence {fig=s7-disc-same-fence width=0.85}
Three pens, each with a fence of 62.8 m, drawn to the same scale. (a) A rectangle 21.4 m by 10 m. (b) A square with sides of 15.7 m. (c) A circle with a radius of 10 m.
:::

::: example ex:disc-fence (Three pens)
(a) A rectangle 21.4 m by 10 m has a fence of $2 \times (21.4 + 10) = 62.8$ m. Its area is $214\ \text{m}^2$. (b) A square with sides of $62.8 \div 4 = 15.7$ m has an area of $15.7 \times 15.7 = 246.49\ \text{m}^2$. (c) A circle with a circumference of 62.8 m has a radius of 10 m, because $2 \times 3.14 \times 10 = 62.8$. Its area is $314\ \text{m}^2$, the most of the three.
:::

In Chapter 6 you saw that the square has the most area of all the rectangles with the same perimeter. The circle does better still: of all the shapes with the same length round them, it has the most area. The proof needs more mathematics than this book has. You can test it with a loop of string on square paper: the rounder the shape, the more squares it covers.

::: check chk:disc-bigger
1. A circle has an area of $20\ \text{cm}^2$. What is the area of a circle with 3 times its radius?
2. A round rug has a radius of 1 m. A second rug has a radius of 2 m. How many times as much cloth does the second rug need?
3. A circle has a circumference of 31.4 cm. Find its radius and its area. A square has the same perimeter. Find its area.
:::
