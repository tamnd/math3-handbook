---
title: The volume of a prism
---

In S7, Chapter 10, you filled a box with layers of cubes. In this section you cut boxes into pieces, and you find the volume of every upright prism from the volume of a box.

## A box, layer by layer

Recall the rule for a box with the length $l$, the width $w$ and the height $h$. The bottom face has the area $lw$, so one layer of unit cubes holds $lw$ cubes, and the box holds $h$ such layers. So the volume of the box is
$$V = lwh = (\text{area of the base}) \times (\text{height}).$$
A box is a prism with a rectangle as its base. We now show that the same rule holds when the base is a triangle or any other polygon.

## Half a box

Take a box that is 4 cm long, 3 cm wide and 2 cm high, as in @fig:cyl-half-box. Cut it with an upright plane through a diagonal of its bottom face. The cut goes down through a diagonal of the top face too, and it splits the box into two pieces.

::: figure fig:cyl-half-box {fig=s12-cyl-half-box width=0.8}
(a) A box 4 cm long, 3 cm wide and 2 cm high, cut by an upright plane through a diagonal of its base. (b) The two pieces are prisms with a right triangle at each end, and they are equal.
:::

Each piece is a prism with a right triangle at each end. The two pieces are equal: a half turn about the upright line through the middle of the box takes one piece onto the other. So each piece has half the volume of the box:
$$V = \frac{4 \times 3 \times 2}{2} = 12\ \text{cm}^3.$$
The base of each piece is a right triangle with the legs 4 cm and 3 cm, so $B = \frac{4 \times 3}{2} = 6\ \text{cm}^2$, and the height is 2 cm. The product $Bh = 6 \times 2 = 12$ gives the same volume. The rule "base times height" is true for these two prisms.

The same cut works for every box. A box with the base $a$ by $b$ and the height $h$ gives two prisms with right triangles as bases. Each one has the volume $\frac{abh}{2} = \frac{ab}{2} \times h$, and $\frac{ab}{2}$ is the area of the triangle.

## Any triangle, any polygon

Now take a triangle $ABC$ that is not a right triangle. Choose its longest side as $AB$, and draw the height $CD$ from $C$ to $AB$, as in @fig:cyl-cut-base (a). The two angles at $A$ and $B$ are then less than $90^\circ$, so the foot $D$ lies between $A$ and $B$. The height cuts the triangle into two right triangles.

::: figure fig:cyl-cut-base {fig=s12-cyl-cut-base width=0.8}
(a) The height $CD$ cuts the triangle $ABC$ into two right triangles. Each right triangle is half of a rectangle (dashed). (b) Two diagonals from one corner cut a pentagon into three triangles.
:::

Build an upright prism on the triangle $ABC$, and cut it with the upright plane through $CD$. You get two upright prisms, each with a right triangle as its base. Every polygon can be cut into triangles in the same way, as in @fig:cyl-cut-base (b). With these cuts we prove the rule for every upright prism.

::: theorem thm:cyl-prism-volume (The volume of an upright prism)
For an upright prism with the base area $B$ and the height $h$, the **volume of a prism** is
$$V = Bh.$$
:::

::: proof
First let the base be a right triangle with the legs $a$ and $b$. Two such prisms make a box $a$ by $b$ by $h$, so the prism has the volume $\frac{abh}{2}$. Its base has the area $B = \frac{ab}{2}$, so $V = Bh$.

Next let the base be any triangle. The height to its longest side cuts it into two right triangles with the areas $B_1$ and $B_2$, so $B = B_1 + B_2$. The upright plane through this height cuts the prism into two prisms with the height $h$. By the first step their volumes are $B_1 h$ and $B_2 h$, so
$$V = B_1 h + B_2 h = (B_1 + B_2)h = Bh.$$

Last let the base be any polygon. Cut it into triangles with the areas $B_1, B_2, \ldots, B_k$. The upright planes through the cuts split the prism into triangular prisms with the height $h$. Add their volumes: $V = B_1 h + \cdots + B_k h = (B_1 + \cdots + B_k)h = Bh$.
:::

The proof uses two facts about volume that you know from S7. Equal solids have equal volumes. If you cut a solid into pieces, the volumes of the pieces add up to the volume of the solid.

::: example ex:cyl-tent (A tent)
A tent is a prism that lies on its side. Its front is a triangle 2 m wide at the bottom and 1.5 m high, and the tent is 2.5 m long. The base is the triangle at the front, with the area
$$B = \frac{2 \times 1.5}{2} = 1.5\ \text{m}^2.$$
The height of the prism is the length of the tent, so $V = 1.5 \times 2.5 = 3.75\ \text{m}^3$. The tent holds $3750$ litres of air.
:::

::: example ex:cyl-pool (A swimming pool)
The pool of @fig:cyl-pool is 25 m long and 10 m wide. The water depth is 1 m at one end and 3 m at the other, and the bottom slopes evenly. The water is a prism that lies on its side. Its base is the trapezium at the side of the pool, with the parallel sides 1 m and 3 m and the distance 25 m between them. In S7, Chapter 7, a trapezium has the area "half the sum of the parallel sides times the distance between them":
$$B = \frac{1 + 3}{2} \times 25 = 50\ \text{m}^2.$$
The height of the prism is the width of the pool, so $V = 50 \times 10 = 500\ \text{m}^3$. That is $500\,000$ litres of water.
:::

::: figure fig:cyl-pool {fig=s12-cyl-pool width=0.8}
The water of a swimming pool 25 m long and 10 m wide. The water depth is 1 m at the left end and 3 m at the right end. The water is a prism with a trapezium as its base. The depths are drawn twice as large as the lengths, so that the slope shows.
:::

::: example ex:cyl-bar-length (A missing length)
A bar of chocolate is a prism with a triangle at each end. The area of an end is $6\ \text{cm}^2$, and the bar has the volume $120\ \text{cm}^3$. How long is the bar? Call the length $h$. Then $6h = 120$, so $h = 20$ cm.
:::

::: pitfall pit:cyl-half (Forgetting the half)
Sara finds the volume of the tent of @ex:cyl-tent as $2 \times 1.5 \times 2.5$, and she gets $7.5\ \text{m}^3$. She has forgotten the factor $\frac{1}{2}$ in the area of the triangle. Her number is the volume of a box around the tent, which is twice the tent.
:::

::: pitfall pit:cyl-which-height (Two heights)
A triangular prism has two different heights: the height of the triangle at its end, and the height of the prism, which is the distance between the ends. Use the height of the triangle to find $B$, and the height of the prism to find $V = Bh$.
:::

::: check chk:cyl-prism-volume
1. A prism has a right triangle with the legs 5 cm and 8 cm at each end, and it is 12 cm long. Find its volume.
2. A prism has a base of area $35\ \text{cm}^2$ and the volume $280\ \text{cm}^3$. How high is it?
3. Why did we choose the longest side of the triangle in the proof of @thm:cyl-prism-volume?
:::
