---
title: The number pi
---

The table in the last section gave about 3.14 for every round thing. In this section you see why the number is the same for every circle, and why it must be between 3 and 4.

## The same number for every circle

Look at @fig:circum-double. The small circle has a diameter of 2 cm. The big circle has a diameter of 4 cm. The big circle is the small circle drawn twice as big. Every length in it is two times as long, so its circumference is two times as long too. The circumference and the diameter both double, so the circumference divided by the diameter does not change.

::: figure fig:circum-double {fig=s7-circum-double width=0.8}
A circle 2 cm across has a circumference of about 6.28 cm. A circle 4 cm across has a circumference of about 12.56 cm. Both lengths double, and $C \div d$ stays the same.
:::

The same is true for ten times as big or half as big. So every circle gives the same number when you divide its circumference by its diameter. This number has a name. It is called **pi**, and we write it with the Greek letter $\pi$:
$$\pi = C \div d.$$
In S12 you will see a full proof that the same number works for every circle.

## Between 3 and 4

You can see that $\pi$ is more than 3 and less than 4 with two shapes that have straight sides. Look at @fig:circum-between.

::: figure fig:circum-between {fig=s7-circum-between width=0.9}
(a) A [[regular-polygon]] with 6 sides inside a circle. Its sides are radii, and its perimeter is $6 \times r = 3 \times d$. (b) A square around the same circle. Its side is $d$, and its perimeter is $4 \times d$.
:::

::: proposition prop:circum-between (Pi is between 3 and 4)
The circumference of every circle is more than 3 diameters and less than 4 diameters:
$$3 \times d < C < 4 \times d, \qquad \text{so} \qquad 3 < \pi < 4.$$
:::

::: proof (Why it works)
In (a), a [[hexagon]] has its six corners on the circle. Draw a radius to each corner. They cut the hexagon into six triangles. Each triangle has two sides that are radii, and its angle at the centre is a sixth of a [[full-turn]]. So each triangle is an [[equilateral-triangle]], and each side of the hexagon is $r$ long. The perimeter of the hexagon is $6 \times r = 3 \times d$. Between two corners, the circle goes out in a curve, and a straight side is the shortest way between the two corners. So the circle is longer than the hexagon: $C > 3 \times d$. In (b), a square fits around the circle, and each side of the square is $d$ long. Its perimeter is $4 \times d$. At each corner of the square, the circle cuts across the corner, and the square goes the long way around it. So the circle is shorter than the square: $C < 4 \times d$.
:::

## Closer and closer

The hexagon gave 3. To get closer to $\pi$, use more sides. Look at @fig:circum-polygons. Each shape has all its corners on a circle that is 1 m across. The more sides the shape has, the closer it fits the circle, and the closer its perimeter is to the circumference.

::: figure fig:circum-polygons {fig=s7-circum-polygons width=0.8}
Regular polygons with 6, 12 and 24 sides inside a circle 1 m across. Their perimeters are about 3.00 m, 3.11 m and 3.13 m.
:::

The perimeters come closer and closer to 3.14 m. You met this idea in S6. More than two thousand years ago, Archimedes used shapes with 96 sides inside and outside a circle. He showed that $\pi$ is between $3\frac{10}{71}$ and $3\frac{1}{7}$. In decimals, both of these start with 3.14.

## The digits of pi

The digits of $\pi$ never end, and they never repeat in a pattern. The number starts
$$\pi = 3.14159265\ldots$$
No fraction and no decimal that ends is exactly equal to $\pi$. In this book we use two numbers that are close to it:

- $\pi \approx 3.14$, rounded to 2 decimal places;
- $\pi \approx \frac{22}{7}$, which is $3\frac{1}{7}$, or about 3.1429. It is easy to use when the diameter is a multiple of 7.

The sign $\approx$ means "is about equal to". An answer that uses 3.14 or $\frac{22}{7}$ is close, but not exact. For measuring jobs it is close enough.

::: pitfall pit:circum-pi-exact (3.14 is not pi)
Pi is not 3.14. It is a little more: 3.14159... When you write $C = 3.14 \times 10 = 31.4$ cm, the true circumference is a little more than 31.4 cm. So say "about 31.4 cm".
:::

::: check chk:circum-pi
1. A circle has a diameter of 10 cm. Without a rule, between which two lengths is its circumference?
2. Which is closer to $\pi$: 3.14 or $\frac{22}{7}$? Use the digits 3.14159.
3. A shape with 12 equal sides has its corners on a circle 2 m across. Its perimeter is about 6.21 m. Is the circumference more or less than 6.21 m? Why?
:::
