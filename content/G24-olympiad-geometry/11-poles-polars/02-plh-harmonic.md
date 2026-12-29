---
title: Harmonic points
---

Let $P$ be a point off a line $AB$, with $\lvert PA \rvert = 2 \lvert PB \rvert$. The bisector of the angle $APB$ meets the segment $AB$ at a point $C$ with $\lvert AC \rvert = 2 \lvert CB \rvert$, by the bisector theorem (@thm:smr-angle-bisector). The other bisector, perpendicular to the first, meets the line $AB$ outside the segment, at a point $D$ with $\lvert AD \rvert = 2 \lvert DB \rvert$, as @prop:plh-bisectors will show. So $(A, B; C, D) = 2/(-2) = -1$. This value appears in so many figures that it has a name.

## The value minus one

::: definition def:plh-harmonic (Harmonic points) {lean="none: G24 writes no Lean; the definition is the value minus one of the cross ratio"}
Four points $A$, $B$, $C$, $D$ of a line, one of which may be $\infty$, are *harmonic* when $(A, B; C, D) = -1$. Then $D$ is the *harmonic conjugate* of $C$ with respect to $A$ and $B$. In the same way four lines through a point are harmonic when $(a, b; c, d) = -1$, and four points of a circle $\Gamma$ are harmonic when $(A, B; C, D)_\Gamma = -1$.
:::

A change of $C$ and $D$ turns $k$ into $1/k$, the swaps of @eq:plh-swaps keep $k$, and $-1$ is its own inverse. So harmonic is a relation between the pairs $\{A, B\}$ and $\{C, D\}$, in any order. Four harmonic points are four different points, since $C = A$ or $D = B$ gives the value $0$, and $A = B$ or $C = D$ gives $1$. If $A$ and $B$ are points, the negative value shows that exactly one of $C$ and $D$ lies between $A$ and $B$.

For the midpoint $M$ of $AB$, $(A, B; M, \infty) = \overline{AM}/\overline{BM} = -1$. Let $C$ be a point of the line with $C \notin \{A, B\}$. By @lem:plh-fourth-point (a), $C$ has exactly one harmonic conjugate $D$ on the line, unless $-1$ is the excluded value $\overline{AC}/\overline{BC}$, that is unless $C = M$. So the conjugate of the midpoint is $\infty$.

::: proposition prop:plh-midpoint (Harmonic points from the midpoint) {lean="none: G24 writes no Lean; the proof is a computation in one coordinate"}
Let $M$ be the midpoint of a segment $AB$, and let $C$, $D$ be points of the line $AB$ with $C \ne B$ and $D \ne A$. Then $(A, B; C, D) = -1$ exactly when
$$ \overline{MC} \cdot \overline{MD} = \lvert MA \rvert^2 . $$ {#eq:plh-midpoint}
In this case $C$ and $D$ are inverse points in the circle with the diameter $AB$, and this circle is orthogonal to each circle through $C$ and $D$.
:::

::: proof
Take a coordinate on the line with $M = 0$, $A = -s$ and $B = s$, where $s = \lvert MA \rvert > 0$. With the coordinates $c \ne s$ and $d \ne -s$ of $C$ and $D$, the condition $(A, B; C, D) = -1$ reads $(c + s)(d - s) = -(c - s)(d + s)$. Expand both sides: $cd - cs + ds - s^2 = -cd - cs + ds + s^2$. So the condition is $cd = s^2$, which is @eq:plh-midpoint.

Then $cd > 0$, so $C$ and $D$ lie on the same ray from $M$, and $\lvert MC \rvert \lvert MD \rvert = s^2$. By @def:ivc-inversion they are inverse points in the circle with the centre $M$ and the radius $s$. Let $\omega$ be a circle through $C$ and $D$. The line $CD$ meets $\omega$ at $C$ and $D$, so the power of $M$ with respect to $\omega$ is $\overline{MC} \cdot \overline{MD} = s^2$ (@prop:rax-power). By @prop:rax-orthogonal the two circles are orthogonal.
:::

## The two bisectors

The opening example holds for every triangle. In the isosceles case, $\infty$ takes the place of $D$.

::: proposition prop:plh-bisectors (The two bisectors) {lean="none: G24 writes no Lean; the proof computes the cross ratio of four lines"}
Let $P$, $A$, $B$ be points that are not collinear. Let $c$ and $d$ be the bisectors of the angle $APB$ and of its supplement, and let $c$ meet the line $AB$ at $C$.

(a) The four lines $PA$, $PB$, $c$, $d$ are harmonic.

(b) If $\lvert PA \rvert \ne \lvert PB \rvert$, then $d$ meets the line $AB$ at a point $D$, and $(A, B; C, D) = -1$.

(c) If $\lvert PA \rvert = \lvert PB \rvert$, then $d$ is parallel to $AB$, $C$ is the midpoint of $AB$, and $(A, B; C, \infty) = -1$.
:::

::: proof
(a) The lines $c$ and $d$ are perpendicular, and the reflection in each of them takes the line $PA$ to the line $PB$. Turn the axes so that $c$ has the angle of inclination $0^\circ$. Then $d$ has $90^\circ$, and $PA$ and $PB$ have angles $\alpha$ and $-\alpha$, with $\sin\alpha \ne 0$ and $\cos\alpha \ne 0$, because $PA$ is neither $c$ nor $d$. By @eq:plh-pencil,
$$ (PA, PB; c, d) = \frac{\sin(-\alpha) \sin(90^\circ + \alpha)}{\sin\alpha \sin(90^\circ - \alpha)} = \frac{-\sin\alpha \cos\alpha}{\sin\alpha \cos\alpha} = -1 . $$

(b) and (c). The line $d$ is parallel to $AB$ exactly when $c$ is perpendicular to $AB$. The reflection in $c$ takes the ray $PA$ to the ray $PB$. If $\lvert PA \rvert = \lvert PB \rvert$, it takes $A$ to $B$, so $c$ is the perpendicular bisector of $AB$, and it meets $AB$ at the midpoint. If $c \perp AB$, the reflection in $c$ keeps the line $AB$ and takes $PA$ to $PB$, so it takes $A$ to $B$, and $\lvert PA \rvert = \lvert PB \rvert$. Now @thm:plh-perspectivity, with the line $AB$, turns (a) into (b), or into (c) with $\infty$ for the parallel line $d$.
:::

@fig:plh-apollonius shows the two bisectors, together with a circle that the next part explains.

::: figure fig:plh-apollonius {fig=g24-plh-apollonius width=0.8}
The bisectors at $P$ meet $AB$ at $C$ and $D$, and $(A, B; C, D) = -1$. The angle $CPD$ is right, so $P$ lies on the circle with the diameter $CD$ (coloured). Its centre $N$ lies on $AB$.
:::

The proof of (a) links a right angle, a bisector and the value $-1$. Any two of them give the third.

::: proposition prop:plh-right-angle (The right angle and the bisector) {lean="none: G24 writes no Lean; the proof solves equations in sines"}
Let $A$, $B$, $C$, $D$ be four different points of a line $\ell$, and let $P$ be a point off $\ell$. Of the three statements

(i) $(A, B; C, D) = -1$,

(ii) $PC \perp PD$,

(iii) the line $PC$ bisects one of the two angles between the lines $PA$ and $PB$,

any two imply the third.
:::

::: proof
The four lines through $P$ are different, and $(A, B; C, D) = P(A, B; C, D)$ by @thm:plh-perspectivity. Turn the axes so that $PC$ has the angle $0^\circ$, and let $\alpha$, $\beta$, $\delta$ be angles of $PA$, $PB$, $PD$. Then $\sin\alpha \ne 0$ and $\sin\beta \ne 0$, and @eq:plh-pencil gives
$$ P(A, B; C, D) = \frac{\sin\alpha \, \sin(\delta - \beta)}{\sin\beta \, \sin(\delta - \alpha)} . $$
Statement (ii) says $\delta \equiv 90^\circ$, and (iii) says $\beta \equiv -\alpha$, both modulo $180^\circ$.

From (ii) and (iii) the value is $-1$, as in @prop:plh-bisectors (a). From (i) and (ii) the value is $\sin\alpha \cos\beta/(\sin\beta \cos\alpha) = -1$, so $\tan\beta = -\tan\alpha$. The tangent has the period $180^\circ$ and takes each value once in a period, so $\beta \equiv -\alpha$. From (i) and (iii), with $\beta = -\alpha$, the value is $-\sin(\delta + \alpha)/\sin(\delta - \alpha) = -1$. So $\sin(\delta + \alpha) - \sin(\delta - \alpha) = 2 \cos\delta \sin\alpha = 0$, and $\cos\delta = 0$ because $\sin\alpha \ne 0$.
:::

## The circle of Apollonius

Fix $A \ne B$ and $k > 0$. Which points $X$ have $\lvert XA \rvert = k \lvert XB \rvert$? For $k = 1$ they fill the perpendicular bisector of $AB$. For $k \ne 1$ the right angle between the bisectors at $X$ puts $X$ on a circle.

::: definition def:plh-apollonius (Circle of Apollonius) {lean="none: G24 writes no Lean; the definition names the circle on a diameter of harmonic points"}
Let $A \ne B$ be points and let $k > 0$ with $k \ne 1$. Let $C$ and $D$ be the points of the line $AB$ with
$$ \frac{\overline{AC}}{\overline{CB}} = k , \qquad \frac{\overline{AD}}{\overline{DB}} = -k . $$
The circle with the diameter $CD$ is the **circle of Apollonius** of $A$ and $B$ with the ratio $k$.
:::

The two points exist and are different, by @prop:rax-signed-ratio, because $k \ne -1$, $-k \ne -1$ and $k \ne -k$. Their cross ratio is $(A, B; C, D) = k/(-k) = -1$.

::: proposition prop:plh-apollonius (The circle of Apollonius) {lean="none: G24 writes no Lean; the proof uses the bisectors, the right angle and the inversion"}
Let $A \ne B$, let $k > 0$ with $k \ne 1$, and let $\omega$ be the circle of Apollonius of $A$ and $B$ with the ratio $k$.

(a) A point $X$ lies on $\omega$ exactly when $\lvert XA \rvert = k \lvert XB \rvert$.

(b) The centre $N$ of $\omega$ lies on the line $AB$, with $\overline{AN} = \dfrac{k^2}{k^2 - 1} \, \overline{AB}$, and the radius is $\rho = \dfrac{k \lvert AB \rvert}{\lvert k^2 - 1 \rvert}$.

(c) The points $A$ and $B$ are inverse points in $\omega$.

(d) Conversely, let $A \ne B$ be inverse points in a circle $\sigma$ with the centre $S$ and the radius $r$. Then $\lvert XA \rvert / \lvert XB \rvert = \lvert SA \rvert / r$ for each point $X$ of $\sigma$, and $\sigma$ is the circle of Apollonius of $A$ and $B$ with the ratio $\lvert SA \rvert / r$.
:::

::: proof
(b) Take a coordinate on the line $AB$ with $A = 0$ and $B = b = \lvert AB \rvert$. Then $C$ and $D$ have the coordinates $c$ and $d$ with $c/(b - c) = k$ and $d/(b - d) = -k$, so $c = kb/(k + 1)$ and $d = kb/(k - 1)$. The centre is the midpoint, with the coordinate $(c + d)/2 = k^2 b/(k^2 - 1)$, and the radius is $\lvert d - c \rvert / 2 = kb/\lvert k^2 - 1 \rvert$.

(c) By @eq:plh-swaps, $(C, D; A, B) = (A, B; C, D) = -1$. By @prop:plh-midpoint, with the pair $C$, $D$ and its midpoint $N$, the points $A$ and $B$ are inverse points in the circle with the diameter $CD$, which is $\omega$.

(a), first half. Let $\lvert XA \rvert = k \lvert XB \rvert$. If $X$ lies on the line $AB$, then $\overline{AX}/\overline{XB} = \pm k$, so $X$ is $C$ or $D$ by @prop:rax-signed-ratio. Otherwise $XAB$ is a triangle. The bisector of the angle $AXB$ meets the segment $AB$ at a point $C'$ with $\lvert AC' \rvert / \lvert C'B \rvert = k$ (@thm:smr-angle-bisector). So $\overline{AC'}/\overline{C'B} = k$, and $C' = C$. Now (i) and (iii) of @prop:plh-right-angle hold, with $X$ in the place of $P$. So $XC \perp XD$, and $X$ lies on the circle with the diameter $CD$ by @cor:cir-semicircle (b).

(d) The point $A$ is not on $\sigma$, since a point of the circle of inversion is its own image and $B \ne A$. Let $X$ be a point of $\sigma$, so that $X$ is its own image. By @lem:ivc-similar (a), with $A$ and $X$,
$$ \lvert BX \rvert = \frac{r^2 \lvert AX \rvert}{\lvert SA \rvert \, \lvert SX \rvert} = \frac{r \lvert AX \rvert}{\lvert SA \rvert} . $$
So $\lvert XA \rvert / \lvert XB \rvert = \lvert SA \rvert / r$. This ratio is not $1$, since $\lvert SA \rvert \lvert SB \rvert = r^2$ and $A \ne B$ lie on one ray from $S$. By the first half of (a), each point of $\sigma$ lies on the circle of Apollonius with this ratio. Three points of $\sigma$ are not collinear (@cor:cir-line-twice), and only one circle passes through them (@prop:cir-three-points). So $\sigma$ is that circle of Apollonius.

(a), second half. Let $X$ lie on $\omega$. By (c) and (d), $\lvert XA \rvert / \lvert XB \rvert$ is the same for all points $X$ of $\omega$. At $X = C$ it is $\lvert AC \rvert / \lvert CB \rvert = k$.
:::

S23 found such a circle with complex numbers in @ex:plane-apollonius. Do not confuse it with the theorem of Apollonius on a median (@thm:cop-apollonius).

## The complete quadrilateral

Four lines in general position meet in six points. Two of the six points are *opposite* when no one of the four lines passes through both of them. There are three pairs of opposite points, and the three lines through them are the diagonals.

::: theorem thm:plh-quadrilateral (The complete quadrilateral) {lean="none: G24 writes no Lean; the proof uses the theorems of Ceva and Menelaus"}
Let four lines be given, no two of them parallel and no three through one point. Name their six meeting points so that the four lines are $ADF$, $BCF$, $ABE$ and $CDE$. The diagonals are $AC$, $BD$ and $EF$.

(a) If $BD$ meets $AC$ at $X$ and $EF$ meets $AC$ at $G$, then $(A, C; X, G) = -1$.

(b) At most one of $BD$ and $EF$ is parallel to $AC$. If $BD \parallel AC$, then $G$ is the midpoint of $AC$. If $EF \parallel AC$, then $X$ is the midpoint of $AC$.

The same holds on each of the other two diagonals.
:::

@fig:plh-quadrilateral shows the four lines and the three diagonals.

::: figure fig:plh-quadrilateral {fig=g24-plh-quadrilateral width=0.8}
Four lines (black) meet in six points. The diagonal $AC$ (coloured) meets the diagonals $BD$ and $EF$ (grey) at $X$ and $G$, and $(A, C; X, G) = -1$.
:::

::: proof
The six points are different, since no three lines pass through one point. The triangle $FAC$ has the point $B$ on its side line $FC$ and the point $D$ on its side line $FA$, and neither is a vertex. Its cevians $AB$ and $CD$ meet at $E$. Put
$$ u = \frac{\overline{CB}}{\overline{BF}} \cdot \frac{\overline{FD}}{\overline{DA}} , $$
a real number with $u \ne 0$. For a point $Y$ of the line $AC$ write $r(Y) = \overline{AY}/\overline{YC}$.

By @thm:cev-menelaus (b) in the triangle $FAC$, $BD \parallel AC$ exactly when $u = 1$. If $u \ne 1$, the point $X$ of $AC$ with $r(X) = -1/u$ exists (@prop:rax-signed-ratio), and by @thm:cev-menelaus (a) the points $X$, $B$, $D$ are collinear. So $BD$ meets $AC$ at $X$.

The line $EF$ does not pass through $A$ or $C$, since $E$ lies on neither $FA$ nor $FC$. If $u \ne -1$, the point $G$ of $AC$ with $r(G) = 1/u$ exists. By @thm:cev-ceva the lines $FG$, $AB$, $CD$ pass through one point or are parallel. The last two meet at $E$, so $FG$ passes through $E$, and $EF$ meets $AC$ at $G$. If $u = -1$ and $EF$ met $AC$ at a point $G$, @thm:cev-ceva would give $r(G) = 1/u = -1$, which no point has. So $EF \parallel AC$ exactly when $u = -1$.

Now $u$ cannot be $1$ and $-1$, which proves the first part of (b). If $u \ne \pm 1$, then $(A, C; X, G) = r(X)/r(G) = -1$. If $u = 1$, then $r(G) = 1$ and $G$ is the midpoint of $AC$. If $u = -1$, then $r(X) = 1$ and $X$ is the midpoint.

For the other diagonals, rename the points. Exchange the names $A$ and $B$, and the names $C$ and $D$. The four lines keep the form of the theorem, and $BD$ takes the place of $AC$. Exchange $A$ and $F$, and $C$ and $E$, and then $EF$ takes the place of $AC$.
:::

By @thm:plh-perspectivity, the lines $FA$, $FC$, $FX$, $FG$ are harmonic too. @exr:plh-feet applies the theorem to the altitudes of a triangle.

::: check chk:plh-harmonic

1. On a line, $A = 0$, $B = 6$ and $C = 2$. Find the harmonic conjugate $D$ of $C$ with respect to $A$ and $B$, and check @eq:plh-midpoint.
2. In a triangle $PAB$, $\lvert PA \rvert = 4$, $\lvert PB \rvert = 2$ and $\lvert AB \rvert = 3$. Find $\lvert CD \rvert$, where $C$ and $D$ are the points where the two bisectors at $P$ meet the line $AB$.
3. For which points $C$ of the line $AB$ is no point of the line the harmonic conjugate of $C$ with respect to $A$ and $B$?
4. Four points $A$, $B$, $C$, $D$ of a line satisfy $\overline{MC} \cdot \overline{MD} = \lvert MA \rvert^2$, where $M$ is the midpoint of $AB$. Can $C$ and $D$ both lie between $A$ and $B$?
:::
