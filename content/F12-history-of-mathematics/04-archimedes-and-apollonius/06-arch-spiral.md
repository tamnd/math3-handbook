---
title: Spirals and neusis
---

On Spirals defines its curve by two uniform motions [@heath1897, p. 165]. A straight line turns at a uniform rate about one fixed end. At the same time a point moves at a uniform rate along the line, from the fixed end, and "the point will describe a spiral". In polar coordinates this is the [[archimedean-spiral|spiral of Archimedes]] $r = a\theta$ with $a > 0$. Two motions at uniform rates make the radius proportional to the angle, and so the spiral divides angles.

## Dividing an angle with the spiral

::: proposition prop:arch-spiral-trisect (The spiral trisects an angle) {lean="none: the statement is about a drawn curve used as a tool, and its content is that r = a theta is strictly increasing"}
Let the first turn of the spiral $r = a\theta$, $0 \le \theta \le 2\pi$, be drawn. Let $\theta_0$ be an angle with $0 < \theta_0 < 2\pi$, measured from the starting line, and let its arm meet the first turn at $Q$. Then the circle about $O$ with radius $OQ/3$ meets the first turn at one point $R$, and the ray $OR$ makes the angle $\theta_0/3$ with the starting line.
:::

::: proof
On the first turn the radius $r = a\theta$ increases strictly with $\theta$. So the circle of radius $\rho$ with $0 < \rho < 2\pi a$ meets the first turn at one point, the point with $\theta = \rho/a$. Here $OQ = a\theta_0$ and $\rho = a\theta_0/3$, so $\theta = \theta_0/3$.
:::

A third of the segment $OQ$ is found with ruler and compass, by parallel lines. So ruler, compass and the drawn spiral together trisect every angle. They also divide an angle in any given ratio of whole numbers. We do not claim that Archimedes used the spiral in this way; the property follows from his definition.

@fig:arch-spiral shows the example below.

::: figure fig:arch-spiral {fig=f12-arch-spiral width=0.6}
The first half turn of a spiral. The ray $OQ$ is at $90^\circ$ from the starting line. The circle of radius $OQ/3$ meets the spiral at $R$, and $OR$ is at $30^\circ$.
:::

::: example ex:arch-spiral-90 (Trisecting a right angle)
Take $a = 1/\pi$, so that half a turn reaches $r = 1$. The arm at $90^\circ$ meets the spiral at $Q$ with $OQ = \frac1\pi \cdot \frac\pi2 = \frac12$. The circle of radius $\frac16$ meets the spiral where $\theta/\pi = \frac16$, that is, at $\theta = \pi/6$, which is $30^\circ$.
:::

## The neusis of the Book of Lemmas

Heath describes a type of construction that the Greeks used beside ruler and compass [@heath1896, p. lxvii]. A straight line is "laid across two given lines or curves so that it passes through a given point", and the part between the two lines or curves has a given length. This is a **neusis construction**. A ruler with two marks can do it: hold the ruler against the given point, and slide and turn it until the marks lie on the two curves.

Proposition 8 of the Book of Lemmas states a property of a figure that such a construction gives [@heath1897, pp. 309-310]. Heath says that it "bears on the problem of trisecting an angle" (p. xxxiii). As @sec:arch-texts said, the Book of Lemmas cannot be by Archimedes in its present form. @fig:arch-neusis shows the figure.

::: figure fig:arch-neusis {fig=f12-arch-neusis width=0.6}
The figure of Book of Lemmas, Proposition 8. The chord $AB$ is produced to $C$ with $BC$ equal to the radius. Then the angle $AOE$ is three times the angle $BCO$.
:::

::: proposition prop:arch-neusis-trisect (Book of Lemmas, Proposition 8) {lean="none: the proof is a chain of angle facts about isosceles triangles, and the neusis that the trisection needs is not a construction in Euclid's sense"}
Let $O$ be the centre of a circle of radius $r$, and let $A$ and $B$ be points of the circle. Let the line $AB$ meet the line of a diameter $DE$ at a point $C$ beyond $B$, with $O$ between $C$ and $E$. If $BC = r$, then $\angle AOE = 3\,\angle BCO$.
:::

::: proof
Put $x = \angle BCO$. The triangle $BCO$ has $BC = BO = r$, so $\angle BOC = x$. The angle $OBA$ is an exterior angle of this triangle, so $\angle OBA = 2x$. The triangle $OAB$ has $OA = OB$, so $\angle OAB = 2x$. Now $\angle AOE$ is the exterior angle at $O$ of the triangle $AOC$, because $C$, $O$ and $E$ lie on one line. So $\angle AOE = \angle OAC + \angle OCA = 2x + x = 3x$.
:::

To trisect a given angle $AOE$, draw the circle about $O$ through $A$ and the diameter through $E$. Then lay a line through $A$ so that the part $BC$ between the circle and the line $DE$ is equal to the radius. This is a neusis. The angle at $C$ is then a third of $AOE$. In @prop:arch-neusis-trisect the point $C$ has $OC = 2r\cos x$, so $C$ lies outside the circle for every angle $AOE$ less than $180^\circ$.

## Neither is a construction with ruler and compass

A5 proves that no construction with ruler and compass trisects the angle of $60^\circ$ (@thm:rcc-trisection). A ruler and compass construct only [[constructible-number|constructible numbers]], and $\cos 20^\circ$ is not one. So both tools above go beyond ruler and compass. The marked ruler is a new tool. The spiral is a new curve, and ruler and compass give only some of its points, not the whole curve. @sec:arch-tools shows how Pappus sorted problems by the curves that they need.

## What the restatement loses

The equation $r = a\theta$ treats the angle as a number, the length of an arc of the unit circle. Archimedes has no such number. His spiral joins two motions, and the radius is to the radius as the turn is to the turn. The restatement makes the trisection a matter of solving $\theta = \rho/a$, which hides the motion.

The proof that a tool fails is also modern. A5 needs fields and degrees of extensions to show that ruler and compass cannot trisect $60^\circ$. None of the Greek texts of this chapter proves that a plane solution is impossible. They give solutions with other tools.

::: check chk:arch-spiral

1. With $a = 1/\pi$, where does the circle of radius $\frac13$ meet the first turn of the spiral, and which angle does that give?
2. In @prop:arch-neusis-trisect, take $\angle AOE = 90^\circ$. Find $\angle BCO$ and $OC$ in terms of $r$.
3. Why does a third of the segment $OQ$ need no new tool?
:::
