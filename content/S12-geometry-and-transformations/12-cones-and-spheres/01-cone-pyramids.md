---
title: Pyramids
---

A [[pyramid]] has one face that is a polygon, its base, and one point outside the plane of the base, its apex. The other faces are triangles that join the sides of the base to the apex. In this section we find the volume of a pyramid. First we guess it with sand, then we see it in a cube, and then we prove it.

## The parts of a pyramid

The height $h$ of a pyramid is the distance from the apex to the plane of the base, measured at a right angle to the base. The point of the plane right under the apex is the foot of the height. In an upright pyramid, as in @fig:cone-parts (a), the foot is the centre of the base. In a slanted pyramid, as in (b), the foot can lie outside the base. The height is then not the length of any edge.

::: figure fig:cone-parts {fig=s12-cone-parts width=0.9}
(a) An upright square pyramid. The dashed height $h$ goes from the apex down to the centre of the base, at a right angle. (b) A slanted pyramid. The foot of its height lies outside the base. (c) A cone with the radius $r$ and the height $h$.
:::

A pyramid gets its name from its base: a triangular pyramid stands on a triangle, and a square pyramid stands on a square. A triangular pyramid has four faces, and each of them is a triangle. So each face can be its base, with the opposite corner as its apex.

## An experiment with sand

Take a hollow square pyramid and a hollow square prism, made of card, with the same base and the same height, as in @fig:cone-sand (a). Fill the pyramid with dry sand and pour the sand into the prism. Do this again until the prism is full.

::: figure fig:cone-sand {fig=s12-cone-sand width=0.85}
(a) A hollow square pyramid and a hollow square prism with the same base and the same height. (b) The sand of one full pyramid fills the prism to one third of its height.
:::

The sand of one pyramid fills the prism to one third of its height, as in (b). Three pyramids of sand fill the prism. So the pyramid seems to have one third of the volume of the prism. An experiment is not a proof, because the sand is never exact. But it gives us a guess to prove.

## Three pyramids make a cube

Take a cube with the side $a$, and one of its corners $V$. Three faces of the cube meet at $V$, and the other three faces do not touch $V$. Join $V$ to every corner of these three far faces, as in @fig:cone-cube-three (a). The lines cut the cube into three pyramids.

::: figure fig:cone-cube-three {fig=s12-cone-cube-three width=1.0}
(a) A cube with the side $a$. The lines from the corner $V$ to the corners of the three far faces cut the cube into three pyramids. (b) The three pyramids set side by side. Each one has the apex $V$, a face of the cube as its base, and the height $a$.
:::

Each pyramid has a square face of the cube as its base and $V$ as its apex. The base has the area $a^2$. An edge of the cube goes from $V$ to the base at a right angle, so the height is $a$. A turn of the cube about its long diagonal through $V$ takes each pyramid onto the next one. So the three pyramids are copies of each other and have equal volumes. Together they fill the cube, so each has the volume
$$\frac{1}{3}a^3 = \frac{1}{3} \times a^2 \times a.$$
This is one third of the base times the height, as the sand told us. Now we prove the same rule for every pyramid.

## The cuts of a pyramid

Cut a pyramid with a plane parallel to its base, at the height $z$ above the base, as in @fig:cone-sections. The cut is a polygon with one corner on each side edge. It looks like the base, but smaller.

::: figure fig:cone-sections {fig=s12-cone-sections width=0.6}
A square pyramid with the height $h$, cut by a plane parallel to its base at the height $z$. The cut (dark) is $h - z$ below the apex. It is a smaller copy of the base.
:::

::: proposition prop:cone-section (The cut of a pyramid)
A pyramid has the base area $B$ and the height $h$. A plane parallel to the base at the height $z$, with $0 \le z \le h$, cuts the pyramid in a copy of the base reduced with the scale factor
$$k = \frac{h - z}{h}.$$
So the cut has the area $k^2 B$.
:::

::: proof (Why it works)
The plane is $h - z$ below the apex, and the base is $h$ below it. Walk from the apex down any side edge. You meet the plane after the part $\frac{h - z}{h}$ of the edge, because the edge goes down evenly. So each corner of the cut is on the way from the apex to a corner of the base, at the same part $k$ of the way. This is a reduction from the apex with the scale factor $k$, and By @prop:simf-basic of Chapter 6, it gives a copy of the base with all lengths times $k$. By S9, a copy with the scale factor $k$ has $k \times k$ times the area.
:::

At the base, $z = 0$ and $k = 1$, so the cut is the base. At the apex, $z = h$ and $k = 0$, so the cut is a point. Halfway up, $k = \frac{1}{2}$, and the cut has one quarter of the area of the base.

The scale factor depends only on $z$ and $h$, not on the shape of the base. This gives a way to compare two pyramids.

::: proposition prop:cone-same-volume (Equal bases, equal heights)
Two pyramids with equal base areas and equal heights have equal volumes.
:::

::: proof
Stand the two pyramids on one floor. Let $B$ be the area of each base and $h$ each height. A plane parallel to the floor at the height $z$ cuts each pyramid in a shape of the area $k^2 B$, with the same $k = \frac{h - z}{h}$, by @prop:cone-section. Above the height $h$ the plane cuts neither pyramid. So the cuts have equal areas at every height, and the principle of Cavalieri (@prop:cyl-cavalieri) says that the volumes are equal.
:::

The two bases can have different shapes. A square pyramid and a triangular pyramid with the same base area and the same height have the same volume.

## The volume of a pyramid

::: theorem thm:cone-pyramid-volume (The volume of a pyramid)
The **volume of a pyramid** with the base area $B$ and the height $h$ is
$$V = \frac{1}{3}Bh.$$
:::

::: proof
First let the base be a triangle $ABC$. Build a triangular prism $ABCA'B'C'$ on it with the height $h$, as in @fig:cone-prism-three (a). Its top end $A'B'C'$ is a copy of $ABC$, and the prism has the volume $Bh$ by @thm:cyl-slanted-prism. Cut the prism along the planes $A'BC$ and $A'B'C$. You get three pyramids with triangular bases, as in (b):

- $T_1 = ABCA'$, with the base $ABC$ and the apex $A'$;
- $T_2 = BCB'A'$, with the base $BCB'$ and the apex $A'$;
- $T_3 = CB'C'A'$, with the base $CB'C'$ and the apex $A'$.

Look at $T_3$ in another way, with the base $A'B'C'$ and the apex $C$. Then $T_1$ and $T_3$ have bases of the same area $B$, the two ends of the prism. Both have the height $h$, the distance between the ends. So $T_1$ and $T_3$ have equal volumes by @prop:cone-same-volume.

Now look at $T_2$ and $T_3$ with the apex $A'$. Their bases $BCB'$ and $CB'C'$ are the two halves of the side face $BCC'B'$, cut by its diagonal $B'C$. The side face is a parallelogram, so the two halves have equal areas. The two bases lie in one plane and have the same apex, so the two pyramids have the same height. So $T_2$ and $T_3$ have equal volumes too.

The three pyramids have equal volumes, and together they fill the prism. So $T_1$ has the volume $\frac{1}{3}Bh$.

Now let any pyramid have the base area $B$ and the height $h$. A triangular pyramid with the base area $B$ and the height $h$ has the volume $\frac{1}{3}Bh$, by the first part of the proof. By @prop:cone-same-volume the two pyramids have equal volumes.
:::

::: figure fig:cone-prism-three {fig=s12-cone-prism-three width=1.0}
(a) A triangular prism $ABCA'B'C'$ cut along the planes $A'BC$ and $A'B'C$. (b) The three pyramids pulled apart: $ABCA'$, $BCB'A'$ and $CB'C'A'$. They have equal volumes.
:::

Chapter 11 left an open question in @pit:cyl-only-base: a pyramid and a box with the same base and height have different volumes. Now we know the answer. The pyramid has one third of the volume of the box.

::: example ex:cone-giza (The Great Pyramid)
The Great Pyramid of Giza in Egypt was built about 4500 years ago. It is a square pyramid. Its base was about 230 m long on each side, and it was about 146 m high. Its volume was about
$$V = \frac{1}{3} \times 230^2 \times 146 = \frac{1}{3} \times 52\,900 \times 146 \approx 2\,570\,000\ \text{m}^3.$$
That is more than two and a half million cubic metres of stone.
:::

::: check chk:cone-pyramids
1. A square pyramid has the base side 9 cm and the height 10 cm. Find its volume.
2. A pyramid has the volume $40\ \text{cm}^3$ and the base area $15\ \text{cm}^2$. Find its height.
3. In @fig:cone-sections the pyramid is 12 cm high, and the plane is 9 cm above the base. What part of the base area is the cut?
:::
