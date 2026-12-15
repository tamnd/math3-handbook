---
title: The surface of a cone
---

A party hat, a paper cup for popcorn and a lampshade are made from flat paper. How much paper do you need? In this section we open the curved side of an upright cone into a flat net, and we find its area. In this section every cone is upright.

## The slant height

::: definition def:cone-slant-height (Slant height)
The **slant height** $l$ of an upright cone is the length of a straight line on its curved side, from the apex to the rim of the base.
:::

All these lines have the same length, because the apex is right above the centre of the base, and every point of the rim has the distance $r$ from the centre. The slant height is longer than the height. You find it with a right triangle inside the cone, as in @fig:cone-slant.

::: figure fig:cone-slant {fig=s12-cone-slant width=0.75}
(a) An upright cone with the radius $r$, the height $h$ and the slant height $l$. (b) The right triangle taken out of the cone. Its legs are $h$ and $r$, and its long side is $l$.
:::

The height goes from the apex down to the centre of the base. The radius goes from the centre to a point of the rim. They meet at a right angle, because the height is at a right angle to the base. The slant line joins their two other ends. So the three lines make a right triangle with the legs $h$ and $r$ and the long side $l$.

::: proposition prop:cone-slant (The slant height of a cone)
An upright cone with the radius $r$ and the height $h$ has the slant height
$$l = \sqrt{r^2 + h^2}.$$
:::

::: proof
The right triangle of @fig:cone-slant (b) has the legs $r$ and $h$ and the long side $l$. By the theorem of Pythagoras (@thm:pyth-theorem), $l^2 = r^2 + h^2$. The slant height is a length, so it is the positive square root of $r^2 + h^2$.
:::

For a cone with the radius 6 cm and the height 8 cm,
$$l = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\ \text{cm}.$$

## The net of a cone

Cut the curved side of a paper cone along one slant line, and lay it flat. You get a part of a circle with the radius $l$, a [[sector]], as in @fig:cone-net. The centre of the sector is the apex, and its arc is the rim of the base. Add the base, a circle with the radius $r$, and you have the net of the cone.

::: figure fig:cone-net {fig=s12-cone-net width=0.75}
The net of a cone with the radius 3 and the slant height 5. The curved side opens out to a sector of a circle with the radius 5 and the angle $216^\circ$. Its arc is as long as the rim of the base, $2\pi \times 3$. The base is a circle with the radius 3.
:::

How large is the sector? Its arc has the length of the rim of the base, $2\pi r$. The whole circle with the radius $l$ has the circumference $2\pi l$. So the arc is the part
$$\frac{2\pi r}{2\pi l} = \frac{r}{l}$$
of the whole circle. An arc and its sector are the same part of their circle, because equal angles at the centre cut equal arcs and equal sectors. So the sector has the angle $\frac{r}{l} \times 360^\circ$. By @prop:disc-sector, its area is the part $\frac{r}{l}$ of the area $\pi l^2$ of the whole circle.

::: theorem thm:cone-curved-area (The curved surface of a cone)
An upright cone with the radius $r$ and the slant height $l$ has a curved side of the area
$$\pi r l.$$
Its surface area, with the base, is
$$S = \pi r^2 + \pi r l.$$
The net of its curved side is a sector with the radius $l$ and the angle $\frac{r}{l} \times 360^\circ$.
:::

::: proof
The curved side opens out to a sector with the radius $l$ that is the part $\frac{r}{l}$ of its circle. So its area is $\frac{r}{l} \times \pi l^2 = \pi r l$. The base is a disc with the area $\pi r^2$.
:::

For the cone of @fig:cone-net, $r = 3$ and $l = 5$. The sector has the angle $\frac{3}{5} \times 360^\circ = 216^\circ$. The curved side has the area $\pi \times 3 \times 5 = 15\pi$, and the surface area is $9\pi + 15\pi = 24\pi \approx 75.4$ square units.

::: example ex:cone-roof (A round roof)
A round tower has a roof that is a cone with the radius 6 m and the height 8 m. How many square metres of roof tiles does it need? The slant height is $l = 10$ m, as we found above. The roof has no base, so only the curved side counts:
$$\pi \times 6 \times 10 = 60\pi \approx 188.5\ \text{m}^2.$$
:::

::: example ex:cone-hat (A party hat)
Lan cuts a half circle with the radius 20 cm from card and rolls it into a hat. The slant height is $l = 20$ cm. The arc is half of $2\pi \times 20$, so it is $20\pi$ cm long. It becomes the rim of the hat, so $2\pi r = 20\pi$ and $r = 10$ cm. The height of the hat is
$$h = \sqrt{20^2 - 10^2} = \sqrt{300} \approx 17.3\ \text{cm}.$$
:::

## The surface of a pyramid

A pyramid has flat faces, so its net is its base and some triangles. For an upright square pyramid the four triangles are copies of each other. To find the area of a triangle, you need its height, from the apex to the middle of a side of the base. Again a right triangle inside the pyramid gives it.

::: example ex:cone-pyramid-surface (A square pyramid)
An upright square pyramid has the base side 10 cm and the height 12 cm. The apex is 12 cm above the centre of the base, and the middle of a side of the base is 5 cm from the centre. So each triangle has the height $\sqrt{5^2 + 12^2} = \sqrt{169} = 13$ cm. Its area is $\frac{1}{2} \times 10 \times 13 = 65\ \text{cm}^2$. The surface area is
$$S = 10^2 + 4 \times 65 = 100 + 260 = 360\ \text{cm}^2.$$
:::

::: pitfall pit:cone-height-slant (Height or slant height)
Kim finds the area of the roof of @ex:cone-roof as $\pi \times 6 \times 8 = 48\pi$. She uses the height $h = 8$ m in place of the slant height $l = 10$ m. The rule $\pi r l$ needs the slant height, which lies on the surface. The rule $\frac{1}{3}\pi r^2 h$ for the volume needs the height, which goes through the inside.
:::

::: check chk:cone-slant
1. A cone has the radius 5 cm and the height 12 cm. Find its slant height and the area of its curved side.
2. The net of the curved side of a cone is a sector with the radius 10 cm and the angle $144^\circ$. Find the radius of the cone.
3. Find the surface area of a cone with the radius 4 cm and the slant height 9 cm. Give the answer with $\pi$.
:::
