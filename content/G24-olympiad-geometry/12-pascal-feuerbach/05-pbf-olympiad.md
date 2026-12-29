---
title: Olympiad problems
---

The first problem has three solutions after one common part. The second falls to Pascal's theorem with a tangent.

## IMO 2016, Problem 1

::: example ex:pbf-imo2016 (IMO 2016, Problem 1)
The triangle $BCF$ has a right angle at $B$. The point $A$ lies on the line $CF$ with $\lvert FA \rvert = \lvert FB \rvert$, and $F$ is between $A$ and $C$. The point $D$ has $\lvert DA \rvert = \lvert DC \rvert$, and $AC$ is the bisector of $\angle DAB$. The point $E$ has $\lvert EA \rvert = \lvert ED \rvert$, and $AD$ is the bisector of $\angle EAC$. Let $M$ be the midpoint of $CF$, and let $X$ complete the parallelogram $AMXE$, with $AM \parallel EX$ and $AE \parallel MX$. Prove that the lines $BD$, $FX$ and $ME$ pass through one point [@imo2016].
:::

Three isosceles triangles with one base angle hide a triangle $DAB$ with the incentre $F$ and an excentre $C$, as @fig:pbf-imo2016 shows. The three solutions follow the shortlist [@imo2016sl, Problem G1].

::: figure fig:pbf-imo2016 {fig=g24-pbf-imo2016 width=0.85}
The figure of IMO 2016, Problem 1. The circle $\Gamma_2$ passes through $A$, $E$, $D$, $M$, $B$, and the three lines meet at $Z$.
:::

::: proof
*The angles.* Let $\theta = \angle FAB = \angle FBA$. The angle $BFC$ is an outer angle of the triangle $ABF$, so it is $2\theta$, and $2\theta < 90^\circ$. The triangles $ABF$, $ACD$ and $ADE$ are isosceles with the base angle $\theta$, and $\angle ABC = 90^\circ + \theta$, as $F$ lies between $A$ and $C$.

*(i) The line $ED$.* The ray $AD$ halves the angle $EAC < 90^\circ$, so $E$ and $C$ are on different sides of $AD$. The alternate angles $EDA$ and $DAC$ are both $\theta$, so the ray from $D$ to $E$ points against the ray from $A$ to $C$. As $X - E = M - A$, the point $X$ lies on the ray from $E$ through $D$.

*(ii) $\lvert DA \rvert = \lvert DB \rvert$.* The triangles $ABF$ and $ACD$ are similar, so $\lvert AB \rvert / \lvert AC \rvert = \lvert AF \rvert / \lvert AD \rvert$. With $\angle BAC = \angle FAD = \theta$, the triangles $ABC$ and $AFD$ are similar, and $\angle AFD = \angle ABC = 90^\circ + \theta$. Let $K$ be the midpoint of $AB$. Then $FK \perp AB$ and $\angle AFK = 90^\circ - \theta$. As $K$ and $D$ are on different sides of $AC$, the points $K$, $F$, $D$ lie on one line, the perpendicular bisector of $AB$.

*(iii) The incentre.* The lines $AC$ and $DK$ are the inner bisectors of the triangle $DAB$ at $A$ and at $D$, and they meet at $F$. So $F$ is the incentre of $DAB$. The line $BC$ is perpendicular to the bisector $BF$, so $C$ is the excentre opposite $A$.

*(iv) The circle $\Gamma_2$.* The angle $AED$ is $180^\circ - 2\theta$, and $\angle ABD = \angle BAD = 2\theta$. The ray $AC$ lies between $AD$ and $AB$, so $E$ and $B$ are on different sides of $AD$, and the quadrilateral $ABDE$ has a circumcircle $\Gamma_2$. The point $E$ of $\Gamma_2$ is on the perpendicular bisector of $AD$, on the other side from $B$. By @thm:cyq-arc-midpoint for $DAB$, the points $B$, $F$, $E$ are collinear and $\lvert EA \rvert = \lvert ED \rvert = \lvert EF \rvert$.

*(v) The point $M$.* By @cor:tcc-incentre-excentre (b) for $DAB$, the midpoint $M$ of $FC$ lies on $\Gamma_2$, on the arc $DB$ without $A$, and $\lvert MB \rvert = \lvert MD \rvert = \lvert MF \rvert = \lvert MC \rvert$. Let $\Gamma_1$ be the circle with the centre $M$ through these four points.

*(vi) A rhombus.* The reflection $\rho$ in the line $DF$ swaps $A$ and $B$, so it keeps $\Gamma_2$ and takes the line $BF$ to $AF$. So $\rho(E)$ is a common point of $\Gamma_2$ and $AC$, which are $A$ and $M$. As $E \ne B$, $\rho(E) = M$. So $E$ and $M$ are mirror images in $DF$, and both are on the perpendicular bisector of $DF$, because $\lvert ED \rvert = \lvert EF \rvert$. The diagonals $EM$ and $DF$ bisect each other, and $EFMD$ is a rhombus with
$$ D - E = M - F , \qquad \lvert EF \rvert = \lvert FM \rvert = \lvert MD \rvert = \lvert DE \rvert . $$ {#eq:pbf-rhombus}

*(vii) $BD$ meets $EM$.* On $\Gamma_2$, the point $E$ is on the arc $AD$ without $B$, and $M$ is on the arc $DB$ without $A$. So the chord $EM$ separates $D$ from $B$, and the chords $BD$ and $EM$ cross at one point $Z$.

*First solution: a reflection.* By (v), @eq:pbf-rhombus and (iv), $\lvert MB \rvert = \lvert MF \rvert = \lvert EF \rvert = \lvert EA \rvert = \lvert MX \rvert$. The incentre $F$ is inside $\Gamma_2$, so it is between $B$ and $E$, and $\lvert EB \rvert = \lvert EF \rvert + \lvert FB \rvert = \lvert FM \rvert + \lvert FA \rvert = \lvert AM \rvert = \lvert EX \rvert$. So $B$ and $X$ have the same distances from $E$ and from $M$. The point $X$ is on the line $ED$ and $B$ is not, so $X$ is the mirror image of $B$ in $EM$. The reflection $\sigma$ in $EM$ takes the ray $EB$ to the ray $EX$, which contains $D$ by (i). As $\lvert EF \rvert = \lvert ED \rvert$, $\sigma(F) = D$. So $\sigma$ takes the line $BD$ to the line $XF$, and it keeps the point $Z$ of $EM$. So $Z$ lies on $XF$.

*Second solution: the radical centre.* By (iv), @eq:pbf-rhombus and (v), $\lvert MX \rvert = \lvert AE \rvert = \lvert EF \rvert = \lvert MF \rvert$, so $X \in \Gamma_1$. The line $EX$ is parallel to $AC = FM$, and the triangle $AEF$ is isosceles. So @prop:dan-isosceles gives
$$ \measuredangle FEX \equiv \measuredangle(FE, FA) \equiv \measuredangle(AF, AE) \equiv \measuredangle FMX . $$
The line $FX$ meets $AC$ only at $F$ and $ED$ only at $X$, so it misses $E$ and $M$. So $E$, $F$, $M$, $X$ lie on a circle $\Gamma_3$ by @thm:dan-concyclic. The radical axes of $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ are the lines $BD$, $FX$, $EM$. The centres are different, since $M$ is on $\Gamma_2$ and $\Gamma_3$, and $F$ is inside $\Gamma_2$ but on $\Gamma_3$. By (vii), $BD$ and $EM$ meet at one point. So @thm:rax-radical-centre (b) excludes collinear centres, and (a) puts $Z$ on $FX$.

*Third solution: parallel sides.* Take the triangles $DMF$ and $BEX$. By @eq:pbf-rhombus, $DM \parallel EB$, and $MF \parallel EX$ by (i). From $X = E + M - A$ and @eq:pbf-rhombus, $X - D = F - A$. With $A + B = 2K$, this gives $X - B = (D - K) + (F - K)$, and both vectors on the right are perpendicular to $AB$ by (ii). So $XB \parallel FD$. By @thm:hmt-parallel-triangles, a homothety or a translation takes $D$, $M$, $F$ to $B$, $E$, $X$. A translation makes $DB \parallel ME$, which (vii) excludes. So it is a homothety, and its centre lies on $DB$, $ME$ and $FX$.
:::

## IMO 2023, Problem 2

::: example ex:pbf-imo2023 (IMO 2023, Problem 2)
The acute triangle $ABC$ has $\lvert AB \rvert < \lvert AC \rvert$ and the circumcircle $\Omega$. Let $S$ be the midpoint of the arc of $\Omega$ from $B$ to $C$ that contains $A$. The altitude from $A$ lies on a line that meets $BS$ at $D$ and meets $\Omega$ again at $E \ne A$. The parallel to $BC$ through $D$ meets the line $BE$ at $L$. The circle $\omega$ through $B$, $D$ and $L$ meets $\Omega$ again at $P \ne B$. Prove that the tangent to $\omega$ at $P$ and the line $BS$ meet on the inner bisector of $\angle BAC$ [@imo2023].
:::

The tangent at $P$ asks for @cor:pbf-pascal-tangent with the double vertex $P$, and the work is to find four more points of $\omega$ [@imo2023sl, Problem G4, Solution 2]. @fig:pbf-imo2023 shows the hexagon $PPMBDT$.

::: figure fig:pbf-imo2023 {fig=g24-pbf-imo2023 width=0.85}
The figure of IMO 2023, Problem 2. The hexagon $PPMBDT$ is inscribed in $\omega$, and its Pascal line is the bisector $AS'$.
:::

::: proof
*Positions.* Let $S'$ be the point of $\Omega$ opposite to $S$. It is the midpoint of the other arc $BC$, so $AS'$ is the bisector of $\angle BAC$ by @thm:cyq-arc-midpoint, and $SS' \perp BC$. Take $\Omega$ as the unit circle with $S = (0, 1)$ and $B = (-p, -q)$, $C = (p, -q)$, where $p > 0$. The triangle is acute, so its circumcentre is inside it, on the side of $A$ and $S$, and $q > 0$. Let $A = (x, y)$. Then $x < 0$ as $\lvert AB \rvert < \lvert AC \rvert$, and $x > -p$ as the angle at $B$ is acute, so $y > q$. Now $E = (x, -y)$, and $D$ is strictly between $B$ and $S$, inside $\Omega$. The point $L$ has the height of $D$, which is more than $-q$. So $L$ is on the line $EB$ beyond $B$, outside $\Omega$, and $L$ is to the left of $B$. In particular $L \ne D$, and $L$ is not on $AE$ or $SS'$.

*The point $P$.* The line $SL$ is not the tangent $y = 1$, so it meets $\Omega$ again at a point $P_0$. Here $P_0 \ne L$, $S'$, $E$, since $L$ is not on $\Omega$, $SS'$ or $SE$ (it is on $BE$, and $L \ne E$). Also $P_0 \ne B$, because the lines $SB$ and $DL$ meet only at $D \ne L$. The lines $SS'$, $S'B$ are perpendicular to $BC$, $BS$, and $DL \parallel BC$. So
$$ \measuredangle LP_0B \equiv \measuredangle SP_0B \equiv \measuredangle SS'B \equiv \measuredangle(BC, BS) \equiv \measuredangle LDB . $$
Neither $P_0$ nor $D$ is on $LB = BE$, so $P_0 \in \omega$ by @thm:dan-concyclic. The circles $\omega \ne \Omega$ meet only at $B$ and $P$, so $P_0 = P$. So $L$, $P$, $S$ are collinear. If $P = A$, then $LA$ is a diameter of $\omega$, since $LD \perp DA$. Then $\angle ABE = 90^\circ$, and $AE$ is a diameter of $\Omega$, so $A = S$, which is false.

*The point $T$.* As $P \ne S$, $S'$, the line $PS'$ meets $AE$ at a point $T$, and $T \ne P$ since $P \ne A$, $E$. The angle $SPS'$ is right, so $PT \perp PL$. If $T = D$, then $LD$ is a diameter of $\omega$, so $BE \perp BS$, like $BS'$. Then $E = S'$ and $A = S$, which is false. So $T \ne D$, and $DT \perp DL$. Now $P$ and $D$ lie on the circle with the diameter $LT$, which is $\omega$, and $T \in \omega$.

*The point $M$.* The reflection in the line through the centre parallel to $BC$ swaps $A$ with $E$ and $S$ with $S'$. So @prop:dan-reflection (b) gives
$$ \measuredangle LPA \equiv \measuredangle SPA \equiv \measuredangle SEA \equiv \measuredangle EAS' \equiv \measuredangle EBS' \equiv \measuredangle LBS' . $$
If $PA \parallel BS'$, this gives $PL = BL$ and $P \in BE$, which is false. So $AP$ meets $BS'$ at a point $M$, which is not $B$ or $P$. The lines $AP$ and $BS'$ meet $SP$ and $BE$ only at $P$ and $B$, so neither contains $L$. Hence $M \ne L$, the points $P$ and $B$ are not on $LM$, and the same equation with @thm:dan-concyclic puts $M$ on $\omega$.

*Pascal.* The five points $P$, $M$, $B$, $D$, $T$ of $\omega$ are different. Indeed, $D$ is inside $\Omega$, $B \notin AE$, $M \ne D$ as $BS'$ meets $BS$ only at $B$, and $M \ne T$ as $AP$ meets $AE$ only at $A \notin PS'$. In the hexagon $PPMBDT$, the line $PM$ meets $DT$ at $A$, and $MB$ meets $TP$ at $S'$. If the tangent at $P$ is parallel to $BD$, then $AS' \parallel BS$ by @cor:pbf-pascal-tangent (b). As $BS \perp BS'$, this gives $\angle AS'B = 90^\circ$. Then $AB$ is a diameter of $\Omega$ and $\angle ACB = 90^\circ$, which is false. So the tangent at $P$ meets $BD$ at a point $X$. By @cor:pbf-pascal-tangent (a), $X$ lies on $AS'$, the bisector of $\angle BAC$.
:::

::: check chk:pbf-olympiad

1. In @ex:pbf-imo2016, why is $X \ne B$, and why does the second solution need $X \ne F$?
2. Which of the three solutions uses the order of the points on $\Gamma_2$, and where?
3. In @ex:pbf-imo2023, why is the tangent at $P$ not parallel to $BD$?
:::
