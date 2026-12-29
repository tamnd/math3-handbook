---
title: Solutions
---

## Answers to the checks

::: answer chk:cxg-dictionary
1. $q = (c - b)/(a - b) = (-1 + i)/(-2) = (1 - i)/2$. Its argument is $\theta = -45^\circ$, so $\angle ABC = 45^\circ$, the points run counterclockwise by @prop:cxg-angle (d), and $\measuredangle ABC \equiv -45^\circ \equiv 135^\circ$.
2. No. Here $k = \dfrac{(-2)(1 + i)}{(-1 - i)(2i)} = \dfrac{-2 - 2i}{2 - 2i} = -i$, which is not real.
3. For $A = C$ the number $k$ is 0 for all $B$ and $D$ different from $A$. Then there are only three points, and three points always lie on a circle or a line, so the test says nothing. For $A = D$ the number $k$ is not defined.
:::

::: answer chk:cxg-unit-circle
1. By @prop:cxg-chord (a) the line is $z + i\,\overline{z} = 1 + i$. For $z = \tfrac12(1 + i)$, $i\,\overline{z} = \tfrac12(i + 1)$, and the sum is $1 + i$. So the point is on the line.
2. At $2 \cdot 1 \cdot i/(1 + i) = 2i(1 - i)/2 = 1 + i$, by @prop:cxg-tangents-meet.
3. $h = 1 + i - 1 = i$, the vertex $B$. The side $AC$ is a diameter, so the angle at $B$ is right, and @prop:cxg-orthocentre, with the letters renamed, gives $h = b$.
:::

::: answer chk:cxg-incentre
1. $uv + vw + wu = e^{i45^\circ} + e^{i135^\circ} + i = (\sqrt2 + 1)i$, so the point is $-(\sqrt2 + 1)i$. It is the excentre $I_b$ opposite to $B$. Indeed, the angle at $B$ is right, so $r_b = s = \sqrt2 + 1$ by @exr:tcc-right-radii with the letters renamed, and $I_b$ is on the imaginary axis below $AC$.
2. Exactly two, by @lem:cxg-square-roots: $(u, v, w)$ and $(-u, -v, -w)$. A change of all three signs keeps each product $uv$, $vw$, $wu$.
:::

::: answer chk:cxg-similar
1. The centre is $(1 + i)/(1 - i) = i$ by @thm:cxg-similarity-centre. The ratio is $\lvert i \rvert = 1$ and the angle is $90^\circ$, so $f$ is the turn about $i$ through $90^\circ$ counterclockwise. Check: $f(i) = -1 + 1 + i = i$.
2. Yes. $0 + \omega \cdot 1 + \omega^2 e^{i60^\circ} = e^{i120^\circ} + e^{i300^\circ} = 0$.
3. $P = Q = R = G$, by @thm:cxg-napoleon (b).
:::

::: answer chk:cxg-choice
1. (a) Yes: a square is a turn by $\pm i$, and a parallelogram is $a + c = b + d$. (b) Not well: there are two circles. Angles, as in Chapter 1, or the spiral similarity of Chapter 6 are shorter. (c) Not well: this is a ratio of angles. Use angles or trigonometry.
2. One answer:

```go file=examples/G24/cxgeo/cxgeo_test.go region=foot
foot := func(a, b, c complex128) complex128 {
    return complex(cmplx.Abs(Foot(b, c, a)-(a+b+c)/2)-0.5, 0)
}
```

The foot from $A$ minus $n$ is $-bc/(2a)$, so the guess is true, by @exr:cxg-nine-point.

3. No. It is evidence. Rounding can hide a small error, and the claim may fail on triangles that the program did not try.
:::

::: answer chk:cxg-olympiad
1. The half diagonal is $\sqrt2$, so the figure is the one of the example scaled by $\sqrt2$, and $t = \sqrt2(\sqrt3 - 1)/2 = (\sqrt6 - \sqrt2)/2$.
2. The angles of the triangle $APD$ are $\alpha$, $3\alpha$ and $180^\circ - 4\alpha$. For $\alpha = 50^\circ$ the last is negative.
:::

## Solutions to the exercises

::: solution exr:cxg-translate
(a) $m = \tfrac12(a + b)$. (b) With $A \ne B$ and $C \ne D$, $\dfrac{a - b}{c - d} = -\dfrac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}}$ (@prop:cxg-lines (b)). (c) $(c - a)(\overline{b} - \overline{a}) = (\overline{c} - \overline{a})(b - a)$. This form also holds for $A = B$, when the points are always collinear. (d) $a + c = b + d$, with $A$, $B$, $C$ not collinear. (e) $c = b + i(a - b)$, by the table of @sec:cxg-dictionary.
:::

::: solution exr:cxg-translate-more
(f) $ab = cd$, by @prop:cxg-chords-meet (a). (g) For two points $Z_1 \ne Z_2$ of the tangent, @prop:cxg-chord (b) gives $(z_1 - z_2) + a^2(\overline{z_1} - \overline{z_2}) = 0$, so its direction quotient is $-a^2$. The chord $BC$ has $-bc$ by @eq:cxg-chord-direction. So the condition is $a^2 = bc$. (h) $z + ab\,\overline{z} = a + b$. (i) $a + b = 0$. (j) $f = \tfrac12(a + b + c - ab/c)$, by @prop:cxg-foot with $\overline{c} = 1/c$.
:::

::: solution exr:cxg-perpendicular-chords
Put $q = (a - b)/(c - d)$. By @eq:cxg-chord-direction, $q/\overline{q} = (-ab)/(-cd) = ab/(cd)$. By @prop:cxg-lines (b), $AB \perp CD$ exactly when $\overline{q} = -q$, that is $q/\overline{q} = -1$, that is $ab = -cd$.
:::

::: solution exr:cxg-euler-line
Here $o = 0$, $g = \tfrac13(a + b + c)$ and $h = a + b + c$ by @prop:cxg-orthocentre. So $h = 3g$, and $O$, $G$, $H$ are on one line through $O$, with $\lvert OH \rvert = 3\lvert OG \rvert$. They are equal exactly when $a + b + c = 0$. Then $\lvert a + b \rvert = \lvert c \rvert = 1$, so $2 + 2\operatorname{Re}(a\overline{b}) = 1$ and $\operatorname{Re}(a\overline{b}) = -\tfrac12$. So $\angle AOB = 120^\circ$, and in the same way $\angle BOC = \angle COA = 120^\circ$. The three chords are equal, and the triangle is equilateral. Conversely, an equilateral triangle has $G = O$.
:::

::: solution exr:cxg-nine-point
By @prop:cxg-orthocentre, $n = \tfrac12(a + b + c)$. The midpoint of $BC$ gives $\tfrac12(b + c) - n = -\tfrac12 a$. The midpoint of $AH$ gives $\tfrac12(a + h) - n = \tfrac12 a$. The foot from $A$ is $\tfrac12(b + c + a - bc/a)$ by @prop:cxg-foot with $\overline{a} = 1/a$, and it gives $-bc/(2a)$. All three have the modulus $\tfrac12$. The other six points follow with the letters moved round.
:::

::: solution exr:cxg-reflect-orthocentre
By @prop:cxg-foot the reflection is $b + c - bc\,\overline{h}$. Here $\overline{h} = 1/a + 1/b + 1/c$, so $bc\,\overline{h} = bc/a + c + b$, and the reflection is $-bc/a$. Its modulus is 1.
:::

::: solution exr:cxg-polygon-product
The numbers $\zeta^k$ for $0 \le k \le n - 1$ are $n$ different roots of $z^n - 1$ (@thm:uni-roots-of-unity). By @thm:fta-factor, $z^n - 1 = (z - 1)q_1(z)$, and $q_1$ has the roots $\zeta, \dots, \zeta^{n-1}$, since $\zeta^k - 1 \ne 0$. Going on $n$ times, $z^n - 1 = \prod_{k=0}^{n-1}(z - \zeta^k)$, with the leading coefficient 1. Take moduli. For $\lvert z \rvert = 1$, $\lvert z^n - 1 \rvert \le \lvert z^n \rvert + 1 = 2$. Equality holds exactly when $-1 = tz^n$ with $t \ge 0$ (@thm:plane-triangle), that is $z^n = -1$. These are the points $e^{i(180^\circ + 360^\circ k)/n}$, the midpoints of the arcs between neighbouring vertices. So the largest product is 2, at these $n$ points. The smallest is 0, at the vertices.
:::

::: solution exr:cxg-excentre
Let $L$ be the midpoint of the arc $BC$ away from $A$. Its number is $l = -vw$. By @cor:tcc-incentre-excentre (b), $L$ is the midpoint of $II_a$. So
$$ I_a = 2l - I = -2vw + (uv + vw + wu) = uv + wu - vw . $$
This is $-(uv + vw + wu)$ with $u$ replaced by $-u$. In the same way $I_b = 2m - I = uv + vw - wu$ comes from the change of $v$, and $I_c = vw + wu - uv$ from the change of $w$.
:::

::: solution exr:cxg-simson
Let $X$, $Y$, $Z$ be the feet on $BC$, $CA$, $AB$. By @prop:cxg-foot with $\overline{p} = 1/p$,
$$ x - y = \tfrac12(b - a)(1 - c/p) = \frac{(b - a)(p - c)}{2p}, \qquad x - z = \frac{(c - a)(p - b)}{2p} . $$
If $P = B$ or $P = C$, two of the feet are equal, and there is nothing to prove. In the same way $P = A$ gives $y = z$. Otherwise put $s = (x - y)/(x - z) = \frac{(b - a)(p - c)}{(c - a)(p - b)}$. Replace each letter by its inverse:
$$ \overline{s} = \frac{(1/b - 1/a)(1/p - 1/c)}{(1/c - 1/a)(1/p - 1/b)} = \frac{(a - b)(c - p)\cdot ac \cdot pb}{ab \cdot pc \cdot (a - c)(b - p)} = s . $$
So $s$ is real, and $Y$ is on the line $XZ$ by @prop:cxg-lines (c).
:::

::: solution exr:cxg-van-aubel
The square on the right of the arrow $x \to y$ has the centre $\tfrac12(x + y) - \tfrac12 i(y - x)$: the midpoint plus half the side turned clockwise. So $p = \tfrac12\bigl((1 + i)a + (1 - i)b\bigr)$, and in the same way for $q$, $r$, $s$. Then
$$ r - p = \tfrac12\bigl((1 + i)(c - a) + (1 - i)(d - b)\bigr) = -i(s - q) . $$
So $\lvert PR \rvert = \lvert QS \rvert$. If $P \ne R$, the quotient $(r - p)/(s - q) = -i$ is purely imaginary, and $PR \perp QS$ by @prop:cxg-lines (b). If $P = R$, then $Q = S$. No step used the shape of $ABCD$.
:::

::: solution exr:cxg-ptolemy
(a) Both sides are $ab - ad - bc + cd$.

(b) Put $z = (a - b)(c - d)$ and $w = (a - d)(b - c)$. By (a) and @thm:plane-triangle, $\lvert AC \rvert\,\lvert BD \rvert = \lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$, which is the inequality.

(c) The points are different, so $z \ne 0$. Equality gives $w = tz$ with $t \ge 0$ (@thm:plane-triangle), and $t > 0$ since $w \ne 0$. So $w/z$ is real. The number of @thm:cxg-concyclic for the points $A$, $C$, $B$, $D$ in this order is
$$ \frac{(b - a)(d - c)}{(b - c)(d - a)} = -\frac{z}{w} , $$
and it is real. So the four points are on a circle or a line. @thm:lgt-ptolemy proves the inequality with a pedal triangle, and it needs a separate case when $A$, $B$, $C$ are collinear. Here one identity covers all positions. Chapter 7 also finds the order of the points in the case of equality. Here that order is hidden in the sign $t > 0$, and we do not decode it.
:::

::: solution exr:cxg-false-guess
A test of the guess:

```go file=examples/G24/cxgeo/cxgeo_test.go region=squares
cen := func(x, y complex128) complex128 { return ((1+1i)*x + (1-1i)*y) / 2 }
guess := func(a, b, c complex128) complex128 {
    if Cross(a, b, c) < 0 {
        b, c = c, b
    }
    p, q, r := cen(b, c), cen(c, a), cen(a, b)
    one := cmplx.Abs(p + Omega*q + Omega*Omega*r)
    other := cmplx.Abs(p + Omega*Omega*q + Omega*r)
    return complex(math.Min(one, other), 0)
}
```

The exchange of $b$ and $c$ makes the triangle counterclockwise, so the squares on the right sides are outside. The function is 0 exactly when $PQR$ is equilateral in one of the two senses, or one point (@prop:cxg-equilateral). The test `TestFalseGuess` gives the worst value $0.731$ on 10,000 triangles, so the guess is false.

For the proof let $A$, $B$, $C$ run counterclockwise; else exchange the names $B$ and $C$, which exchanges $Q$ and $R$ only. With the centres of @exr:cxg-van-aubel, $p = \tfrac12\bigl((1 + i)b + (1 - i)c\bigr)$, $q = \tfrac12\bigl((1 + i)c + (1 - i)a\bigr)$, $r = \tfrac12\bigl((1 + i)a + (1 - i)b\bigr)$. Then
$$ i(r - q) = \tfrac12\bigl(-2a + (1 + i)b + (1 - i)c\bigr) = p - a . $$
So $\lvert AP \rvert = \lvert QR \rvert$. The point $P$ is on the other side of $BC$ from $A$, so $P \ne A$, and $AP \perp QR$ by @prop:cxg-lines (b).
:::

::: solution exr:cxg-newton-incentre
Let the incircle be the unit circle, so $I = 0$. Let it touch $AB$, $BC$, $CD$, $DA$ at $P$, $Q$, $R$, $S$. The point $A$ is the common point of the tangents at $S$ and $P$, so $s + p \ne 0$ and $a = 2sp/(s + p)$ by @prop:cxg-tangents-meet. In the same way $b = 2pq/(p + q)$, $c = 2qr/(q + r)$ and $d = 2rs/(r + s)$. The conjugate is $\overline{a} = 2/(s + p)$. Let $e_1 = p + q + r + s$ and $e_3 = pqr + pqs + prs + qrs$. Then
$$ a + c = \frac{2(spq + spr + qrs + pqr)}{(s + p)(q + r)} = \frac{2e_3}{(s + p)(q + r)}, \qquad \overline{a} + \overline{c} = \frac{2e_1}{(s + p)(q + r)} . $$
Let $M$ and $N$ be the midpoints of $AC$ and $BD$, with $M \ne N$. If $m = 0$ or $n = 0$, then $I$ is one of them. Otherwise $\overline{a} + \overline{c} \ne 0$, so $e_1 \ne 0$ and $m/\overline{m} = e_3/e_1$. The same computation gives $n/\overline{n} = e_3/e_1$, since $e_1$ and $e_3$ do not change when the letters move round. So $m\overline{n} = \overline{m}n$ is real, and $m = tn$ with a real $t \ne 1$. Then $(0 - m)/(n - m) = -t/(1 - t)$ is real, and $I$ is on the line $MN$ by @prop:cxg-lines (c).
:::

## Hints

::: hint exr:cxg-touch-triangle
Take the incircle as the unit circle. Then $a = 2yz/(y + z)$, and so on, by @prop:cxg-tangents-meet. Put $o = 2xyz(x + y + z)/\bigl((x + y)(y + z)(z + x)\bigr)$. Check that $o - a = -2y^2z^2/\bigl((x + y)(y + z)(z + x)\bigr)$. So $\lvert o - a \rvert = 2/\lvert (x + y)(y + z)(z + x) \rvert$, the same for the three vertices, and $o$ is the circumcentre (@prop:cir-three-points). The orthocentre of $XYZ$ is $x + y + z$ by @prop:cxg-orthocentre. Show that $o/(x + y + z)$ is equal to its conjugate. If $x + y + z = 0$, then the orthocentre is $I$ itself.
:::

::: hint exr:cxg-imo1975
Take $a = -1$, $b = 1$ and $C$ above the real axis, so $A$, $B$, $C$ run counterclockwise. Then $r = -i\tan 15^\circ = -(2 - \sqrt3)i$. By the law of sines in $BCP$, $\lvert BP \rvert / \lvert BC \rvert = \sin 30^\circ/\sin 105^\circ$, and the same holds in $CAQ$. With $\lambda = (1 + i)(\sqrt3 - 1)/2$ this gives $p = 1 + \overline{\lambda}(c - 1)$ and $q = -1 + \lambda(c + 1)$. Prove $q - r = i(p - r)$: compare the coefficients of $c$, where $i\overline{\lambda} = \lambda$, and the constants, which are both $(3 - \sqrt3)(-1 + i)/2$. Also $P \ne R$, since $p = r$ gives $c = 1 + (r - 1)/\overline{\lambda} = -\sqrt3\,i$, which is below the real axis.
:::

::: hint exr:cxg-imo1986
With $\rho = \omega^2$, the turn through $120^\circ$ clockwise is $P_{k+1} = \rho P_k + (1 - \rho)a_{k+1}$. Three steps give $P_{3m+3} = P_{3m} + t$ with $t = (1 - \rho)(a_3 + \rho a_2 + \rho^2 a_1)$, so $P_{1986} = P_0 + 662t$. Hence $t = 0$. Multiply $a_3 + \omega^2 a_2 + \omega a_1 = 0$ by $\omega^2$ and use @prop:cxg-equilateral (a).
:::
