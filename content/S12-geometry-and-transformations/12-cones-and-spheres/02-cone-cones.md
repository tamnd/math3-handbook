---
title: Cones
---

An ice cream cone, a funnel, a pile of sand and the roof of a round tower are cones. A [[cone]] is like a pyramid with a round base. In this section we compare a cone with a pyramid by the principle of Cavalieri, and we find its volume.

## The parts of a cone

A cone has a base that is a circle, and an apex outside the plane of the base. Its curved side is made of all the straight lines from the apex to the rim of the base. The radius $r$ of the cone is the radius of the base. The height $h$ is the distance from the apex to the plane of the base, at a right angle to it, as in @fig:cone-parts (c). In an upright cone the foot of the height is the centre of the base. In a slanted cone it is not.

A plane parallel to the base cuts a cone in a circle. The reason is the same as for a pyramid in @prop:cone-section. Each point of the cut is on a straight line from the apex to the rim, at the part $k = \frac{h - z}{h}$ of the way. So the cut is a copy of the base reduced with the scale factor $k$. It is a circle with the radius $kr$, and its area is $k^2 \pi r^2$.

## Comparing a cone with a pyramid

Stand a cone with the radius $r$ and the height $h$ on a floor. Beside it, stand a square pyramid with the same height $h$, whose base has the same area $\pi r^2$, as in @fig:cone-cavalieri.

::: figure fig:cone-cavalieri {fig=s12-cone-cavalieri width=0.75}
A square pyramid and a cone stand on one floor. Their bases have the same area 4, and they have the same height 3. A plane parallel to the floor cuts each solid. The two cuts (dark) again have equal areas.
:::

A plane at the height $z$ cuts the cone in a circle of the area $k^2 \pi r^2$. It cuts the pyramid in a square of the area $k^2 \pi r^2$, with the same $k$. So the cuts have equal areas at every height, and the two solids have equal volumes. This proves the rule for the cone.

::: theorem thm:cone-cone-volume (The volume of a cone)
The **volume of a cone** with the radius $r$ and the height $h$ is
$$V = \frac{1}{3}\pi r^2 h.$$
This is true for upright and for slanted cones.
:::

::: proof
Compare the cone with a square pyramid that has the same height $h$ and the base area $\pi r^2$, as above. At every height the two cuts have equal areas, so the two solids have equal volumes by the principle of Cavalieri. The pyramid has the volume $\frac{1}{3} \times \pi r^2 \times h$ by @thm:cone-pyramid-volume.
:::

The base of the cone has the area $B = \pi r^2$. So the rule for the cone is the rule for the pyramid once more: one third of the base times the height. A cylinder with the same base and height has the volume $\pi r^2 h$. So a cone has one third of the volume of the cylinder around it.

Now we can answer the question of the opening. The round cup of @fig:cone-opening is a cylinder with the radius 3 cm and the height 9 cm. The cone cup has the same radius and the same height. So
$$V_\text{cup} = \pi \times 3^2 \times 9 = 81\pi \approx 254\ \text{cm}^3, \qquad V_\text{cone} = \frac{1}{3} \times 81\pi = 27\pi \approx 85\ \text{cm}^3.$$
One round cup fills exactly three cone cups. The answer does not depend on the sizes: it is 3 for every cylinder and cone with the same base and height.

::: example ex:cone-sand-pile (A pile of sand)
A truck drops sand in a pile that is a cone. The pile is 4 m wide at the bottom and 1.5 m high. Its radius is $r = 2$ m, so
$$V = \frac{1}{3} \times \pi \times 2^2 \times 1.5 = 2\pi \approx 6.28\ \text{m}^3.$$
:::

::: example ex:cone-funnel (A missing height)
A paper cone for popcorn must hold $300\ \text{cm}^3$, and its top must be 10 cm wide. How high must the cone be? The radius is 5 cm, so the base has the area $\pi \times 5^2 = 25\pi \approx 78.5\ \text{cm}^2$. Call the height $h$. Then $\frac{1}{3} \times 78.5 \times h = 300$, so $78.5h = 900$ and $h = \frac{900}{78.5} \approx 11.5$ cm.
:::

::: example ex:cone-radius (A missing radius)
A cone is 6 cm high and has the volume $50\pi\ \text{cm}^3$. Then $\frac{1}{3}\pi r^2 \times 6 = 50\pi$, so $2r^2 = 50$ and $r^2 = 25$. The radius is the positive square root, $r = \sqrt{25} = 5$ cm.
:::

::: pitfall pit:cone-third (Do not forget the third)
Ben finds the volume of the sand pile of @ex:cone-sand-pile as $\pi \times 2^2 \times 1.5 = 6\pi \approx 18.8\ \text{m}^3$. He forgets the factor $\frac{1}{3}$ and finds the volume of a cylinder, three times too much. A cone and a pyramid get narrower toward the apex, so they hold less than the cylinder or the prism on the same base.
:::

The diameter trap of @pit:cyl-diameter is here too. If a problem gives the width of a cone, halve it to get the radius before you square it.

::: check chk:cone-cones
1. Find the volume of a cone with the radius 3 cm and the height 7 cm. Give the exact answer with $\pi$, and an answer to one decimal place.
2. A cylinder holds $600\ \text{cm}^3$. How much does a cone with the same base and the same height hold?
3. A cone has the base area $20\ \text{cm}^2$ and the volume $100\ \text{cm}^3$. Find its height.
:::
