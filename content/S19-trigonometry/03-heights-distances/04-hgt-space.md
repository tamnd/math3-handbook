---
title: "Triangles in space and the size of the earth"
---

Many problems of heights and distances do not lie in one plane. A tower is seen from two points in different directions, or a roof slopes in two directions. The method stays the same: find right triangles, one at a time, each in its own plane.

## A line and a plane

A vertical tower stands on level ground. The line from a point $A$ on the ground to the top $P$ of the tower is a slanted line. The foot $F$ of the tower is the point of the ground under $P$. The angle of elevation of $P$ from $A$ is the angle $PAF$.

::: definition def:hgt-line-plane (Angle between a line and a plane)
Let a line meet a plane at the point $A$, and let $P$ be another point of the line. Let $F$ be the foot of the perpendicular from $P$ to the plane. If $F \ne A$, the angle $PAF$ is the angle that the line makes with the plane, or in short, its **angle with the plane**. If $F = A$, the line is perpendicular to the plane, and the angle is $90^\circ$.
:::

The angle does not depend on the choice of $P$ on the line. Another point $P'$ gives a foot $F'$ on the line $AF$, and the right triangles $AFP$ and $AF'P'$ are similar. So an angle of elevation is the angle between the line of sight and the horizontal plane.

The perpendicular $PF$ is perpendicular to every line in the plane through $F$. So each triangle $PFX$, with $X$ in the plane, has a right angle at $F$. This fact gives the right triangles in the examples below.

## A tower seen from two directions

In @fig:hgt-space a tower is seen from a point to its south and from a point to its east.

::: figure fig:hgt-space {fig=s19-hgt-space width=0.6}
A vertical tower $FP$ on level ground. The point $A$ is due south of $F$, and $B$ is due east of $F$. The angles $AFP$, $BFP$ and $AFB$ are right angles.
:::

::: example ex:hgt-tower-space (Two observers)
From the point $A$, 50 m due south of the foot $F$ of a tower, the elevation of the top $P$ is $38^\circ$. From a point $B$ due east of $F$, the elevation of $P$ is $26^\circ$. Find the height of the tower and the distance $AB$.

Look at @fig:hgt-space. The triangle $AFP$ is in a vertical plane and has the right angle at $F$. So the height is $h = FP = 50 \tan 38^\circ \approx 39.06$ m. The triangle $BFP$ is in another vertical plane, with the right angle at $F$. So $FB = \frac{h}{\tan 26^\circ} \approx 80.09$ m. The third triangle $AFB$ lies on the ground. South and east make a right angle at $F$, so $AB = \sqrt{50^2 + 80.09^2} \approx 94.42$ m.
:::

Each of the three right triangles lies in its own plane. Draw each of them flat, beside the sketch in space, and write the known lengths on it.

## The faces and the edges of a pyramid

::: example ex:hgt-pyramid (The Great Pyramid)
A pyramid has a square base with the side 230 m, and its top $P$ is 146 m above the centre $O$ of the base. Find the angle between a face and the base, and the angle between an edge and the base.

Let $M$ be the midpoint of a side of the base. Then $OM = 115$ m. The line $PM$ goes straight up the face, perpendicular to the side, and it is the steepest line in the face. We take the angle between this line and the base as the angle between the face and the base. It is the angle $PMO$, in the right triangle $POM$. So $\tan \angle PMO = \frac{146}{115}$, and the angle is about $51.77^\circ$.

Let $C$ be a corner of the base. The distance $OC$ is half the diagonal of the square, $115\sqrt2 \approx 162.63$ m. The angle between the edge $PC$ and the base is the angle $PCO$, with $\tan \angle PCO = \frac{146}{162.63}$. So this angle is about $41.91^\circ$.
:::

The edge is less steep than the face, since $OC > OM$. A person who climbs along an edge goes up more slowly than one who climbs straight up the middle of a face.

## How far is the horizon

The surface of the earth is nearly a sphere with the radius $R \approx 6371$ km. A person on the sea shore sees the sea up to the horizon. The line of sight to the horizon touches the sphere, as in @fig:hgt-horizon.

::: figure fig:hgt-horizon {fig=s19-hgt-horizon width=0.55}
A cut through the centre $O$ of the earth. The point $M$ is at the height $h$ above the surface. The line $MH$ touches the circle at $H$, so $OH \perp MH$. The dip $\theta$ of the horizon from $M$ equals the angle $MOH$.
:::

::: example ex:hgt-horizon (The distance to the horizon)
The eye of a person is at the height $h$ above the sea. In @fig:hgt-horizon the tangent $MH$ is perpendicular to the radius $OH$ (@thm:cir-tangent-radius). The theorem of Pythagoras in the triangle $OHM$ gives
$$ MH^2 = (R + h)^2 - R^2 = 2Rh + h^2 . $$
When $h$ is small next to $R$, the term $h^2$ is tiny, and $MH \approx \sqrt{2Rh}$. For an eye 1.7 m above the sea, $h = 0.0017$ km, and $MH \approx \sqrt{2 \cdot 6371 \cdot 0.0017} \approx 4.65$ km.
:::

## Measuring the earth

The horizon also gives a way to measure the earth. From the top $M$ of a mountain, the horizon is a little below the horizontal. This angle $\theta$ is the dip of the horizon.

::: example ex:hgt-earth (The radius of the earth from a mountain)
The horizontal line at $M$ is perpendicular to $OM$, and $MH$ is perpendicular to $OH$. So the angle between the two lines at $M$ equals the angle $MOH$ at the centre: both are $90^\circ - \angle OMH$. In the right triangle $OHM$,
$$ \cos \theta = \frac{OH}{OM} = \frac{R}{R + h} . $$
We solve for $R$: $R \cos \theta + h \cos \theta = R$, so
$$ R = \frac{h \cos \theta}{1 - \cos \theta} . $$
For a mountain with $h = 1$ km and the dip $\theta = 1.00^\circ$, this gives $R \approx 6565$ km.
:::

This method is sensitive to the measured angle. With $\theta = 1.01^\circ$ the formula gives $R \approx 6435$ km, and with $\theta = 0.99^\circ$ it gives $R \approx 6698$ km. An error of one hundredth of a degree changes $R$ by 2 %. The reason is again a small difference: $1 - \cos \theta$ is close to 0. The air also bends the light near the ground, and this changes the dip. So the method gives the size of the earth, but not to many digits.

::: check chk:hgt-space
1. In @ex:hgt-tower-space, find the elevation of the top of the tower from the midpoint of $AB$.
2. A cube has the edge 1. Find the angle between a diagonal of the cube and its base.
3. How far can a person see from the top of a tower 100 m above the sea?
:::
