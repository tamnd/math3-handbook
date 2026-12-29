---
title: Olympiad problems
---

The power turns lengths and common points into equations. Ask two questions: which point has equal powers for two circles, and which circles have the given lines as radical axes?

::: example ex:rax-imo2009 (IMO 2009, Problem 2)
The problem is from the olympiad in Bremen [@imo2009]. Let $ABC$ be a triangle with the circumcentre $O$. Let $P$ be a point of the side $CA$ and $Q$ a point of the side $AB$, both different from the endpoints. Let $K$, $L$, $M$ be the midpoints of $BP$, $CQ$, $PQ$, and let $\Gamma$ be the circle through $K$, $L$, $M$. If the line $PQ$ touches $\Gamma$, prove that $\lvert OP \rvert = \lvert OQ \rvert$.
:::

*How the figure leads to the idea.* The points $P$ and $Q$ are inside the circumcircle $\Omega$, and $\lvert OP \rvert = \lvert OQ \rvert$ says that they have the same power for $\Omega$. By @prop:rax-power, this is $\lvert AP \rvert \lvert PC \rvert = \lvert AQ \rvert \lvert QB \rvert$. In a sketch, $MK \parallel AB$ and $ML \parallel AC$, so the triangles $MKL$ and $APQ$ share angles.

::: proof
*The midlines.* In the triangle $PQB$, @thm:pgm-midpoint gives $MK \parallel QB$ and $\lvert MK \rvert = \tfrac{1}{2}\lvert QB \rvert$. In the triangle $QPC$, it gives $ML \parallel PC$ and $\lvert ML \rvert = \tfrac{1}{2}\lvert PC \rvert$. So $MK \parallel AB$ and $ML \parallel AC$.

*The tangent.* As $PQ$ is the tangent to $\Gamma$ at $M$, @prop:dan-tangent gives $\measuredangle MLK \equiv \measuredangle(PQ, MK) \equiv \measuredangle(PQ, AB) \equiv \measuredangle PQA$. In the same way $\measuredangle MKL \equiv \measuredangle(PQ, ML) \equiv \measuredangle(PQ, AC) \equiv \measuredangle QPA$.

*The sines.* By @prop:dan-signed, two angles of triangles with the same directed angle are equal or have the sum $180^\circ$, so their sines are equal. The law of sines (@thm:law-sines-circle) in the triangles $MKL$ and $APQ$ gives
$$ \frac{\lvert MK \rvert}{\lvert ML \rvert} = \frac{\sin \angle MLK}{\sin \angle MKL} = \frac{\sin \angle PQA}{\sin \angle QPA} = \frac{\lvert AP \rvert}{\lvert AQ \rvert} . $$
With the midlines, $\lvert QB \rvert \lvert AQ \rvert = \lvert PC \rvert \lvert AP \rvert$.

*The power.* The point $P$ is between $A$ and $C$ on a chord of $\Omega$, so @prop:rax-power gives $\operatorname{pow}(P, \Omega) = \overline{PA} \cdot \overline{PC} = -\lvert AP \rvert \lvert PC \rvert$. In the same way $\operatorname{pow}(Q, \Omega) = -\lvert AQ \rvert \lvert QB \rvert$. The two powers are equal, so $\lvert OP \rvert^2 = \lvert OQ \rvert^2$.
:::

::: example ex:rax-imo1995 (IMO 1995, Problem 1)
The problem is from the olympiad in Toronto [@imo1995]. Let $A$, $B$, $C$, $D$ be four points of a line in this order. The circles $\omega_1$ and $\omega_2$ with the diameters $AC$ and $BD$ meet at $X$ and $Y$, and the line $XY$ meets $BC$ at $Z$. Let $P \ne Z$ be a point of the line $XY$. The line $CP$ meets $\omega_1$ again at $M$, and $BP$ meets $\omega_2$ again at $N$. Prove that the lines $AM$, $DN$ and $XY$ have a common point.
:::

*How the figure leads to the idea.* The line $XY$ is the radical axis of $\omega_1$ and $\omega_2$. If $A$, $M$, $N$, $D$ are on a third circle, then $AM$ and $DN$ are the other two radical axes, and the radical centre is the common point (@fig:rax-imo1995).

::: figure fig:rax-imo1995 {fig=g24-rax-imo1995 width=0.55}
IMO 1995, Problem 1. The dashed circle through $A$, $M$, $N$, $D$ makes $AM$, $DN$ and $XY$ three radical axes, and they meet at the radical centre $S$.
:::

::: proof
*A special case.* If $P = X$, then $M = N = X$, and the three lines pass through $X$. The same holds for $P = Y$. From now on $P \ne X, Y$, so $P$ is on neither circle.

*The axis.* By @thm:rax-radical-axis (b), $XY$ is the radical axis, perpendicular to $AD$ at $Z$, so $P$ is not on $AD$. As $B$ is inside $\omega_1$ and on $\omega_2$, its powers differ, and $Z \ne B$. In the same way $Z \ne C$. So $CP$ is not perpendicular to $AC$, it is not a tangent, and $M \ne C$. Also $M \ne A$, as $P$ is not on $CA$. So $M$ is not on $AD$, and in the same way $N \ne B$ and $N$ is not on $AD$. If $M = N$, this point is on both circles, so it is $X$ or $Y$. It is on $CP$ and on $XY$, and these lines differ as $Z \ne C$. So it is $P$, which is false. So $M \ne N$.

*Two circles through four points.* The lines $CM$ and $BN$ meet at $P$, and $\overline{PC} \cdot \overline{PM} = \operatorname{pow}(P, \omega_1) = \operatorname{pow}(P, \omega_2) = \overline{PB} \cdot \overline{PN}$. By @thm:rax-power-converse, $B$, $C$, $M$, $N$ are on one circle. By @cor:cir-semicircle, $MA \perp MC$ and $NB \perp ND$. With @thm:dan-concyclic for this circle,
$$ \begin{aligned} \measuredangle AMN &\equiv \measuredangle(MA, MC) + \measuredangle CMN \equiv 90^\circ + \measuredangle CBN , \\ \measuredangle ADN &\equiv \measuredangle(DB, BN) + \measuredangle(BN, DN) \equiv \measuredangle CBN + 90^\circ . \end{aligned} $$
If $M$ were on $AN$, then $\measuredangle ADN \equiv \measuredangle AMN \equiv 0^\circ$ would put $N$ on $AD$. The point $D$ is not on $AN$ either, because $N$ is not on $AD$. So @thm:dan-concyclic gives a circle $\omega_3$ through $A$, $M$, $N$, $D$.

*The radical centre.* The centres of $\omega_1$ and $\omega_2$ are on $AD$. If the centre of $\omega_3$ were on $AD$ too, it would be the midpoint of $AD$, and $MD \perp MA$ by @cor:cir-semicircle. Then $MD$ and $MC$ would be the same line, and $C = D$. So the centres are not collinear. The radical axes of the three pairs are $XY$, $AM$ and $DN$, by @thm:rax-radical-axis (b), and they meet at one point by @thm:rax-radical-centre (a).
:::

::: check chk:rax-olympiad
1. In @ex:rax-imo2009, why is $\lvert OP \rvert = \lvert OQ \rvert$ the same as $\lvert AP \rvert \lvert PC \rvert = \lvert AQ \rvert \lvert QB \rvert$?
2. In @ex:rax-imo1995, which point plays the part of $S$ when $P = X$?
3. In @ex:rax-imo1995, why do the points $B$, $C$, $M$, $N$ lie on one circle?
:::
