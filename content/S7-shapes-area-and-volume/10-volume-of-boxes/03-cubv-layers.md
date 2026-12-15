---
title: Boxes, layer by layer
---

Counting cubes one at a time is slow. For a box, you can count much faster. In this section you find the rule that gives the volume of a box from three lengths.

## The cuboid

A brick, a shoe box and a room have the same kind of shape. A **cuboid** is a solid with six faces, and each face is a [[rectangle]]. The faces meet at square corners. A cube is a cuboid whose faces are all squares. In this book we also call a cuboid a box.

A cuboid has three lengths that tell its size: the length, the width (from front to back) and the height. The width is also called the depth.

## Counting by layers

Look at @fig:cubv-layers. A box is 4 cm long, 3 cm wide and 2 cm high. Fill it with cubes of 1 cm. The bottom layer has 3 rows of 4 cubes, so it has $4 \times 3 = 12$ cubes. That is the same as the number of squares of 1 cm on the bottom of the box, its area in square centimetres. The box is 2 cm high, so it holds 2 layers: $2 \times 12 = 24$ cubes.

::: figure fig:cubv-layers {fig=s7-cubv-layers width=0.95}
(a) One layer of a box 4 cm long and 3 cm wide: 12 cubes. (b) A second layer on the first, which is grey: 24 cubes. (c) The box 4 cm long, 3 cm wide and 2 cm high.
:::

This works for every box with whole lengths in centimetres. The length gives the cubes in one row, the width gives the rows in one layer, and the height gives the layers.

::: proposition prop:cubv-box (The volume of a box)
A box with length $l$, width $w$ and height $h$, all in the same unit, has the volume
$$V = l \times w \times h.$$
The bottom face of the box has the area $l \times w$, so the volume is also the area of the bottom times the height.
:::

::: proof (Why it works)
Take whole lengths in centimetres. One row along the length holds $l$ cubes of 1 cm. One layer holds $w$ such rows, so it holds $l \times w$ cubes. The box holds $h$ such layers, so it holds $l \times w \times h$ cubes, and each cube is $1\ \text{cm}^3$. For lengths that are decimals, cut the cubes into smaller cubes, such as cubes of 1 mm, and count in the same way. The rule stays the same.
:::

The unit of the answer is the cube of the unit of the lengths. Lengths in centimetres give cubic centimetres, and lengths in metres give cubic metres.

::: example ex:cubv-60 (A box 5 cm by 4 cm by 3 cm)
Look at @fig:cubv-base-height. The bottom of the box is 5 cm by 4 cm, so it has the area $5 \times 4 = 20\ \text{cm}^2$, and one layer holds 20 cubes. The box is 3 cm high, so its volume is $20 \times 3 = 60\ \text{cm}^3$. With one rule: $V = 5 \times 4 \times 3 = 60\ \text{cm}^3$.
:::

::: figure fig:cubv-base-height {fig=s7-cubv-base-height width=0.8}
(a) The bottom of a box, 5 cm by 4 cm: 20 squares, so one layer is 20 cubes. (b) The box is 3 cm high, so it holds 3 layers.
:::

A cube has all three lengths the same. A cube with edges of $s$ has the volume $V = s \times s \times s$. A cube with edges of 5 cm has the volume $5 \times 5 \times 5 = 125\ \text{cm}^3$.

You can multiply the three lengths in any order, so choose an easy order. For a box 25 cm by 7 cm by 4 cm, first find $25 \times 4 = 100$, and then $100 \times 7 = 700\ \text{cm}^3$.

The room of @fig:cubv-room has the volume $4 \times 3 \times 2.5 = 30\ \text{m}^3$. This is the answer of the count in @sec:cubv-cubic-units, with one multiplication.

::: pitfall pit:cubv-mixed-units (Lengths in different units)
A box is 2 m long, 50 cm wide and 30 cm high. Ben writes $2 \times 50 \times 30 = 3000$. This mixes metres and centimetres. First write all the lengths in one unit. In centimetres: $200 \times 50 \times 30 = 300\,000\ \text{cm}^3$. In metres: $2 \times 0.5 \times 0.3 = 0.3\ \text{m}^3$. Both answers are the same volume, because $0.3 \times 1\,000\,000 = 300\,000$.
:::

::: pitfall pit:cubv-add (Adding the lengths)
Kim adds the three lengths of the box in @fig:cubv-base-height: $5 + 4 + 3 = 12$. This is not the volume. The sum of the lengths is a length, and a volume counts cubes. The box holds 3 layers of 20 cubes, which is 60 cubes.
:::

## A missing length

If you know the volume of a box and two of its lengths, you can find the third length. Look at @fig:cubv-missing (a). A box is 6 cm long and 5 cm wide, and its volume is $120\ \text{cm}^3$. One layer holds $6 \times 5 = 30$ cubes. How many layers make 120 cubes? $120 \div 30 = 4$. So the box is 4 cm high.

::: figure fig:cubv-missing {fig=s7-cubv-missing width=0.8}
(a) A box 6 cm long and 5 cm wide, with a volume of 120 cm³. What is its height? (b) A cube with a volume of 64 cm³. What is its edge?
:::

::: proposition prop:cubv-missing (A missing length)
If a box has the volume $V$, the length $l$ and the width $w$, then its height is
$$h = V \div (l \times w).$$
In words: the height is the volume divided by the area of the bottom.
:::

::: proof (Why it works)
By @prop:cubv-box, $V = (l \times w) \times h$. A division undoes a multiplication, so $V \div (l \times w) = h$.
:::

For a cube, you need the number that you multiply by itself three times. In @fig:cubv-missing (b), the cube has a volume of $64\ \text{cm}^3$. Try the edges in turn: $3 \times 3 \times 3 = 27$ is too small, and $4 \times 4 \times 4 = 64$. So the edge is 4 cm.

::: check chk:cubv-layers
1. Find the volume of a box 8 cm long, 6 cm wide and 5 cm high.
2. Find the volume of a cube with edges of 10 cm.
3. A box is 1.5 m long, 1 m wide and 0.8 m high. Find its volume in cubic metres.
4. A box has a volume of $96\ \text{cm}^3$. Its bottom is 4 cm by 6 cm. How high is it?
:::
