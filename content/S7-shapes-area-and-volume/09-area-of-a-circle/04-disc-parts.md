---
title: Parts of circles, rings and other shapes
---

Many round things are not whole circles. In this section you find their areas with the rule for a circle. As in Chapter 6, you add pieces or take pieces away.

## Half circles, quarter circles and sectors

A half circle is half of a circle, so its area is half of the area of the circle. A quarter circle has a quarter of the area. Look at @fig:disc-parts.

::: figure fig:disc-parts {fig=s7-disc-parts width=0.85}
(a) A half circle with a radius of 4 cm. (b) A quarter circle with a radius of 6 cm. (c) A sector with an angle of $60^\circ$ and a radius of 6 cm.
:::

::: example ex:disc-half-quarter (Half and quarter)
(a) The whole circle of radius 4 cm has an area of $3.14 \times 16 = 50.24\ \text{cm}^2$. The half circle has $50.24 \div 2 = 25.12\ \text{cm}^2$. (b) The whole circle of radius 6 cm has $3.14 \times 36 = 113.04\ \text{cm}^2$. The quarter circle has $113.04 \div 4 = 28.26\ \text{cm}^2$.
:::

A half circle is a sector with an angle of $180^\circ$, and a quarter circle is a sector with an angle of $90^\circ$. Any sector is a part of the whole circle, and its angle tells you which part.

::: proposition prop:disc-sector (The area of a sector)
A sector with an angle of $a$ degrees at the centre is $a \div 360$ of its circle. Its area is
$$\text{area} = \frac{a}{360} \times 3.14 \times r \times r.$$
:::

::: proof (Why it works)
Suppose 360 divided by $a$ is a whole number $n$, as for $a = 60$ and $n = 6$. Then $n$ copies of the sector fit round the centre with no gap and no overlap, because their angles add up to $360^\circ$, a full turn (Chapter 1). The copies are all the same, so each one has $1 \div n$ of the area of the circle, and $1 \div n = a \div 360$. For other angles, cut the circle into sectors of $1^\circ$. There are 360 of them, all the same, and a sector of $a$ degrees is made of $a$ of them.
:::

::: example ex:disc-sixth (One sixth of a circle)
The sector in @fig:disc-parts (c) has an angle of $60^\circ$, and $60 \div 360 = \frac{1}{6}$. Its area is $113.04 \div 6 = 18.84\ \text{cm}^2$.
:::

## Rings

A ring is the part between two circles with the same centre. A washer, a path round a round pond and a doughnut have the shape of a ring. To find the area of a ring, take the small circle away from the big circle. Look at @fig:disc-ring.

::: figure fig:disc-ring {fig=s7-disc-ring width=0.8}
(a) A circle with a radius of 4 cm. (b) A circle with a radius of 2 cm, which is taken away from the middle. (c) The ring that is left.
:::

::: example ex:disc-ring (A ring)
The big circle has an area of $3.14 \times 4 \times 4 = 50.24\ \text{cm}^2$. The small circle has $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$. The ring has $50.24 - 12.56 = 37.68\ \text{cm}^2$.

There is a shorter way. Both areas have the factor 3.14, so take the radius squares away first: $16 - 4 = 12$, and $3.14 \times 12 = 37.68\ \text{cm}^2$.
:::

::: pitfall pit:disc-ring (Do not take the radii away first)
Kim takes the radii away first: $4 - 2 = 2$, and $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$. That is the area of the small circle, not of the ring. The ring is wide, but it goes all the way round, so it has much more area. Take the areas away, or take the radius squares away, never the radii.
:::

## Shapes made of rectangles and parts of circles

A shape made of simpler shapes is a [[composite-shape|composite shape]]. In Chapter 6 you found the area of composite shapes made of rectangles. Now the pieces can also be half circles and quarter circles. Look at @fig:disc-composite.

::: figure fig:disc-composite {fig=s7-disc-composite width=0.9}
(a) A sports field: a rectangle 100 m long and 60 m wide, with a half circle at each end. (b) A window: a rectangle 60 cm wide and 80 cm high, with a half circle on top. (c) A square of 8 cm, with a quarter circle of radius 8 cm cut away.
:::

::: example ex:disc-field (A sports field)
The field in @fig:disc-composite (a) is a rectangle with a half circle at each end. The diameter of each half circle is 60 m, so its radius is 30 m. The two half circles make one whole circle: $3.14 \times 30 \times 30 = 2826\ \text{m}^2$. The rectangle is $100 \times 60 = 6000\ \text{m}^2$. The field is $6000 + 2826 = 8826\ \text{m}^2$, a little less than 1 hectare.
:::

::: example ex:disc-window (A window)
The window in @fig:disc-composite (b) is a rectangle of $60 \times 80 = 4800\ \text{cm}^2$ with a half circle of radius 30 cm on top. The half circle is $3.14 \times 30 \times 30 \div 2 = 1413\ \text{cm}^2$. The glass covers $4800 + 1413 = 6213\ \text{cm}^2$.
:::

::: example ex:disc-corner (Take a part away)
The shape in @fig:disc-composite (c) is a square of 8 cm with a quarter circle of radius 8 cm taken away. The square has $64\ \text{cm}^2$. The quarter circle has $3.14 \times 8 \times 8 \div 4 = 50.24\ \text{cm}^2$. What is left is $64 - 50.24 = 13.76\ \text{cm}^2$.
:::

Before you start, ask two questions. Which pieces make the shape? Do I add each piece, or take it away?

::: check chk:disc-parts
1. Find the area of a half circle with a diameter of 20 cm.
2. A ring is between two circles with radii of 10 cm and 6 cm. Find its area.
3. A garden is a rectangle 6 m by 4 m with a half circle on one of its short sides. Find its area.
4. A sector has an angle of $90^\circ$ and a radius of 2 cm. What part of a circle is it? Find its area.
:::
