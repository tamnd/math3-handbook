---
title: Olympiad problems
---

Choose the centre of an inversion at a point where many of the circles meet. Then those circles become lines, and the question often becomes one about a triangle.

## IMO 1996, Problem 2

::: example ex:ivc-imo1996 (IMO 1996, Problem 2)
Let $P$ be a point inside a triangle $ABC$ with $\angle APB - \angle ACB = \angle APC - \angle ABC$. Let $D$ and $E$ be the incentres of the triangles $APB$ and $APC$. Show that $AP$, $BD$ and $CE$ meet at a point [@imo1996].
:::

*How the figure leads to the idea.* The angles at $P$ and at the vertices sit in triangles with the common vertex $A$. An inversion at $A$ turns each of the angles $APB$ and $ACB$ into an angle at $B'$, by @lem:ivc-similar (b). Their difference becomes an angle of the triangle $P'B'C'$ (@fig:ivc-imo1996).

::: figure fig:ivc-imo1996 {fig=g24-ivc-imo1996 width=0.97}
(a) The point $P$ and the three lines through $U$. (b) After an inversion at $A$, the triangle $P'B'C'$ has two equal sides.
:::

::: proof
Invert at $A$ with any radius $k$. By @lem:ivc-similar (b) for the pairs $P, B$ and $C, B$, we get $\measuredangle P'B'A \equiv \measuredangle APB$ and $\measuredangle AB'C' \equiv -\measuredangle ACB$. So by the laws of @prop:dan-laws,
$$ \measuredangle P'B'C' \equiv \measuredangle APB - \measuredangle ACB , \qquad \measuredangle B'C'P' \equiv \measuredangle ABC - \measuredangle APC , $$
where the second one follows in the same way.

Let $A$, $B$, $C$ run clockwise; the other case is the same with all signs changed. The point $P$ is on the side of $AB$ where $C$ is, so $A, B, P$ run clockwise by @lem:dan-orientation (b). By (a) of the lemma, $A, P, B$ and $A, C, B$ run counterclockwise. In the same way, $P$ is on the side of $AC$ where $B$ is, and $A, P, C$ run clockwise as $A, B, C$ do. So by @prop:dan-signed,
$$ \measuredangle P'B'C' \equiv \angle ACB - \angle APB , \qquad \measuredangle B'C'P' \equiv \angle ABC - \angle APC . $$
By the hypothesis the two right sides are equal.

The points $P'$, $B'$, $C'$ are not on a line. Otherwise $P$ would lie on $\Gamma$, the circumcircle, by @thm:ivc-line-circle (b). But the ray $AP$ meets the side $BC$ at an inner point $X$, with $P$ between $A$ and $X$. The line $AX$ meets $\Gamma$ again at $Y$, and $X$ is between $A$ and $Y$ by @lem:cir-inside, as $X$ is inside $\Gamma$. So $P$ is between $A$ and $Y$, and it is not on $\Gamma$. Now @prop:dan-isosceles gives $\lvert P'B' \rvert = \lvert P'C' \rvert$.

By @eq:ivc-distance this reads $\lvert PB \rvert / (\lvert AP \rvert \lvert AB \rvert) = \lvert PC \rvert / (\lvert AP \rvert \lvert AC \rvert)$, so $\lvert AB \rvert / \lvert BP \rvert = \lvert AC \rvert / \lvert CP \rvert$. The line $BD$ bisects the angle $ABP$ and meets $AP$ at a point $U$ with $\lvert AU \rvert / \lvert UP \rvert = \lvert AB \rvert / \lvert BP \rvert$, by @thm:smr-angle-bisector. In the same way $CE$ meets $AP$ at a point $V$ with $\lvert AV \rvert / \lvert VP \rvert = \lvert AC \rvert / \lvert CP \rvert$. The two ratios are equal, so $U = V$.
:::

The proof used the position of $P$ twice: for the senses of the triples, and to keep $P$ off $\Gamma$.

## IMO 2015, Problem 3

::: example ex:ivc-imo2015 (IMO 2015, Problem 3)
Let $ABC$ be an acute triangle with $AB > AC$, with the circumcircle $\Gamma$, the orthocentre $H$, and the foot $F$ of the altitude from $A$. Let $M$ be the midpoint of $BC$. Let $Q$ be the point on $\Gamma$ with $\angle HQA = 90^\circ$, and $K$ the point on $\Gamma$ with $\angle HKQ = 90^\circ$. Assume that the points $A$, $B$, $C$, $K$, $Q$ are all different and lie on $\Gamma$ in this order. Prove that the circles $KQH$ and $FKM$ touch [@imo2015].
:::

*How the figure leads to the idea.* Two right angles at $Q$ and $K$ mean two circles through $H$, with the diameters $HA$ and $HQ$. An inversion at $H$ makes them lines. With the right radius, and a half turn after it, it also takes $A$ to $F$ and $\Gamma$ to the nine-point circle.

::: proof
*The map.* The triangle is acute, so $H$ is inside it and between $A$ and $F$. By @thm:cyq-reflect-orthocentre (a), the mirror image $H_a$ of $H$ in $BC$ is on $\Gamma$, and $\lvert HH_a \rvert = 2\lvert HF \rvert$. So @prop:rax-power gives $\operatorname{pow}(H, \Gamma) = -2\lvert HA \rvert \lvert HF \rvert$. In this proof let $\Phi$ be the inversion with the centre $H$ and $k^2 = \lvert HA \rvert \lvert HF \rvert$, followed by the half turn about $H$. As in @prop:ivc-root-bc, $\Phi$ undoes itself, and it keeps touching at points other than $H$. Also $\Phi(A) = F$.

By @thm:ivc-line-circle (d), the inversion takes $\Gamma$ to its image under the homothety with the centre $H$ and the factor $-\tfrac12$. After the half turn the factor is $\tfrac12$. So $\Phi(\Gamma)$ has the centre $N$, the midpoint of $OH$, and the radius $\tfrac12 R$. It is the nine-point circle $\nu$ of @thm:tcc-nine-point.

*The points.* The circle with the diameter $HA$ goes to the line through $F$ perpendicular to $HA$, by @thm:ivc-line-circle (c). This line is $BC$. So $\Phi(Q)$ is on $\nu$ and on $BC$, and it is not $F = \Phi(A)$. The line $BC$ meets $\nu$ at $F$ and $M$, and $F \ne M$ as $AB \ne AC$. So $\Phi(Q) = M$, and $H$, $Q$, $M$ are on one line. In the same way, the circle with the diameter $HQ$ goes to the line $\ell$ through $M$ perpendicular to $HM$. So $K^* = \Phi(K)$ is the second common point of $\ell$ and $\nu$.

*The two circles.* The circle $KQH$ goes to the line through $K^*$ and $M$, which is $\ell$. The circle $FKM$ goes to a curve through $A$, $K^*$ and $Q$. Both $AQ$ and $\ell$ are perpendicular to $HM$. They are different lines, because $M$ is inside $\Gamma$ and so $M \ne Q$. So $A$, $Q$, $K^*$ are not on a line, and the curve is the circle $AQK^*$.

We show that $K^*$ is on the perpendicular bisector of $AQ$. Let $X$ be the midpoint of $AH$. By @thm:tcc-nine-point, $XM$ is a diameter of $\nu$. So $XK^* \perp \ell$ by @cor:cir-semicircle, or $K^* = X$. Hence $K^*$ is on the line through $X$ parallel to $HM$. By @thm:cyq-reflect-orthocentre (b), $O$ is the midpoint of $AH'$, where $H'$ is the mirror image of $H$ in $M$. As $AB \ne AC$, the point $M$ is not on the line $AH$, so $AHH'$ is a triangle, and its midpoints give $XO \parallel HM$. So $K^*$ is on the line through $O$ parallel to $HM$, which is the perpendicular bisector of $AQ$.

So the centre of the circle $AQK^*$ is on the line through $K^*$ perpendicular to $\ell$. By @thm:cir-tangent-radius, $\ell$ touches this circle at $K^*$. As $\Phi$ keeps touching, the circles $KQH$ and $FKM$ touch at $K$.
:::

The proof used that the triangle is acute and $AB \ne AC$, but not the order of the points on $\Gamma$.

## When not to invert

An inversion helps when several circles pass through one point, or when products of lengths appear. It does not help when the figure has no such point, because then each circle becomes another circle. Every lemma also costs a check of positions, as above. If an angle chase is short, use it.

::: check chk:ivc-olympiad
1. In @ex:ivc-imo1996, where would the proof fail for a point $P$ outside the triangle?
2. In @ex:ivc-imo2015, why is $\Phi(A) = F$?
3. In @ex:ivc-imo2015, find $\Phi(B)$ and $\Phi(C)$.
:::
