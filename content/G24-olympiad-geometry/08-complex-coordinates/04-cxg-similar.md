---
title: Rotations and spiral similarities
---

Rotations, homotheties and spiral similarities have the form $z \mapsto \alpha z + \beta$. Chapter 6 found the centre of a spiral similarity on two circles (@thm:hmt-spiral-centre). Here it is one quotient. G2 Chapter 2 studies these maps in full (@sec:ipl-similarities), and we prove only what we need.

## The centre

::: theorem thm:cxg-similarity-centre (The centre of a similarity) {lean="none: G24 writes no Lean"}
Let $f(z) = \alpha z + \beta$ with $\alpha \ne 0$.

(a) If $\alpha \ne 1$, then $f$ keeps exactly one point, the point $o = \beta/(1 - \alpha)$, and $f(z) = o + \alpha(z - o)$. So $f$ is the spiral similarity with the centre $O$, the ratio $\lvert\alpha\rvert$ and an argument of $\alpha$ as its angle.

(b) If $\alpha = 1$, then $f$ is the translation by $\beta$.

(c) Let $A \ne B$, and let $A' \ne B'$. Exactly one map $z \mapsto \alpha z + \beta$ takes $A$ to $A'$ and $B$ to $B'$. It has $\alpha = (b' - a')/(b - a)$, and it is a translation exactly when $b' - a' = b - a$.
:::

::: proof
(a) The equation $f(z) = z$ is $(1 - \alpha)z = \beta$, and it has the one solution $o$. Since $\beta = o - \alpha o$, we get $f(z) = \alpha z + o - \alpha o = o + \alpha(z - o)$. This is @def:hmt-spiral with $w = \alpha \ne 1$.

(b) Here $f(z) = z + \beta$.

(c) The conditions are $\alpha a + \beta = a'$ and $\alpha b + \beta = b'$. Subtraction gives $\alpha(b - a) = b' - a'$, so $\alpha$ is the quotient of the statement, and it is not 0. Then $\beta = a' - \alpha a$, so the map is unique, and this map satisfies both conditions. By (b) it is a translation exactly when $\alpha = 1$.
:::

The fixed point in part (a) is also in @prop:ipl-complex-form of G2. In (a) with $\lvert\alpha\rvert = 1$ the map is a rotation, and with a real $\alpha \ne 1$ it is a homothety.

## Similar triangles

Chapter 6 calls two triangles *similar with the same sense* when $(c' - a')/(b' - a') = (c - a)/(b - a)$ (@eq:hmt-same-sense). The next proposition writes this without fractions and adds the other sense.

::: proposition prop:cxg-similar-triangles (Similar triangles) {lean="none: G24 writes no Lean"}
Let $ABC$ and $A'B'C'$ be triangles.

(a) They are similar with the same sense exactly when
$$ a(b' - c') + b(c' - a') + c(a' - b') = 0 . $$

(b) They are similar, with $A$, $B$, $C$ matched to $A'$, $B'$, $C'$, exactly when the equation of (a) holds for $a'$, $b'$, $c'$ or for $\overline{a'}$, $\overline{b'}$, $\overline{c'}$. In the second case the senses of the two triangles differ.
:::

::: proof
(a) Multiply out: the left side is $(b - a)(c' - a') - (c - a)(b' - a')$. Divide by $(b - a)(b' - a') \ne 0$.

(b) Put $q = (c - a)/(b - a)$ and $q' = (c' - a')/(b' - a')$. Let the triangles be similar. Then $\lvert q' \rvert = \lvert A'C' \rvert / \lvert A'B' \rvert = \lvert AC \rvert / \lvert AB \rvert = \lvert q \rvert$. Let $\theta$ and $\theta'$ be the arguments of $q$ and $q'$ in $(-180^\circ, 180^\circ)$. By @prop:cxg-angle (d) at the vertex $A$, $\lvert\theta'\rvert = \angle B'A'C' = \angle BAC = \lvert\theta\rvert$. So $q' = q$ or $q' = \overline{q}$. The first is (a). The second says $\overline{q'} = q$, which is (a) for the conjugates. Conversely, (a) for $a'$, $b'$, $c'$ gives the similarity by @sec:hmt-same-sense. The conjugation $z \mapsto \overline{z}$ is the reflection in the real axis. It keeps lengths and angles and reverses the sense, since it changes the sign of $pv - qu$ in @def:dan-orientation. So (a) for the conjugates gives a similarity in which the senses differ.
:::

## Equilateral triangles

Let $\omega = \cos 120^\circ + i\sin 120^\circ = e^{i120^\circ}$, as in @prop:uni-equilateral. This is @eq:uni-omega with $n = 3$. Then $\omega^3 = 1$, $1 + \omega + \omega^2 = 0$ and $\overline{\omega} = \omega^2$. S23 proves @prop:uni-equilateral for $a \ne b$. We add the case of equal points and the other sense.

::: proposition prop:cxg-equilateral (Equilateral triangles) {lean="none: G24 writes no Lean"}
Let $a$, $b$, $c$ be complex numbers.

(a) $a + \omega b + \omega^2 c = 0$ exactly when $a = b = c$, or $A$, $B$, $C$ form an equilateral triangle in counterclockwise order.

(b) $a + \omega^2 b + \omega c = 0$ exactly when $a = b = c$, or $A$, $B$, $C$ form an equilateral triangle in clockwise order.
:::

::: proof
(a) Multiply the equation by $\omega$: it becomes $c + \omega a + \omega^2 b = 0$, the same equation for $c$, $a$, $b$. So two equal numbers may be taken as $a = b$. Then the equation is $(1 + \omega)a + \omega^2 c = \omega^2(c - a) = 0$, so $c = a$. Conversely $a = b = c$ gives $a(1 + \omega + \omega^2) = 0$. Now let $a$, $b$, $c$ be different. With $1 + \omega = -\omega^2$ the equation becomes $c - b = \omega(b - a)$, that is
$$ \frac{c - b}{a - b} = -\omega = e^{-i60^\circ} . $$
If this holds, then $\lvert BC \rvert = \lvert BA \rvert$, and by @prop:cxg-angle (d), $\angle ABC = 60^\circ$ and $A$, $B$, $C$ run counterclockwise. An isosceles triangle with the angle $60^\circ$ at the apex is equilateral. Conversely, for an equilateral triangle in counterclockwise order the quotient has the modulus 1 and the argument $-60^\circ$ by @prop:cxg-angle (d), so it is $e^{-i60^\circ}$.

(b) The conjugate of the equation is $\overline{a} + \omega\overline{b} + \omega^2\overline{c} = 0$. The reflection in the real axis reverses the sense, so (a) for the conjugates gives (b).
:::

## Napoleon's theorem

::: theorem thm:cxg-napoleon (Napoleon's theorem) {lean="none: Napoleon's theorem is not in Mathlib (new)"}
Let $A$, $B$, $C$ be three different points. Let $X$, $Y$, $Z$ be the points such that $B, X, C$ and $C, Y, A$ and $A, Z, B$ are equilateral triangles in counterclockwise order, and let $P$, $Q$, $R$ be their centres. Let $G$ be the centroid of $A$, $B$, $C$.

(a) Either $P$, $Q$, $R$ form an equilateral triangle in counterclockwise order with the centre $G$, or $P = Q = R = G$.

(b) $P = Q = R$ exactly when $A$, $B$, $C$ form an equilateral triangle in clockwise order.

(c) Let $A$, $B$, $C$ run counterclockwise. Then $X$ and $A$ are on different sides of the line $BC$, $Y$ and $B$ on different sides of $CA$, and $Z$ and $C$ on different sides of $AB$. If they run clockwise, each of these pairs is on the same side.

The same holds with clockwise and counterclockwise exchanged everywhere.
:::

::: proof
By @prop:cxg-equilateral (a), $b + \omega x + \omega^2 c = 0$, so $x = -\omega^2 b - \omega c$, and
$$ p = \tfrac13(b + c + x) = \tfrac13\bigl((1 - \omega^2)b + (1 - \omega)c\bigr) . $$
In the same way $q = \tfrac13\bigl((1 - \omega^2)c + (1 - \omega)a\bigr)$ and $r = \tfrac13\bigl((1 - \omega^2)a + (1 - \omega)b\bigr)$.

(a) In $p + \omega q + \omega^2 r$, the coefficient of $a$ is $\tfrac13\bigl(\omega(1 - \omega) + \omega^2(1 - \omega^2)\bigr) = \tfrac13(\omega - \omega^4) = 0$. The coefficients of $b$ and $c$ are $\tfrac13(1 - \omega^3) = 0$ in the same way. So $p + \omega q + \omega^2 r = 0$, and @prop:cxg-equilateral (a) gives the two cases. Also $p + q + r = \tfrac13(2 - \omega - \omega^2)(a + b + c) = a + b + c$, so the centroid of $P$, $Q$, $R$ is $G$, and it is the centre of an equilateral triangle.

(b) The same computation gives $p + \omega^2 q + \omega r = -(a + \omega^2 b + \omega c)$. If $P = Q = R$, the left side is $p(1 + \omega + \omega^2) = 0$. So $a + \omega^2 b + \omega c = 0$, and the triangle $ABC$ is equilateral in clockwise order by @prop:cxg-equilateral (b). Conversely, let this hold. Then $p + \omega q + \omega^2 r = 0 = p + \omega^2 q + \omega r$. The difference gives $(\omega - \omega^2)(q - r) = 0$, so $q = r$, and then $p = -(\omega + \omega^2)q = q$.

(c) The points $B, X, C$ run counterclockwise, so $B, C, X$ run clockwise (@lem:dan-orientation (a)). The points $B, C, A$ run in the sense of $A, B, C$. So $X$ and $A$ are on different sides of $BC$ exactly when $A$, $B$, $C$ run counterclockwise (@lem:dan-orientation (b)). The same holds for $Y$ and $Z$.

For the other sense, apply the theorem to the conjugate points, as in the proof of @prop:cxg-equilateral (b).
:::

For a counterclockwise triangle, (c) says that the theorem builds the triangles outside, and by (b) their centres are never one point. With the senses exchanged, each triangle is on the same side of its line as $ABC$. The centres of these three form the inner triangle, which is one point exactly when $ABC$ is equilateral (@fig:cxg-napoleon). This answers the opening question, and S23 sets the outer case as @exr:uni-napoleon.

::: figure fig:cxg-napoleon {fig=g24-cxg-napoleon width=0.95}
Left: the equilateral triangles outside $ABC$ and the outer triangle $PQR$ of their centres. Right: the triangles on the same side as $ABC$ and the smaller inner triangle $P'Q'R'$, in the other sense. Both have the centre $G$, the black dot.
:::

::: check chk:cxg-similar
1. Find the centre, the ratio and the angle of $f(z) = iz + 1 + i$.
2. Are $0$, $1$, $e^{i60^\circ}$ an equilateral triangle in counterclockwise order? Test with @prop:cxg-equilateral.
3. Let $ABC$ be equilateral and clockwise. Where are the centres $P$, $Q$, $R$ of @thm:cxg-napoleon?
:::
