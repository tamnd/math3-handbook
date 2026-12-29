---
title: The Feuerbach point in coordinates
---

The second proof uses the barycentric coordinates of Chapter 9. There we found the radical axis of $\omega$ and $\nu$ (@prop:bry-incircle-nine-point). Now we show that this line meets $\omega$ at one point only. A point of the radical axis has the same power for both circles, so the two circles have only this point in common.

::: proposition prop:pbf-feuerbach-coordinates (The Feuerbach point in coordinates) {lean="none: G24 writes no Lean; the proof is a computation with polynomials"}
Let $ABC$ be a triangle that is not equilateral. Then
$$ F = \bigl( (s - a)(b - c)^2 : (s - b)(c - a)^2 : (s - c)(a - b)^2 \bigr) . $$
If $a$, $b$, $c$ are three different numbers, the radical axis of $\omega$ and $\nu$ touches $\omega$ at $F$, and $F$ is the only common point of $\omega$ and $\nu$.
:::

::: proof
*Two equal sides.* Let $b = c$, so $a \ne b$ and $s - b = s - c$. The triple is $(0 : 1 : 1)$ times $(s - b)(a - b)^2$, so it is the point $M$, and $F = M$ by @sec:pbf-feuerbach. The cases $c = a$ and $a = b$ are the same.

*New letters.* Now let $a$, $b$, $c$ be different. Put
$$ \alpha = (s - a)(b - c) , \qquad \beta = (s - b)(c - a) , \qquad \gamma = (s - c)(a - b) . $$
These are not $0$, and $\alpha + \beta + \gamma = s \cdot 0 - \bigl( a(b - c) + b(c - a) + c(a - b) \bigr) = 0$. For a point $(x : y : z)$ put $X = (s - a)x$, $Y = (s - b)y$, $Z = (s - c)z$.

*The incircle.* By @cor:bry-circles-named (b), the incircle is @eq:bry-circle with $(u, v, w) = \bigl( (s - a)^2, (s - b)^2, (s - c)^2 \bigr)$. In this equation the coefficient of $xy$ is $(s - a)^2 + (s - b)^2 - c^2 = -2(s - a)(s - b)$, because $c = (s - a) + (s - b)$. The other two products are the same. So $\omega$ is
$$ X^2 + Y^2 + Z^2 - 2XY - 2YZ - 2ZX = 0 . $$ {#eq:pbf-incircle}

*The radical axis.* Multiply the equation of @prop:bry-incircle-nine-point by $-(s - a)(s - b)(s - c)$. The term with $x$ becomes $(s - b)(s - c)(c - a)(a - b) \cdot (s - a)x = \beta\gamma X$, and the other terms change in the same way. So the radical axis $L$ is $\beta\gamma X + \gamma\alpha Y + \alpha\beta Z = 0$, or $X/\alpha + Y/\beta + Z/\gamma = 0$.

*One common point.* Take a point of $L$, and put $u = X/\alpha$ and $v = Y/\beta$. Then $Z = -\gamma(u + v)$. Put $X = \alpha u$, $Y = \beta v$ and this $Z$ into the left side of @eq:pbf-incircle. With $\alpha + \gamma = -\beta$ and $\beta + \gamma = -\alpha$, the coefficient of $u^2$ is $\alpha^2 + \gamma^2 + 2\alpha\gamma = \beta^2$, the coefficient of $v^2$ is $\alpha^2$, and the coefficient of $uv$ is $2\gamma(\alpha + \beta + \gamma) - 2\alpha\beta = -2\alpha\beta$. So the left side is $(\beta u - \alpha v)^2$.

Thus a point of $L$ is on $\omega$ exactly when $\beta u = \alpha v$, that is $u = \alpha k$ and $v = \beta k$ for a number $k$, with $k \ne 0$ because $(0, 0, 0)$ is no point. Then $X : Y : Z = \alpha^2 : \beta^2 : -\gamma(\alpha + \beta) = \alpha^2 : \beta^2 : \gamma^2$. Divide by $s - a$, $s - b$, $s - c$ to get the triple of the proposition. Its sum is positive, so it is a point. A point of $L$ is on $\omega$ exactly when it is on $\nu$, and each common point of $\omega$ and $\nu$ is on $L$. So the two circles have exactly one common point. They touch there, and this point is $F$.
:::

For $a = 14$, $b = 15$, $c = 13$ we get $F = (28 : 6 : 8) = (14 : 3 : 4)$. The coordinates do not show from which side the circles touch.

## The excircles

The formulas of the proof are identities in $a$, $b$, $c$, so they stay true with $-a$ in place of $a$. Then $s - a$, $s - b$, $s - c$ become $s$, $-(s - c)$, $-(s - b)$. So the triple of the incircle becomes $\bigl( s^2, (s - c)^2, (s - b)^2 \bigr)$, the powers of the vertices for $\omega_a$ (@prop:tcc-tangent-lengths). The powers for $\nu$ contain only $a^2$, so they do not change. The proof also needs that $\alpha$, $\beta$, $\gamma$ are not $0$. For $b \ne c$ this stays true, because $s$, $s - b$, $s - c$, $c + a$ and $a + b$ are positive. So the same proof shows that the radical axis of $\nu$ and $\omega_a$ meets $\omega_a$ only at the point with the triple below. The point where $\nu$ touches $\omega_a$ (@thm:pbf-feuerbach (b)) is on this line, so it is
$$ F_a = \bigl( s(b - c)^2 : -(s - c)(c + a)^2 : -(s - b)(a + b)^2 \bigr) . $$

::: check chk:pbf-coordinates
1. Show that the point $(14 : 3 : 4)$ is inside the triangle with $a = 14$, $b = 15$, $c = 13$.
2. Why is the sum of the triple of $F$ positive?
3. Where does the proof use that $a$, $b$, $c$ are different?
:::
