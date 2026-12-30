---
title: "Bearings"
---

On a map or at sea, a direction is given by an angle from north. Sailors, pilots and walkers with a compass use this way, and it leads to right triangles with one side to the north and one side to the east.

## Directions as angles from north

::: definition def:hgt-bearing (Bearing)
The **bearing** of a point $B$ from a point $A$ is the angle from the direction north at $A$ to the ray $AB$, measured clockwise. It is written with three digits, from $000^\circ$ up to but not including $360^\circ$.
:::

So east has the bearing $090^\circ$, south $180^\circ$ and west $270^\circ$. @fig:hgt-bearing shows the bearings $060^\circ$ and $300^\circ$. The three digits avoid mistakes when a number is read over a radio: "zero six zero" cannot be heard as "six hundred".

::: figure fig:hgt-bearing {fig=s19-hgt-bearing width=0.85}
(a) The ray $AB$ is turned $60^\circ$ clockwise from north: the bearing of $B$ from $A$ is $060^\circ$. (b) The bearing $300^\circ$ points between west and north west, $60^\circ$ to the west of north.
:::

::: pitfall pit:hgt-clockwise (Bearings and angles in the plane)
In mathematics we measure angles counterclockwise from the positive $x$-axis, which points east. A bearing is measured clockwise from north. So the bearing $060^\circ$ is the direction at $30^\circ$ above the $x$-axis, not $60^\circ$. Draw the north line every time, and mark the angle from it.
:::

## East and north parts of a trip

Let $B$ be at the distance $d$ from $A$ on the bearing $b$. Drop the perpendicular from $B$ to the north-south line through $A$. This makes a right triangle with the hypotenuse $d$. Its legs tell how far $B$ is to the east or the west of $A$, and how far to the north or the south.

::: proposition prop:hgt-components (East and north parts)
Let $B$ be at the distance $d$ from $A$ on the bearing $b$ with $0^\circ < b < 90^\circ$. Then $B$ is $d \sin b$ to the east of $A$ and $d \cos b$ to the north of $A$.
:::

::: proof
Let $K$ be the foot of the perpendicular from $B$ to the north line at $A$. The triangle $AKB$ has the right angle at $K$, the hypotenuse $AB = d$ and the angle $b$ at $A$. The side opposite $b$ is $KB$, the distance to the east, so $KB = d \sin b$. The adjacent side is $AK$, the distance to the north, so $AK = d \cos b$.
:::

For the other directions, use the acute angle between the ray $AB$ and the north-south line:

| bearing $b$ | acute angle | east or west | north or south |
|---|---|---|---|
| $0^\circ < b < 90^\circ$ | $b$ | $d \sin b$ east | $d \cos b$ north |
| $90^\circ < b < 180^\circ$ | $180^\circ - b$ | $d \sin(180^\circ - b)$ east | $d \cos(180^\circ - b)$ south |
| $180^\circ < b < 270^\circ$ | $b - 180^\circ$ | $d \sin(b - 180^\circ)$ west | $d \cos(b - 180^\circ)$ south |
| $270^\circ < b < 360^\circ$ | $360^\circ - b$ | $d \sin(360^\circ - b)$ west | $d \cos(360^\circ - b)$ north |

Chapter 5 defines the sine and the cosine of every angle. Then one rule covers all four rows: $B$ is $d \sin b$ to the east and $d \cos b$ to the north, where a negative number means west or south.

## The way back

::: proposition prop:hgt-back (The bearing back)
If the bearing of $B$ from $A$ is $b$, then the bearing of $A$ from $B$ is $b + 180^\circ$ when $b < 180^\circ$, and $b - 180^\circ$ when $b \ge 180^\circ$.
:::

::: proof
The east and north parts of the way from $B$ to $A$ are the parts of the way from $A$ to $B$ with the signs changed: east becomes west and north becomes south. In the table above, this moves a row two places down or up, and the acute angle stays the same. The bearings in the new row differ from $b$ by $180^\circ$.
:::

For example, the bearing of $A$ from $B$ in @fig:hgt-bearing (a) is $240^\circ$.

## A trip in two parts

In @fig:hgt-ship a ship changes its course once, and the two courses make a right angle.

::: figure fig:hgt-ship {fig=s19-hgt-ship width=0.55}
A ship sails 12 km from $S$ on the bearing $060^\circ$ to $T$, and then 8 km on the bearing $150^\circ$ to $E$. The two courses differ by $90^\circ$, so the angle at $T$ is a right angle.
:::

::: example ex:hgt-ship (A turn through a right angle)
A ship sails 12 km on the bearing $060^\circ$, and then 8 km on the bearing $150^\circ$. How far is it from the start, and on which bearing must it sail to return?

The two bearings differ by $90^\circ$, so the course turns through a right angle at $T$ (@fig:hgt-ship). The theorem of Pythagoras gives $SE = \sqrt{12^2 + 8^2} = \sqrt{208} \approx 14.42$ km. In the right triangle $STE$, $\tan \angle TSE = \frac{8}{12}$, so $\angle TSE \approx 33.69^\circ$. The bearing of $E$ from $S$ is $60^\circ + 33.69^\circ \approx 093.7^\circ$. By @prop:hgt-back, the ship must sail on the bearing $273.7^\circ$ to return.
:::

When the turn is not a right angle, add the east and the north parts of the two courses.

::: example ex:hgt-two-legs (Adding the parts)
A walker goes 10 km on the bearing $030^\circ$ and then 6 km on the bearing $110^\circ$. Find the distance and the bearing from the start.

The first part goes $10 \sin 30^\circ = 5$ km east and $10 \cos 30^\circ \approx 8.660$ km north. The second part has the acute angle $180^\circ - 110^\circ = 70^\circ$ with the south line. It goes $6 \sin 70^\circ \approx 5.638$ km east and $6 \cos 70^\circ \approx 2.052$ km south. Together the walker is $5 + 5.638 = 10.638$ km east and $8.660 - 2.052 = 6.608$ km north of the start. So the distance is $\sqrt{10.638^2 + 6.608^2} \approx 12.52$ km. The bearing $b$ has $\tan b = \frac{10.638}{6.608}$, so $b \approx 058.2^\circ$.
:::

Chapter 4 solves the same problem with the law of cosines, in one triangle.

::: check chk:hgt-bearings
1. Give the bearings of north east, south east and south west.
2. The bearing of $Q$ from $P$ is $215^\circ$. What is the bearing of $P$ from $Q$?
3. A plane flies 300 km on the bearing $250^\circ$. How far to the west and how far to the south of the start is it?
:::
