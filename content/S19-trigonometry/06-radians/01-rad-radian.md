---
title: "Measuring an angle by an arc"
---

An angle at the centre of a circle cuts an arc from the circle. A larger angle cuts a longer arc, and the same angle in a larger circle also cuts a longer arc. In this section we find the exact rule, and we use it to measure angles by arcs.

## Arcs and angles

::: proposition prop:rad-arc-degrees (The arc of an angle in degrees)
In a circle with the radius $r$, a central angle of $a$ degrees, with $0 < a \le 360$, cuts an arc of length
$$ s = \frac{a}{360} \cdot 2\pi r = \frac{\pi a}{180}\, r . $$
:::

::: proof
The proof is the proof of @prop:disc-sector, with arcs in place of areas. If $n$ copies of the angle fill a full turn, then $n$ copies of the arc fill the circle with no gap and no overlap. The copies have equal lengths, because a turn about the centre takes one of them to the next and keeps lengths. So each arc is $\frac1n$ of the circumference $2\pi r$ of @prop:circum-formula, and $\frac1n = \frac{a}{360}$. For other angles, cut the circle into 360 equal arcs of $1^\circ$, and take $a$ of them. If $a$ is not a whole number, use arcs of $0.1^\circ$, $0.01^\circ$ and so on.
:::

The formula has a surprising consequence. Divide both sides by $r$:
$$ \frac{s}{r} = \frac{\pi a}{180} . $$
The right side does not depend on the circle. So the ratio of the arc to the radius depends only on the angle. In a circle with the radius 1 the arc of the angle is this ratio itself. This gives a new way to measure angles.

## The radian

::: definition def:rad-radian (Radian)
Let an angle be in standard position, and let a point start at $(1, 0)$ and turn about $O$ with the terminal side. The radian measure of the angle is the distance that the point travels along the unit circle, with a plus sign for a counterclockwise turn and a minus sign for a clockwise turn. An angle of one **radian** is an angle with the radian measure 1.
:::

For an angle between $0^\circ$ and $360^\circ$, the radian measure is the length of the arc that the angle cuts from the unit circle. By @prop:rad-arc-degrees it is also $\frac{s}{r}$ for an arc $s$ on a circle of any radius $r$ about the vertex. An angle of 1 radian cuts an arc as long as the radius, as @fig:rad-one-radian shows. A full turn moves the point once round the unit circle, a distance of $2\pi$. So a full turn is $2\pi$ radians, and two full turns are $4\pi$ radians.

::: figure fig:rad-one-radian {fig=s19-rad-one-radian width=0.42}
An angle of 1 radian at the centre $O$ cuts an arc with the same length $r$ as the radius.
:::

::: proposition prop:rad-convert (Degrees and radians)
An angle of $a$ degrees has the radian measure $\frac{\pi a}{180}$. An angle with the radian measure $x$ has $\frac{180 x}{\pi}$ degrees. In short,
$$ 180^\circ = \pi \text{ radians}, \qquad 1 \text{ radian} = \frac{180^\circ}{\pi} \approx 57.30^\circ . $$
:::

::: proof
For $0 < a \le 360$, the arc on the unit circle has the length $\frac{\pi a}{180}$ by @prop:rad-arc-degrees with $r = 1$. Each further full turn adds $360^\circ$ and $2\pi$ to the two measures, and $2\pi = \frac{\pi \cdot 360}{180}$. A clockwise turn changes the sign of both measures. So the rule holds for every angle. The second rule is the first one solved for $a$.
:::

To change degrees into radians, multiply by $\frac{\pi}{180}$. To change radians into degrees, multiply by $\frac{180}{\pi}$. The angles of Chapter 2 have short radian measures, as in the table and in @fig:rad-special.

| Degrees | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ | $270^\circ$ | $360^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Radians | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\frac{2\pi}{3}$ | $\frac{3\pi}{4}$ | $\frac{5\pi}{6}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |

::: figure fig:rad-special {fig=s19-rad-special width=0.55}
The points of the unit circle for the multiples of $\frac{\pi}{6}$ and of $\frac{\pi}{4}$, labelled with their radian measures.
:::

It helps to think of $\pi$ as a half turn. Then $\frac{\pi}{2}$ is a quarter turn, $\frac{\pi}{3}$ is a third of a half turn, and $\frac{5\pi}{6}$ is five sixths of a half turn.

::: example ex:rad-convert (Conversions)
(a) $210^\circ = 210 \cdot \frac{\pi}{180} = \frac{7\pi}{6}$. (b) $-45^\circ = -\frac{\pi}{4}$. (c) $\frac{5\pi}{3} = \frac{5\pi}{3} \cdot \frac{180^\circ}{\pi} = 300^\circ$. (d) $2.5 = 2.5 \cdot \frac{180^\circ}{\pi} \approx 143.24^\circ$. (e) $1^\circ = \frac{\pi}{180} \approx 0.01745$.
:::

From now on we write a radian measure with no unit. The angle $\frac{\pi}{2}$ is the angle of $\frac{\pi}{2}$ radians, and $\sin 2$ is the sine of the angle of 2 radians. An angle in degrees always has the sign $^\circ$. So $\sin 30^\circ = \frac12$, but $\sin 30$ is the sine of 30 radians, which is about $-0.988$.

Two angles are coterminal when they differ by an integer number of full turns. In radians this is a multiple of $2\pi$. For example, $\frac{13\pi}{6} = \frac{\pi}{6} + 2\pi$, so $\frac{13\pi}{6}$ and $\frac{\pi}{6}$ are coterminal.

::: example ex:rad-coterminal (The angle 10)
Where is the terminal side of the angle 10? We have $\frac{10}{2\pi} \approx 1.59$, so the angle is one full turn and a further $10 - 2\pi \approx 3.717$. This is more than $\pi \approx 3.142$ and less than $\frac{3\pi}{2} \approx 4.712$. So the terminal side lies in the third quadrant. In degrees, $10 \approx 572.96^\circ$, coterminal with about $212.96^\circ$.
:::

::: pitfall pit:rad-mode (The mode of the calculator)
A calculator has a degree mode and a radian mode, often shown as DEG and RAD. In the wrong mode it gives a wrong answer with no warning. Check the mode with a value you know. In degree mode $\sin 90 = 1$. In radian mode $\sin 90 \approx 0.894$ and $\sin\frac{\pi}{2} = 1$.
:::

::: check chk:rad-radian
1. Convert to radians: $40^\circ$, $225^\circ$, $-120^\circ$, $720^\circ$.
2. Convert to degrees: $\frac{3\pi}{4}$, $\frac{7\pi}{6}$, $-\frac{\pi}{12}$, $3$.
3. In which quadrant does the angle $5$ lie? And the angle $-2$?
:::
