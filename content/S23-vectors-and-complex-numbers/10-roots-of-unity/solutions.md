---
title: Solutions
---

## Check yourself

::: answer chk:uni-roots
1. $1$, $i$, $-1$, $-i$ and $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$ (all four choices of signs).
2. $\omega^{12} = \omega^{10}\,\omega^2 = \omega^2$, $\omega^{-1} = \omega^4$ and $\overline{\omega^2} = \omega^3$.
3. $(-i)^6 = ((-i)^2)^3 = (-1)^3 = -1$, so $-i$ is not a sixth root of unity. $(-i)^{12} = ((-i)^6)^2 = 1$, so it is a twelfth root of unity.
:::

::: answer chk:uni-nth-roots
1. $-8$ has the modulus $8$ and the argument $\pi$. The roots have the modulus $2$ and the angles $\frac{\pi}{3}$, $\pi$, $\frac{5\pi}{3}$: they are $1 + \sqrt{3}\,i$, $-2$ and $1 - \sqrt{3}\,i$.
2. $a^2 - b^2 = -5$, $2ab = 12$ and $a^2 + b^2 = 13$. So $a^2 = 4$, and the roots are $2 + 3i$ and $-2 - 3i$.
3. For example $(1 + i)\,\omega^3 = -1 - i$, and $(1 + i)\,\omega = \frac{1 - \sqrt{3}}{2} + \frac{1 + \sqrt{3}}{2}\,i$, with $\omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
:::

::: answer chk:uni-sums
1. The 100 terms form 25 groups of four, $i^{4j}(1 + i + i^2 + i^3)$, and each group is $0$ by @thm:uni-sum-zero with $n = 4$. The sum is $0$.
2. $\omega^k$ with $k = 1, 3, 5, 7$: $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$, with all four choices of signs.
3. $1 \cdot \omega \cdot \omega^2 = \omega^3 = 1$, and @prop:uni-product gives $(-1)^2 = 1$.
:::

::: answer chk:uni-polygons
1. $(1 + 2i)\,i^k$: $1 + 2i$, $-2 + i$, $-1 - 2i$, $2 - i$.
2. $2\omega = -1 + \sqrt{3}\,i$ and $\omega^2(1 + \sqrt{3}\,i) = 1 - \sqrt{3}\,i$. The sum $0 + 2\omega + \omega^2(1 + \sqrt{3}\,i)$ is $0$, so the triangle is equilateral.
3. $2i$, $2i\,\omega = -\sqrt{3} - i$ and $2i\,\omega^2 = \sqrt{3} - i$.
:::

## Exercises

::: solution exr:uni-list
(a) $\pm 1$ and $\pm\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. (b) $\pm 1$, $\pm i$ and $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$. (c) $1$, $\frac{\sqrt{3}}{2} + \frac{1}{2}\,i$, $\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ and $i$, at the angles $0^\circ$, $30^\circ$, $60^\circ$, $90^\circ$. The drawings are a regular hexagon, a regular octagon, and a quarter of a regular 12-gon.
:::

::: solution exr:uni-powers
(a) $15 = 2 \cdot 7 + 1$, so $\omega^{15} = \omega$. (b) $\omega^{-3} = \omega^{-3}\,\omega^7 = \omega^4$. (c) $50 = 7 \cdot 7 + 1$, so $\omega^{50} = \omega$. (d) $\overline{\omega^5} = \omega^2$ by @prop:uni-powers. (e) $\omega^4\,\omega^6 = \omega^{10} = \omega^3$.
:::

::: solution exr:uni-cube-roots
(a) $3$, $3\omega = -\frac{3}{2} + \frac{3\sqrt{3}}{2}\,i$ and $3\omega^2 = -\frac{3}{2} - \frac{3\sqrt{3}}{2}\,i$.

(b) $-i$ has the modulus $1$ and the angle $\frac{3\pi}{2}$. The roots have the angles $\frac{\pi}{2}$, $\frac{7\pi}{6}$, $\frac{11\pi}{6}$: they are $i$, $-\frac{\sqrt{3}}{2} - \frac{1}{2}\,i$ and $\frac{\sqrt{3}}{2} - \frac{1}{2}\,i$. Check: $i^3 = -i$.

(c) $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$. The roots are $2^{1/6}\left(\cos\theta + i\sin\theta\right)$ with $\theta = \frac{\pi}{12}$, $\frac{3\pi}{4}$, $\frac{17\pi}{12}$.
:::

::: solution exr:uni-square-roots
(a) $a^2 - b^2 = -3$, $2ab = -4$, $a^2 + b^2 = 5$. So $a^2 = 1$, and the roots are $1 - 2i$ and $-1 + 2i$.

(b) $a^2 - b^2 = 8$, $2ab = -6$, $a^2 + b^2 = 10$. So $a^2 = 9$, and the roots are $3 - i$ and $-3 + i$.

(c) $a^2 - b^2 = 0$, $2ab = 2$, $a^2 + b^2 = 2$. So $a^2 = 1$, and the roots are $1 + i$ and $-1 - i$.
:::

::: solution exr:uni-is-root
A root of unity has modulus $1$, so (d) and (f) are not roots of unity: their moduli are $\sqrt{2}$ and $\frac{\sqrt{2}}{2}$. The others are: (a) $n = 2$; (b) $n = 4$; (c) the angle is $\frac{\pi}{4}$, so $n = 8$; (e) this is $\omega$ for $n = 3$, so $n = 3$.
:::

::: solution exr:uni-quadratic
(a) $D = (3 + i)^2 - 4(2 + 2i) = -2i$, and $(1 - i)^2 = -2i$. So $z = \frac{3 + i \pm (1 - i)}{2}$, that is $z = 2$ or $z = 1 + i$. Check: $4 - 2(3 + i) + 2 + 2i = 0$.

(b) $D = i^2 - 8 = -9$, and $(3i)^2 = -9$. So $z = \frac{-i \pm 3i}{2}$, that is $z = i$ or $z = -2i$. Check: $i^2 + i \cdot i + 2 = 0$.
:::

::: solution exr:uni-z6
With $u = z^3$: $u^2 + 7u - 8 = (u - 1)(u + 8) = 0$, so $z^3 = 1$ or $z^3 = -8$. The first gives $1$ and $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. The second gives $-2$ times these: $-2$ and $1 \pm \sqrt{3}\,i$.
:::

::: solution exr:uni-sum-cos7
Take the real part of @eq:uni-sum-zero for $n = 7$: $\sum_{k = 0}^{6} \cos\frac{2\pi k}{7} = 0$. Since $\cos\frac{2\pi (7 - k)}{7} = \cos\left(2\pi - \frac{2\pi k}{7}\right) = \cos\frac{2\pi k}{7}$, the terms for $k$ and $7 - k$ are equal. So $1 + 2\left(\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7}\right) = 0$.
:::

::: solution exr:uni-power-sums
(a) $\omega^2$ is the $\omega$ of $n = 3$, so the sum is the sum of the cube roots of unity, $0$. (b) This is $\omega$ times the sum (a), so it is $0$. (c) By @prop:uni-power-sums with $n = 6$ and $m = 3$, the sum is $0$; indeed $\omega^3 = -1$ and the terms are $1, -1, 1, -1, 1, -1$. (d) $\omega^5 = \overline{\omega}$, so the product is $|1 + \omega|^2 = \left(\frac{3}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 = 3$.
:::

::: solution exr:uni-primitive-list
By @prop:uni-primitive, $k$ must have no common factor with $n$. For $n = 6$: $k = 1, 5$, two roots. For $n = 8$: $k = 1, 3, 5, 7$, four roots. For $n = 10$: $k = 1, 3, 7, 9$, four roots. The primitive sixth roots of unity are $\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:uni-hexagon
By @eq:uni-polygon with $c = 2 + i$, $v - c = 2$ and $\omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$, the vertices are $c + 2\omega^k$:
$$ 4 + i, \quad 3 + (1 + \sqrt{3})\,i, \quad 1 + (1 + \sqrt{3})\,i, \quad i, \quad 1 + (1 - \sqrt{3})\,i, \quad 3 + (1 - \sqrt{3})\,i. $$
:::

::: solution exr:uni-third-vertex
Here $b - a = 3 + i$. For the triangle on the left of the arrow from $a$ to $b$, $c = b + \omega(b - a)$ with $\omega = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$:
$$ c = \frac{5 - \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i. $$
For the other one, $c' = b + \overline{\omega}(b - a) = \frac{5 + \sqrt{3}}{2} + \frac{3 - 3\sqrt{3}}{2}\,i$ (@pit:uni-orientation).
:::

::: solution exr:uni-z4-real
(a) $-4$ has the modulus $4$ and the argument $\pi$. One fourth root is $\sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right) = 1 + i$. Multiply by $1, i, -1, -i$: the solutions are $1 + i$, $-1 + i$, $-1 - i$ and $1 - i$.

(b) $(z - 1 - i)(z - 1 + i) = (z - 1)^2 - i^2 = z^2 - 2z + 2$ and $(z + 1 - i)(z + 1 + i) = (z + 1)^2 + 1 = z^2 + 2z + 2$. Their product is $(z^2 + 2)^2 - (2z)^2 = z^4 + 4z^2 + 4 - 4z^2 = z^4 + 4$.
:::

::: hint exr:uni-cos-sum-alpha
Multiply @eq:uni-sum-zero by $\cos\alpha + i\sin\alpha$.
:::

::: solution exr:uni-cos-sum-alpha
By the rule for products in polar form, $(\cos\alpha + i\sin\alpha)\,\omega^k = \cos\left(\alpha + \frac{2\pi k}{n}\right) + i\sin\left(\alpha + \frac{2\pi k}{n}\right)$. The sum of these numbers over $k = 0, \dots, n - 1$ is $(\cos\alpha + i\sin\alpha)$ times the sum of @eq:uni-sum-zero, so it is $0$. Its real part is the sum of the cosines, and its imaginary part is the sum of the sines.
:::

::: hint exr:uni-golden
$1 - \omega^2 = (1 - \omega)(1 + \omega)$. Compute $|1 + \omega|^2 = (1 + \omega)(1 + \overline{\omega})$ with @eq:uni-cos72.
:::

::: solution exr:uni-golden
(a) $|1 - \omega^2| = |1 - \omega|\,|1 + \omega|$, so the diagonal divided by the side is $|1 + \omega|$. Now
$$ |1 + \omega|^2 = 2 + \omega + \overline{\omega} = 2 + 2\cos 72^\circ = 2 + \frac{\sqrt{5} - 1}{2} = \frac{3 + \sqrt{5}}{2} = \left(\frac{1 + \sqrt{5}}{2}\right)^2. $$
So $|1 + \omega| = \frac{1 + \sqrt{5}}{2}$.

(b) By the formula for the double angle, $2 + 2\cos 72^\circ = 2 + 2(2\cos^2 36^\circ - 1) = 4\cos^2 36^\circ$. So $|1 + \omega| = 2\cos 36^\circ$, and $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: hint exr:uni-order-divides
Divide $n$ by $d$ with remainder: $n = qd + r$ with $0 \le r < d$. Show that $\zeta^r = 1$.
:::

::: solution exr:uni-order-divides
With the hint, $\zeta^r = \zeta^n\,(\zeta^d)^{-q} = 1 \cdot 1 = 1$. Since $0 \le r < d$ and $d$ is the smallest power $d \ge 1$ that gives $1$, $r = 0$. So $d$ divides $n$. The number $\zeta$ is a $d$-th root of unity, and no smaller power $\zeta^m$ with $1 \le m < d$ is $1$, so it is a primitive $d$-th root of unity.

For $n = 12$: $d = 1$ gives $1$; $d = 2$ gives $\omega^6 = -1$; $d = 3$ gives $\omega^4, \omega^8$; $d = 4$ gives $\omega^3, \omega^9$; $d = 6$ gives $\omega^2, \omega^{10}$; $d = 12$ gives $\omega, \omega^5, \omega^7, \omega^{11}$. That is $1 + 1 + 2 + 2 + 2 + 4 = 12$.
:::

::: hint exr:uni-circle-triangle
For complex numbers, as for vectors, $|u + v|^2 + |u - v|^2 = 2|u|^2 + 2|v|^2$. Use it with $u = a$ and $v = b$.
:::

::: solution exr:uni-circle-triangle
Since $a + b = -c$, $|a + b| = |c| = 1$. By the rule of the hint, $|a - b|^2 = 2 + 2 - 1 = 3$, so $|a - b| = \sqrt{3}$. In the same way $|b - c| = |c - a| = \sqrt{3}$. All three sides are equal.
:::

::: hint exr:uni-sum-squares
Write $|z - \omega^k|^2 = (z - \omega^k)(\overline{z} - \overline{\omega^k})$ and use $|z| = |\omega^k| = 1$.
:::

::: solution exr:uni-sum-squares
With the hint, $|z - \omega^k|^2 = 2 - z\,\overline{\omega^k} - \overline{z}\,\omega^k$. Add over $k = 0, \dots, n - 1$. The sum of the $\omega^k$ is $0$ by @thm:uni-sum-zero, and so is the sum of their conjugates. The total is $2n$.
:::

::: hint exr:uni-binomial
Let $\omega$ be as in @eq:uni-omega for $n = 3$. Expand $(1 + 1)^n + (1 + \omega)^n + (1 + \omega^2)^n$ with the binomial theorem, and use @prop:uni-power-sums. Then note that $1 + \omega = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$.
:::

::: solution exr:uni-binomial
By the binomial theorem the sum of the hint is $\sum_{k} \binom{n}{k}(1 + \omega^k + \omega^{2k})$. By @prop:uni-power-sums the bracket is $3$ when 3 divides $k$ and $0$ otherwise. So the sum is $3$ times the left side of the exercise. Now $1 + \omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$, and $1 + \omega^2$ is its conjugate. By De Moivre's formula, $(1 + \omega)^n + (1 + \omega^2)^n = 2\cos\frac{n\pi}{3}$. So the sum is $2^n + 2\cos\frac{n\pi}{3}$.
:::

::: hint exr:uni-napoleon
Let $a$, $b$, $c$ be counterclockwise, and let $\omega$ be as in @prop:uni-equilateral. The triangle on the side $bc$ is $c$, $b$, $p$ counterclockwise, so $c + \omega b + \omega^2 p = 0$. Find $p$ and the centre $g_1 = \frac{b + c + p}{3}$. Do the same for the other sides, and test $g_1 + \omega g_2 + \omega^2 g_3$.
:::

::: solution exr:uni-napoleon
From the hint, $p = -\omega c - \omega^2 b$ and $g_1 = \frac{1}{3}\left((1 - \omega^2)\,b + (1 - \omega)\,c\right)$. In the same way, with the triangles $a, c, q$ and $b, a, r$, the centres are $g_2 = \frac{1}{3}\left((1 - \omega^2)\,c + (1 - \omega)\,a\right)$ and $g_3 = \frac{1}{3}\left((1 - \omega^2)\,a + (1 - \omega)\,b\right)$. In $3(g_1 + \omega g_2 + \omega^2 g_3)$ the factor of $a$ is $\omega(1 - \omega) + \omega^2(1 - \omega^2) = \omega - \omega^4 = 0$. The factor of $b$ is $(1 - \omega^2) + \omega^2(1 - \omega) = 1 - \omega^3 = 0$, and the factor of $c$ is $(1 - \omega) + \omega(1 - \omega^2) = 1 - \omega^3 = 0$. So $g_1 + \omega g_2 + \omega^2 g_3 = 0$. The centres are not all at one point. Indeed, $g_1 + g_2 + g_3 = \frac{1}{3}(2 - \omega - \omega^2)(a + b + c) = a + b + c$, so one common point would be the centroid of $abc$, which is inside the triangle, but $g_1$ is outside it. If two centres were equal, the equation would make the third one equal too. By @prop:uni-equilateral, $g_1$, $g_2$, $g_3$ is an equilateral triangle.
:::
