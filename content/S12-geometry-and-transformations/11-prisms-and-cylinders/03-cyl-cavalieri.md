---
title: Pushing a stack
---

The proof of @thm:cyl-prism-volume cuts an upright prism into pieces of boxes. A slanted prism does not come apart into boxes so easily. In this section we find its volume with a stack of paper.

## A stack of paper

Take a pack of 16 equal sheets of paper and put them in a neat stack: a box, as in @fig:cyl-paper (a). Now push the stack from one side, so that each sheet slides a little over the sheet under it. If each sheet moves by the same step, the stack becomes a slanted prism, as in (b). If the sheets move by different steps, the sides of the stack become curved, as in (c).

::: figure fig:cyl-paper {fig=s12-cyl-paper width=0.9}
Three stacks of the same 16 sheets of paper, with the same height. (a) A straight stack is a box. (b) Each sheet is pushed the same step to the right, and the stack becomes a slanted prism. (c) The sheets are pushed by different steps, and the sides become curved.
:::

The three stacks have the same volume. They are made of the same sheets, and a push does not change the volume of a sheet. They also have the same height, and each sheet is a thin cross-section of the same area at its height.

Now imagine thinner and thinner sheets. The stack becomes a solid, and each sheet becomes a cross-section. This leads to a rule that compares two solids by their cross-sections. The rule carries the name of the Italian mathematician Bonaventura Cavalieri, who published it in 1635.

## The principle of Cavalieri

::: proposition prop:cyl-cavalieri (The principle of Cavalieri, a basic fact)
Two solids lie between two parallel planes. Suppose that every plane parallel to these two planes cuts the two solids in cross-sections of equal area. Then the two solids have equal volumes.
:::

The **principle of Cavalieri** is a basic fact in this book, with no proof. The stack of paper makes it believable. A proof needs a careful meaning of volume for solids with curved faces, and it comes in later books with integrals.

@fig:cyl-cavalieri shows how we use the principle. Stand the two solids on one floor, so that the floor is the lower plane, and compare the cuts of each plane parallel to the floor. The two solids can have different shapes. Only the areas of the cuts at each height must agree.

::: figure fig:cyl-cavalieri {fig=s12-cyl-cavalieri width=0.75}
A box with a square base of side 2 and a slanted cylinder stand on the same floor and have the same height. A plane parallel to the floor cuts the box in a square and the cylinder in a circle. Both cuts (dark) have the area 4. The same is true at every height, so the two solids have equal volumes.
:::

## The volume of a slanted prism

::: theorem thm:cyl-slanted-prism (The volume of a slanted prism)
A slanted prism with the base area $B$ and the height $h$ has the volume
$$V = Bh.$$
Here $h$ is the distance between the planes of the two ends, measured at a right angle to them.
:::

::: proof
Stand the slanted prism on one end, on a floor. Beside it, stand an upright prism with the same base and the same height $h$. By @prop:cyl-same-section, every plane parallel to the floor cuts each prism in a copy of the base, so both cuts have the area $B$. Above the height $h$ and below the floor the plane cuts neither prism. By the principle of Cavalieri the two prisms have equal volumes. The upright prism has the volume $Bh$ by @thm:cyl-prism-volume.
:::

So the rule "base times height" holds for every prism, upright or slanted. Now we can answer the question of the opening. The two stacks of coins in @fig:cyl-opening have the same height, and at each height they have a coin of the same size. So they have the same volume of metal, as we expected.

::: example ex:cyl-leaning-block (A leaning block)
A block of wood is a slanted prism. Each end is a rectangle 4 cm by 3 cm, and the slanted side edges are 10 cm long. The block leans, so the top end is only 8 cm above the bottom end. The base has the area $B = 4 \times 3 = 12\ \text{cm}^2$ and the height is $h = 8$ cm, so $V = 12 \times 8 = 96\ \text{cm}^3$.
:::

::: pitfall pit:cyl-slant-length (The slanted edge is not the height)
In @ex:cyl-leaning-block, Ben computes $12 \times 10 = 120\ \text{cm}^3$. He uses the length of a slanted edge as the height. But the block is a pushed stack of thin rectangles of $12\ \text{cm}^2$, and the stack is only 8 cm high. The volume is $96\ \text{cm}^3$.
:::

The principle needs equal areas at every height. Equal bases and equal heights are not enough.

::: pitfall pit:cyl-only-base (Equal bases are not enough)
A square pyramid and a box have the same square base and the same height. Their cuts at the floor have equal areas. But the cuts of the pyramid get smaller as they go up, and the cuts of the box do not. So the principle of Cavalieri says nothing here, and the volumes are different. Chapter 12 (@thm:cone-pyramid-volume) shows that the pyramid has one third of the volume of the box.
:::

::: example ex:cyl-two-prisms (Different shapes, equal volumes)
A prism stands on a right triangle with the legs 6 cm and 4 cm, and a box stands on a rectangle 4 cm by 3 cm. Both are 5 cm high. The triangle has the area $\frac{6 \times 4}{2} = 12\ \text{cm}^2$, and the rectangle has the area $12\ \text{cm}^2$ too. So at every height the two cuts have the area $12\ \text{cm}^2$, and the two solids have the same volume, $12 \times 5 = 60\ \text{cm}^3$.
:::

::: check chk:cyl-cavalieri
1. A slanted prism has a base of area $20\ \text{cm}^2$. Its top end is 6 cm above the bottom end, and its slanted edges are 7 cm long. Find its volume.
2. Two solids stand on a floor and have the same height. At every height, the cut of the first solid is a square of area $9\ \text{cm}^2$, and the cut of the second is a triangle of area $9\ \text{cm}^2$. What do you know about their volumes?
3. Do the three stacks of @fig:cyl-paper have the same surface area? Give a reason.
:::
