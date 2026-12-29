---
title: The dictionary
---

Coordinates turn a figure into equations, but a rotation in coordinates needs a sine and a cosine for each point. Complex numbers do a rotation with one product. This section translates the basic words of geometry into equations with complex numbers and their conjugates.

## Points as numbers

As in Chapter 6, the point $(x, y)$ is the complex number $x + iy$, and the small letter of a point is its number: $a$ for $A$, $z$ for $Z$. We measure angles in degrees. For an angle $\theta$ we write $e^{i\theta} = \cos\theta + i\sin\theta$. S23 uses this notation in radians (@def:moivre-exp-i-theta), and its rules (@prop:moivre-exp-rules) hold in degrees too. The distance is $\lvert AB \rvert = \lvert a - b \rvert$. The table below collects the words that need no proof: the first three are averages of vectors, and the last is @prop:polar-rotate-about.

| Figure | Number |
| --- | --- |
| the midpoint of $AB$ | $\tfrac12(a + b)$ |
| the centroid of $ABC$ | $\tfrac13(a + b + c)$ |
| $ABCD$ is a parallelogram | $a + c = b + d$, with $A$, $B$, $C$ not collinear |
| $Z$ turned about $O$ through $\theta$ counterclockwise | $o + e^{i\theta}(z - o)$ |

A number $q$ is real exactly when $q = \overline{q}$, and a number $q \ne 0$ is purely imaginary exactly when $q = -\overline{q}$ (@prop:cx-conj-rules (a) and (d)). These two tests are the reason for the conjugates in the next proposition. The proposition rests on the quotient @eq:hmt-arg of Chapter 6: for $Y \ne Z$ and $U \ne V$, each argument of $(v - u)/(z - y)$ is congruent to $\measuredangle(YZ, UV)$.

::: proposition prop:cxg-lines (Parallel, perpendicular, collinear) {lean="none: G24 writes no Lean"}
Let $A \ne B$ and $C \ne D$.

(a) The lines $AB$ and $CD$ are parallel or equal exactly when
$$ \frac{a - b}{c - d} = \frac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}} . $$

(b) The lines $AB$ and $CD$ are perpendicular exactly when
$$ \frac{a - b}{c - d} = -\frac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}} . $$

(c) A point $Z$ is on the line $AB$ exactly when
$$ \frac{z - a}{b - a} = \frac{\overline{z} - \overline{a}}{\overline{b} - \overline{a}} . $$
:::

::: proof
Put $q = (a - b)/(c - d) = (b - a)/(d - c)$. This is not 0, and $\overline{q}$ is the right side of (a) by @prop:cx-conj-rules. By @eq:hmt-arg, each argument $\theta$ of $q$ has $\measuredangle(CD, AB) \equiv \theta$.

(a) The equation says that $q$ is real, that is $\theta \equiv 0$. By @prop:dan-laws (iii), this holds exactly when the lines are parallel or equal.

(b) The equation says that $q$ is purely imaginary, that is $\theta \equiv 90^\circ$. By @prop:dan-laws (iv), this holds exactly when the lines are perpendicular.

(c) For $Z = A$ both sides are 0. For $Z \ne A$, the lines $AZ$ and $AB$ share the point $A$, so they are parallel or equal exactly when they are equal, that is when $Z$ is on $AB$. Now apply (a) to $A$, $Z$ and $A$, $B$.
:::

Each denominator in the proposition is a difference of two different points. A formula with $c - d$ in a denominator says nothing when $C = D$, and a solution must treat that case apart.

## The directed angle and the quotient

The argument of $q = (c - b)/(a - b)$ is an angle modulo $360^\circ$, while $\measuredangle ABC$ is known only modulo $180^\circ$. Part (b) below is the form that we use most: it removes the modulus and the extra $180^\circ$ in one step.

::: proposition prop:cxg-angle (The directed angle and the quotient) {lean="none: G24 writes no Lean; Mathlib has the oriented angle of two vectors in Mathlib/Geometry/Euclidean/Angle/Oriented, modulo 360 degrees"}
Let $A \ne B$ and $C \ne B$, and put $q = (c - b)/(a - b)$.

(a) Each argument $\theta$ of $q$ has $\measuredangle ABC \equiv \theta$.

(b) For each $x$ with $x \equiv \measuredangle ABC$, we have $q/\overline{q} = e^{2ix}$.

(c) Let $D \ne E$ and $F \ne E$, and put $r = (f - e)/(d - e)$. Then $\measuredangle ABC \equiv \measuredangle DEF$ exactly when $q/\overline{q} = r/\overline{r}$, that is, exactly when $q/r$ is real.

(d) Let $A$, $B$, $C$ be not collinear, and let $\theta$ be the argument of $q$ with $-180^\circ < \theta < 180^\circ$. Then $\angle ABC = \lvert\theta\rvert$. Also $\theta > 0$ when $A$, $B$, $C$ run clockwise, and $\theta < 0$ when they run counterclockwise.
:::

::: proof
(a) This is @eq:hmt-arg for the lines $BA$ and $BC$.

(b) Write $q = \lvert q \rvert e^{i\theta}$. Then $\overline{q} = \lvert q \rvert e^{-i\theta}$, and $q/\overline{q} = e^{2i\theta}$ by @prop:polar-quotient. By (a), $x - \theta$ is a multiple of $180^\circ$, so $2x - 2\theta$ is a multiple of $360^\circ$, and $e^{2ix} = e^{2i\theta}$.

(c) Let $x \equiv \measuredangle ABC$ and $y \equiv \measuredangle DEF$. By (b) and @prop:polar-equal, $q/\overline{q} = r/\overline{r}$ exactly when $2x - 2y$ is a multiple of $360^\circ$, that is $x \equiv y$. The equation $q/\overline{q} = r/\overline{r}$ is $q/r = \overline{q}/\overline{r} = \overline{q/r}$, so it says that $q/r$ is real.

(d) Put $u = a - b$ and $v = c - b$, so $q = v\overline{u}/\lvert u \rvert^2$. For $u = u_1 + iu_2$ and $v = v_1 + iv_2$,
$$ v\overline{u} = (u_1 v_1 + u_2 v_2) + i(u_1 v_2 - u_2 v_1) . $$
The real part is the dot product of the vectors $\overrightarrow{BA}$ and $\overrightarrow{BC}$. So $\cos\angle ABC = \operatorname{Re} q / \lvert q \rvert = \cos\theta$, and $\angle ABC = \lvert\theta\rvert$, since both lie in $[0^\circ, 180^\circ]$. The imaginary part $u_1 v_2 - u_2 v_1$ is the number $pv - qu$ of @def:dan-orientation for the triple $B$, $A$, $C$. It is positive exactly when $B$, $A$, $C$ run counterclockwise, that is when $A$, $B$, $C$ run clockwise (@lem:dan-orientation (a)). Its sign is the sign of $\sin\theta$, and so the sign of $\theta$.
:::

Part (d) agrees with @prop:dan-signed. For $A = 1$, $B = 0$, $C = 1 + i$ we get $q = 1 + i$ and $\theta = 45^\circ$. These points run clockwise, and Chapter 1 found $\measuredangle ABC = 45^\circ$ for them. Watch the order of the letters: the turn from $BA$ to $BC$ is counterclockwise exactly when the path $A$, $B$, $C$ turns clockwise.

@fig:cxg-dictionary shows the three tests of this section. The left picture is @prop:cxg-lines, the middle one is @prop:cxg-angle, and the right one is the next theorem.

::: figure fig:cxg-dictionary {fig=g24-cxg-dictionary width=0.95}
Left: $AB \parallel CD$ makes the quotient $(a - b)/(c - d)$ real. Middle: the argument of $(c - b)/(a - b)$ is the turn from $BA$ to $BC$. Right: on a circle, $C$ and $D$ see $AB$ at equal directed angles, so the two quotients have a real ratio.
:::

## Four points on a circle

::: theorem thm:cxg-concyclic (Four points on a circle) {lean="none: G24 writes no Lean; Mathlib has the concyclic test with oriented angles in Mathlib/Geometry/Euclidean/Angle/Sphere.lean"}
Let $A$, $B$, $C$, $D$ be four different points. They lie on one circle or on one line exactly when the number
$$ k = \frac{(c - a)(d - b)}{(c - b)(d - a)} $$
is real.
:::

::: proof
We have $k = \dfrac{(a - c)/(b - c)}{(a - d)/(b - d)}$. By @prop:cxg-angle (c), applied at the vertices $C$ and $D$, the number $k$ is real exactly when $\measuredangle BCA \equiv \measuredangle BDA$.

*Case 1: $C$ and $D$ are not on the line $AB$.* By @thm:dan-concyclic, $\measuredangle ACB \equiv \measuredangle ADB$ exactly when the four points are on one circle. By @prop:dan-laws (i) this is the condition $\measuredangle BCA \equiv \measuredangle BDA$. They cannot lie on one line, since $C$ is not on $AB$.

*Case 2: $C$ is on the line $AB$.* Then $\measuredangle BCA \equiv 0$. So $k$ is real exactly when $\measuredangle BDA \equiv 0$, that is when $D$ is on $AB$ (@prop:dan-laws (iii)), and then all four points are on the line $AB$. They cannot lie on one circle, because a line meets a circle at most twice. If $D$ is on $AB$, the same argument holds with $C$ and $D$ exchanged.
:::

The name of $k$ is the cross ratio, and Chapter 11 studies it. Here we need only the test. In the theorem the four points must be different, because each factor is a difference of two of them.

::: check chk:cxg-dictionary
1. Let $a = 0$, $b = 2$, $c = 1 + i$. Compute $q = (c - b)/(a - b)$ and $\measuredangle ABC$. Do $A$, $B$, $C$ run clockwise?
2. Are the points $1$, $i$, $-1$, $1 + 2i$ on one circle?
3. Why does the test of @thm:cxg-concyclic fail for $A = C$?
:::
