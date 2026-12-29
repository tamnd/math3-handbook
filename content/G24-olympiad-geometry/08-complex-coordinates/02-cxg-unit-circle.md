---
title: Points on the unit circle
---

Many olympiad figures have one circle through many points. Put its centre at 0 and take its radius as the unit of length. This choice of coordinates changes no line, no angle and no ratio. On the unit circle the conjugate is a fraction: $\lvert a \rvert = 1$ gives $a\overline{a} = 1$ by @prop:plane-modulus-rules (a), so
$$ \overline{a} = \frac{1}{a} . $$
The equations of @sec:cxg-dictionary become short polynomial equations. In this section the letters $a$, $b$, $c$, $d$ are always points of the unit circle, while $z$ may be any point.

## Chords and tangents

::: proposition prop:cxg-chord (The chord and the tangent) {lean="none: G24 writes no Lean"}
Let $\lvert a \rvert = \lvert b \rvert = 1$.

(a) If $a \ne b$, a point $Z$ is on the line $AB$ exactly when $z + ab\,\overline{z} = a + b$.

(b) A point $Z$ is on the tangent at $A$ exactly when $z + a^2\,\overline{z} = 2a$.
:::

::: proof
(a) By @prop:cxg-lines (c), $Z$ is on $AB$ exactly when $(z - a)/(b - a) = (\overline{z} - \overline{a})/(\overline{b} - \overline{a})$. With $\overline{a} = 1/a$ and $\overline{b} = 1/b$,
$$ \frac{\overline{z} - \overline{a}}{\overline{b} - \overline{a}} = \frac{(a\overline{z} - 1)/a}{(a - b)/(ab)} = \frac{-b(a\overline{z} - 1)}{b - a} . $$
Multiply both sides by $b - a \ne 0$. The condition becomes $z - a = -ab\,\overline{z} + b$, which is the equation.

(b) The tangent at $A$ is the line through $A$ perpendicular to the radius $OA$ (@thm:cir-tangent-radius). The point $A$ satisfies the equation, because $a + a^2/a = 2a$. For $Z \ne A$, the point is on the tangent exactly when $AZ \perp OA$. By @prop:cxg-lines (b) this is $(z - a)/a = -(\overline{z} - 1/a)/(1/a) = -(a\overline{z} - 1)$, that is $z - a = -a^2\overline{z} + a$.
:::

Part (b) is part (a) with $b = a$: the tangent is the chord whose two ends have come together. This is no proof, but it helps to remember the formula.

::: proposition prop:cxg-foot (The foot of a perpendicular) {lean="none: G24 writes no Lean"}
Let $\lvert a \rvert = \lvert b \rvert = 1$ with $a \ne b$, and let $Z$ be any point of the plane. The foot of the perpendicular from $Z$ to the line $AB$ is
$$ p = \tfrac12\bigl(a + b + z - ab\,\overline{z}\bigr) , $$
and the reflection of $Z$ in the line $AB$ is $2p - z = a + b - ab\,\overline{z}$.
:::

::: proof
The point $P$ is on $AB$ by @prop:cxg-chord (a):
$$ p + ab\,\overline{p} = \tfrac12\Bigl(a + b + z - ab\,\overline{z} + ab\Bigl(\frac1a + \frac1b + \overline{z} - \frac{z}{ab}\Bigr)\Bigr) = a + b . $$
Next, $2(z - p) = z - a - b + ab\,\overline{z}$, and its conjugate is $\overline{z} - 1/a - 1/b + z/(ab) = 2(z - p)/(ab)$. Also $\overline{a - b} = (b - a)/(ab)$. So the quotient $s = (z - p)/(a - b)$ has $\overline{s} = -s$. If $z \ne p$, then $ZP \perp AB$ by @prop:cxg-lines (b), so $P$ is the foot. If $z = p$, then $Z$ is on $AB$ and is its own foot. The reflection of $Z$ in $AB$ is the point $2p - z$, because $P$ is the midpoint of $Z$ and its image.
:::

The point $Z$ need not lie on the circle: the formula holds for each point of the plane. Only the two ends of the chord must lie on the circle.

## Two chords and two tangents

The direction of a chord is a product. For $a \ne b$ on the circle, $\overline{a - b} = (b - a)/(ab)$, so
$$ \frac{a - b}{\overline{a - b}} = -ab . $$ {#eq:cxg-chord-direction}

::: proposition prop:cxg-chords-meet (Two chords) {lean="none: G24 writes no Lean"}
Let $a$, $b$, $c$, $d$ be on the unit circle with $a \ne b$ and $c \ne d$.

(a) The lines $AB$ and $CD$ are parallel or equal exactly when $ab = cd$.

(b) If $ab \ne cd$, the lines $AB$ and $CD$ meet at exactly one point, the point
$$ z = \frac{ab(c + d) - cd(a + b)}{ab - cd} . $$
:::

::: proof
(a) By @prop:cxg-lines (a), the lines are parallel or equal exactly when $(a - b)/\overline{(a - b)} = (c - d)/\overline{(c - d)}$. By @eq:cxg-chord-direction this is $-ab = -cd$.

(b) By (a) the lines are neither parallel nor equal, so they meet at exactly one point $Z$. By @prop:cxg-chord (a), $z + ab\,\overline{z} = a + b$ and $z + cd\,\overline{z} = c + d$. Multiply the first equation by $cd$ and the second by $ab$, and subtract. The terms with $\overline{z}$ cancel, and $(ab - cd)z = ab(c + d) - cd(a + b)$.
:::

If $ab = cd$, the lines are equal exactly when $\{a, b\} = \{c, d\}$, since a line meets the circle at most twice. So two different chords with $ab = cd$ are parallel and have no common point.

::: proposition prop:cxg-tangents-meet (Two tangents) {lean="none: G24 writes no Lean"}
Let $a \ne b$ be on the unit circle. The tangents at $A$ and $B$ meet exactly when $a + b \ne 0$, and then they meet at the one point
$$ t = \frac{2ab}{a + b} . $$
:::

::: proof
A common point $Z$ satisfies $z + a^2\overline{z} = 2a$ and $z + b^2\overline{z} = 2b$ by @prop:cxg-chord (b). Subtract: $(a^2 - b^2)\overline{z} = 2(a - b)$, and after division by $a - b \ne 0$, $(a + b)\overline{z} = 2$. If $a + b = 0$, no point satisfies this, so the tangents have no common point. If $a + b \ne 0$, then $\overline{z} = 2/(a + b)$, and $z = 2/(1/a + 1/b) = 2ab/(a + b)$. So there is at most one common point. This $t$ is one: $t + a^2\overline{t} = (2ab + 2a^2)/(a + b) = 2a$, and in the same way for $b$.
:::

For $a + b = 0$ the chord $AB$ is a diameter, and the two tangents are parallel. @fig:cxg-chord shows the formulas of this section in one picture.

::: figure fig:cxg-chord {fig=g24-cxg-chord width=0.6}
The unit circle with the chord $AB$ and the foot $P$ of the perpendicular from a point $Z$ outside the circle. The tangents at $A$ and $B$ meet at $T = 2ab/(a + b)$.
:::

## The orthocentre

::: proposition prop:cxg-orthocentre (The orthocentre and the nine-point centre) {lean="none: G24 writes no Lean"}
Let $ABC$ be a triangle whose circumcircle is the unit circle. Then the orthocentre is $h = a + b + c$, the centre of the nine-point circle is $n = \tfrac12(a + b + c)$, and its radius is $\tfrac12$. If the angle at $C$ is right, then $h = c$.
:::

::: proof
The circumcentre is $o = 0$, and complex numbers add like vectors. So $h = a + b + c$ is @prop:tcc-ah-om. By @thm:tcc-nine-point, $N$ is the midpoint of $OH$, so $n = \tfrac12 h$, and the radius is half the circumradius 1. If the angle at $C$ is right, then $AB$ is a diameter (@cor:cir-semicircle), so $a + b = 0$ and $h = c$.
:::

The formula covers acute, right and obtuse triangles at once. @fig:cxg-orthocentre shows an obtuse triangle, where $H$ is outside the circle. @exr:cxg-nine-point proves the nine-point circle again, in one line for each point.

::: figure fig:cxg-orthocentre {fig=g24-cxg-orthocentre width=0.55}
An obtuse triangle on the unit circle. The orthocentre $H = a + b + c$ lies outside the circle. The nine-point circle, dashed, has the centre $N = \tfrac12(a + b + c)$ and the radius $\tfrac12$.
:::

::: check chk:cxg-unit-circle
1. Write the equation of the line through $1$ and $i$. Is the point $\tfrac12(1 + i)$ on it?
2. Where do the tangents at $1$ and $i$ meet?
3. The triangle has the vertices $1$, $i$, $-1$. Find $h$ and say why the answer is a vertex.
:::
