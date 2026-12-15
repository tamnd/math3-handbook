---
title: The volume of a cylinder
---

A can, a water pipe, a coin and a round tower are cylinders. In this section we compare a cylinder with a box by the principle of Cavalieri, and we find its volume.

## The parts of a cylinder

A [[cylinder]] has two ends that are equal circles in parallel planes, and a curved side that joins them. The radius $r$ of the cylinder is the radius of an end. The line through the centres of the two ends is the axis. The height $h$ is the distance between the planes of the two ends, measured at a right angle to them.

In an upright cylinder the axis is at a right angle to the ends, as in @fig:cyl-parts-cylinder (a). Then the height is the length of the axis. In a slanted cylinder the axis leans, as in (b), and the height is shorter than the slanted side.

::: figure fig:cyl-parts-cylinder {fig=s12-cyl-parts-cylinder width=0.8}
(a) An upright cylinder with the radius $r$ and the height $h$. The dashed axis joins the centres of the two ends. (b) A slanted cylinder. Its height $h$ is the distance from the top end down to the plane of the bottom end, at a right angle to it.
:::

A cylinder is not a prism, because its ends are not polygons. But its cross-sections behave like those of a prism. A plane parallel to the ends cuts the cylinder in a circle with the radius $r$, the same as the ends, as you saw in @fig:cyl-cross-section (b). The reason is the same as in @prop:cyl-same-section: the cut is a copy of the bottom end, moved by one slide.

## The area of a disc, again

In S7, Chapter 9, you cut a disc of radius $r$ into many equal sectors, and you laid them side by side with their points up and down in turn, as in @fig:cyl-disc (a). The sectors make a shape that is nearly a rectangle. Its height is $r$, and its length is half the circumference, $\pi r$. With more and more sectors the shape gets closer to the rectangle, so the disc has the area $\pi r \times r = \pi r^2$, as @prop:disc-area says.

::: figure fig:cyl-disc {fig=s12-cyl-disc width=0.9}
(a) A disc of radius $r$ cut into 16 sectors makes nearly a rectangle $\pi r$ long and $r$ high. (b) A cylinder of radius $r$ and a box with the base $\pi r$ by $r$ stand on one floor and have the same height. A plane cuts both of them in shapes of the area $\pi r^2$ (dark).
:::

## The volume

::: theorem thm:cyl-cylinder-volume (The volume of a cylinder)
The **volume of a cylinder** with the radius $r$ and the height $h$ is
$$V = \pi r^2 h.$$
This is true for upright and for slanted cylinders.
:::

::: proof
Stand the cylinder on one end, on a floor. Beside it, stand a box with the height $h$ whose base is a rectangle $\pi r$ by $r$, as in @fig:cyl-disc (b). Every plane parallel to the floor, between the floor and the height $h$, cuts the cylinder in a circle of radius $r$, with the area $\pi r^2$. It cuts the box in a rectangle $\pi r$ by $r$, with the area $\pi r \times r = \pi r^2$. By the principle of Cavalieri the two solids have equal volumes. The box has the volume $\pi r \times r \times h = \pi r^2 h$.
:::

The base of the cylinder has the area $B = \pi r^2$. So the rule for the cylinder is the rule for the prism once more: the volume is the area of the base times the height.

::: example ex:cyl-can (A can)
The can of @fig:cyl-can-pipe (a) is 7 cm wide and 11 cm high. Its radius is half the width, $r = 3.5$ cm. So
$$V = \pi \times 3.5^2 \times 11 = \pi \times 12.25 \times 11 = 134.75\pi \approx 423\ \text{cm}^3.$$
That is about $423$ mL. The label on the can says 400 mL, because a can is not filled to the top.
:::

::: figure fig:cyl-can-pipe {fig=s12-cyl-can-pipe width=0.75}
(a) A can 7 cm wide and 11 cm high. (b) A piece of water pipe 50 cm long. The outer radius is 5 cm and the inner radius is 4 cm, so a cut across the pipe is a ring.
:::

::: example ex:cyl-tank (A water tank)
An upright water tank has the radius 0.5 m and the height 1.2 m. It holds
$$V = \pi \times 0.5^2 \times 1.2 = 0.3\pi \approx 0.942\ \text{m}^3.$$
A cubic metre is 1000 litres, so the tank holds about 942 litres.
:::

::: example ex:cyl-tank-height (A missing height)
A family wants a tank with the radius 0.5 m that holds 1000 litres, which is $1\ \text{m}^3$. How high must it be? The base has the area $\pi \times 0.5^2 = 0.25\pi \approx 0.785\ \text{m}^2$. Call the height $h$. Then $0.785h = 1$, so $h = \frac{1}{0.785} \approx 1.27$ m.
:::

::: example ex:cyl-pipe (A pipe)
The pipe of @fig:cyl-can-pipe (b) is 50 cm long. A cut across it is a ring: a disc of radius 5 cm with a disc of radius 4 cm taken out. The ring has the area
$$\pi \times 5^2 - \pi \times 4^2 = 25\pi - 16\pi = 9\pi \approx 28.3\ \text{cm}^2.$$
So the plastic of the pipe has the volume $9\pi \times 50 = 450\pi \approx 1414\ \text{cm}^3$. The hole is a cylinder of radius 4 cm. It holds $16\pi \times 50 = 800\pi \approx 2513\ \text{cm}^3$ of water, about 2.5 litres.
:::

The radius appears squared in $V = \pi r^2 h$. So if you double the radius of a cylinder and keep its height, the volume becomes $2^2 = 4$ times as large. If you double the height and keep the radius, the volume becomes only 2 times as large.

::: pitfall pit:cyl-diameter (Use the radius)
Kim finds the volume of the can of @ex:cyl-can with the width 7 cm in place of the radius: $\pi \times 7^2 \times 11 \approx 1693\ \text{cm}^3$. This is 4 times too large. When a problem gives the diameter, halve it first.
:::

::: pitfall pit:cyl-square-pi (Square the radius, not pi)
The formula $\pi r^2 h$ squares only $r$. The number $(\pi r)^2 h$ is about $\pi$ times too large. Compute $r^2$ first, then multiply by $\pi$ and by $h$.
:::

::: check chk:cyl-cylinder-volume
1. Find the volume of a cylinder with the radius 2 cm and the height 10 cm. Give the exact answer with $\pi$, and an answer to one decimal place.
2. A glass is a cylinder with the inside radius 3 cm. How high is the water if the glass holds $200\ \text{cm}^3$ of water?
3. A slanted cylinder has the radius 1 m. Its top end is 3 m above the floor, and its slanted side is 3.5 m long. Find its volume.
:::
