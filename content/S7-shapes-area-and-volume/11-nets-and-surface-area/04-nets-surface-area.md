---
title: Surface area
---

How much card do you need to make a box? How much paper covers a present? To answer, add the areas of all the faces. The net helps, because it shows every face once.

## Add the faces

The **surface area** of a solid is the total area of all its faces. It is the area of its net. We measure it in square units, such as $\text{cm}^2$ or $\text{m}^2$, like any other area.

::: example ex:nets-cube-squares (A cube with edges of 3 cm)
Look at @fig:nets-cube-grid. Each face of the cube is a square of 3 cm by 3 cm, so it has an area of $3 \times 3 = 9\ \text{cm}^2$. You can see the 9 small squares on each face that you can see. The cube has 6 faces, so its surface area is $6 \times 9 = 54\ \text{cm}^2$.
:::

::: figure fig:nets-cube-grid {fig=s7-nets-cube-grid width=0.4}
A cube with edges of 3 cm. Each face is cut into 9 squares of 1 cm by 1 cm.
:::

The same steps work for every cube. If the edge is $a$, each face has an area of $a \times a$. There are 6 faces, so the surface area of a cube is $6 \times a \times a$.

## The surface area of a box

A box has three pairs of faces, as in @fig:nets-pairs. Let the box be $l$ long, $w$ wide and $h$ high. The top and the bottom are each $l$ by $w$. The front and the back are each $l$ by $h$. The left and the right are each $w$ by $h$.

::: figure fig:nets-pairs {fig=s7-nets-pairs width=1}
The same box three times, $l$ long, $w$ wide and $h$ high. (a) The top and the bottom are shaded. (b) The front and the back are shaded. (c) The left and the right are shaded.
:::

::: proposition prop:nets-box-surface (The surface area of a box)
A box that is $l$ long, $w$ wide and $h$ high has the surface area
$$2 \times (l \times w + l \times h + w \times h).$$
A cube with edge $a$ has the surface area $6 \times a \times a$.
:::

::: proof (Why it works)
The six faces of the box are rectangles, and each pair has two faces that are the same. One face of each pair has the area $l \times w$, $l \times h$ or $w \times h$ (Chapter 6). The sum of these three areas is half of the surface area, so we multiply it by 2. For a cube, all three lengths are $a$, and $2 \times (a \times a + a \times a + a \times a) = 6 \times a \times a$.
:::

::: example ex:nets-box-surface (The box of @fig:nets-box-net)
The box is 6 cm long, 4 cm wide and 2 cm high. The top is $6 \times 4 = 24\ \text{cm}^2$, the front is $6 \times 2 = 12\ \text{cm}^2$ and the side is $4 \times 2 = 8\ \text{cm}^2$. These add up to $24 + 12 + 8 = 44\ \text{cm}^2$. The surface area is $2 \times 44 = 88\ \text{cm}^2$.
:::

::: pitfall pit:nets-units (Square units, not cubic units)
Kim finds the surface area of the box and writes $88\ \text{cm}^3$. But the surface area is an area. It counts the squares that cover the outside, so its unit is $\text{cm}^2$. The volume of the box counts the small cubes that fill it (Chapter 10), and its unit is $\text{cm}^3$. For this box, that is $6 \times 4 \times 2 = 48\ \text{cm}^3$, a different number with a different unit.
:::

## Prisms and pyramids

For a prism or a pyramid, find the area of each face from the net and add them. Some faces are triangles. A triangle has the area base times height divided by 2 (Chapter 7).

::: example ex:nets-tent (The tent of @fig:nets-prism-net)
Each end is a triangle with a base of 6 cm and a height of 4 cm, so its area is $6 \times 4 \div 2 = 12\ \text{cm}^2$. The two ends give $24\ \text{cm}^2$. The three rectangles make one rectangle 8 cm long and 16 cm wide, which is $8 \times 16 = 128\ \text{cm}^2$. The surface area is $24 + 128 = 152\ \text{cm}^2$.
:::

::: example ex:nets-pyramid (The pyramid of @fig:nets-pyramid-net)
The bottom is a square with an area of $6 \times 6 = 36\ \text{cm}^2$. Each triangle has a base of 6 cm and a height of 5 cm, so its area is $6 \times 5 \div 2 = 15\ \text{cm}^2$. The four triangles give $4 \times 15 = 60\ \text{cm}^2$. The surface area is $36 + 60 = 96\ \text{cm}^2$.
:::

::: pitfall pit:nets-which-height (Use the height of the triangle)
For the faces of a pyramid, use the height of each triangle, from the middle of its bottom edge up its face to the top. Do not use the height of the pyramid, from the middle of the bottom straight up to the top. The pyramid of @fig:nets-pyramid-net is only 4 cm high, but each triangle has a height of 5 cm.
:::

For a tin, add the two circles and the label. A tin with a radius of 4 cm and a height of 10 cm has circles of $3.14 \times 4 \times 4 = 50.24\ \text{cm}^2$ each (Chapter 9). Its label is $25.12 \times 10 = 251.2\ \text{cm}^2$. The surface area is $50.24 + 50.24 + 251.2 = 351.68\ \text{cm}^2$.

::: check chk:nets-surface
1. Find the surface area of a cube with edges of 5 cm.
2. Find the surface area of a box that is 10 cm long, 5 cm wide and 4 cm high.
3. A square pyramid has a bottom with sides of 4 cm. Each triangle has a height of 3 cm. Find its surface area.
4. A cube has a surface area of $150\ \text{cm}^2$. How long is each edge?
:::
