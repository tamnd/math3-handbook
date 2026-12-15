---
title: Area, volume and the number pi
---

When a photo is enlarged with the scale factor 2, the paper needs 4 times as much area, not 2 times. S9 found this rule for rectangles (@prop:scl-area). Now we prove it for every triangle, every polygon and every circle. Then we keep the promise of S7, and we prove that every circle has the same $\pi$.

## Area

@fig:simf-area-triangle shows a triangle and its enlargement with the scale factor 2 from the corner $B$. The base doubles, and the height doubles too.

::: figure fig:simf-area-triangle {fig=s12-simf-area-triangle width=0.5}
The triangle $ABC$ and its enlargement $A'BC'$ with the scale factor 2 from $B$. The foot $H$ of the height goes to the foot $H'$. The base and the height both double, so the area is $2 \times 2 = 4$ times as large.
:::

::: theorem thm:simf-area (Area of similar figures)
If two triangles, two polygons or two circles are similar with the scale factor $k$, then the area of the second is $k^2$ times the area of the first.
:::

::: proof
Triangles. Let the triangle be $ABC$, and let $H$ be the foot of the perpendicular from $A$ to the line $BC$. The enlargement takes $A$, $B$, $C$, $H$ to $A'$, $B'$, $C'$, $H'$. The points $B$, $C$ and $H$ lie on one line, so their images lie on one line too, by @prop:simf-basic. The angle $AHB$ is a right angle, and the enlargement keeps it. So $A'H'$ is the height of $A'B'C'$ on the base $B'C'$. Also $B'C' = k \times BC$ and $A'H' = k \times AH$. By @prop:cutm-triangle,
$$
\text{area of } A'B'C' = \tfrac{1}{2} \times k \times BC \times k \times AH = k^2 \times \text{area of } ABC.
$$
The moves after the enlargement keep lengths and right angles, so in the same way they keep the base, the height and the area.

Polygons. Cut the polygon into triangles. The enlargement and the moves take these triangles to triangles that make up the second polygon. The area of each piece is multiplied by $k^2$, so the sum is multiplied by $k^2$ too.

Circles. The enlargement from the centre takes the circle with the radius $r$ onto the circle with the radius $kr$. By @prop:disc-area its area is
$$
\pi \times (kr)^2 = k^2 \times \pi r^2.
$$
:::

A common error is to multiply the area by $k$. Lengths go with $k$, but an area has a length in two directions, so it goes with $k \times k$.

::: example ex:simf-photo (Enlarge a photo)
A photo is 10 cm by 15 cm. It is enlarged with the scale factor 3. How many times as much paper does the enlargement need?

Step 1. The enlargement is 30 cm by 45 cm.

Step 2. The areas are $10 \times 15 = 150$ cm$^2$ and $30 \times 45 = 1350$ cm$^2$.

Step 3. $1350 \div 150 = 9 = 3^2$. The enlargement needs 9 times as much paper, not 3 times.
:::

## Volume

A solid has lengths in three directions. If all of them are multiplied by $k$, the volume is multiplied by $k \times k \times k$. S9 found this rule for boxes (@prop:scl-volume). With Chapter 11 we can prove it for prisms and cylinders.

::: proposition prop:simf-volume (Volume of similar prisms and cylinders)
Take an upright prism or a cylinder. Replace its base by a similar base with the scale factor $k$, and its height $h$ by $k \times h$. Then the volume is multiplied by $k^3$.
:::

::: proof
By @thm:cyl-prism-volume and @thm:cyl-cylinder-volume, the volume is the area $B$ of the base times the height $h$. By @thm:simf-area the new base has the area $k^2 \times B$. So the new volume is
$$
k^2 B \times k h = k^3 \times Bh.
$$
:::

::: example ex:simf-tins (Two tins)
A tin is 10 cm high and holds 0.3 L. A similar tin is 20 cm high. How much does it hold?

Step 1. The scale factor is $k = 20 \div 10 = 2$.

Step 2. The volume is multiplied by $2^3 = 8$. The large tin holds $8 \times 0.3 = 2.4$ L.
:::

## Every circle has the same pi

In S7 you measured round things and found that the circumference divided by the diameter was about 3.14 each time (@sec:circum-pi). S7 gave a reason: a circle drawn twice as big has every length twice as long. Now we can make this reason exact. @fig:simf-same-pi shows the idea.

::: figure fig:simf-same-pi {fig=s12-simf-same-pi width=0.4}
Two circles with the same centre $O$ and the radii 1 and 2. The enlargement from $O$ with the scale factor 2 takes the small circle onto the large one, and the small hexagon onto the large hexagon.
:::

::: theorem thm:simf-same-pi (Every circle has the same pi)
For every circle, the circumference divided by the diameter is the same number.
:::

::: proof
Take two circles. A slide keeps lengths, so we may slide one circle until both have the same centre $O$. Let the small circle have the diameter $d$ and the circumference $C$, and the large one the diameter $D$ and the circumference $C'$. Let $k = D \div d$.

Step 1. The enlargement from $O$ with the scale factor $k$ takes each point at the distance $\tfrac{1}{2} d$ from $O$ to a point at the distance $\tfrac{1}{2} D$. So it takes the small circle onto the large one.

Step 2. Draw a [[regular-polygon|regular polygon]] with $n$ sides inside the small circle, with its corners on the circle. Let $p$ be its perimeter. The enlargement takes its corners onto the large circle, and each side to a side $k$ times as long, by @prop:simf-basic. So it gives a regular polygon with $n$ sides inside the large circle, with the perimeter $kp$. The two polygons give the same ratio:
$$
\frac{kp}{D} = \frac{kp}{kd} = \frac{p}{d}.
$$

Step 3. S7 showed that, as $n$ grows, the perimeters of these polygons come as near to the circumference as we like. So the ratios $p \div d$ come as near to $C \div d$ as we like, and the same ratios come as near to $C' \div D$. Suppose that $C \div d$ and $C' \div D$ were different. Then for a large $n$ one ratio $p \div d$ would be near both numbers, nearer than half the gap between them. That is not possible. So $C \div d = C' \div D$.
:::

This number is $\pi$. The proof uses one idea from S7: the circumference is the number that the perimeters of the polygons inside come near to. Later volumes study such numbers with more care.

::: check chk:simf-area-volume
1. Two triangles are similar with the scale factor 3. The small one has the area 4 cm$^2$. What is the area of the large one?
2. Two similar cylinders are 5 cm and 10 cm high. How many times the volume of the small one is the volume of the large one?
3. A square with the side 2 cm is enlarged with the scale factor $\tfrac{1}{2}$. What part of the old area is the new area?
:::
