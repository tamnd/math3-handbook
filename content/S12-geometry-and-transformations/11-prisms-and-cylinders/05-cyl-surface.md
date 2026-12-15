---
title: The surface of prisms and cylinders
---

The volume tells you how much a can holds. The surface area tells you how much metal it takes to make the can, or how much paper covers its label. In S7, Chapter 11, you found the surface area of a box from its net. In this section you do the same for any upright prism and for a cylinder.

## The net of an upright prism

Cut an upright prism along some of its edges and lay it flat. You get its [[net]]: the two ends, and one rectangle for each side of the base. In @fig:cyl-prism-net the base is a right triangle with the sides 3 cm, 4 cm and 5 cm, and the prism is 6 cm high.

::: figure fig:cyl-prism-net {fig=s12-cyl-prism-net width=0.8}
The net of an upright prism 6 cm high whose base is a right triangle with the sides 3 cm, 4 cm and 5 cm. The three side rectangles make one long rectangle, 12 cm long and 6 cm high.
:::

The side rectangles all have the height $h$ of the prism. Their widths are the sides of the base. Laid side by side, they make one long rectangle. Its length is the perimeter $P$ of the base, and its height is $h$.

::: proposition prop:cyl-prism-surface (The surface area of an upright prism)
An upright prism with the base area $B$, the base perimeter $P$ and the height $h$ has the surface area
$$S = 2B + Ph.$$
:::

::: proof
The surface is made of the two ends and the sides. The two ends have the area $B$ each, so together $2B$. The sides are rectangles of height $h$. Their widths add up to $P$, so together they make a rectangle $P$ by $h$, with the area $Ph$.
:::

For the prism of @fig:cyl-prism-net the base has the area $B = \frac{1}{2} \times 3 \times 4 = 6\ \text{cm}^2$ and the perimeter $P = 3 + 4 + 5 = 12$ cm. So
$$S = 2 \times 6 + 12 \times 6 = 12 + 72 = 84\ \text{cm}^2.$$

For a box with the sides $a$, $b$ and $c$, take the base $a$ by $b$. Then $B = ab$ and $P = 2a + 2b$, so $S = 2ab + (2a + 2b)c = 2ab + 2bc + 2ca$. This is the rule of @prop:nets-box-surface.

## The net of a cylinder

Take an empty can and cut off the two ends. Then cut the curved side straight down, from the top to the bottom, and lay it flat. You get a rectangle, as in @fig:cyl-net.

::: figure fig:cyl-net {fig=s12-cyl-net width=0.7}
The net of a cylinder with the radius $r$ and the height $h$: two circles of radius $r$ and a rectangle. The rectangle is $h$ high, and its length is the circumference of an end, $2\pi r$.
:::

The height of the rectangle is the height $h$ of the cylinder. Its length went once round the edge of an end, so it is the circumference $2\pi r$. The curved side therefore has the area $2\pi r \times h$. The cylinder is like a prism with many small sides, and $2\pi r$ plays the part of the perimeter of its base.

::: proposition prop:cyl-cylinder-surface (The surface area of a cylinder)
The **surface area of a cylinder** is the area of its two ends and its curved side together. An upright cylinder with the radius $r$ and the height $h$ has a curved side with the area $2\pi r h$, and the surface area
$$S = 2\pi r^2 + 2\pi r h.$$
:::

::: proof
The net of the cylinder is two circles of radius $r$ and a rectangle $2\pi r$ by $h$. The circles have the area $\pi r^2$ each, and the rectangle has the area $2\pi r h$. The net covers the surface with no gap and no overlap, so the areas add up.
:::

::: example ex:cyl-label (The label of a can)
The can of @ex:cyl-can has the radius 3.5 cm and the height 11 cm. The label covers the curved side:
$$2\pi \times 3.5 \times 11 = 77\pi \approx 241.9\ \text{cm}^2.$$
The two ends have the area $2 \times \pi \times 3.5^2 = 24.5\pi \approx 77.0\ \text{cm}^2$. So the whole can takes $101.5\pi \approx 318.9\ \text{cm}^2$ of metal, if no metal is lost at the seams.
:::

::: example ex:cyl-pillar (Paint a pillar)
A round pillar has the radius 0.3 m and the height 4 m. Its ends touch the floor and the roof, so only the curved side is painted:
$$2\pi \times 0.3 \times 4 = 2.4\pi \approx 7.54\ \text{m}^2.$$
One litre of paint covers $8\ \text{m}^2$, so one litre is enough for one coat.
:::

::: example ex:cyl-open-tank (A tank with no lid)
The tank of @ex:cyl-tank has the radius 0.5 m and the height 1.2 m, and it has no lid. Its surface is one end and the curved side:
$$\pi \times 0.5^2 + 2\pi \times 0.5 \times 1.2 = 0.25\pi + 1.2\pi = 1.45\pi \approx 4.56\ \text{m}^2.$$
:::

Surface area and volume grow in different ways. If you double the radius and the height of a cylinder, each length in its net doubles, so the surface area becomes 4 times as large. The volume becomes $2^2 \times 2 = 8$ times as large.

::: pitfall pit:cyl-area-volume (Area or volume)
The numbers $2\pi r h$ and $\pi r^2 h$ look alike, but they measure different things. The first is an area, in square units such as $\text{cm}^2$. The second is a volume, in cubic units such as $\text{cm}^3$. Write the unit with every answer, and ask which one the problem wants.
:::

::: pitfall pit:cyl-slanted-net (A slanted side is not a rectangle)
The rule $S = 2B + Ph$ is for upright prisms, and $2\pi r h$ is for upright cylinders. The sides of a slanted prism are parallelograms, and their height is not $h$. Volumes do not change when you push a stack, but surface areas do.
:::

::: check chk:cyl-surface
1. An upright prism is 10 cm high, and its base is a square with the side 4 cm. Find its surface area.
2. A cylinder has the radius 2 cm and the height 5 cm. Find the area of its curved side and its surface area. Give exact answers with $\pi$.
3. A paper tube is open at both ends. It has the radius 2 cm and the length 30 cm. How much paper does it take?
:::
