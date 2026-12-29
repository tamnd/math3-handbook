---
title: The polar
---

In the opening, the tangents from $P$ touch the circle at $U$ and $V$, and the construction finds the line $UV$. This line is defined by $P$ and the circle. It exists also when $P$ lies inside the circle, where there are no tangents.

In this section $\omega$ is a circle with the centre $O$ and the radius $r$. We take $O$ as the origin and read points as position vectors (@def:coord-position-vector), as in Chapter 10.

::: definition def:plh-polar (Polar of a point) {lean="none: G24 writes no Lean; the definition is a line through the inverse point"}
Let $P \ne O$, and let $P'$ be the inverse of $P$ in $\omega$ (@def:ivc-inversion). The *polar* of $P$ with respect to $\omega$ is the line through $P'$ perpendicular to $OP$. The point $P$ is the *pole* of this line.
:::

Each line that does not pass through $O$ is the polar of exactly one point. The foot $F$ of the perpendicular from $O$ to the line must be $P'$, so $P$ is the inverse of $F$. A line through $O$ has no pole.

::: proposition prop:plh-la-hire (La Hire's theorem) {lean="none: G24 writes no Lean; the proof is a computation with the dot product"}
Let $P$ and $X$ be points different from $O$.

(a) $X$ lies on the polar of $P$ exactly when $P \cdot X = r^2$.

(b) $X$ lies on the polar of $P$ exactly when $P$ lies on the polar of $X$.

(c) If $P$ lies outside $\omega$, the polar of $P$ meets $\omega$ at two points $U$ and $V$, and $PU$ and $PV$ are the tangents from $P$. If $P$ lies on $\omega$, the polar is the tangent at $P$. If $P$ lies inside $\omega$, the polar does not meet $\omega$.
:::

@fig:plh-opening (b) shows a pole and its polar, and a second pole on this polar.

::: proof
(a) By @def:ivc-inversion, $P' = (r^2 / \lvert P \rvert^2) P$, so $P \cdot P' = r^2$. A point $X \ne P'$ lies on the polar exactly when $X - P'$ is perpendicular to $P$ (@cor:dot-perpendicular), that is when $P \cdot X = P \cdot P' = r^2$ (@prop:dot-rules). The point $X = P'$ satisfies both conditions.

(b) The condition of (a) is symmetric in $P$ and $X$.

(c) The polar is at the distance $d = \lvert OP' \rvert = r^2 / \lvert OP \rvert$ from $O$. Its points are $P' + t \mathbf{u}$, with a unit vector $\mathbf{u} \perp P$ and real $t$, at the distance $\sqrt{d^2 + t^2}$ from $O$. So the polar meets $\omega$ at two points if $d < r$, at one point if $d = r$, and at no point if $d > r$. These cases are $\lvert OP \rvert > r$, $\lvert OP \rvert = r$ and $\lvert OP \rvert < r$.

Let $X$ be a point of $\omega$, so that $X \cdot X = r^2$. By (a), $X$ lies on the polar exactly when $X \cdot (P - X) = 0$, that is when $X = P$ or $XP \perp OX$. By @thm:cir-tangent-radius, $XP \perp OX$ means that $XP$ is the tangent at $X$. For $P$ on $\omega$, $P' = P$, and the polar is the line through $P$ perpendicular to $OP$, the tangent at $P$.
:::

So the polar of a point outside $\omega$ is the line $UV$ through the points of contact. La Hire's theorem lets us move between a point and the lines through it. All the poles of the lines through $P$ lie on the polar of $P$.

## The polar and harmonic points

The next theorem gives the polar from harmonic points, with no centre and no inverse point.

::: theorem thm:plh-polar-harmonic (The polar from harmonic points) {lean="none: G24 writes no Lean; the proof uses the midpoint of the chord and the dot product"}
Let $P \ne O$ be a point not on $\omega$, and let a line $\ell$ through $P$ meet $\omega$ at two points $C$ and $D$. The harmonic conjugate of $P$ with respect to $C$ and $D$ is the point $Q$ where $\ell$ meets the polar of $P$. It is $\infty$ exactly when $\ell$ is parallel to the polar, and then $P$ is the midpoint of $CD$.
:::

::: proof
Let $N$ be the midpoint of $CD$. The centre $O$ lies on the perpendicular bisector of $CD$, so $N - O = N$ is perpendicular to $\ell$. Give $\ell$ a direction with the unit vector $\mathbf{e}$. For a point $X$ of $\ell$, $X = N + \overline{NX} \, \mathbf{e}$, and the same for $P$. So, by @prop:dot-rules,
$$ P \cdot X = \lvert ON \rvert^2 + \overline{NP} \cdot \overline{NX} . $$
By Pythagoras in the triangle $ONC$, $\lvert ON \rvert^2 = r^2 - \lvert NC \rvert^2$. With La Hire's theorem (a), $X$ lies on the polar exactly when $\overline{NP} \cdot \overline{NX} = \lvert NC \rvert^2$.

No point of the polar is $C$ or $D$. Otherwise, by La Hire's theorem (c), $\ell$ would be the tangent at that point, but it meets $\omega$ twice. Now @prop:plh-midpoint, with the pair $C$, $D$ and its midpoint $N$, says that $(C, D; P, X) = -1$ exactly when $\overline{NP} \cdot \overline{NX} = \lvert NC \rvert^2$. So a point $X$ of $\ell$ is the harmonic conjugate of $P$ exactly when it lies on the polar.

The polar is perpendicular to $OP$. So $\ell$ is parallel to it exactly when $\ell \perp OP$, that is when $N = P$. In this case $P$ is the midpoint of $CD$, and $(C, D; P, \infty) = -1$. In the other case $\ell$ meets the polar at one point $Q$, and $(C, D; P, Q) = -1$.
:::

For a tangent from $P$ outside $\omega$, with the point of contact $C$, the polar passes through $C$ by La Hire's theorem (c). So the theorem holds there too, with $C = D = Q$.

::: lemma lem:plh-diagonal-polar (The diagonal points lie on the polar) {lean="none: G24 writes no Lean; the lemma combines the complete quadrilateral and the polar"}
Let $A$, $B$, $C$, $D$ be four different points of $\omega$. Let the lines $AB$ and $CD$ meet at $P$, the lines $AD$ and $BC$ at $X$, and the lines $AC$ and $BD$ at $Y$. Then $P \ne O$, and the polar of $P$ is the line $XY$.
:::

::: proof
The point $P$ is not on $\omega$, since it lies on the two lines $AB$ and $CD$, which have no common point on $\omega$. If $P = O$, the reflection in $O$ exchanges $A$ with $B$ and $C$ with $D$, and it takes the line $AD$ to the line $BC$. Then $AD \parallel BC$, which is false. So $P \ne O$.

Any two of the four lines $AC$, $BD$, $AD$, $BC$ meet. No three of them pass through one point, since two of the three meet at a point of $\omega$ that is not on the third. Apply @thm:plh-quadrilateral with the names $A$, $C$, $B$, $D$, $Y$, $X$ in place of $A$, $B$, $C$, $D$, $E$, $F$. Its diagonals are $AB$, $CD$ and $XY$. So the harmonic conjugate of $P$ with respect to $A$ and $B$ is the point where $XY$ meets $AB$, or $\infty$ if $XY \parallel AB$. The same holds on $CD$.

By @thm:plh-polar-harmonic, the polar of $P$ meets $AB$ and $CD$ at the same points as $XY$, and has the same parallel cases. The lines $AB$ and $CD$ are not parallel, so $XY$ meets one of them, say $CD$, at a point $H$, and the polar passes through $H$. If $XY$ also meets $AB$, at $G$, then $G \ne H$, because $G$ and $H$ are not $P$. Then both lines are $GH$. If $XY \parallel AB$, both lines are the parallel to $AB$ through $H$.
:::

## Tangents with a ruler only

Now we can answer the opening question, with the case of parallel lines.

::: algorithm alg:plh-ruler-tangent (Tangents from a point with a ruler only) {lean="none: G24 writes no Lean; the algorithm is a construction with a ruler"}
Given: a circle $\omega$ and a point $P$ outside it.

1. Draw two lines through $P$ that cut $\omega$, at $A$, $B$ and at $C$, $D$.
2. If $AD \parallel BC$ or $AC \parallel BD$, draw a third line through $P$ that cuts $\omega$, and use it in the place of the second line.
3. Let $AD$ and $BC$ meet at $X$, and let $AC$ and $BD$ meet at $Y$.
4. The line $XY$ meets $\omega$ at $U$ and $V$. Draw the lines $PU$ and $PV$.
:::

::: proof
By @lem:plh-diagonal-polar, $XY$ is the polar of $P$. By La Hire's theorem (c), it meets $\omega$ at $U$ and $V$, and $PU$ and $PV$ are the tangents.

It remains to show that step 2 needs only one more line. Let $AD \parallel BC$. The perpendicular bisectors of the chords $AD$ and $BC$ pass through $O$ and have the same direction, so they are one line $s$. The reflection in $s$ exchanges $A$ with $D$ and $B$ with $C$. It takes the line $AB$ to the line $DC$, so it keeps their meeting point $P$, and $s$ is the line $OP$. So the second line is the reflection of the first line in $OP$. The case $AC \parallel BD$ gives the same. Only one line is the reflection of the first line, so the third line works.
:::

::: example ex:plh-polar-bisects (The polar bisects an angle)
Let the tangents from a point $P$ outside $\omega$ touch $\omega$ at $U$ and $V$, and let $M$ be the midpoint of $UV$. A line through $P$, other than $OP$, meets $\omega$ at $C$ and $D$. Prove that the line $UV$ bisects the angle $CMD$.
:::

*How the figure leads to the idea.* The line $UV$ is the polar of $P$, so it cuts the segment $CD$ at the harmonic conjugate $Q$ of $P$. The point $M$ is the inverse point $P'$, so $MP \perp MQ$. A right angle and harmonic points give a bisector.

::: proof
By La Hire's theorem (c), $UV$ is the polar of $P$, so $UV \perp OP$. The perpendicular bisector of $UV$ passes through $O$, so it is the line $OP$, and $M$ lies on $OP$. The line $CD$ meets $OP$ only at $P$, and $M \ne P$, since $M$ lies inside $\omega$. So $M$ is not on $CD$.

The line $CD$ is not parallel to the polar, since otherwise $P$ would be the midpoint of the chord $CD$ and lie inside $\omega$ (@thm:plh-polar-harmonic). So $CD$ meets $UV$ at a point $Q$ with $(C, D; P, Q) = -1$, and $Q \ne M$. The power $\overline{PC} \cdot \overline{PD}$ is positive (@prop:rax-power), so $P$ is not between $C$ and $D$. Exactly one point of a harmonic pair lies between $C$ and $D$, so $Q$ does.

Now $(C, D; Q, P) = -1$ and $MQ \perp MP$. By @prop:plh-right-angle, the line $MQ$ bisects one of the two angles between $MC$ and $MD$. The point $Q$ lies between $C$ and $D$, so this is the angle $CMD$.
:::

::: check chk:plh-polar

Let $\omega$ have the centre $(0, 0)$ and the radius $2$.

1. Find the polars of $P = (4, 0)$ and of $X = (1, 1)$.
2. Find the points of contact of the tangents from $(4, 0)$.
3. The $x$-axis meets $\omega$ at $C = (2, 0)$ and $D = (-2, 0)$. Find the point $Q$ of the $x$-axis on the polar of $P = (4, 0)$, and compute $(C, D; P, Q)$.
4. Use La Hire's theorem and question 1 to decide whether $X = (1, 1)$ lies on the polar of $P = (4, 0)$.
:::
