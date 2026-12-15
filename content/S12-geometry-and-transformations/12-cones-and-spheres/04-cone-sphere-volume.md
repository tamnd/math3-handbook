---
title: The volume of a sphere
---

A ball has no base, no apex and no flat face. So the rules for prisms and pyramids do not fit it. More than 2200 years ago Archimedes found a clever way: he compared half a ball with a cylinder that has a cone cut out of it. In this section we follow his idea.

## Spheres and hemispheres

A [[sphere]] with the centre $O$ and the radius $r$ is the solid of all points whose distance from $O$ is at most $r$. Its surface is made of the points at the distance exactly $r$ from $O$. In everyday words, a sphere is a ball.

Every plane through the centre cuts the sphere into two equal halves. Each half is a **hemisphere**. It has a flat face, a disc with the radius $r$, and a curved surface. A bowl and a dome are hemispheres.

## The idea of Archimedes

Put a hemisphere with the radius $r$ on its flat face, as in @fig:cone-archimedes (a). Beside it, put a cylinder with the radius $r$ and the height $r$. Cut a cone out of the cylinder: the apex of the cone is at the centre of the bottom, and its base is the top of the cylinder, as in (b).

::: figure fig:cone-archimedes {fig=s12-cone-archimedes width=0.95}
(a) A hemisphere with the radius $r$ stands on its flat face. (b) A cylinder with the radius $r$ and the height $r$, with a cone cut out of it. The apex of the cone is at the centre of the bottom. A plane at the height $z$ cuts (a) in a disc and (b) in a ring (dark).
:::

Both solids have the height $r$. Now cut them with a plane parallel to the floor at the height $z$. @fig:cone-profile shows the two solids cut in half through the middle, seen from the side, so that we can measure the cuts.

::: figure fig:cone-profile {fig=s12-cone-profile width=0.75}
The two solids of @fig:cone-archimedes cut in half and seen from the side. (a) The hemisphere is a quarter of a disc. At the height $z$ its cut reaches $\sqrt{r^2 - z^2}$ from the axis. (b) The cylinder with the cone taken out is a square less a triangle. At the height $z$ its cut runs from $z$ to $r$.
:::

::: proposition prop:cone-equal-cuts (The cuts of Archimedes)
At every height $z$ with $0 \le z \le r$, the plane cuts the hemisphere and the cylinder with the cone taken out in shapes of the same area,
$$\pi r^2 - \pi z^2.$$
:::

::: proof
The cut of the hemisphere is a disc whose centre is on the axis, at the height $z$ above the centre $O$. Call its radius $s$. Take a point $P$ on the rim of this disc, as in @fig:cone-profile (a). The distance $OP$ is $r$, because $P$ is on the surface of the sphere. The triangle with the corners $O$, $P$ and the centre of the disc has a right angle at the centre of the disc. Its legs are $z$ and $s$, and its long side is $r$. By the theorem of Pythagoras (@thm:pyth-theorem), $s^2 + z^2 = r^2$, so $s^2 = r^2 - z^2$. The disc has the area $\pi s^2 = \pi r^2 - \pi z^2$.

The cut of the cylinder is a disc with the radius $r$. The cut of the cone at the height $z$ is a disc whose radius is $z$. The cone grows from a point at the bottom to the radius $r$ at the height $r$. So at each height its radius is equal to the height, as the diagonal of @fig:cone-profile (b) shows. When we take the cone out, the cut is a ring: the disc with the radius $r$ less the disc with the radius $z$. Its area is $\pi r^2 - \pi z^2$.
:::

## The volume

Above the height $r$ neither solid is cut. So the principle of Cavalieri says that the hemisphere has the same volume as the cylinder with the cone taken out. The cylinder has the volume $\pi r^2 \times r = \pi r^3$. The cone has the volume $\frac{1}{3}\pi r^2 \times r = \frac{1}{3}\pi r^3$. So the hemisphere has the volume
$$\pi r^3 - \frac{1}{3}\pi r^3 = \frac{2}{3}\pi r^3.$$
A sphere is two hemispheres.

::: theorem thm:cone-sphere-volume (The volume of a sphere)
The **volume of a sphere** with the radius $r$ is
$$V = \frac{4}{3}\pi r^3.$$
A hemisphere with the radius $r$ has the volume $\frac{2}{3}\pi r^3$.
:::

::: proof
By @prop:cone-equal-cuts and the principle of Cavalieri, a hemisphere has the volume of a cylinder with the radius $r$ and the height $r$, less the cone with the same base and height. That is $\pi r^3 - \frac{1}{3}\pi r^3 = \frac{2}{3}\pi r^3$. Two hemispheres make the sphere, so $V = 2 \times \frac{2}{3}\pi r^3 = \frac{4}{3}\pi r^3$.
:::

The radius is cubed in this rule, because a volume has three lengths. A ball with the radius 3 cm has the volume
$$V = \frac{4}{3} \times \pi \times 3^3 = \frac{4}{3} \times 27\pi = 36\pi \approx 113.1\ \text{cm}^3.$$

## A sphere in a cylinder

Put a ball with the radius $r$ in the smallest can that holds it, as in @fig:cone-in-cylinder. The can is a cylinder with the radius $r$ and the height $2r$. The ball touches its bottom, its top and its side all round.

::: figure fig:cone-in-cylinder {fig=s12-cone-in-cylinder width=0.4}
A ball with the radius $r$ in a cylinder that fits round it. The cylinder has the radius $r$ and the height $2r$.
:::

The cylinder has the volume $\pi r^2 \times 2r = 2\pi r^3$. The ball has the volume $\frac{4}{3}\pi r^3$, which is $\frac{2}{3}$ of $2\pi r^3$. So the ball fills two thirds of the can. A cone in the same can, with the same base and height, has the volume $\frac{1}{3} \times 2\pi r^3 = \frac{2}{3}\pi r^3$. The volumes of the cone, the ball and the cylinder are in the ratio
$$\frac{2}{3}\pi r^3 : \frac{4}{3}\pi r^3 : 2\pi r^3 = 1 : 2 : 3.$$
Archimedes proved this ratio, and he was proud of it.

::: example ex:cone-football (A football)
A football has the radius 11 cm. Its volume is
$$V = \frac{4}{3} \times \pi \times 11^3 = \frac{4}{3} \times 1331\pi \approx 5575\ \text{cm}^3,$$
which is about 5.6 litres of air.
:::

::: example ex:cone-bowl (A bowl)
A bowl is a hemisphere with the inside radius 6 cm. It holds
$$V = \frac{2}{3} \times \pi \times 6^3 = \frac{2}{3} \times 216\pi = 144\pi \approx 452\ \text{cm}^3,$$
a little less than half a litre.
:::

::: pitfall pit:cone-cube-radius (Cube the radius)
Ben finds the volume of the ball with the radius 3 cm as $\frac{4}{3}\pi \times 3^2 = 12\pi$. He squares the radius in place of cubing it. A volume needs three lengths, so the radius appears three times: $r^3 = r \times r \times r$. Also, when a problem gives the diameter of a ball, halve it first.
:::

::: check chk:cone-sphere-volume
1. Find the volume of a ball with the radius 6 cm. Give the answer with $\pi$.
2. A glass marble has the diameter 2 cm. Find its volume to one decimal place.
3. A dome is a hemisphere with the radius 10 m. How many cubic metres of air are inside it?
:::
