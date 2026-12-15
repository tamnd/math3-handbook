---
title: Solids made of boxes
---

Many solids are not one box. A step, a house or a letter L can be built from two or more boxes. In this section you find their volumes, and you see what happens to a volume when a box grows.

## Join the boxes

In Chapter 6 you found the area of a [[composite-shape]] by cutting it into rectangles. You can do the same with a solid: cut it into boxes, find the volume of each box, and add.

::: example ex:cubv-two-cuts (One solid, two cuts)
The solid in @fig:cubv-composite is 5 cm long and 3 cm wide. Its left part is 4 cm high, and its right part is 2 cm high.

Cut (a) goes across, at a height of 2 cm. The bottom box is $5 \times 3 \times 2 = 30\ \text{cm}^3$. The top box is $2 \times 3 \times 2 = 12\ \text{cm}^3$. The total is $30 + 12 = 42\ \text{cm}^3$.

Cut (b) goes up and down. The left box is $2 \times 3 \times 4 = 24\ \text{cm}^3$. The right box is $3 \times 3 \times 2 = 18\ \text{cm}^3$. The total is $24 + 18 = 42\ \text{cm}^3$.

Both cuts give the same volume, because the cubes are the same. The two boxes must not overlap, or some cubes are counted twice.
:::

::: figure fig:cubv-composite {fig=s7-cubv-composite width=0.8}
One solid cut into two boxes in two ways. (a) A cut across. (b) A cut up and down. The grey box is one of the two parts.
:::

## Take a piece away

Sometimes it is easier to find the volume of a full box and then subtract the missing piece.

::: example ex:cubv-take-away (A box with a step cut out)
The solid in @fig:cubv-take-away is a box 6 cm long, 4 cm wide and 3 cm high, with a piece cut out at the top right. The piece is 2 cm long, 4 cm wide and 1 cm high. The full box is $6 \times 4 \times 3 = 72\ \text{cm}^3$. The piece is $2 \times 4 \times 1 = 8\ \text{cm}^3$. So the solid is $72 - 8 = 64\ \text{cm}^3$.
:::

::: figure fig:cubv-take-away {fig=s7-cubv-take-away width=0.75}
(a) A solid made from a box with a piece cut out. (b) The full box, with the missing piece in grey.
:::

## The same volume, different boxes

Kim has 24 cubes of 1 cm. She builds boxes, and she uses all 24 cubes each time. Each box has a volume of $24\ \text{cm}^3$, but the boxes look different. She can build six boxes: $1 \times 1 \times 24$, $1 \times 2 \times 12$, $1 \times 3 \times 8$, $1 \times 4 \times 6$, $2 \times 2 \times 6$ and $2 \times 3 \times 4$.

The box $1 \times 1 \times 24$ is a long thin stick. The box $2 \times 3 \times 4$ is the closest to a cube. In Chapter 11 you will see that these boxes need different amounts of card to wrap them, even though they hold the same volume.

## Double every edge

What happens to the volume if a box grows? Look at @fig:cubv-double. A cube with edges of 1 cm has a volume of $1\ \text{cm}^3$. Double each edge to 2 cm, and the cube holds $2 \times 2 \times 2 = 8$ small cubes. With edges of 3 cm, it holds 27.

::: figure fig:cubv-double {fig=s7-cubv-double width=0.7}
Cubes with edges of 1 cm, 2 cm and 3 cm. They hold 1, 8 and 27 cubes of 1 cm.
:::

::: proposition prop:cubv-double (Double every edge)
If you double the length, the width and the height of a box, its volume becomes 8 times as large.
:::

::: proof (Why it works)
The new box has the lengths $2l$, $2w$ and $2h$. Its volume is $2l \times 2w \times 2h = (2 \times 2 \times 2) \times (l \times w \times h) = 8 \times l \times w \times h$. Each doubling gives one factor of 2, and there are three lengths.
:::

The box of @fig:cubv-base-height is $5 \times 4 \times 3 = 60\ \text{cm}^3$. A box with double the edges is $10 \times 8 \times 6 = 480\ \text{cm}^3$, and $480 = 8 \times 60$. If you double only the height, the volume is $5 \times 4 \times 6 = 120\ \text{cm}^3$, which is 2 times as large.

::: pitfall pit:cubv-double-twice (Double the edges, not double the volume)
Lan thinks that a box with double the edges holds twice as much. It holds 8 times as much. A cube of 2 cm is not 2 cubes of 1 cm. It is 8 cubes of 1 cm.
:::

::: check chk:cubv-solids
1. A solid is made of a box 6 cm by 2 cm by 2 cm and a box 2 cm by 2 cm by 3 cm on top of it. Find its volume.
2. A box 5 cm by 5 cm by 4 cm has a hole cut through it, 1 cm by 1 cm by 4 cm. Find the volume that is left.
3. List two different boxes that you can build with 12 cubes of 1 cm.
4. A cube has edges of 3 cm. Another cube has edges of 6 cm. How many times as large is its volume?
:::
