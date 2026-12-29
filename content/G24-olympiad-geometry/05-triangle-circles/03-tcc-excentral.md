---
title: The triangle of the excentres
---

The four centres $I$, $I_a$, $I_b$, $I_c$ lie on six bisectors: three bisectors of the angles and three bisectors of the outer angles. At each vertex the two bisectors are perpendicular. So the four centres form a figure full of right angles, and the facts of @sec:tcc-nine-point apply to it. In particular, the point $L$ of @thm:cyq-arc-midpoint gets a second meaning.

## The excentral triangle

::: theorem thm:tcc-excentral (The excentral triangle) {lean="none: G24 writes no Lean; the proof uses perpendicular bisectors and directed angles"}
Let $I_a$, $I_b$, $I_c$ be the excentres of the triangle $ABC$.

(a) The points $I_a$, $I_b$, $I_c$ are not collinear. The line $I_b I_c$ is the bisector of the outer angle at $A$, and in the same way for $I_c I_a$ at $B$ and $I_a I_b$ at $C$.

(b) The lines $I_a A$, $I_b B$, $I_c C$ are the altitudes of the triangle $I_a I_b I_c$. They meet at $I$, so $I$ is its orthocentre, and $A$, $B$, $C$ are the feet of its altitudes.

(c) The angles of $I_a I_b I_c$ at $I_a$, $I_b$, $I_c$ are $90^\circ - \tfrac12 A$, $90^\circ - \tfrac12 B$, $90^\circ - \tfrac12 C$. So the triangle is acute, and $ABC$ is its orthic triangle.
:::

We call $I_a I_b I_c$ the *excentral triangle* of $ABC$ (@fig:tcc-excentral).

::: figure fig:tcc-excentral {fig=g24-tcc-excentral width=0.6}
The excentral triangle $I_a I_b I_c$. Its altitudes pass through $A$, $B$, $C$ and meet at $I$. The circumcircle of $ABC$ passes through the midpoint $L$ of $II_a$.
:::

::: proof
(a) An excircle touches the three side lines, and its radius is positive. So no excentre lies on a side line. By @def:tcc-excircle, $I_b$ and $I_c$ both lie on the bisector of an outer angle at $A$, and the two outer angles at $A$ have one bisector line (@sec:tcc-excircles). They are different: $I_b$ is on the bisector of the angle $B$, and $I_c$ is on the bisector of the outer angle at $B$. These two lines are perpendicular, and they meet only at $B$, which is not an excentre. So the line $I_b I_c$ is the outer bisector at $A$. The point $I_a$ is on the bisector of the angle $A$, which meets the outer bisector only at $A$. Since $I_a \ne A$, the point $I_a$ is not on the line $I_b I_c$.

(b) The line $I_a A$ is the bisector of the angle $A$, so it is perpendicular to the outer bisector $I_b I_c$ at the point $A$ of that line. So $I_a A$ is the altitude from $I_a$, and $A$ is its foot. The same holds at $B$ and $C$. The three bisectors of the angles meet at $I$ by @thm:ctr-incentre.

(c) The line $I_a B$ is the outer bisector at $B$, so it is perpendicular to $IB$. In the same way $I_a C \perp IC$. By @prop:dan-laws (ii) and (iv),
$$ \measuredangle(I_a B, I_a C) \equiv \measuredangle(I_a B, IB) + \measuredangle(IB, IC) + \measuredangle(IC, I_a C) \equiv 90^\circ + \measuredangle BIC + 90^\circ \equiv \measuredangle BIC . $$
The lines $I_a B$ and $I_a C$ are the lines $I_a I_c$ and $I_a I_b$. Let $\theta_a$ be the ordinary angle of the excentral triangle at $I_a$. By @prop:dan-signed, $\theta_a \equiv \pm \measuredangle(I_a I_c, I_a I_b)$ and $\measuredangle BIC \equiv \pm \angle BIC$. By @ex:ctr-angle-bic, $\angle BIC = 90^\circ + \tfrac12 A$. So $\theta_a \equiv \pm (90^\circ + \tfrac12 A)$, and with $0^\circ < \theta_a < 180^\circ$ this leaves $\theta_a = 90^\circ + \tfrac12 A$ or $\theta_a = 90^\circ - \tfrac12 A$. The same holds at $I_b$ and $I_c$. The three angles have the sum $180^\circ$. The three smaller values already have the sum $270^\circ - \tfrac12 (A + B + C) = 180^\circ$. So each angle takes its smaller value. All three are less than $90^\circ$, and by (b) and @def:cyq-orthic, $ABC$ is the orthic triangle of $I_a I_b I_c$.
:::

Now @thm:cyq-orthic-incentre (a), applied to the acute triangle $I_a I_b I_c$, says that its orthocentre $I$ is the incentre of its orthic triangle $ABC$. This agrees with the start.

## The circumcircle as a nine-point circle

::: corollary cor:tcc-incentre-excentre (The circumcircle and the excentres) {lean="none: G24 writes no Lean; the corollary applies the nine-point circle to the excentral triangle"}
Let $\Gamma$ be the circumcircle of $ABC$, with the centre $O$ and the radius $R$, and let $L$ be the point of @thm:cyq-arc-midpoint.

(a) $\Gamma$ is the nine-point circle of the excentral triangle.

(b) $L$ is the midpoint of $II_a$, and $\lvert LB \rvert = \lvert LC \rvert = \lvert LI \rvert = \lvert LI_a \rvert$. So $B$, $C$, $I$, $I_a$ lie on the circle with the centre $L$.

(c) The midpoint $L'$ of $I_b I_c$ is the point of $\Gamma$ opposite to $L$. If $b = c$, then $L' = A$.

(d) The circumcentre of $I_a I_b I_c$ is the point $2O - I$, the reflection of $I$ in $O$, and its circumradius is $2R$.
:::

::: proof
(a) By @thm:tcc-nine-point, the nine-point circle of $I_a I_b I_c$ passes through the feet $A$, $B$, $C$ of its altitudes. Only one circle passes through three points that are not collinear, so it is $\Gamma$.

(b) The midpoint of $II_a$ is the midpoint of a segment from the orthocentre to a vertex, so it lies on $\Gamma$ by (a). By @prop:tcc-exradius (a), the points lie on the bisector at $A$ in the order $A$, $I$, $I_a$, so the midpoint is not $A$. By @thm:cyq-arc-midpoint, the line $AI$ meets $\Gamma$ only at $A$ and $L$. So $L$ is the midpoint, $\lvert LI \rvert = \lvert LI_a \rvert$, and @thm:cyq-arc-midpoint gives the rest.

(c) We apply @thm:tcc-nine-point to the excentral triangle. Then the midpoint $L'$ of the side $I_b I_c$ and the midpoint $L$ of $II_a$ are the ends of a diameter of $\Gamma$. The line $LL'$ passes through $O$, and $L$ is on the perpendicular bisector of $BC$, which also passes through $O$. So $L'$ is the second point of $\Gamma$ on that bisector. If $b = c$, then $A$ is on the perpendicular bisector of $BC$ by @thm:iso-perp-bisector, and $A \ne L$, so $L' = A$.

(d) By @thm:tcc-nine-point, the centre $O$ of the nine-point circle is the midpoint of the orthocentre $I$ and the circumcentre $O_e$ of the excentral triangle. So $O_e = 2O - I$. The radius of the nine-point circle is half the circumradius, so the circumradius is $2R$.
:::

::: example ex:tcc-ii-a (The length of $II_a$)
Prove that $\lvert II_a \rvert = 4R \sin \tfrac{A}{2}$, and that $\lvert LB \rvert = 2R \sin \tfrac{A}{2}$.
:::

*How the figure leads to the idea.* In @fig:tcc-excentral the segment $II_a$ is a diameter of a circle through $B$ and $C$. Its centre $L$ is on $\Gamma$. So $\lvert II_a \rvert = 2 \lvert LB \rvert$, and $LB$ is a chord of $\Gamma$. The law of sines turns a chord into an angle.

::: proof
By @thm:cyq-arc-midpoint, $L$ and $A$ are on different sides of $BC$, and $L$ is on the bisector line at $A$. The bisector ray from $A$ meets the segment $BC$, and the opposite ray stays on the side of $A$. So $L$ is on the bisector ray, and $\angle BAL = \tfrac12 A$. The triangle $ABL$ has the circumcircle $\Gamma$, so @thm:law-sines-circle gives $\lvert LB \rvert = 2R \sin \angle BAL = 2R \sin \tfrac{A}{2}$. By @cor:tcc-incentre-excentre (b), $\lvert II_a \rvert = 2 \lvert LB \rvert = 4R \sin \tfrac{A}{2}$.
:::

## The Nagel point

The touch points of the incircle give the Gergonne point of @def:cev-gergonne. The touch points $D'$, $E'$, $F'$ of the excircles on the sides give another point (@fig:tcc-nagel). By @prop:tcc-tangent-lengths for each excircle,
$$ \lvert BD' \rvert = \lvert AE' \rvert = s - c , \qquad \lvert CD' \rvert = \lvert AF' \rvert = s - b , \qquad \lvert CE' \rvert = \lvert BF' \rvert = s - a . $$

::: figure fig:tcc-nagel {fig=g24-tcc-nagel width=0.56}
Arcs of the three excircles touch the sides at $D'$, $E'$, $F'$. Equal strokes mark equal tangent lengths. The lines $AD'$, $BE'$, $CF'$ meet at one point.
:::

::: proposition prop:tcc-nagel-concurrent (The lines to the touch points of the excircles) {lean="none: G24 writes no Lean; the proof is Ceva's theorem"}
The lines $AD'$, $BE'$, $CF'$ pass through one point.
:::

::: proof
By @prop:tcc-excentres (b), each of $D'$, $E'$, $F'$ is an inner point of its side, so none is a vertex. Inner points make all three directed ratios of @thm:cev-ceva positive:
$$ \frac{\overline{BD'}}{\overline{D'C}} \cdot \frac{\overline{CE'}}{\overline{E'A}} \cdot \frac{\overline{AF'}}{\overline{F'B}} = \frac{s - c}{s - b} \cdot \frac{s - a}{s - c} \cdot \frac{s - b}{s - a} = 1 . $$
So the three lines pass through one point or are parallel. By @lem:ctr-cevians-cross, the segments $BE'$ and $CF'$ meet, since $E'$ is between $A$ and $C$ and $F'$ is between $A$ and $B$. So the lines are not parallel, and they pass through one point.
:::

::: definition def:tcc-nagel (Nagel point) {lean="none: G24 writes no Lean; the point is defined by the proposition before"}
The common point of the lines $AD'$, $BE'$, $CF'$ is the **Nagel point** of $ABC$.
:::

By @prop:tcc-touch-points, $D'$ is the reflection of $D$ in the midpoint of $BC$. In an equilateral triangle, $D' = D$, and the Nagel point, the Gergonne point and $I$ are all the centre of the triangle.

::: check chk:tcc-excentral
1. A triangle has the angles $40^\circ$, $60^\circ$, $80^\circ$ at $A$, $B$, $C$. Find the angles of its excentral triangle.
2. A triangle has $R = 5$ and the angle $60^\circ$ at $A$. Find $\lvert II_a \rvert$ and the circumradius of the excentral triangle.
3. Why does the proof of @prop:tcc-nagel-concurrent need @lem:ctr-cevians-cross?
:::
