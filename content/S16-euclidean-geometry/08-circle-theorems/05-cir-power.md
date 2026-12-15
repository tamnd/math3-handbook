---
title: Crossing chords and the power of a point
---

Two chords of a circle cross at a point $P$. Each chord is cut into two pieces. Measure them in a few drawings: the pieces themselves change, but the product of the two pieces of one chord is always equal to the product for the other. Similar triangles (Chapter 6) explain this.

::: theorem thm:cir-intersecting-chords (Crossing chords)
Let $AB$ and $CD$ be two chords of a circle that cross at a point $P$, so that $P$ is between $A$ and $B$ and between $C$ and $D$. Then
$$PA \cdot PB = PC \cdot PD.$$
:::

@fig:cir-power (a) shows the two chords.

::: figure fig:cir-power {fig=s16-cir-power width=1.0}
(a) Crossing chords: $\triangle PAC \sim \triangle PDB$, so $PA \cdot PB = PC \cdot PD$. (b) Two secants from an outside point: $PA \cdot PB = PC \cdot PD$. (c) A tangent and a secant: $PT^2 = PA \cdot PB$.
:::

::: proof
Look at the triangles $PAC$ and $PDB$ in @fig:cir-power (a). The angles $\angle APC$ and $\angle DPB$ are vertically opposite angles, so they are equal (@thm:prf-vertical-angles).

The points $A$ and $D$ are on the same side of the line $BC$. Indeed, $A$ is on the ray $BP$, because $P$ is between $A$ and $B$, and $D$ is on the ray $CP$, because $P$ is between $C$ and $D$. By @lem:prf-ray-one-side both are on the side of $P$. So by @cor:cir-same-arc, the inscribed angles $\angle BAC$ and $\angle BDC$ on the chord $BC$ are equal, that is, $\angle PAC = \angle PDB$.

By AA (@thm:smr-aa), $\triangle PAC \sim \triangle PDB$, with $P \to P$, $A \to D$, $C \to B$. The ratios of matching sides are equal: $PA : PD = PC : PB$. Multiplying out gives $PA \cdot PB = PC \cdot PD$.
:::

::: example ex:cir-arch (The radius of an arch)
A stone arch over a road is part of a circle. The arch is 24 m wide at the ground and 4 m high in the middle. Find its radius. Let the ends of the arch be $A$ and $B$, and let $M$ be the midpoint of $AB$. The line through $M$ perpendicular to $AB$ passes through the centre (@thm:cir-chord-perp), and it meets the circle at the top $T$ of the arch and at a point $S$ below the road, with $TS = 2r$. The chords $AB$ and $TS$ cross at $M$, so $MA \cdot MB = MT \cdot MS$, that is, $12 \cdot 12 = 4 \cdot (2r - 4)$. So $2r - 4 = 36$, and $r = 20$ m.
:::

The same product appears when the point is outside the circle.

::: proposition prop:cir-secants (Two secants from a point)
Let $P$ be a point outside a circle. Let a line through $P$ meet the circle at $A$ and $B$, with $A$ between $P$ and $B$, and let a second line through $P$ meet the circle at $C$ and $D$, with $C$ between $P$ and $D$. Then
$$PA \cdot PB = PC \cdot PD.$$
:::

::: proof
The triangles $PAD$ and $PCB$ have the common angle at $P$. The point $B$ is on the other side of the line $AC$ from $P$, because $A$ is between $P$ and $B$. In the same way, $D$ is on the other side of the line $AC$ from $P$. So $B$ and $D$ are on the same side of the line $AC$, and by @cor:cir-same-arc, $\angle ABC = \angle ADC$, that is, $\angle PBC = \angle PDA$. By AA, $\triangle PAD \sim \triangle PCB$, with $P \to P$, $A \to C$, $D \to B$. So $PA : PC = PD : PB$, and $PA \cdot PB = PC \cdot PD$.
:::

If the second line turns until it touches the circle, $C$ and $D$ come together at the point of contact $T$, and the product $PC \cdot PD$ becomes $PT^2$. The theorem of the tangent and the chord proves this limit case.

::: proposition prop:cir-tangent-secant (A tangent and a secant)
Let $P$ be a point outside a circle, let the tangent from $P$ touch the circle at $T$, and let a line through $P$ meet the circle at $A$ and $B$, with $A$ between $P$ and $B$. Then
$$PT^2 = PA \cdot PB.$$
:::

::: proof
The points $P$ and $B$ are on opposite sides of the line $TA$, because $A$ is between them. By @thm:cir-tangent-chord, applied to the chord $TA$ and the point $P$ of the tangent, $\angle PTA = \angle TBA$, that is, $\angle PTA = \angle PBT$. The triangles $PTA$ and $PBT$ also have the common angle at $P$. By AA, $\triangle PTA \sim \triangle PBT$, with $P \to P$, $T \to B$, $A \to T$. So $PT : PB = PA : PT$, and $PT^2 = PA \cdot PB$.
:::

::: example ex:cir-horizon (How far is the horizon?)
From the top of a tower 100 m high, how far can we see over a calm sea? Take the Earth as a ball of radius $R = 6371$ km, and cut it by the plane through the tower and the centre. In this plane the tower stands on a circle of radius $R$, and the line of sight touches the circle at a point $T$ of the horizon. The line from the top $P$ through the centre meets the circle at the foot $A$ of the tower and at the opposite point $B$. By @prop:cir-tangent-secant, $PT^2 = PA \cdot PB = 0.1 \cdot (0.1 + 12\,742)$ in kilometres, which is about $1274.2$. So $PT \approx 35.7$ km.
:::

## The power of a point

In the three results of this section, a point $P$ and a line through it give a product $PA \cdot PB$, and the product is the same for every line through $P$. So the product belongs to the point and the circle. We now compute it.

::: definition def:cir-power (Power of a point)
Let a circle have centre $O$ and radius $r$, and let $P$ be a point. The number $OP^2 - r^2$ is the **power of a point** $P$ with respect to the circle.
:::

The power is negative when $P$ is inside the circle, zero when $P$ is on it, and positive when $P$ is outside it.

::: proposition prop:cir-power (The product is the power)
Let $P$ be a point that is not on a circle with centre $O$ and radius $r$. If a line through $P$ meets the circle at $A$ and $B$, then
$$PA \cdot PB = |OP^2 - r^2|.$$
If $P$ is outside the circle and the tangent from $P$ touches it at $T$, then $PT^2 = OP^2 - r^2$.
:::

::: proof
If $P = O$, every chord through $P$ is a diameter, and $PA \cdot PB = r \cdot r = r^2 = |0 - r^2|$. Otherwise the line $OP$ meets the circle at the two points $E$ and $F$ with $OE = OF = r$, one on each side of $O$, by the ruler axiom. On a ruler along this line with $O$ at 0 and $P$ at $p = OP > 0$, the points $E$ and $F$ are at $-r$ and $r$. So
$$PE \cdot PF = |p + r| \cdot |p - r| = |p^2 - r^2| = |OP^2 - r^2|.$$
If $P$ is inside the circle, @thm:cir-intersecting-chords gives $PA \cdot PB = PE \cdot PF$ for every chord $AB$ through $P$. If $P$ is outside, @prop:cir-secants gives the same for every secant through $P$, and @prop:cir-tangent-secant gives $PT^2 = PE \cdot PF$.
:::

For the tangent, the theorem of Pythagoras gives a second proof: the triangle $OTP$ has a right angle at $T$, so $PT^2 = OP^2 - r^2$.

::: pitfall pit:cir-power-pieces (The wrong pieces)
For two secants from an outside point $P$, the rule multiplies the distances from $P$ to the two points on each line: $PA \cdot PB$, where $PB$ is the whole secant segment. A common error is to multiply the outer piece by the inner piece, $PA \cdot AB$. With $PA = 4$, $AB = 5$ and $PC = 3$, the correct rule gives $4 \cdot 9 = 3 \cdot PD$, so $PD = 12$ and $CD = 9$. The wrong rule gives $4 \cdot 5 = 3 \cdot CD$ and $CD = 20/3$, which is false. For crossing chords the two pieces are both measured from $P$, so there the products of the pieces are correct.
:::

::: check chk:cir-power
1. Two chords cross at $P$, with $PA = 6$, $PB = 4$ and $PC = 3$. Find $PD$.
2. A secant from $P$ meets a circle at $A$ and $B$, with $PA = 5$ and $PB = 20$. How long is the tangent segment from $P$?
3. A circle has radius 5, and $OP = 3$. Find the power of $P$, and the product $PA \cdot PB$ for a chord $AB$ through $P$.
:::
