---
title: Harmonic quadrilaterals
---

In a triangle $ABC$, the tangents to the circumcircle at $A$ and $C$ meet on the symmedian from $B$ (@prop:lgt-symmedian-tangents). Let this symmedian meet the circle again at $D$. The four points $A$, $B$, $C$, $D$ are then harmonic on the circle, and this explains the tangents.

::: definition def:plh-harmonic-quadrilateral (Harmonic quadrilateral) {lean="none: G24 writes no Lean; the definition is the value minus one of a cross ratio on a circle"}
Four different points $A$, $B$, $C$, $D$ of a circle $\Gamma$ form a **harmonic quadrilateral** $ABCD$ when $(A, C; B, D)_\Gamma = -1$.
:::

By @prop:plh-circle (b) and (c), this holds exactly when $A$ and $C$ separate $B$ and $D$ and
$$ \lvert AB \rvert \, \lvert CD \rvert = \lvert BC \rvert \, \lvert DA \rvert . $$ {#eq:plh-harmonic-sides}
So $A$, $B$, $C$, $D$ lie on $\Gamma$ in this order, and the products of opposite sides are equal. The relation is the same for the pairs $\{A, C\}$ and $\{B, D\}$, so $BCDA$ is harmonic too.

::: proposition prop:plh-harmonic-tangents (Tangents and a chord) {lean="none: G24 writes no Lean; the proof uses similar triangles and the fourth-point lemma"}
Let $A$, $B$, $C$, $D$ be four different points of a circle $\Gamma$ with the centre $O$ and the radius $r$.

(a) If $AC$ is not a diameter, the tangents at $A$ and $C$ meet at a point $T$, and $ABCD$ is harmonic exactly when $T$ lies on the line $BD$.

(b) If $AC$ is a diameter, $ABCD$ is harmonic exactly when $BD \perp AC$, that is when $BD$ is parallel to the tangents at $A$ and $C$.
:::

@fig:plh-harmonic-quad shows case (a).

::: figure fig:plh-harmonic-quad {fig=g24-plh-harmonic-quad width=0.7}
A harmonic quadrilateral $ABCD$. The tangents at $A$ and $C$ meet at $T$ on the line $BD$ (coloured). The line $BD$ is the symmedian from $B$ of the triangle $ABC$.
:::

::: proof
In both cases we find a point $D'$ of $\Gamma$, different from $A$, $B$, $C$, with $\lvert AB \rvert \, \lvert CD' \rvert = \lvert CB \rvert \, \lvert AD' \rvert$. By @prop:plh-circle (b), $\lvert (A, C; B, D')_\Gamma \rvert = 1$. The value $1$ belongs only to $D' = B$ (@lem:plh-fourth-point (c)), so $(A, C; B, D')_\Gamma = -1$. By the same lemma, $ABCD$ is harmonic exactly when $D = D'$.

(a) The tangents are perpendicular to $OA$ and $OC$ (@thm:cir-tangent-radius (b)), and $OA \nparallel OC$, so they meet at a point $T$. A tangent meets $\Gamma$ only at its point of contact, so $T$ is not on $\Gamma$, and $\lvert OT \rvert^2 = r^2 + \lvert TA \rvert^2 > r^2$. By @thm:cir-equal-tangents, $\lvert TA \rvert = \lvert TC \rvert$.

The line $TB$ is not a tangent. Otherwise $\lvert TB \rvert = \lvert TA \rvert = \lvert TC \rvert$, and $O \ne T$ both lie on the perpendicular bisectors of $AB$ and $BC$. Then $A$ and $C$ are both the reflection of $B$ in the line $OT$, and $A = C$. So $TB$ meets $\Gamma$ again at a point $D' \ne B$. The tangent $TA$ meets $\Gamma$ only at $A$, so $D' \ne A$, and in the same way $D' \ne C$.

By @prop:rax-power, $\overline{TB} \cdot \overline{TD'} = \lvert TA \rvert^2 > 0$. So $D'$ lies on the ray $TB$, and $\lvert TA \rvert / \lvert TB \rvert = \lvert TD' \rvert / \lvert TA \rvert$. The triangles $TAB$ and $TD'A$ have the same angle at $T$, so they are similar by @thm:smr-sas, and $\lvert AB \rvert / \lvert D'A \rvert = \lvert TA \rvert / \lvert TD' \rvert$. In the same way $\lvert CB \rvert / \lvert D'C \rvert = \lvert TC \rvert / \lvert TD' \rvert$. The right sides are equal, which gives the equation for $D'$. Now $D = D'$ exactly when $D$ lies on the line $TB$, since this line meets $\Gamma$ only at $B$ and $D'$.

(b) Let $D'$ be the reflection of $B$ in the line $AC$. It lies on $\Gamma$, since the line passes through $O$. It is not $B$, since the line $AC$ meets $\Gamma$ only at $A$ and $C$. The reflection keeps $A$ and $C$, so $\lvert AD' \rvert = \lvert AB \rvert$ and $\lvert CD' \rvert = \lvert CB \rvert$, and $D' \notin \{A, C\}$. The line through $B$ perpendicular to $AC$ meets $\Gamma$ only at $B$ and $D'$. So $D = D'$ exactly when $BD \perp AC$.
:::

::: corollary cor:plh-harmonic-symmedian (The symmedian of a harmonic quadrilateral) {lean="none: G24 writes no Lean; the corollary combines two propositions"}
If $ABCD$ is a harmonic quadrilateral, the line $BD$ is the symmedian from $B$ of the triangle $ABC$.
:::

::: proof
By @cor:cir-semicircle (a), $\angle ABC = 90^\circ$ if $AC$ is a diameter. Conversely, if $\angle ABC = 90^\circ$, then $B$ lies on the circle with the diameter $AC$ (part (b)), and this circle is $\Gamma$ by @prop:cir-three-points. If $\angle ABC \ne 90^\circ$, the tangents at $A$ and $C$ meet at $T$, which lies on $BD$ by @prop:plh-harmonic-tangents (a) and on the symmedian from $B$ by @prop:lgt-symmedian-tangents. Since $T \ne B$, both lines are the line $BT$. If $\angle ABC = 90^\circ$, the line $BD$ and the symmedian pass through $B$ and are parallel to the tangents at $A$ and $C$, by the same two propositions. So they are equal.
:::

By the symmetry of the definition, $DB$ is also the symmedian from $D$ of $ADC$. So the symmedian from $B$ of a triangle $ABC$ meets the circumcircle again at the one point $D$ that makes $ABCD$ harmonic.

::: example ex:plh-ptolemy (The diagonals of a harmonic quadrilateral)
Let $ABCD$ be a harmonic quadrilateral. Prove that $\lvert AC \rvert \, \lvert BD \rvert = 2 \lvert AB \rvert \, \lvert CD \rvert$.
:::

*How the figure leads to the idea.* The vertices lie on $\Gamma$ in the order $A$, $B$, $C$, $D$, and the claim joins the diagonals to the sides. This is the form of Ptolemy's theorem.

::: proof
The points lie on $\Gamma$, and $A$ and $C$ separate $B$ and $D$. So equality holds in @thm:lgt-ptolemy: $\lvert AC \rvert \, \lvert BD \rvert = \lvert AB \rvert \, \lvert CD \rvert + \lvert BC \rvert \, \lvert DA \rvert$. By @eq:plh-harmonic-sides the two terms on the right are equal.
:::

::: check chk:plh-harmonic-quad

1. Is a square $ABCD$ a harmonic quadrilateral? Where do the tangents at $A$ and $C$ meet the line $BD$?
2. A harmonic quadrilateral $ABCD$ has $\lvert AB \rvert = 2$, $\lvert BC \rvert = 3$ and $\lvert CD \rvert = 4$. Find $\lvert DA \rvert$ and $\lvert AC \rvert \, \lvert BD \rvert$.
3. In a triangle $ABC$ with $\lvert AB \rvert = \lvert BC \rvert$, which point $D$ makes $ABCD$ harmonic?
:::
