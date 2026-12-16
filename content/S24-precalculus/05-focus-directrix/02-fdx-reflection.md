---
title: "The tangent and the reflection property"
---

A ray of light that hits a flat mirror leaves it at the same angle as it came in. In S16, @exr:iso-heron-reflection found this rule as the shortest path from one point to another by way of the mirror. A curved mirror acts at each point like a flat mirror along its tangent line there. So to follow a ray into a dish we need the tangent to the parabola, and the directrix gives it with almost no algebra.

## The tangent is a perpendicular bisector

Take the parabola $x^2 = 4fy$ with $f > 0$, its focus $F = (0, f)$ and its directrix $\ell$, the line $y = -f$. For a point $P = (x_0, y_0)$ of the parabola, let $D = (x_0, -f)$ be its foot on $\ell$. Then $PF = PD$, so $P$ is on the [[perpendicular-bisector|perpendicular bisector]] of the segment $FD$, as in @fig:fdx-tangent.

::: lemma lem:fdx-bisector-tangent (The tangent bisects $FD$)
Let $m$ be the perpendicular bisector of $FD$. Then $m$ passes through $P$, it is not upright, and it meets the parabola only at $P$. So $m$ is the [[tangent-to-parabola|tangent]] at $P$, in the sense of @def:sys-tangent. It passes through the midpoint $M = \left(\frac{x_0}{2}, 0\right)$ of $FD$.
:::

::: proof
The perpendicular bisector of $FD$ is the set of points at equal distances from $F$ and $D$, and $PF = PD$, so $P$ is on $m$. The points $F$ and $D$ have different heights $f$ and $-f$, so $FD$ is not level, and $m$, at right angles to it, is not upright.

Let $Q$ be a point of $m$ other than $P$, and let $E$ be its foot on $\ell$. If $E = D$, then $Q$ is on the upright line through $D$, which meets $m$ only at $P$; so $E \neq D$. Then $QD$ is the hypotenuse of the right triangle $QED$, and
$$ QF = QD > QE = d(Q, \ell). $$
So $Q$ is not on the parabola. The midpoint of $F = (0, f)$ and $D = (x_0, -f)$ is $\left(\frac{x_0}{2}, 0\right)$.
:::

::: figure fig:fdx-tangent {fig=s24-fdx-tangent width=0.6}
The parabola $x^2 = 4y$ and its point $P = (3, 2.25)$. The tangent at $P$ is the perpendicular bisector of $F$ and $D$, and it passes through their midpoint $M$. A ray that comes straight down to $P$ leaves along $PF$: the three marked angles are equal.
:::

The lemma also gives the slope of the tangent. The line $m$ passes through $M = \left(\frac{x_0}{2}, 0\right)$ and $P = (x_0, y_0)$, so for $x_0 \neq 0$ its slope is
$$ \frac{y_0 - 0}{x_0 - \frac{x_0}{2}} = \frac{2y_0}{x_0} = \frac{x_0}{2f}, $$
using $y_0 = \frac{x_0^2}{4f}$. For $y = x^2$, with $f = \frac{1}{4}$, the slope is $2x_0$, as in @prop:sys-tangent-slope of S15. At the vertex, $x_0 = 0$, the points $P$ and $M$ coincide, and the tangent is the $x$-axis.

## Equal angles

::: theorem thm:fdx-reflection (Reflection property of the parabola)
At each point $P$ of a parabola, the tangent makes equal angles with the segment $PF$ to the focus and with the line through $P$ parallel to the axis. So a ray that travels parallel to the axis and hits the inside of the parabola at $P$ leaves along $PF$, through the focus. A ray from the focus leaves parallel to the axis.
:::

::: proof
If $P$ is the vertex, the ray runs along the axis, hits the tangent at right angles, and goes straight back through $F$. Otherwise, the triangle $FPD$ has $PF = PD$, so it is an [[isosceles-triangle|isosceles triangle]] with the apex $P$. The triangles $PMF$ and $PMD$ have $PF = PD$, $MF = MD$ and the side $PM$ in common, so they are congruent by three sides. So the tangent $PM$ makes equal angles with $PF$ and with $PD$.

The line $PD$ is the upright line through $P$, parallel to the axis. A ray that comes down this line to $P$ arrives along the extension of $DP$ above $P$. The angle between this extension and the tangent, on the far side of $P$, is vertically opposite to the angle between $PD$ and the tangent. So the incoming ray and the outgoing ray $PF$ make equal angles with the tangent, which is the law of the mirror. A ray from $F$ retraces this path backwards.
:::

This is the **reflection property** of the parabola: every ray parallel to the axis is sent to the focus, as in @fig:fdx-opening. The angle of each ray depends on where it hits, but all of them meet at $F$. The word *focus* is Latin for "fireplace": sunlight collected by a parabolic mirror gathers at the focus with enough heat to light a fire. A second proof, with an isosceles triangle on the axis, is in @exr:fdx-isosceles.

## Folding a parabola

The lemma gives a way to make a parabola from a sheet of paper. Mark a point $F$ near the bottom edge of the sheet, and take the edge as the line $\ell$. Pick a point $D$ on the edge and fold the sheet so that $D$ lands on $F$. The crease is the set of points at equal distances from $D$ and $F$, the perpendicular bisector of $FD$. So by @lem:fdx-bisector-tangent it is a tangent of the parabola with the focus $F$ and the directrix $\ell$. Repeat with many points $D$, and the creases outline the parabola, as in @fig:fdx-fold.

::: figure fig:fdx-fold {fig=s24-fdx-fold width=0.75}
Seventeen creases, each made by folding a point $D$ of the line $\ell$ (the thick line at the bottom) onto the point $F$. Every crease touches the parabola with the focus $F$ and the directrix $\ell$, and together they outline it.
:::

## Designing a dish

::: example ex:fdx-dish (Where the receiver goes)
A dish is 60 cm across, with a depth of 9 cm. Put its vertex at the origin with the axis upward, as in @fig:fdx-dish. Its rim passes through $(30, 9)$, and the cross-section is $x^2 = 4fy$, so $900 = 4f \cdot 9$ and $f = 25$. The receiver goes on the axis, 25 cm from the bottom of the dish. That is 16 cm beyond the rim, which is why the arm of a dish sticks out so far.
:::

::: figure fig:fdx-dish {fig=s24-fdx-dish width=0.7}
A dish 60 cm across, with a depth of 9 cm, drawn to scale. The focus $F$, where the receiver goes, is 25 cm from the bottom, well beyond the rim.
:::

A dish with a large depth has its focus inside the bowl, and a shallow one has it far out. For a dish of the width $w$ and the depth $h$, the rim is at $\left(\frac{w}{2}, h\right)$, so $\frac{w^2}{4} = 4fh$ and $f = \frac{w^2}{16h}$. A car headlamp runs the reflection property backwards. Its bulb sits at the focus of a parabolic mirror, and the light that leaves the bulb toward the mirror comes out as a parallel beam.

## The ellipse reflects from focus to focus

The ellipse has a reflection property too, with the second focus in place of the far-away source. As for the circle in S16, a tangent to an ellipse is a line that meets it at exactly one point.

::: proposition prop:fdx-ellipse-reflection (Reflection property of the ellipse)
Let $P$ be a point of an ellipse with the foci $F_1$ and $F_2$. The line $m$ through $P$ that makes equal angles with $PF_1$ and with $PF_2$, on its two sides, is the tangent at $P$. So a ray from $F_1$ that hits the inside of the ellipse at $P$ is reflected through $F_2$.
:::

::: proof
If $P$ is on the line $F_1F_2$, it is a vertex, $m$ is the upright line there, and the claim holds by symmetry. Otherwise, let $F_2'$ be the [[reflection-in-a-line|mirror image]] of $F_2$ in $m$, as in @fig:fdx-ellipse-reflect. The reflection keeps $P$ and turns the ray $PF_2$ onto the ray on the other side of $m$ that makes the same angle with $m$. That is the extension of $F_1P$ beyond $P$. So $F_2'$ lies on the line $F_1P$, beyond $P$, with $PF_2' = PF_2$, and
$$ F_1F_2' = PF_1 + PF_2 = 2a. $$
Let $Q$ be any other point of $m$. Then $QF_2 = QF_2'$, since $m$ is the mirror. The points $F_1$, $Q$ and $F_2'$ are not on one line, since the line $F_1F_2'$ meets $m$ only at $P$. By the triangle inequality,
$$ QF_1 + QF_2 = QF_1 + QF_2' > F_1F_2' = 2a, $$
so $Q$ is outside the ellipse. So $m$ meets the ellipse only at $P$, and it is the tangent. The equal angles are the law of the mirror.
:::

::: figure fig:fdx-ellipse-reflect {fig=s24-fdx-ellipse-reflect width=0.65}
The ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$ with the tangent at $P$. A ray from $F_1$ is reflected to $F_2$, with equal angles on the two sides. The mirror image $F_2'$ of $F_2$ in the tangent lies on the line $F_1P$, at the distance $2a = 10$ from $F_1$.
:::

This is the proof of S16 for the shortest path that bounces off a line. Of all the paths from $F_1$ to $F_2$ by way of the line $m$, the one through $P$ is the shortest, and every other one is longer than $2a$. The hyperbola has a similar property, with the tangent between the two focal lines instead of outside them; it is @exr:fdx-hyperbola-reflect.

::: check chk:fdx-reflection
1. A dish is 1.2 m across, with a depth of 0.2 m. How far from its bottom is the focus?
2. Use @lem:fdx-bisector-tangent to find the tangent to $x^2 = 4y$ at $(2, 1)$, and check that it meets the parabola only once.
3. A sound starts at the focus $(-4, 0)$ of the elliptical room $\frac{x^2}{25} + \frac{y^2}{9} = 1$. Where do all its echoes from the wall pass?
4. A ray travels down the axis of a parabolic mirror. Where does it go after it hits the mirror?
:::
