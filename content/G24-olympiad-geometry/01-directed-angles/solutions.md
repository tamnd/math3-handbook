---
title: Solutions
---

## Check yourself

::: answer chk:dan-toolbox
1. @cor:cir-same-arc. Check that all four points lie on one circle and that the two points are on the same side of the chord $AB$. On opposite sides, @thm:cir-inscribed gives supplementary angles instead.
2. $\lvert AB \rvert = \sqrt{25 + 144} = 13$, $\lvert AC \rvert = \sqrt{81 + 144} = 15$ and $\lvert BC \rvert = 14$. The centre $O$ is on the perpendicular bisector $x = 7$ of $BC$, and $\lvert OB \rvert = \lvert OA \rvert$ gives $49 + y^2 = 4 + (12 - y)^2$, so $O = (7, 33/8)$. The altitude from $A$ is the line $x = 5$, and the altitude from $B$ is perpendicular to $AC$, whose direction is $(9, -12)$, so it is the line $3x - 4y = 0$. They meet at $H = (5, 15/4)$.
3. The triangle has a right angle, because $5^2 + 12^2 = 13^2$. Its area is $30$ and its perimeter is $30$, so $r = 2$ by @prop:ara-inradius. The hypotenuse is a diameter of the circumcircle by @cor:cir-semicircle (b), so $R = 13/2$.
:::

::: answer chk:dan-lines
1. $\measuredangle(\ell, m) \equiv 40^\circ - 150^\circ = -110^\circ \equiv 70^\circ$ and $\measuredangle(m, \ell) \equiv 110^\circ$.
2. By @prop:dan-signed, $\measuredangle ABC \equiv -35^\circ \equiv 145^\circ$. The triple $C$, $B$, $A$ runs clockwise, so $\measuredangle CBA \equiv 35^\circ$.
3. Yes. By law (i), $\measuredangle(m, \ell) \equiv -\measuredangle(\ell, m)$, and $-90^\circ \equiv 90^\circ$. Both say $\ell \perp m$.
:::

::: answer chk:dan-circle
1. By @prop:dan-signed, $\measuredangle AXB \equiv 70^\circ$, and @thm:dan-concyclic gives $\measuredangle AYB \equiv 70^\circ$. The point $Y$ is on the other side, so $A$, $Y$, $B$ run counterclockwise (@lem:dan-orientation (b)) and $\measuredangle AYB \equiv -\angle AYB$. Hence $\angle AYB = 110^\circ$.
2. It says that $\measuredangle(\ell, m)$ is $\equiv 0$ or $\equiv 90^\circ$: the lines are parallel, equal or perpendicular.
3. $\lvert AB \rvert = \lvert AC \rvert$. Indeed, @prop:dan-tangent gives $\measuredangle(t, AB) \equiv \measuredangle ACB$, and $t \parallel BC$ gives $\measuredangle(t, AB) \equiv \measuredangle(BC, AB) = \measuredangle CBA$. So $\measuredangle CBA \equiv \measuredangle ACB$, that is, $\measuredangle ABC \equiv \measuredangle BCA$ by law (i), and @prop:dan-isosceles ends the proof.
:::

::: answer chk:dan-one-proof
1. The line touches $\Gamma_2$ at $A$, so $D = A$. It is not tangent to $\Gamma_1$, so $C$ is its second point on $\Gamma_1$.
2. The last step uses @thm:dan-concyclic, which needs $D$ and $B$ off the line $FA$. Also, three points on a line do not lie on a circle, so the claim would be false.
3. In the last step. The point $\sigma(X)$ lies on $FK$ and on $GL$, and two different lines have at most one common point, so $\sigma(X) = X$. For equal lines this step fails, and the problem does not define $X$ at all.
:::

::: answer chk:dan-solution
1. The tangent to $\Gamma_1$ at $A$.
2. They run clockwise, so the ordinary angles at $C$ and $D$ are $40^\circ$ and $60^\circ$ by @prop:dan-signed, and the angle at $B$ is $80^\circ$. Counterclockwise is impossible: the angles at $C$ and $D$ would be $140^\circ$ and $120^\circ$, with a sum over $180^\circ$.
3. The line $AB$ meets $\Gamma_1$ only at $A$ and $B$ (@cor:cir-line-twice). The point $C$ is not $B$, because $B$ is not on $a$, and $C \ne A$ by assumption.
:::

## Solutions to the exercises

::: solution exr:dan-read
$\measuredangle(\ell, m) \equiv 110^\circ - 30^\circ = 80^\circ$, $\measuredangle(m, \ell) \equiv -80^\circ \equiv 100^\circ$, $\measuredangle(m, n) \equiv 160^\circ - 110^\circ = 50^\circ$ and $\measuredangle(n, \ell) \equiv 30^\circ - 160^\circ = -130^\circ \equiv 50^\circ$. Check: $\measuredangle(\ell, m) + \measuredangle(m, n) \equiv 130^\circ \equiv 160^\circ - 30^\circ = \measuredangle(\ell, n)$.
:::

::: solution exr:dan-triangle-numbers
The points run counterclockwise, so @prop:dan-signed gives $\measuredangle ABC \equiv -60^\circ \equiv 120^\circ$. The triples $B, C, A$ and $C, A, B$ run in the same sense (@lem:dan-orientation (a)), so $\measuredangle BCA \equiv -70^\circ \equiv 110^\circ$ and $\measuredangle CAB \equiv -50^\circ \equiv 130^\circ$. The sum is $360^\circ \equiv 0$. By law (i), $\measuredangle ACB \equiv -110^\circ \equiv 70^\circ$.
:::

::: solution exr:dan-true-false
(a) True. $\measuredangle CBA = \measuredangle(BC, BA) \equiv -\measuredangle(BA, BC)$ by law (i).

(b) True. By @cor:dan-collinear with $P = B$ and $X = C$, the points $B$, $A$, $A'$ are collinear, so $A'$ lies on the line $BA$.

(c) False. Take $A = (1, 1)$, $B = (0, 0)$ and $C = (1, 0)$. The lines $BA$ and $BC$ have the inclinations $45^\circ$ and $0^\circ$, so $\measuredangle ABC \equiv -45^\circ \equiv 135^\circ$, but $\angle ABC = 45^\circ$.
:::

::: solution exr:dan-two-diameters
If $B = C$ or $B = D$, two of the three points are equal, and they lie on a line. Otherwise $\angle ABC = \angle ABD = 90^\circ$ by @cor:cir-semicircle (a), and law (iv) gives $\measuredangle(BC, BA) \equiv 90^\circ \equiv \measuredangle(BD, BA)$. By @cor:dan-collinear with $P = B$ and $\ell = BA$, the points $B$, $C$, $D$ are collinear.
:::

::: solution exr:dan-quadrilateral-sum
Consecutive points are different, so the lines $AB$, $BC$, $CD$, $DA$ exist, and $\measuredangle ABC = \measuredangle(AB, BC)$, $\measuredangle BCD = \measuredangle(BC, CD)$, $\measuredangle CDA = \measuredangle(CD, DA)$ and $\measuredangle DAB = \measuredangle(DA, AB)$. By law (ii) the sum is $\measuredangle(AB, AB)$, which is $\equiv 0$ by law (iii).
:::

::: solution exr:dan-bisector-reflection
Let $\beta$, $\gamma$ and $\lambda$ be the angles of inclination of $AB$, $AC$ and $d$. By @pit:dan-order, $\lambda - \beta \equiv \gamma - \lambda$ for both bisectors, so $2\lambda - \beta \equiv \gamma$. By @prop:dan-reflection (a), the line $\sigma(AB)$ has the angle of inclination $\equiv \gamma$. It passes through $\sigma(A) = A$, so it is the line $AC$ by @lem:dan-direction (a). Now @prop:dan-reflection (b) gives $\measuredangle(AC, \sigma(\ell)) = \measuredangle(\sigma(AB), \sigma(\ell)) \equiv -\measuredangle(AB, \ell)$, and law (i) turns this into $\measuredangle(AB, \ell) \equiv \measuredangle(\sigma(\ell), AC)$.
:::

::: solution exr:dan-halving-mistake
The first claim is right, by @prop:dan-signed. The mistake is the division by 2 (@pit:dan-halving). From @prop:dan-centre, $2\measuredangle ACB \equiv 100^\circ$, so $\measuredangle ACB$ is $\equiv 50^\circ$ or $\equiv 140^\circ$. To decide, take $C$ on the side of $AB$ where $O$ is. Then $\angle ACB = 40^\circ$ by @thm:cir-inscribed (a), and $A$, $C$, $B$ run counterclockwise like $A$, $O$, $B$ (@lem:dan-orientation (b)), so $\measuredangle ACB \equiv -40^\circ \equiv 140^\circ$. By @thm:dan-concyclic, $\measuredangle ACB \equiv 140^\circ$ for every other point $C$ of the circle.
:::

::: solution exr:dan-tangent-parallel
Call the parallel line $p$. The lines $t$ and $AB$ are different, since $AB$ meets the circle twice, and both pass through $A$. So $p$ is not parallel to $AB$, nor to $AC$, and the points $D$ and $E$ exist, with $D \ne A, B$ and $E \ne A, C$. The line $EB$ meets $AB$ only at $B$ and $AC$ only at $E$, so $D$ and $C$ are not on it. Now
$$ \measuredangle EDB = \measuredangle(p, AB) \equiv \measuredangle(t, AB) \equiv \measuredangle ACB = \measuredangle ECB , $$
by laws (ii) and (iii), @prop:dan-tangent and $CA = CE$. Now use @thm:dan-concyclic with the chord $EB$.
:::

::: solution exr:dan-altitudes
As in the solution of @ex:dan-reflected-orthocentre, $B$, $H$, $C$ are different and not collinear. Let $K$ and $\rho$ be the centre and the radius of the circle through them (@prop:cir-three-points). Let $\sigma$ be the reflection in $BC$, and let $\Omega$ be the circumcircle, with radius $R$. By @ex:dan-reflected-orthocentre, $H' = \sigma(H)$ lies on $\Omega$, and $H' \ne B, C$. A reflection keeps distances (@def:mov-rigid), so $\sigma(K)$ is equally far, at the distance $\rho$, from $\sigma(B) = B$, $\sigma(C) = C$ and $H'$. The only circle through $B$, $C$, $H'$ is $\Omega$, so $\sigma(K) = O$ and $\rho = R$. The other two circles are the same with the letters changed.
:::

::: solution exr:dan-meet-angle
The centres $O_1 \ne O_2$ lie on the perpendicular bisector $s$ of $AB$ (@thm:iso-perp-bisector). The reflection $\sigma$ in $s$ maps $A$ to $B$, fixes $O_1$ and $O_2$ and keeps distances, so it maps each circle onto itself. The line $\sigma(t_1)$ passes through $B$ and has exactly one point in common with $\sigma(\Gamma_1) = \Gamma_1$, so it is the tangent $u_1$ (@def:cir-tangent). In the same way $\sigma(t_2) = u_2$. By @prop:dan-reflection (b), $\measuredangle(u_1, u_2) \equiv -\measuredangle(t_1, t_2)$. For $\measuredangle(t_1, t_2) \equiv x$, both pairs of lines make the ordinary angles $x$ and $180^\circ - x$.
:::

::: solution exr:dan-two-tangents
Let $t_C$ and $t_D$ be the tangents. The points $C$ and $D$ are different, because a common point other than $A$ would be $B$, which is not on $a$. The line $a$ meets $\Gamma_1$ at two points, so $a \ne t_C$, and $t_C$ meets $a$ only at $C$. In the same way $t_D$ meets $a$ only at $D$. Hence $P$ is not on $a$, and $B$ is not on $a$ either. The points $C$, $A$, $B$ of $\Gamma_1$ are different, and so are $D$, $A$, $B$ of $\Gamma_2$. By law (ii) and @prop:dan-tangent, applied at $C$ on $\Gamma_1$ and at $D$ on $\Gamma_2$,
$$ \measuredangle CPD = \measuredangle(t_C, t_D) \equiv \measuredangle(t_C, CA) + \measuredangle(DA, t_D) \equiv \measuredangle CBA - \measuredangle DBA \equiv \measuredangle CBD . $$
By @thm:dan-concyclic with the chord $CD$, the points $P$, $C$, $B$, $D$ are concyclic.

If $a$ touches $\Gamma_1$ at $A$, then $C = A$ and $t_C = a$, so the step "$t_C$ meets $a$ only at $C$" fails. Then $P = D$, and the four points are only the three points $A$, $B$, $D$.
:::

::: solution exr:dan-sketch
Let $p = PA$ and $q = PB$, and let $t$ be the tangent to $\Gamma_1$ at $P$. The points $P$, $A$, $B$ are not collinear, so $p$ and $q$ meet only at $P$, and $P$ is not on $\Gamma_2$. So $C \ne D$, $C \ne B$ and $D \ne A$.

By @prop:dan-tangent on $\Gamma_1$, $\measuredangle(t, p) \equiv \measuredangle PBA = \measuredangle(q, AB)$. So it is enough to prove $\measuredangle(CD, p) \equiv \measuredangle(q, AB)$; then laws (i) to (iii) give $CD \parallel t$ or $CD = t$. And $CD \ne t$: if $P$ were on $CD$, this line would be $PC = p$, and then $D = P$, but $P$ is not on $\Gamma_2$.

*Case $C \ne A$ and $D \ne B$.* The points $A$, $B$, $C$, $D$ are four different points of $\Gamma_2$, and $C$, $B$ are not on the line $DA$. By @thm:dan-concyclic, $\measuredangle(CD, p) = \measuredangle DCA \equiv \measuredangle DBA = \measuredangle(q, AB)$.

*Case $C = A$ and $D \ne B$.* The line $p$ touches $\Gamma_2$ at $A$, so $\measuredangle(p, AD) \equiv \measuredangle ABD$ by @prop:dan-tangent. Then $\measuredangle(CD, p) = \measuredangle(AD, p) \equiv \measuredangle DBA = \measuredangle(q, AB)$.

*Case $C \ne A$ and $D = B$.* The line $q$ touches $\Gamma_2$ at $B$, so $\measuredangle(q, BA) \equiv \measuredangle BCA = \measuredangle(CD, p)$.

*Case $C = A$ and $D = B$.* Take a third point $Y$ of $\Gamma_2$. By @prop:dan-tangent, $\measuredangle(p, AB) \equiv \measuredangle AYB$ and $\measuredangle(q, BA) \equiv \measuredangle BYA$. So $\measuredangle(CD, p) = \measuredangle(AB, p) \equiv -\measuredangle AYB = \measuredangle BYA \equiv \measuredangle(q, AB)$.
:::

::: hint exr:dan-opening-lines
Write $\measuredangle(CC', DD') \equiv \measuredangle(CC', CB) + \measuredangle CBD + \measuredangle(DB, DD')$ by law (ii). Move the first term to the point $A$ of $\Gamma_1$ and the last term to the point $A$ of $\Gamma_2$ with @thm:dan-concyclic. You get $\measuredangle(AC', AB)$ and $\measuredangle(AB, AD')$, and $AC' = AD'$.
:::

::: hint exr:dan-locus
For $\theta \equiv 0$, the condition says that $X$ is on the line $AB$, by law (iii). For $\theta \not\equiv 0$, take the line $t$ through $A$ with $\measuredangle(t, AB) \equiv \theta$, and the circle through $A$ and $B$ that touches $t$. Its centre lies on the perpendicular to $t$ at $A$ and on the perpendicular bisector of $AB$. Use @prop:dan-tangent and then @thm:dan-concyclic in both directions. The answer is this circle without $A$ and $B$.
:::

::: hint exr:dan-midpoint-circle
Let $K_1$, $K_2$ and $K$ be the feet of the perpendiculars from $O_1$, $O_2$ and $N$ to $a$. By @thm:cir-chord-perp, $K_1$ and $K_2$ are the midpoints of $AC$ and $AD$. When $C = A$, the line $a$ is the tangent, and $K_1 = A$ by @thm:cir-tangent-radius (b); the same holds for $D = A$. Show that $K$ is the midpoint of $K_1K_2$. So $K$ is the midpoint of $AM$, and $NK \perp a$. Hence $\lvert NM \rvert = \lvert NA \rvert$, also when $M = A$. And $\lvert NA \rvert = \lvert NB \rvert$, because $N$ is on the perpendicular bisector of $AB$.
:::

::: hint exr:dan-imo1959
(a) The turn about $M$ through $90^\circ$ that takes $A$ to $C$ takes $F$ to $B$, so $AF \perp BC$. So $N'$ sees the diagonals $AC$ and $FB$ at right angles. When $M$ is the midpoint of $AB$, $C = F$, and this point is $N$ and $N'$. (b) The point $N$ lies on the circle with diameter $AB$, and $\measuredangle ANM \equiv \measuredangle ACM$ in the first circle. The point $M$ is between $A$ and $B$, so the line $NM$ is the inner bisector of the right angle at $N$. It passes through the midpoint $S$ of the other arc $AB$ of that circle. (c) In axes with $A = (0, 0)$, $B = (1, 0)$ and $M = (m, 0)$, $P = (m/2, m/2)$ and $Q = ((1 + m)/2, (1 - m)/2)$. The midpoints form the open segment of the line $y = 1/4$ from $x = 1/4$ to $x = 3/4$.
:::
