---
title: Directed angles of lines
---

In @ex:dan-bhc the answer was $180^\circ - \angle A$ for an acute triangle and $\angle A$ when the angle at $B$ is obtuse. The two answers differ because two lines that cross make two angles, $x$ and $180^\circ - x$. The school angle $\angle BHC$ picks one of them with the help of the figure. We now measure the angle from one line to another line, with a sense of turn, and we forget multiples of $180^\circ$. Then one formula holds in every figure.

We write $x \equiv y$ when $x - y$ is a multiple of $180^\circ$, and we read $\equiv$ as "is congruent to". You may add and subtract such congruences and multiply them by whole numbers. You may not divide them by 2, as @pit:dan-halving shows. Fix axes as in S19: a turn through $90^\circ$ counterclockwise takes the positive $x$-axis to the positive $y$-axis. We write $P(\theta) = (\cos\theta, \sin\theta)$, as in @def:uci-sin-cos.

## The definition

::: definition def:dan-directed-angle (Directed angle) {lean="none: G24 writes no Lean; Mathlib has the oriented angle of two vectors, and the directed angle of two lines is twice it"}
Let $\ell$ and $m$ be lines with the angles of inclination $\alpha$ and $\beta$ (@def:uci-inclination). The **directed angle** from $\ell$ to $m$ is $\measuredangle(\ell, m) = \beta - \alpha$, read modulo $180^\circ$. For points $A \ne B$ and $C \ne B$ we write $\measuredangle ABC = \measuredangle(BA, BC)$.
:::

So $\measuredangle(\ell, m)$ is the angle through which $\ell$ must turn counterclockwise to become parallel to $m$ (@fig:dan-turn). A turn through $180^\circ$ brings a line back onto itself, so only the angle modulo $180^\circ$ has a meaning. In $\measuredangle ABC$ the order of the letters matters: the turn goes from the line $BA$ to the line $BC$. For example, let $A = (1, 0)$, $B = (0, 0)$ and $C = (1, 1)$. The line $BA$ has the inclination $0^\circ$ and $BC$ has $45^\circ$. So $\measuredangle ABC = 45^\circ$ and $\measuredangle CBA = -45^\circ \equiv 135^\circ$.

::: figure fig:dan-turn {fig=g24-dan-turn width=0.85}
The two directed angles of two lines. The line $\ell$ turns counterclockwise through $\measuredangle(\ell, m)$ to become parallel to $m$, and $m$ turns through $\measuredangle(m, \ell)$ to become parallel to $\ell$. The two angles add up to $180^\circ$.
:::

The next lemma links the definition with directions, and it shows that the axes do not matter. At a first reading you can skip the proofs of @lem:dan-direction and @lem:dan-orientation. Come back to them after @sec:dan-one-proof.

::: lemma lem:dan-direction (Directions and axes) {lean="none: G24 writes no Lean; the lemma is a computation with the addition formulas"}
(a) A line $\ell$ with the angle of inclination $\alpha$ consists of the points $Q + tP(\alpha)$, where $Q$ is a point of $\ell$ and $t$ runs through the real numbers. If $\ell$ contains the points $Q$ and $Q + P(\theta)$, then $\alpha \equiv \theta$.

(b) If we move the origin and turn the axes, each directed angle keeps its value.
:::

::: proof
(a) By @def:uci-inclination, the line through the origin $O$ and $P(\alpha)$ is parallel to $\ell$ or equal to it. A line through $Q$ with the same slope, or vertical when $\cos\alpha = 0$, is $\ell$ (@thm:ppl-parallel), so $\ell$ consists of the points $Q + tP(\alpha)$. If $Q + P(\theta)$ is on $\ell$, then $P(\theta) = tP(\alpha)$ for some $t$, and $t = \pm 1$ because both points are on the unit circle. Now $-P(\alpha) = P(\alpha + 180^\circ)$ by @thm:uci-symmetry (c). So $\theta$ is coterminal with $\alpha$ or with $\alpha + 180^\circ$, and $\theta \equiv \alpha$ by @prop:uci-coterminal.

(b) A move of the origin changes no direction. Turn the axes through $\varphi$. The new axes have the unit vectors $e_1 = P(\varphi)$ and $e_2 = P(\varphi + 90^\circ) = (-\sin\varphi, \cos\varphi)$ (@prop:uci-quarter). They are perpendicular unit vectors, so the new coordinates of a vector $v$ are $v \cdot e_1$ and $v \cdot e_2$. For $v = P(\theta)$, @thm:afm-addition gives
$$ v \cdot e_1 = \cos(\theta - \varphi), \qquad v \cdot e_2 = \sin(\theta - \varphi). $$
By (a), each angle of inclination changes by $-\varphi$ modulo $180^\circ$, and the differences stay the same.
:::

## Four laws

::: proposition prop:dan-laws (The laws of directed angles) {lean="none: G24 writes no Lean; the laws are computations with angles of inclination"}
For all lines $\ell$, $m$ and $n$:

(i) $\measuredangle(\ell, m) \equiv -\measuredangle(m, \ell)$;

(ii) $\measuredangle(\ell, m) + \measuredangle(m, n) \equiv \measuredangle(\ell, n)$;

(iii) $\measuredangle(\ell, m) \equiv 0$ exactly when $\ell$ and $m$ are parallel or equal;

(iv) $\measuredangle(\ell, m) \equiv 90^\circ$ exactly when $\ell \perp m$.
:::

::: proof
Let $\alpha$, $\beta$ and $\gamma$ be the angles of inclination of $\ell$, $m$ and $n$. Then (i) is $\beta - \alpha = -(\alpha - \beta)$, and (ii) is $(\beta - \alpha) + (\gamma - \beta) = \gamma - \alpha$.

(iii) Both angles lie in $[0^\circ, 180^\circ)$, so $\beta - \alpha \equiv 0$ exactly when $\alpha = \beta$. If $\alpha = \beta = 90^\circ$, both lines are vertical, and two vertical lines are parallel or equal. If $\alpha = \beta \ne 90^\circ$, both slopes are $\tan\alpha$ (@prop:uci-slope), and the lines are parallel or equal by @thm:ppl-parallel. Conversely, let $\ell$ and $m$ be parallel or equal. A line that is not vertical meets every vertical line, so either both are vertical and $\alpha = \beta = 90^\circ$, or both have the same slope $k$ by @thm:ppl-parallel. In the second case the unit vector $(1, k)/\sqrt{1 + k^2}$ is $P(\theta)$ for an angle $\theta$ (@prop:uci-point). Each line contains, with each of its points $Q$, the point $Q + P(\theta)$, so @lem:dan-direction (a) gives $\alpha \equiv \theta \equiv \beta$, and then $\alpha = \beta$.

(iv) By @lem:dan-direction (a), the lines have the directions $P(\alpha)$ and $P(\beta)$, and $P(\alpha) \cdot P(\beta) = \cos(\beta - \alpha)$ by @thm:afm-addition. By @cor:dot-perpendicular, $\ell \perp m$ exactly when $\cos(\beta - \alpha) = 0$. The cosine is 0 exactly at the angles coterminal with $90^\circ$ or $270^\circ$, that is, when $\beta - \alpha \equiv 90^\circ$.
:::

Law (ii) says that a turn from $\ell$ to $m$, then from $m$ to $n$, is a turn from $\ell$ to $n$. With three letters, (ii) reads $\measuredangle ABC + \measuredangle CBD \equiv \measuredangle ABD$ for points $A$, $C$, $D$ other than $B$.

The first use of the laws is a test for three points on a line.

::: corollary cor:dan-collinear (Three points on a line) {lean="none: G24 writes no Lean; the corollary follows from the laws (ii) and (iii)"}
Let $P$, $A$ and $B$ be points with $A \ne P$ and $B \ne P$, and let $\ell$ be a line. Then $P$, $A$ and $B$ are collinear exactly when $\measuredangle(PA, PB) \equiv 0$, and exactly when $\measuredangle(PA, \ell) \equiv \measuredangle(PB, \ell)$. In particular, for a point $X \ne P$, they are collinear exactly when $\measuredangle APX \equiv \measuredangle BPX$.
:::

::: proof
By (i) and (ii), $\measuredangle(PA, \ell) - \measuredangle(PB, \ell) \equiv \measuredangle(PA, PB)$. By (iii) this is 0 exactly when the lines $PA$ and $PB$ are parallel or equal. They share the point $P$, so this happens exactly when they are equal, that is, when $B$ is on the line $PA$.
:::

## Directed angles and ordinary angles

To compare $\measuredangle ABC$ with $\angle ABC$ we need the sense in which three points run (@fig:dan-abc).

::: definition def:dan-orientation (Orientation) {lean="none: G24 writes no Lean; the orientation is the sign of a determinant of coordinates"}
Let $A$, $B$ and $C$ be points that are not collinear, and let $p$, $q$, $u$ and $v$ be as in @prop:cop-triangle-area. The points $A$, $B$, $C$ run *counterclockwise* when $pv - qu > 0$, and *clockwise* when $pv - qu < 0$.
:::

The number $pv - qu$ is not 0, because a triangle has a positive area. It keeps its value when we turn the axes as in @lem:dan-direction (b): the new coordinates $(p', q')$ are $(p\cos\varphi + q\sin\varphi, -p\sin\varphi + q\cos\varphi)$, the same holds for $(u', v')$, and $p'v' - q'u' = (pv - qu)(\cos^2\varphi + \sin^2\varphi) = pv - qu$.

::: lemma lem:dan-orientation (Facts on orientation) {lean="none: G24 writes no Lean; the facts are computations with the sign of pv minus qu"}
Let $A$, $B$ and $C$ be points that are not collinear.

(a) The points $B$, $C$, $A$ run in the same sense as $A$, $B$, $C$, and the points $B$, $A$, $C$ run in the other sense.

(b) Two points $X$ and $Y$ off the line $AB$ are on the same side of it exactly when $A$, $B$, $X$ and $A$, $B$, $Y$ run in the same sense.
:::

::: proof
Write $[U, V] = U_x V_y - U_y V_x$ for two vectors $U$ and $V$. Then $pv - qu = [B - A, C - A]$. This bracket changes sign when $U$ and $V$ change places, and $[U, V + tU] = [U, V]$.

(a) $[C - B, A - B] = [(C - A) - (B - A), -(B - A)] = [B - A, C - A]$, and $[A - B, C - B] = [-(B - A), (C - A) - (B - A)] = -[B - A, C - A]$.

(b) Put $f(P) = [B - A, P - A]$. Then $f(P) = 0$ exactly when $P$ is on the line $AB$, and $f(X + t(Y - X)) = (1 - t)f(X) + tf(Y)$. If $f(X)$ and $f(Y)$ have the same sign, $f$ is not 0 on the segment $XY$, so the segment does not meet $AB$. Then $X$ and $Y$ are on the same side by Axiom 3 (b) of @def:prf-axiom-plane. If the signs differ, $f$ is 0 at $t = f(X)/(f(X) - f(Y))$, which lies between 0 and 1, so the segment meets $AB$ and the sides differ by Axiom 3 (a).
:::

::: figure fig:dan-abc {fig=g24-dan-abc width=0.85}
The two senses of three points. In (a) the points $A$, $B$, $C$ run clockwise, and $\measuredangle ABC \equiv \angle ABC$. In (b) they run counterclockwise, and $\measuredangle ABC \equiv -\angle ABC$.
:::

::: proposition prop:dan-signed (Directed angle and ordinary angle) {lean="none: G24 writes no Lean; the proof compares the dot product and the determinant of two vectors"}
Let $A$, $B$ and $C$ be points that are not collinear. If they run clockwise, then $\measuredangle ABC \equiv \angle ABC$. If they run counterclockwise, then $\measuredangle ABC \equiv -\angle ABC$.
:::

::: proof
By @prop:uci-point there are angles $a$ and $c$ with $A - B = \lvert BA \rvert P(a)$ and $C - B = \lvert BC \rvert P(c)$, and by @lem:dan-direction (a), $\measuredangle ABC \equiv c - a$. Let $\gamma$ be the angle in $[0^\circ, 360^\circ)$ coterminal with $c - a$. By @thm:afm-addition,
$$ (A - B) \cdot (C - B) = \lvert BA \rvert \lvert BC \rvert \cos\gamma, \qquad [A - B, C - B] = \lvert BA \rvert \lvert BC \rvert \sin\gamma . $$
The bracket is $-[B - A, C - A]$ by (a) of @lem:dan-orientation, so it is not 0, and $\gamma \ne 0^\circ, 180^\circ$. By @thm:dot-cosine the dot product is also $\lvert BA \rvert \lvert BC \rvert \cos\angle ABC$.

If $0^\circ < \gamma < 180^\circ$, then $\sin\gamma > 0$, so $[B - A, C - A] < 0$ and the points run clockwise. Both $\gamma$ and $\angle ABC$ lie between $0^\circ$ and $180^\circ$ and have the same cosine, so $\angle ABC = \gamma \equiv \measuredangle ABC$ by @prop:law-cosine-fixes. If $180^\circ < \gamma < 360^\circ$, then $\sin\gamma < 0$ and the points run counterclockwise. Now $\cos(360^\circ - \gamma) = \cos\gamma$ by @thm:uci-symmetry (a), so $\angle ABC = 360^\circ - \gamma \equiv -\measuredangle ABC$.
:::

Why does clockwise go with the plus sign? Stand at $B$. When $A$, $B$, $C$ run clockwise, the shorter turn from the ray $BA$ to the ray $BC$ is counterclockwise, so it counts as positive.

## A triangle, an isosceles triangle, a reflection

::: proposition prop:dan-triangle-sum (The sum in a triangle) {lean="none: G24 writes no Lean; the sum follows from the laws (ii) and (iii)"}
For three different points $A$, $B$ and $C$,
$$ \measuredangle ABC + \measuredangle BCA + \measuredangle CAB \equiv 0 . $$
:::

::: proof
The sum is $\measuredangle(AB, BC) + \measuredangle(BC, CA) + \measuredangle(CA, AB)$, which is $\measuredangle(AB, AB) \equiv 0$ by (ii) twice and (iii).
:::

::: proposition prop:dan-isosceles (Isosceles triangles) {lean="none: G24 writes no Lean; the proposition combines the signed angle with the school test"}
Let $A$, $B$ and $C$ be points that are not collinear. Then $\lvert AB \rvert = \lvert AC \rvert$ exactly when $\measuredangle ABC \equiv \measuredangle BCA$.
:::

::: proof
The triples $A, B, C$ and $B, C, A$ run in the same sense (@lem:dan-orientation (a)). So @prop:dan-signed gives $\measuredangle ABC \equiv s\angle B$ and $\measuredangle BCA \equiv s\angle C$ with the same sign $s = \pm 1$. The difference $\angle B - \angle C$ lies strictly between $-180^\circ$ and $180^\circ$, so it is $\equiv 0$ exactly when $\angle B = \angle C$. By @cor:iso-iff, this happens exactly when $\lvert AB \rvert = \lvert AC \rvert$.
:::

::: proposition prop:dan-reflection (A reflection changes the sign) {lean="none: G24 writes no Lean; the proof is a computation in axes along the mirror"}
Let $\sigma$ be the reflection in a line $s$ with the angle of inclination $\lambda$.

(a) The image of a line with the angle of inclination $\theta$ has the angle of inclination $\equiv 2\lambda - \theta$.

(b) For all lines $\ell$ and $m$, $\measuredangle(\sigma(\ell), \sigma(m)) \equiv -\measuredangle(\ell, m)$.
:::

::: proof
(a) Put the origin on $s$ and turn the axes through $\lambda$, so that $s$ is the new $x$-axis. By the proof of @lem:dan-direction (b), the line now has the angle of inclination $\equiv \theta - \lambda$. By @def:mov-flip, $\sigma$ maps $(x, y)$ to $(x, -y)$ in these axes, so it maps the points $Q + tP(\theta - \lambda)$ to the points $\sigma(Q) + tP(\lambda - \theta)$, by @thm:uci-symmetry (a). The image has the angle of inclination $\equiv \lambda - \theta$ in the new axes, and $\equiv 2\lambda - \theta$ in the old ones.

(b) If $\ell$ and $m$ have the angles $\alpha$ and $\beta$, then (a) gives $(2\lambda - \beta) - (2\lambda - \alpha) = -(\beta - \alpha)$.
:::

The two bisectors of an angle show what directed angles cannot do.

::: pitfall pit:dan-order (Both bisectors look alike)
Let $d$ be the bisector of the angle $\angle BAC$, and let $e$ be the line through $A$ perpendicular to $d$. A point $D \ne A$ of $d$ inside the angle is on the side of $AB$ where $C$ is and on the side of $AC$ where $B$ is. By @lem:dan-orientation, the triples $B, A, D$ and $D, A, C$ run in the same sense, so $\measuredangle(AB, d) \equiv \measuredangle(d, AC)$ by @prop:dan-signed. Add $90^\circ$ to both sides: $\measuredangle(AB, e) \equiv \measuredangle(e, AC)$ as well. The equation $\measuredangle(AB, \ell) \equiv \measuredangle(\ell, AC)$ says $2\lambda \equiv \beta + \gamma$ for the angles of inclination, and among the lines through $A$ it has exactly these two solutions. So an equation of directed angles never tells the inner bisector from the outer one. When a problem needs the inner bisector, add an argument about sides.
:::

## The angle at the orthocentre

::: example ex:dan-orthocentre (The orthocentre in every triangle)
Let $ABC$ be a triangle with no right angle, and let $H$ be its orthocentre. Prove that $\measuredangle BHC \equiv \measuredangle CAB$. Deduce that $\angle BHC = 180^\circ - \angle A$ when the angles at $B$ and $C$ are acute, and $\angle BHC = \angle A$ when one of them is obtuse.
:::

The lines $HB$ and $HC$ are the altitudes, and each altitude is perpendicular to a side. Law (iv) turns each right angle into $90^\circ$, and law (ii) walks from one altitude to the other through the two sides at $A$. For the ordinary angles we need only the side of $BC$ on which $H$ lies.

::: proof
Let $h_b$ and $h_c$ be the altitudes from $B$ and $C$. If $H = B$, then $B$ is on $h_c$, so $AB \perp BC$, a right angle at $B$. So $H \ne B$, and in the same way $H \ne C$, and $HB = h_b$, $HC = h_c$. By (ii) and (iv),
$$ \measuredangle BHC = \measuredangle(h_b, h_c) \equiv \measuredangle(h_b, CA) + \measuredangle(CA, AB) + \measuredangle(AB, h_c) \equiv 90^\circ + \measuredangle CAB + 90^\circ \equiv \measuredangle CAB . $$
Now take axes with the foot $D$ of the altitude from $A$ at the origin and $BC$ on the $x$-axis. Then $A = (0, a)$ with $a > 0$, $B = (b, 0)$ and $C = (c, 0)$. The altitude from $B$ is perpendicular to $C - A = (c, -a)$, and it meets $x = 0$ at $H = (0, -bc/a)$. By @lem:dan-foot, $b \ne 0 \ne c$, and $D$ is between $B$ and $C$ exactly when the angles at $B$ and $C$ are acute. In that case $bc < 0$, and $H$ is on the side of $BC$ where $A$ is. If one of the two angles is obtuse, then $bc > 0$, and $H$ is on the other side.

By @lem:dan-orientation, $C, A, B$ runs in the same sense as $A, B, C$ and in the sense opposite to $B, A, C$. In the first case $B, H, C$ runs in the sense of $B, A, C$, so @prop:dan-signed turns the equation into $s\angle BHC \equiv -s\angle A$ with $s = \pm 1$. Both angles lie between $0^\circ$ and $180^\circ$, so $\angle BHC + \angle A = 180^\circ$. In the second case the senses agree, the equation becomes $\angle BHC \equiv \angle A$, and the angles are equal.
:::

::: check chk:dan-lines
1. The line $\ell$ has the angle of inclination $150^\circ$, and $m$ has $40^\circ$. Find $\measuredangle(\ell, m)$ and $\measuredangle(m, \ell)$ in $[0^\circ, 180^\circ)$.
2. The points $A$, $B$, $C$ run counterclockwise, and $\angle ABC = 35^\circ$. Find $\measuredangle ABC$ and $\measuredangle CBA$ in $[0^\circ, 180^\circ)$.
3. Does $\measuredangle(\ell, m) \equiv 90^\circ$ say the same as $\measuredangle(m, \ell) \equiv 90^\circ$?
:::
