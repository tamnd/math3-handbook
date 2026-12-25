---
title: Inversion in a circle
---

The reflection in a line fixes the line and swaps its two sides. Inversion does the same for a circle: it fixes the circle and swaps the inside with the outside.

::: definition def:pdh-inversion (Inversion in a circle)
Let $C$ be a circle with the centre $O$ and the radius $r$. The **inversion in a circle** $C$ maps each point $P \ne O$ to the point $P'$ on the ray from $O$ through $P$ with
$$OP \cdot OP' = r^2.$$
We write $\iota_C$, or $\iota_{a,r}$ when $C$ has the centre $a$ and the radius $r$.
:::

::: lean def:pdh-inversion
:::

A point of $C$ is fixed, a point inside $C$ goes outside, and a point near $O$ goes far away. Since $OP' \cdot OP = r^2$ as well, $\iota_C(P') = P$, so $\iota_C \circ \iota_C$ is the identity. The centre has no image. We add one point $\infty$ to the plane and put $\iota_C(O) = \infty$ and $\iota_C(\infty) = O$. Then $\iota_C$ is a bijection of $\mathbb{C} \cup \{ \infty \}$.

## The formula

In the complex plane the ray from $a$ through $z$ consists of the points $a + t(z - a)$ with $t > 0$.

::: proposition prop:pdh-inversion-complex (Inversion in complex form)
The inversion in the circle with the centre $a$ and the radius $r$ is
$$\iota_{a,r}(z) = a + \frac{r^2}{\overline{z} - \overline{a}}.$$
:::

::: proof
The image is $a + t(z - a)$ with $t > 0$ and $t |z - a|^2 = r^2$. So $t = r^2 / |z - a|^2$. By @prop:cx-conj-rules, $|z - a|^2 = (z - a)(\overline{z} - \overline{a})$, so $t(z - a) = r^2 / (\overline{z} - \overline{a})$.
:::

::: lean prop:pdh-inversion-complex
:::

For the unit circle the formula is $\iota_{0,1}(z) = 1 / \overline{z}$. The map $s(z) = a + rz$ is a similarity (@prop:ipl-complex-form), and
$$\iota_{a,r} = s \circ \iota_{0,1} \circ s^{-1},$$
since $s(1 / \overline{w})$ with $w = (z - a)/r$ is $a + r^2 / (\overline{z} - \overline{a})$.

## Circles and lines as one family

A line through $O$ goes to itself under $\iota_C$. A line that misses $O$ goes to a circle, as @fig:pdh-inversion shows. To treat lines and circles together we give them one equation.

::: definition def:pdh-generalized-circle (Generalized circle)
A **generalized circle** is the set of points $z$ of the plane with
$$A |z|^2 + \overline{B} z + B \overline{z} + C = 0,$$
where $A$ and $C$ are real, $B$ is complex and $|B|^2 > AC$. We add the point $\infty$ when $A = 0$.
:::

::: lean def:pdh-generalized-circle
:::

The triple $(A, B, C)$ is fixed by the set up to a real factor other than $0$. If $A \ne 0$, divide by $A$. With $|z + B/A|^2 = |z|^2 + (\overline{B} z + B \overline{z})/A + |B|^2/A^2$ the equation becomes
$$\Big| z + \frac{B}{A} \Big|^2 = \frac{|B|^2 - AC}{A^2},$$
the circle with the centre $-B/A$ and the radius $\sqrt{|B|^2 - AC} / |A|$. If $A = 0$, then $B \ne 0$ and the equation is $2 \operatorname{Re}(\overline{B} z) + C = 0$, a line with the normal $B$. Conversely the circle $|z - c| = r$ is the triple $(1, -c, |c|^2 - r^2)$ (@prop:plane-circle), and each line has a triple with $A = 0$. The circles through $0$ are the triples with $C = 0$.

::: theorem thm:pdh-inversion-circles (Inversion maps circles to circles) {lean="none: Mathlib has the image of a sphere through the centre of an inversion, but not the image of each generalized circle"}
An inversion maps each generalized circle onto a generalized circle. For the unit circle, the image of the triple $(A, B, C)$ is the triple $(C, B, A)$.
:::

::: proof
Let $\iota = \iota_{0,1}$, and let $w = \iota(z) = 1 / \overline{z}$, so $z = 1 / \overline{w}$. Put this into the equation and multiply by $|w|^2 = w \overline{w}$:
$$\frac{A}{|w|^2} + \frac{\overline{B}}{\overline{w}} + \frac{B}{w} + C = 0 \iff A + \overline{B} w + B \overline{w} + C |w|^2 = 0.$$
So $w$ lies on the triple $(C, B, A)$, and $|B|^2 > CA$ still holds. The points $0$ and $\infty$ match too: $0$ lies on $(A, B, C)$ exactly when $C = 0$, and then $\infty$ lies on the image, which has the first entry $0$. For another circle use $\iota_{a,r} = s \circ \iota \circ s^{-1}$. A similarity maps lines to lines and circles to circles.
:::

So a circle through the centre $O$ goes to a line that misses $O$, a circle that misses $O$ goes to a circle that misses $O$, and lines through $O$ stay fixed as sets.

::: figure fig:pdh-inversion {fig=g2-pdh-inversion width=0.62}
Inversion in the unit circle. The point $P$ and its image $P'$ lie on one ray from $O$ with $OP \cdot OP' = 1$. The line $\operatorname{Re} z = 1/2$ goes to the circle $|z - 1| = 1$ through $O$, and the small circle about $1.6 i$ goes to a circle inside.
:::

::: example ex:pdh-inversion-line (A line becomes a circle)
The line $\operatorname{Re} z = 1/2$ is $z + \overline{z} - 1 = 0$, the triple $(0, 1, -1)$. Inversion in the unit circle gives $(-1, 1, 0)$, that is $-|z|^2 + z + \overline{z} = 0$, or $|z - 1|^2 = 1$. The points $1/2$ and $1/2 \pm i/2$ of the line go to $2$ and $1 \pm i$, which lie on this circle.
:::

The reflection in a line has a formula of the same shape. For the line $\overline{B} z + B \overline{z} + C = 0$, the reflection moves $z$ along the normal $B$ by twice its distance from the line, and a short computation gives $z \mapsto -(B \overline{z} + C) / \overline{B}$. For a circle, @prop:pdh-inversion-complex with the triple $(1, -a, |a|^2 - r^2)$ gives $-(B \overline{z} + C)/(\overline{z} + \overline{B})$. Both are the case of one formula: the map
$$z \mapsto -\frac{B \overline{z} + C}{A \overline{z} + \overline{B}}$$
is the inversion in the triple $(A, B, C)$ when $A \ne 0$, and the reflection in it when $A = 0$. From now on we call the reflection in a line the inversion in that line.

## Angles

::: theorem thm:pdh-inversion-angles (Inversion keeps angles) {lean="none: Mathlib has the derivative of an inversion, but not the fact that it keeps angles"}
If two curves meet at a point $P \ne O$ at the angle $\theta$, their images under an inversion meet at $\iota(P)$ at the angle $\theta$. The inversion reverses the orientation.
:::

::: proof
By the similarity $s$ it is enough to treat the unit circle. In real coordinates $\iota(x) = x / |x|^2$. Its partial derivatives are
$$\frac{\partial}{\partial x_j} \frac{x_i}{|x|^2} = \frac{\delta_{ij}}{|x|^2} - \frac{2 x_i x_j}{|x|^4},$$
so the derivative at $x$ is the matrix $|x|^{-2} (I - 2 u u^{\mathsf{T}})$ with $u = x / |x|$. The matrix $I - 2 u u^{\mathsf{T}}$ is the reflection in the line through $0$ perpendicular to $u$. It keeps the angle between two tangent vectors and has the determinant $-1$, and the factor $|x|^{-2} > 0$ changes neither.
:::

The proof also shows how much the inversion stretches. Near $x$ it multiplies short lengths by $|x|^{-2}$, and for $\iota_{a,r}$ by $r^2 / |z - a|^2$. We use this in @sec:pdh-metric.

## Orthogonal circles

::: definition def:pdh-orthogonal-circles (Orthogonal circles)
Two circles that meet at a point $P$ are **orthogonal circles** if their tangents at $P$ are perpendicular. A line and a circle are orthogonal if the line passes through the centre of the circle.
:::

::: lean def:pdh-orthogonal-circles
:::

::: lemma lem:pdh-power-of-point (Orthogonal circles and the power of a point) {lean="none: this library has not stated it yet"}
Let the circles $C_1$ and $C_2$ have the centres $O_1$, $O_2$ and the radii $r_1$, $r_2$. The following are equivalent.

1. $C_1$ and $C_2$ are orthogonal.
2. $O_1 O_2^2 = r_1^2 + r_2^2$.
3. The power of $O_1$ with respect to $C_2$ is $r_1^2$.

For the triples $(A_1, B_1, C_1)$ and $(A_2, B_2, C_2)$ of two generalized circles, they are orthogonal exactly when $2 \operatorname{Re}(B_1 \overline{B_2}) = A_1 C_2 + A_2 C_1$.
:::

::: proof
Let $C_1$ and $C_2$ meet at $P$. The tangent to $C_2$ at $P$ is perpendicular to $O_2 P$ (@thm:cir-tangent-radius). So the tangents are perpendicular exactly when $O_2 P$ lies along the tangent to $C_1$, that is when $O_1 P \perp O_2 P$. By the theorem of Pythagoras and its converse this is part 2. If part 2 holds, then $|r_1 - r_2| < O_1 O_2 < r_1 + r_2$, so the circles do meet. Part 3 is part 2 with the power of @def:cir-power, $O_1 O_2^2 - r_2^2$. For the triples with $A_1 = A_2 = 1$, the centres are $-B_1$ and $-B_2$, and part 2 reads $|B_1 - B_2|^2 = |B_1|^2 - C_1 + |B_2|^2 - C_2$, which is $2 \operatorname{Re}(B_1 \overline{B_2}) = C_1 + C_2$. The case of a line, with $A_1 = 0$, says that the line passes through the centre $-B_2$.
:::

The unit circle is the triple $(1, 0, -1)$. A generalized circle $(A, B, C)$ is orthogonal to it exactly when $0 = -A + C$, that is when $A = C$. These are the circles of the next theorem, drawn in @fig:pdh-orthogonal.

::: theorem thm:pdh-orthogonal-fixed (Orthogonal circles are fixed) {lean="none: this library has not stated it yet"}
Let $C$ be a circle with the centre $O$.

1. The inversion $\iota_C$ maps each circle orthogonal to $C$ onto itself.
2. If $P \ne O$ is not on $C$, each circle through $P$ and $\iota_C(P)$ is orthogonal to $C$.
:::

::: proof
1. Let $D$ be orthogonal to $C$. By @lem:pdh-power-of-point the power of $O$ with respect to $D$ is $r^2 > 0$, so $O$ lies outside $D$. Let $P$ lie on $D$. The line $OP$ meets $D$ at $P$ and at a second point $Q$, with $Q = P$ when the line is tangent. By @prop:cir-power, $OP \cdot OQ = r^2$. Since $O$ is outside $D$, $Q$ lies on the ray from $O$ through $P$. So $Q = \iota_C(P)$, and $\iota_C$ maps $D$ into $D$. As $\iota_C$ is its own inverse, it maps $D$ onto $D$.
2. Let $D$ pass through $P$ and $P' = \iota_C(P)$. The points $P$ and $P'$ lie on one ray from $O$, so $O$ is outside $D$, and by @prop:cir-power the power of $O$ is $OP \cdot OP' = r^2$. So $D$ is orthogonal to $C$ by @lem:pdh-power-of-point.
:::

::: figure fig:pdh-orthogonal {fig=g2-pdh-orthogonal width=0.6}
Three circles orthogonal to the unit circle $C$. At a meeting point the radii of the two circles are perpendicular, so $O_1 O^2 = 1 + r_1^2$. The circle through $P$ and $P' = \iota_C(P)$ is one of them, and $\iota_C$ maps each of them onto itself.
:::

::: check chk:pdh-inversion
1. Find the image of $2 + 2i$ under inversion in the unit circle.
2. Find the image of the circle $|z - 2| = 1$ under inversion in the unit circle.
3. Are the circles $|z| = 1$ and $|z - 2| = \sqrt{3}$ orthogonal?
:::
