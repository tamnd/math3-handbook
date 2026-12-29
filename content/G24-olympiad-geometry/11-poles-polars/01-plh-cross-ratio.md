---
title: The cross ratio
---

Project the points of a line $\ell$ from a point $P$ onto a second line $m$: each point $X$ of $\ell$ goes to the point where $PX$ meets $m$. Lengths and ratios change under this map, but a quotient of two ratios stays. This quotient is the tool of the whole chapter.

## Four points on a line

We give the line a direction, so that each segment $AB$ of it has a directed length $\overline{AB}$ (@def:rax-directed-length).

::: definition def:plh-cross-ratio (Cross ratio of four points) {lean="none: G24 writes no Lean; the definition is a quotient of directed lengths"}
Let $A$, $B$, $C$, $D$ be points of a line, with $C \ne B$ and $D \ne A$. Their *cross ratio* is
$$ (A, B; C, D) = \frac{\overline{AC} \cdot \overline{BD}}{\overline{BC} \cdot \overline{AD}} . $$ {#eq:plh-cross-ratio}
One of the four letters may be replaced by the sign $\infty$, the *point at infinity* of the line. Then we leave out the two factors that contain $\infty$:
$$ (\infty, B; C, D) = \frac{\overline{BD}}{\overline{BC}}, \quad (A, \infty; C, D) = \frac{\overline{AC}}{\overline{AD}}, \quad (A, B; \infty, D) = \frac{\overline{BD}}{\overline{AD}}, \quad (A, B; C, \infty) = \frac{\overline{AC}}{\overline{BC}} . $$
:::

When we turn the direction of the line around, all four directed lengths change their sign, and the value stays the same. When also $D \ne B$, the cross ratio is the quotient $r(C)/r(D)$ of the two ratios $r(X) = \overline{AX}/\overline{XB}$ of @prop:rax-signed-ratio. In a coordinate $x$ on the line, $\overline{XY} = y - x$.

The sign $\infty$ is not a point of the plane, only a way of speaking. The rule comes from a limit. Fix $A$, $B$, $C$ and let $D$ move far away on the line, in either direction. Then $\overline{BD}/\overline{AD} = 1 + \overline{BA}/\overline{AD}$ tends to $1$, so $(A, B; C, D)$ tends to $\overline{AC}/\overline{BC} = (A, B; C, \infty)$. The other three places are the same.

Three changes of the order keep the cross ratio:
$$ (A, B; C, D) = (B, A; D, C) = (C, D; A, B) = (D, C; B, A) . $$ {#eq:plh-swaps}
Each one only moves the factors of @eq:plh-cross-ratio, and it changes the sign of all of them or of none. So they hold also with $\infty$, and they bring $\infty$ into any place we like. For four different points, a change of $C$ and $D$ gives the inverse value: $(A, B; D, C) = 1/(A, B; C, D)$.

## Four lines through a point

Let four lines through a point $P$ meet a line $m$ at $A$, $B$, $C$, $D$. We want a number, computed from the lines only, that gives $(A, B; C, D)$ for every such $m$. It is a quotient of sines.

::: definition def:plh-pencil (Cross ratio of four lines) {lean="none: G24 writes no Lean; the definition is a quotient of sines of angles of inclination"}
Let $a$, $b$, $c$, $d$ be lines through one point $P$, with $c \ne b$ and $d \ne a$, and let $\alpha$, $\beta$, $\gamma$, $\delta$ be their angles of inclination (@def:uci-inclination). Their cross ratio is
$$ (a, b; c, d) = \frac{\sin(\gamma - \alpha) \sin(\delta - \beta)}{\sin(\gamma - \beta) \sin(\delta - \alpha)} . $$ {#eq:plh-pencil}
For points $A$, $B$, $C$, $D$ different from $P$ we write $P(A, B; C, D)$ for $(PA, PB; PC, PD)$. The map from the points of one line to the points of another line, along the lines through $P$, is a *perspectivity* with centre $P$. The point $P$ lies on neither line. If the line through $P$ and a point is parallel to the other line, the image of this point is $\infty$.
:::

The angles of inclination lie in $[0^\circ, 180^\circ)$, so $c \ne b$ and $d \ne a$ make the denominator nonzero. If we replace $\gamma$ by $\gamma + 180^\circ$, the two sines with $\gamma$ change their sign, and the quotient stays. So for each line we may use any angle $\theta$ such that the line has the direction $(\cos\theta, \sin\theta)$ (@lem:dan-direction (a)).

Choose real numbers $x$, $y$, $z$ with $x \equiv \measuredangle(a, b)$, $y \equiv \measuredangle(a, c)$ and $z \equiv \measuredangle(a, d)$. We may use $\alpha$, $\alpha + x$, $\alpha + y$, $\alpha + z$ as the four angles, and @eq:plh-pencil becomes
$$ (a, b; c, d) = \frac{\sin y \, \sin(z - x)}{\sin(y - x) \, \sin z} . $$ {#eq:plh-pencil-angles}
Each of $x$, $y$, $z$ appears once in the numerator and once in the denominator, so a change by $180^\circ$ does not change the value. By @lem:dan-direction (b) the value stays when we move the origin or turn the axes.

::: theorem thm:plh-perspectivity (A perspectivity keeps the cross ratio) {lean="none: G24 writes no Lean; the proof is a computation with cotangents"}
Let $a$, $b$, $c$, $d$ be four different lines through a point $P$, and let $m$ be a line that does not pass through $P$.

(a) If $m$ meets $a$, $b$, $c$, $d$ at $A$, $B$, $C$, $D$, then $(A, B; C, D) = (a, b; c, d)$.

(b) At most one of the four lines is parallel to $m$. If one is, then $m$ meets the other three, and (a) holds with $\infty$ in the place of the parallel line.
:::

@fig:plh-pencil shows four lines through $P$ and two lines that cut them.

::: figure fig:plh-pencil {fig=g24-plh-pencil width=0.75}
Lines $a$, $b$, $c$, $d$ through $P$ meet $m$ at $A$, $B$, $C$, $D$ and $m'$ at $A'$, $B'$, $C'$, $D'$. Both sets of points have the cross ratio of the lines.
:::

::: proof
Through $P$ there is only one line parallel to $m$, so at most one of the four is parallel to $m$. Both sides of (a) keep their values when we move the origin or turn the axes. So we may take $m$ as the $x$-axis, with its direction as the direction of the line. Then $P = (p, q)$ with $q \ne 0$, because $P$ is not on $m$.

A line through $P$ with the angle of inclination $\theta \ne 0^\circ$ consists of the points $P + t(\cos\theta, \sin\theta)$ (@lem:dan-direction (a)). It meets the $x$-axis where $q + t \sin\theta = 0$, that is at the point with the coordinate $p - q \cot\theta$. So the addition formula for the sine gives
$$ \overline{AC} = q(\cot\alpha - \cot\gamma) = \frac{q \sin(\gamma - \alpha)}{\sin\alpha \sin\gamma} , $$
and in the same way for the other three directed lengths of @eq:plh-cross-ratio. In the quotient the factors $q$, $\sin\alpha$, $\sin\beta$, $\sin\gamma$ and $\sin\delta$ cancel, and what is left is @eq:plh-pencil. This proves (a).

For (b), the equations @eq:plh-swaps hold for lines too, with the same proof. So we may take $d$ as the line parallel to $m$, that is $\delta = 0^\circ$. The formula above gives
$$ (A, B; C, \infty) = \frac{\overline{AC}}{\overline{BC}} = \frac{\sin(\gamma - \alpha) \sin\beta}{\sin\alpha \sin(\gamma - \beta)} , $$
and this is @eq:plh-pencil with $\delta = 0^\circ$.
:::

So two lines $m$ and $m'$ that cut the four lines give $(A, B; C, D) = (A', B'; C', D')$, as in @fig:plh-pencil. By (b) this holds also when one of the points on $m$ or on $m'$ is $\infty$.

## Four points on a circle

Let $A$, $B$, $C$, $D$ lie on a circle $\Gamma$, and let $P$ be a fifth point of $\Gamma$. When $P$ moves on $\Gamma$, the angles between the lines $PA$, $PB$, $PC$, $PD$ do not change. So their cross ratio belongs to the four points.

::: proposition prop:plh-circle (The cross ratio on a circle) {lean="none: G24 writes no Lean; the proof uses the inscribed angle theorem with directed angles"}
Let $A$, $B$, $C$, $D$ be four different points of a circle $\Gamma$. For a point $P$ of $\Gamma$ and a point $X$ of $\Gamma$, let $p_X$ be the line $PX$ if $X \ne P$, and the tangent to $\Gamma$ at $P$ if $X = P$.

(a) The four lines $p_A$, $p_B$, $p_C$, $p_D$ are different, and their cross ratio is the same for each point $P$ of $\Gamma$. This number is the cross ratio $(A, B; C, D)_\Gamma$ of the four points on $\Gamma$.

(b) $\lvert (A, B; C, D)_\Gamma \rvert = \dfrac{\lvert AC \rvert \lvert BD \rvert}{\lvert BC \rvert \lvert AD \rvert}$.

(c) $(A, B; C, D)_\Gamma < 0$ exactly when $A$ and $B$ separate $C$ and $D$.
:::

For $P = A$ the line $p_A$ is the tangent $t_A$ at $A$, and $(A, B; C, D)_\Gamma = (t_A, AB; AC, AD)$. @fig:plh-circle shows this case and a point $P$ that is not one of the four.

::: figure fig:plh-circle {fig=g24-plh-circle width=0.7}
Four points of a circle, seen from a point $P$ of the circle (grey) and from $A$ (coloured), where the tangent $t_A$ takes the place of the line to $A$. Both sets of lines have the same cross ratio.
:::

::: proof
(a) Let $X \ne Y$ be two of the four points. If $P$ is neither of them, then $p_X \ne p_Y$, because a line meets $\Gamma$ at most twice (@cor:cir-line-twice). If $P = X$, then $p_X$ is the tangent, which meets $\Gamma$ only at $P$ (@def:cir-tangent), and $p_Y$ passes through $Y \ne P$. So the four lines are different.

Fix a point $P_0$ of $\Gamma$ that is not one of the four points. We show that $\measuredangle(p_X, p_Y) \equiv \measuredangle X P_0 Y$ for every point $P$ of $\Gamma$ and all $X \ne Y$ among $A$, $B$, $C$, $D$. If $P \notin \{X, Y\}$, the points $P$ and $P_0$ are not on the line $XY$, and @thm:dan-concyclic gives $\measuredangle XPY \equiv \measuredangle XP_0Y$. If $P = X$, the points $X$, $Y$, $P_0$ are different, and @prop:dan-tangent gives $\measuredangle(t_X, XY) \equiv \measuredangle XP_0Y$. If $P = Y$, the same proposition gives $\measuredangle(t_Y, YX) \equiv \measuredangle YP_0X$. Both sides change their sign when we change the order of the two lines (@def:dan-directed-angle), so $\measuredangle(YX, t_Y) \equiv \measuredangle XP_0Y$.

So the three directed angles from $p_A$ to $p_B$, $p_C$, $p_D$ are the same at $P$ as at $P_0$. By @eq:plh-pencil-angles the cross ratio is the same too.

(b) Take $P$ different from the four points. By @eq:plh-pencil-angles and (a), each sine in the cross ratio is the sine of a directed angle $\measuredangle XPY$. By @prop:dan-signed this angle is $\pm \angle XPY$ modulo $180^\circ$, so the sine is $\pm \sin \angle XPY$. The triangle $XPY$ has the circumcircle $\Gamma$, with the radius $R$. By @thm:law-sines-circle, $\lvert XY \rvert = 2R \sin\angle XPY$. Put this into the four sines, and the factors $2R$ cancel.

(c) The lines through $C$ and through $D$ that are parallel to $AB$ meet $\Gamma$ in at most four points. Choose $P$ on $\Gamma$ different from these points and from $A$, $B$, $C$, $D$. Then $PC$ and $PD$ meet the line $AB$, at $C'$ and $D'$. By @thm:plh-perspectivity, $(A, B; C, D)_\Gamma = (A, B; C', D')$. The point $C'$ is not $A$, since otherwise the line $PA$ would contain $C$, a third point of $\Gamma$. In the same way $C' \ne B$, $D' \ne A$ and $D' \ne B$. So the value is $r(C')/r(D')$, and $r(X) > 0$ exactly when $X$ lies between $A$ and $B$ (@prop:rax-signed-ratio).

By @prop:rax-power, $\overline{C'A} \cdot \overline{C'B} = \overline{C'P} \cdot \overline{C'C}$, since both are the power of $C'$. By @lem:rax-directed-rules (d), $C'$ lies between $A$ and $B$ exactly when it lies between $P$ and $C$. This holds exactly when $P$ and $C$ lie on opposite sides of the line $AB$. The same holds for $D'$ and $D$.

So the value is negative exactly when $C$ and $D$ lie on opposite sides of $AB$. By the test with sides in @sec:lgt-ptolemy, this means that $A$ and $B$ separate $C$ and $D$.
:::

For a square $ABCD$ in a circle, $A$ and $C$ separate $B$ and $D$, and the four sides are equal. So $(A, C; B, D)_\Gamma = -1$.

## Three points and a value fix the fourth

Many proofs in this chapter show that two points are equal because they have the same cross ratio with the same three points. The next lemma makes this valid.

::: lemma lem:plh-fourth-point (Three points and a value fix the fourth) {lean="none: G24 writes no Lean; the lemma solves a linear equation for a point of a line"}
(a) Let $A$, $B$, $C$ be three different points of a line $\ell$, and let $\lambda = \overline{AC}/\overline{BC} = (A, B; C, \infty)$. For each real $k \ne \lambda$ there is exactly one point $D \ne A$ of $\ell$ with $(A, B; C, D) = k$. No point $D$ gives the value $\lambda$. The point $D$ is different from $A$, $B$, $C$ exactly when $k \notin \{0, 1, \lambda\}$.

(b) Let $a$, $b$, $c$ be three different lines through a point $P$. For each real $k$ there is exactly one line $d \ne a$ through $P$ with $(a, b; c, d) = k$. It is different from $b$ and $c$ exactly when $k \notin \{0, 1\}$.

(c) Let $A$, $B$, $C$ be three different points of a circle $\Gamma$. For each real $k \notin \{0, 1\}$ there is exactly one point $D$ of $\Gamma$, different from $A$, $B$, $C$, with $(A, B; C, D)_\Gamma = k$. No such point $D$ gives the value $0$ or $1$.

In each case, two points or two lines with the same cross ratio with the same three are equal.
:::

::: proof
(a) If $D = B$, the value is $0$. For $D \ne B$, the value is $r(C)/r(D)$, and $r(C) \ne 0$ because $C \ne A$. So we need $r(D) = r(C)/k$, with $k \ne 0$. By @prop:rax-signed-ratio, the map $r$ takes each value except $-1$, each value once. So there is exactly one such $D$, unless $r(C)/k = -1$, that is $k = -r(C) = \overline{AC}/\overline{BC} = \lambda$. The value $1$ belongs to $D = C$, and $D \ne A$ always.

(b) Let $m$ be a line parallel to $a$ that does not pass through $P$. It is not parallel to $b$ or $c$, so it meets them at $B$ and $C$, and $B \ne C$. Each line $d \ne a$ through $P$ meets $m$ at one point $D$, and each point of $m$ is on one such line. If $d$ is not $b$ or $c$, then $(a, b; c, d) = (\infty, B; C, D) = \overline{BD}/\overline{BC}$ by @thm:plh-perspectivity (b). For $d = b$ and $d = c$, @eq:plh-pencil gives $0$ and $1$, and $\overline{BD}/\overline{BC}$ has the same values. For each $k$ there is exactly one point $D$ of $m$ with $\overline{BD} = k \, \overline{BC}$. The value $0$ belongs to $D = B$ and the value $1$ to $D = C$.

(c) Let $t_A$ be the tangent at $A$, so that $(A, B; C, D)_\Gamma = (t_A, AB; AC, AD)$ for each fourth point $D$. By (b) there is exactly one line $d \ne t_A$ through $A$ with $(t_A, AB; AC, d) = k$, and $d$ is not $AB$ or $AC$. By @thm:cir-tangent-radius (b), each tangent at $A$ is perpendicular to $OA$, where $O$ is the centre. So $t_A$ is the only tangent at $A$, and $d$ is not a tangent, and it meets $\Gamma$ at a second point $D$ (@def:cir-tangent). This point $D$ is not $B$ or $C$, and it has the value $k$. Each other point $D'$ with the value $k$ gives a line $AD'$ with the same cross ratio, so $AD' = d$ and $D' = D$. The values $0$ and $1$ belong only to the lines $AB$ and $AC$.
:::

The excluded value $\lambda$ in (a) belongs to $\infty$. So with $\infty$ allowed, each value except $0$ and $1$ gives one new fourth point, also on a line.

::: check chk:plh-cross-ratio

1. The points $A$, $B$, $C$, $D$ have the coordinates $0$, $1$, $2$, $3$ on a line. Compute $(A, B; C, D)$ and $(A, B; D, C)$.
2. For the same $A$, $B$, $C$, which value of $(A, B; C, D)$ belongs to no point $D \ne A$?
3. Four lines through $P$ have the angles of inclination $0^\circ$, $90^\circ$, $45^\circ$ and $135^\circ$. Compute their cross ratio.
4. Four points lie on a circle in the cyclic order $A$, $B$, $C$, $D$. Which of $(A, B; C, D)_\Gamma$ and $(A, C; B, D)_\Gamma$ is negative?
:::
