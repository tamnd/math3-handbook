---
title: Filling with cubes
---

Every solid takes up space. A brick takes up more space than a die, and a room has more space inside it than a box. In this section you measure this space with cubes.

## Volume and the unit cube

The amount of space that a solid takes up is its **volume**. To measure an area, you count squares. To measure a volume, you count cubes. Look at @fig:cubv-unit-cube. A square with sides of 1 cm is the unit of area. A cube with edges of 1 cm is a unit of volume. Its six faces are all squares of 1 cm by 1 cm.

::: figure fig:cubv-unit-cube {fig=s7-cubv-unit-cube width=0.55}
(a) A square with sides of 1 cm: its area is 1 square centimetre. (b) A cube with edges of 1 cm: its volume is 1 cubic centimetre.
:::

A **unit cube** is a cube whose edges are 1 unit long. The unit can be 1 cm, 1 m or any length that you choose. All unit cubes of one kind are the same, so they fit together with no gaps. A row of them is straight, and a layer of them is flat. The volume of a solid is the number of unit cubes that fill it.

::: example ex:cubv-opening (Ben's box and Lan's box)
Count the cubes in @fig:cubv-opening. In Ben's box, one layer has 4 rows of 3, or 12 cubes. There are 2 layers, so the box holds $12 + 12 = 24$ cubes. In Lan's box, one layer has $3 \times 3 = 9$ cubes, and there are 3 layers: $9 + 9 + 9 = 27$ cubes. Lan's box holds 3 cubes more. The volume of Lan's box is bigger, even though Ben's box is longer.
:::

## Cubes that you cannot see

A picture of a solid shows only the front, the top and one side. Some cubes can be behind other cubes or under them. Look at the solids in @fig:cubv-stacks.

::: figure fig:cubv-stacks {fig=s7-cubv-stacks width=0.95}
Four solids made of unit cubes. A is 2 cubes long, 2 wide and 2 high. B is a staircase. C is a layer of 3 by 2 cubes with a row of 2 on top at the left. D is 3 cubes long, 2 wide and 2 high.
:::

In A, you can see 7 cubes. But the bottom layer has 4 cubes and the top layer has 4 cubes, so A has 8 cubes. One cube is at the back, at the bottom on the left. It has a cube in front of it, a cube on top of it and a cube on its right, so no face of it is in view. In B, every cube shows, and there are $1 + 2 + 3 = 6$ cubes.

::: example ex:cubv-count-layers (Count by layers)
Count solid C in @fig:cubv-stacks layer by layer. The bottom layer is 3 cubes long and 2 cubes wide: $3 \times 2 = 6$ cubes. The top layer is the row of 2 at the left end, one cube at the front and one at the back. So C has $6 + 2 = 8$ cubes. One cube of the bottom layer is under the back cube of the top row, so you cannot see it. The count by layers finds it.
:::

Solid D has 2 layers, and each layer has $3 \times 2 = 6$ cubes. So D has 12 cubes, and 2 of them are out of view.

::: pitfall pit:cubv-only-in-view (Count only the cubes in view)
Ben counts the cubes he can see in solid D and gets 10. This is wrong: two cubes at the back of the bottom layer are hidden. A solid made of cubes has no holes inside it unless the picture tells you so. Count layer by layer, or row by row, and do not count from the picture of the faces.
:::

## The same cubes in a new shape

Take the cubes of a solid apart and build a new solid with all of them. Look at @fig:cubv-same-cubes. Lan builds a row, a wall and a staircase, each with the same 6 cubes.

::: figure fig:cubv-same-cubes {fig=s7-cubv-same-cubes width=0.8}
The same 6 cubes make (a) a row, (b) a wall 3 long and 2 high and (c) a staircase.
:::

::: proposition prop:cubv-same (A new shape, the same volume)
When you move the unit cubes of a solid to make a new solid, and you use all of them, the new solid has the same volume.
:::

::: proof (Why it works)
The volume is the number of unit cubes. Moving the cubes does not make new cubes and does not take any away, so the count stays the same.
:::

So the row, the wall and the staircase all have a volume of 6 cubes. They look different. The row is the longest, and the staircase is the tallest. Volume does not tell you the shape. It tells you only how much space there is.

The same is true of water. Pour 1 litre of water from a tall bottle into a wide bowl. The water changes its shape, but it is still 1 litre.

::: check chk:cubv-fill
1. How many unit cubes are in a solid made of 3 layers, with 5 cubes in each layer?
2. A solid is a cube made of unit cubes, 3 cubes long, 3 wide and 3 high. How many unit cubes are there? How many are out of view in a picture like @fig:cubv-stacks?
3. Kim builds a wall with 8 cubes. Then she builds a tower 1 cube long, 1 cube wide and 8 cubes high. Which solid has the bigger volume?
:::
