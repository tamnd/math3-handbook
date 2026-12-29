---
title: Antiparallel lines
---

Draw an acute triangle $ABC$ with its circumcentre $O$, and the line $EF$ through the feet of two altitudes. The line $AO$ seems to be perpendicular to $EF$. The link is a third line, the tangent to the circumcircle at $A$. Equation (1) of @sec:cyq-altitudes says how $EF$ sits between the lines $AB$ and $AC$. This section names that relation.

## Lines that are parallel in a mirror

A line parallel to $BC$ makes the same angle with $AB$ as $BC$ does. Reflect it in the bisector of the angle at $A$. The reflection exchanges the lines $AB$ and $AC$ and changes the sign of directed angles (@prop:dan-reflection). The image is a line $\ell$ with $\measuredangle(AB, \ell) \equiv -\measuredangle(AC, BC) \equiv \measuredangle(BC, CA)$. Such a line is parallel to $BC$ in the mirror.

::: definition def:cyq-antiparallel (Antiparallel lines) {lean="none: Mathlib has oriented angles but no name for antiparallel lines"}
Let $ABC$ be a triangle. A line $\ell$ is **antiparallel** to $BC$ with respect to the lines $AB$ and $AC$ if
$$ \measuredangle(AB, \ell) \equiv \measuredangle(BC, CA) . $$
:::

The condition is symmetric in the two lines through $A$. Add $\measuredangle(\ell, AC)$ to both sides and use the addition law of @prop:dan-laws: the condition becomes $\measuredangle(AB, AC) \equiv \measuredangle(BC, CA) + \measuredangle(\ell, AC)$. As $\measuredangle(AB, AC) \equiv \measuredangle(AB, BC) + \measuredangle(BC, CA)$, it is the same as
$$ \measuredangle(\ell, AC) \equiv \measuredangle(AB, BC) . $$
By (1), $\measuredangle(AB, EF) \equiv -\measuredangle(EF, AB) \equiv -\measuredangle(CA, BC) \equiv \measuredangle(BC, CA)$. So the line $EF$ is antiparallel to $BC$ for every triangle with no right angle. All lines antiparallel to $BC$ make the same directed angle with $AB$, so any two of them are parallel or equal, by @prop:dan-laws. The next result finds them all.

::: proposition prop:cyq-antiparallel (Three forms of an antiparallel) {lean="none: Mathlib has the concyclic test with oriented angles, but no antiparallel lines"}
Let $ABC$ be a triangle with the circumcircle $\Gamma$, and let $t$ be the tangent to $\Gamma$ at $A$.

(a) The tangent $t$ is antiparallel to $BC$.

(b) A line $\ell$ is antiparallel to $BC$ exactly when $\ell$ is parallel to $t$ or equal to $t$.

(c) Let $\ell$ be a line different from $BC$ that meets the line $AB$ at $P$ and the line $AC$ at $Q$, with $P \ne A$ and $Q \ne A$. If $P \ne B$ and $Q \ne C$, then $\ell$ is antiparallel to $BC$ exactly when $B$, $C$, $P$, $Q$ lie on one circle. If $P = B$, then $\ell$ is antiparallel to $BC$ exactly when the circle $BCQ$ touches the line $AB$ at $B$. If $Q = C$, then it is antiparallel exactly when the circle $BCP$ touches the line $AC$ at $C$.
:::

@fig:cyq-antiparallel shows the tangent $t$ and an antiparallel $PQ$ with its circle.

::: figure fig:cyq-antiparallel {fig=g24-cyq-antiparallel width=0.6}
A circle through $B$ and $C$ meets the side lines again at $P$ and $Q$. The line $PQ$ is antiparallel to $BC$: the single arcs show $\angle APQ = \angle ACB$, and $PQ$ is parallel to the tangent $t$ at $A$. The line $AO$ is perpendicular to $PQ$, and the double arcs show that $AO$ and the altitude $AD$ make equal angles with the sides at $A$.
:::

::: proof
*(a)* By @prop:dan-tangent, $\measuredangle(t, AB) \equiv \measuredangle ACB = \measuredangle(CA, CB)$. Change the sign of both sides: $\measuredangle(AB, t) \equiv \measuredangle(CB, CA) = \measuredangle(BC, CA)$. This is the definition.

*(b)* By (a) and the definition, $\ell$ is antiparallel to $BC$ exactly when $\measuredangle(AB, \ell) \equiv \measuredangle(AB, t)$. By the addition law this means $\measuredangle(t, \ell) \equiv 0$, and by @prop:dan-laws this holds exactly when $\ell$ and $t$ are parallel or equal.

*(c)* First the points. The line $\ell$ is not $AB$, since it contains $Q$, which is not on $AB$ (as $Q \ne A$). In the same way $\ell$ is not $AC$. The points $P$ and $Q$ are different, since a common point of $AB$ and $AC$ is $A$.

Suppose that $P \ne B$ and $Q \ne C$. The four points $B$, $C$, $P$, $Q$ are then different. The line $BQ$ is not $AB$, because $Q$ is not on $AB$, so it meets $AB$ only at $B$, and $P$ is not on it. It is not $AC$ either, because $B$ is not on $AC$, so it meets $AC$ only at $Q$, and $C$ is not on it. By @thm:dan-concyclic, $B$, $C$, $P$, $Q$ lie on one circle exactly when $\measuredangle BPQ \equiv \measuredangle BCQ$. The line $PB$ is $AB$ and the line $CQ$ is $CA$, so this condition reads $\measuredangle(AB, \ell) \equiv \measuredangle(BC, CA)$, which is the definition.

Suppose that $P = B$. Then $Q \ne C$, since otherwise $\ell = BC$. The points $B$, $Q$, $C$ are not collinear, because the line $BC$ meets $AC$ only at $C$. By @prop:dan-tangent for the circle $BQC$, the line $AB$ through $B$ touches it exactly when $\measuredangle(AB, BQ) \equiv \measuredangle BCQ = \measuredangle(BC, CA)$. As $BQ = \ell$, this is the definition again. The case $Q = C$ is the same with the roles of $B$ and $C$ exchanged, and it uses the symmetric form $\measuredangle(\ell, AC) \equiv \measuredangle(AB, BC)$ of the condition.
:::

In ordinary angles, for $P$ inside the side $AB$ and $Q$ inside the side $AC$, the proposition says that $\angle APQ = \angle ACB$ and $\angle AQP = \angle ABC$. Indeed, the definition and its symmetric form give $\measuredangle APQ \equiv \measuredangle BCA$ and $\measuredangle PQA \equiv \measuredangle ABC$. Write $P - A = s(B - A)$ and $Q - A = t(C - A)$. The number $pv - qu$ of @def:dan-orientation for $A$, $P$, $Q$ is $st$ times the number for $A$, $B$, $C$. If $st > 0$, then $A$, $P$, $Q$ runs in the sense of $A$, $B$, $C$, and so of $B$, $C$, $A$ and of $P$, $Q$, $A$ (@lem:dan-orientation (a)). By @prop:dan-signed the ordinary angles are then equal. So the equations hold when $P$ and $Q$ are on the rays $AB$ and $AC$, or both on the opposite rays. If $st < 0$, the senses are opposite, and $\angle APQ = 180^\circ - \angle ACB$. With equal angles, the triangle $APQ$ is similar to $ABC$ with the vertices $P$ and $Q$ exchanged, by @thm:smr-aa. This is the school form of an antiparallel.

## The circumradius and the altitude

The tangent at $A$ is perpendicular to $AO$, and the antiparallels are parallel to the tangent. This answers the question of the opening, as @fig:cyq-antiparallel shows.

::: proposition prop:cyq-circumradius-altitude (The circumradius and the altitude) {lean="none: Mathlib has the circumcentre and the altitude but not this relation"}
Let $ABC$ be a triangle with the circumcentre $O$, and let $D$ be the foot of the altitude from $A$.

(a) $\measuredangle(AB, AO) \equiv \measuredangle(AD, AC)$. So the reflection in the bisector of the angle at $A$ maps the line $AO$ to the line $AD$.

(b) Every line antiparallel to $BC$ is perpendicular to $AO$. In particular, if the triangle has no right angle, then $AO \perp EF$.
:::

::: proof
Let $t$ be the tangent at $A$. By @thm:cir-tangent-radius (b), $t \perp AO$.

*(a)* By @prop:cyq-antiparallel (a) and the laws of @prop:dan-laws,
$$ \measuredangle(AB, AO) \equiv \measuredangle(AB, t) + \measuredangle(t, AO) \equiv \measuredangle(BC, CA) + 90^\circ . $$
Also $AD \perp BC$, so $\measuredangle(AD, AC) \equiv \measuredangle(AD, BC) + \measuredangle(BC, CA) \equiv 90^\circ + \measuredangle(BC, CA)$. The two results agree. Let $\sigma$ be the reflection in the bisector of the angle at $A$. It exchanges the lines $AB$ and $AC$ and changes the sign of directed angles (@prop:dan-reflection). So $\sigma$ maps $AO$ to a line $m$ through $A$ with $\measuredangle(AC, m) \equiv -\measuredangle(AB, AO) \equiv \measuredangle(AC, AD)$. Then $\measuredangle(m, AD) \equiv 0$, and two lines through $A$ with this property are equal (@prop:dan-laws). So $m = AD$.

*(b)* A line antiparallel to $BC$ is parallel or equal to $t$ by @prop:cyq-antiparallel (b), and $t \perp AO$. So the line is perpendicular to $AO$. The line $EF$ is antiparallel to $BC$ by (1).
:::

Two lines through a vertex that are mirror images in the bisector are called isogonal.

::: check chk:cyq-antiparallel
1. In a triangle with $\angle B = 50^\circ$ and $\angle C = 60^\circ$, a line meets the sides $AB$ and $AC$ at inner points $P$ and $Q$ with $\angle APQ = 60^\circ$. Is $PQ$ antiparallel to $BC$? Do $B$, $C$, $Q$, $P$ lie on one circle? Find $\angle AQP$.
2. For which triangles is the tangent to the circumcircle at $A$ parallel to $BC$?
3. A triangle has $\angle B = 50^\circ$ and $\angle C = 70^\circ$. Find the angle between the lines $AO$ and $AD$.
:::
