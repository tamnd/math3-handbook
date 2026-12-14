---
title: Solutions
---

## Check yourself

::: answer chk:polar-argument
1. $\arg(3i) = \pi/2$, $\arg(-5) = \pi$ and $\arg(1 - i) = -\pi/4$.
2. Here $a < 0$ and $b > 0$, so $\arg z = \arctan(-\sqrt{3}) + \pi = -\pi/3 + \pi = 2\pi/3$.
3. No. The number $-\pi$ is an argument of $-2$, but it is not in $(-\pi, \pi]$. The principal argument is $\arg(-2) = \pi$.
4. For example $\pi/2$, $5\pi/2$ and $-3\pi/2$.
:::

::: answer chk:polar-form
1. $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, $-3 = 3(\cos\pi + i\sin\pi)$ and $-2i = 2\left(\cos\left(-\frac{\pi}{2}\right) + i\sin\left(-\frac{\pi}{2}\right)\right)$.
2. $6\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right) = 3 + 3\sqrt{3}\,i$.
3. No, because of the minus sign. It is $3\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$.
4. $\overline{z} = 2\left(\cos\left(-\frac{\pi}{5}\right) + i\sin\left(-\frac{\pi}{5}\right)\right)$ and $-z = 2\left(\cos\frac{6\pi}{5} + i\sin\frac{6\pi}{5}\right)$. With the principal argument, $-z = 2\left(\cos\left(-\frac{4\pi}{5}\right) + i\sin\left(-\frac{4\pi}{5}\right)\right)$.
:::

::: answer chk:polar-product
1. $6\left(\cos\frac{\pi}{2} + i\sin\frac{\pi}{2}\right) = 6i$.
2. $|3 + 4i| \cdot |5 - 12i| = 5 \cdot 13 = 65$.
3. Multiplication by $-2$ is a half turn about $0$ and a stretch by $2$. Multiplication by $3i$ is a quarter turn counterclockwise and a stretch by $3$.
4. $\arg z + \arg w = -\pi/2 - \pi/2 = -\pi$. But $zw = (-i)^2 = -1$, so $\arg(zw) = \pi$. The two angles differ by $2\pi$.
:::

::: answer chk:polar-rotations
1. $3\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right) = \frac{3}{2} + \frac{3\sqrt{3}}{2}\,i$.
2. The half turn about $1$ sends $z$ to $2 \cdot 1 - z = 2 - (2 + i) = -i$.
3. With $a = 0$ and $b = 2$: $b + i(b - a) = 2 + 2i$ and $a + i(b - a) = 2i$.
:::

## Exercises

::: solution exr:polar-args-basic
(a) $0$. (b) $-\pi/2$. (c) Second quadrant: $\arctan(-1) + \pi = 3\pi/4$. (d) Fourth quadrant, $a > 0$: $\arctan(-1/\sqrt{3}) = -\pi/6$. (e) Third quadrant: $\arctan\sqrt{3} - \pi = \pi/3 - \pi = -2\pi/3$.
:::

::: solution exr:polar-to-cartesian
(a) $\sqrt{2} + \sqrt{2}\,i$. (b) $-3$. (c) $4\left(\frac{\sqrt{3}}{2} - \frac{1}{2}\,i\right) = 2\sqrt{3} - 2i$. (d) $-\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:polar-to-polar
(a) $5\left(\cos\frac{\pi}{2} + i\sin\frac{\pi}{2}\right)$. (b) $2(\cos\pi + i\sin\pi)$. (c) $\sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$. (d) $2\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)$.

(e) The modulus is $\sqrt{27 + 9} = 6$. The number lies in the third quadrant, so the argument is $\arctan\frac{1}{\sqrt{3}} - \pi = \frac{\pi}{6} - \pi = -\frac{5\pi}{6}$. So $-3\sqrt{3} - 3i = 6\left(\cos\left(-\frac{5\pi}{6}\right) + i\sin\left(-\frac{5\pi}{6}\right)\right)$.
:::

::: solution exr:polar-multiply-basic
$zw = 8\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right) = 4 + 4\sqrt{3}\,i$, since $\frac{\pi}{12} + \frac{\pi}{4} = \frac{\pi}{3}$. And $w/z = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) = \sqrt{3} + i$, since $\frac{\pi}{4} - \frac{\pi}{12} = \frac{\pi}{6}$.
:::

::: solution exr:polar-times-i-basic
$iz = -5 + 2i$, a quarter turn counterclockwise. $-z = -2 - 5i$, a half turn. $-iz = 5 - 2i$, a quarter turn clockwise. The four points are the corners of a square with centre $0$.
:::

::: solution exr:polar-arg-traps
(a) In this book $\arg(-i) = -\pi/2$ and $\arg(-1 - i) = -3\pi/4$. With the range $[0, 2\pi)$ the values are $3\pi/2$ and $5\pi/4$.

(b) The number $-2 - 2\sqrt{3}\,i$ lies in the third quadrant, but $\arctan\sqrt{3} = \pi/3$ is an angle in the first quadrant. The arctangent gives the direction of the opposite number $2 + 2\sqrt{3}\,i$. By @eq:polar-arg-formula, the correct value is $\pi/3 - \pi = -2\pi/3$.

(c) By @ex:polar-convert, $\arg z = 5\pi/6$, so $\arg z + \arg w = 5\pi/3$. The product is $zw = 3 - 2\sqrt{3}\,i + i^2 = 2 - 2\sqrt{3}\,i$. It lies in the fourth quadrant, and $\arg(zw) = \arctan(-\sqrt{3}) = -\pi/3$. The two angles differ by $5\pi/3 - (-\pi/3) = 2\pi$.

(d) For the negative real numbers. There $\overline{z} = z$ and $\arg \overline{z} = \pi$, but $-\arg z = -\pi$. For every other $z \ne 0$, $-\arg z$ is an argument of $\overline{z}$ by @eq:polar-conjugate, and it lies in $(-\pi, \pi)$.
:::

::: solution exr:polar-not-polar
(a) A half turn removes the minus sign: $3\left(\cos\frac{6\pi}{5} + i\sin\frac{6\pi}{5}\right)$. With the principal argument $\frac{6\pi}{5} - 2\pi = -\frac{4\pi}{5}$, it is $3\left(\cos\left(-\frac{4\pi}{5}\right) + i\sin\left(-\frac{4\pi}{5}\right)\right)$.

(b) $2\left(\cos\left(-\frac{\pi}{7}\right) + i\sin\left(-\frac{\pi}{7}\right)\right)$.

(c) $\sin\frac{\pi}{3} = \cos\frac{\pi}{6}$ and $\cos\frac{\pi}{3} = \sin\frac{\pi}{6}$, so the number is $4\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$.
:::

::: solution exr:polar-exact-cos
Multiplied out: $(\sqrt{3} + i)(1 + i) = \sqrt{3} + \sqrt{3}\,i + i - 1 = (\sqrt{3} - 1) + (\sqrt{3} + 1)i$. In polar form, $\sqrt{3} + i = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$ and $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, so the product is $2\sqrt{2}\left(\cos\frac{5\pi}{12} + i\sin\frac{5\pi}{12}\right)$. Compare the real parts and the imaginary parts:
$$ \cos\frac{5\pi}{12} = \frac{\sqrt{3} - 1}{2\sqrt{2}} = \frac{\sqrt{6} - \sqrt{2}}{4}, \qquad \sin\frac{5\pi}{12} = \frac{\sqrt{3} + 1}{2\sqrt{2}} = \frac{\sqrt{6} + \sqrt{2}}{4}. $$
:::

::: solution exr:polar-modulus-product
The modulus of a product is the product of the moduli, and the modulus of a quotient is the quotient of the moduli. With $|1 + 2i| = \sqrt{5}$, $|3 - 4i| = 5$ and $|2 - i| = \sqrt{5}$, the result is $\dfrac{(\sqrt{5})^3 \cdot 5}{(\sqrt{5})^2} = 5\sqrt{5}$.
:::

::: solution exr:polar-rotate-point
Here $z - c = 3 - i$, with modulus $\sqrt{10}$.

(a) $i(3 - i) = 1 + 3i$, so $z' = 2 + 5i$.

(b) $-(3 - i) = -3 + i$, so $z' = -2 + 3i$.

(c) $\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right)(3 - i) = \frac{3 + \sqrt{3}}{2} + \frac{3\sqrt{3} - 1}{2}\,i$, so $z' = \frac{5 + \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i$.

In each case $z' - c$ is $z - c$ times a number with modulus $1$, so $|z' - c| = \sqrt{10}$.
:::

::: solution exr:polar-square
Here $b - a = 3 + i$ and $i(b - a) = -1 + 3i$. The square on the left of the arrow from $a$ to $b$ has the corners $b + i(b - a) = 3 + 5i$ and $a + i(b - a) = 4i$. The square on the right has the corners $b - i(b - a) = 5 - i$ and $a - i(b - a) = 2 - 2i$.
:::

::: solution exr:polar-region
(a) The ray from $0$ at the angle $\pi/3$, without the point $0$. The opposite ray has the principal argument $\pi/3 - \pi = -2\pi/3$, so it is not part of the set.

(b) A part of a ring: the points between the circles of radius $1$ and $2$ about $0$, and between the rays at the angles $\pi/4$ and $3\pi/4$, with the boundary.

(c) The points with $\pi/2 < \arg z \le \pi$: the second quadrant without the imaginary axis, together with the negative real axis.
:::

::: hint exr:polar-arg-sum-rule
A number with a positive real part has its principal argument in $(-\pi/2, \pi/2)$.
:::

::: solution exr:polar-arg-sum-rule
Both $\arg z$ and $\arg w$ lie in $(-\pi/2, \pi/2)$, so their sum lies in $(-\pi, \pi)$. By @cor:polar-mod-arg the sum is an argument of $zw$. The principal argument is the only argument in $(-\pi, \pi]$, so $\arg(zw) = \arg z + \arg w$.

For the example, let $z = 1 + i$ and $w = -\sqrt{3} + i$, with $\arg z = \pi/4$ and $\arg w = 5\pi/6$. The sum is $13\pi/12 > \pi$. The product is $zw = (-1 - \sqrt{3}) + (1 - \sqrt{3})i$, in the third quadrant, and $\arg(zw) = 13\pi/12 - 2\pi = -11\pi/12$.
:::

::: hint exr:polar-two-rotations
Write both rotations with @eq:polar-rotate-about, and put the result of the first into the second. The half turn about $c$ sends $z$ to $2c - z$.
:::

::: solution exr:polar-two-rotations
(a) The first turn sends $z$ to $iz$. The second sends $p$ to $1 + i(p - 1)$. Together, $z$ goes to $1 + i(iz - 1) = 1 - z - i = -z + (1 - i)$.

(b) The half turn about $c$ sends $z$ to $2c - z$. This is the map of (a) when $2c = 1 - i$, so $c = \frac{1}{2} - \frac{1}{2}\,i$. The turns add to $\pi/2 + \pi/2 = \pi$, as for two turns about $0$, but the centre moves.
:::

::: hint exr:polar-equilateral-test
The triangle is equilateral exactly when $w = uz$ or $w = \overline{u}z$, with $u = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$. Show that $u$ and $\overline{u}$ are the two roots of $t^2 - t + 1 = 0$, and put $t = w/z$.
:::

::: solution exr:polar-equilateral-test
First, the triangle $0$, $z$, $w$ is equilateral exactly when $w = uz$ or $w = \overline{u}z$. If $w = uz$, then $|w| = |z|$, and $|w - z| = |u - 1|\,|z| = |z|$, because $u - 1 = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ has modulus $1$. The case $w = \overline{u}z$ is the same. Conversely, in an equilateral triangle the angle at $0$ is $\pi/3$ and $|w| = |z|$, so $w$ is $z$ turned about $0$ through $\pi/3$ or through $-\pi/3$.

Next, $u + \overline{u} = 2\cos\frac{\pi}{3} = 1$ and $u\overline{u} = |u|^2 = 1$. So $(t - u)(t - \overline{u}) = t^2 - t + 1$, and the roots of $t^2 - t + 1 = 0$ are exactly $u$ and $\overline{u}$. Put $t = w/z$ and multiply by $z^2 \ne 0$: $w = uz$ or $w = \overline{u}z$ exactly when $w^2 - zw + z^2 = 0$.
:::

::: hint exr:polar-cosine-rule
Use $|p|^2 = p\,\overline{p}$, and $q + \overline{q} = 2\operatorname{Re} q$ for $q = z\overline{w}$.
:::

::: solution exr:polar-cosine-rule
We have $|z + w|^2 = (z + w)(\overline{z} + \overline{w}) = z\overline{z} + w\overline{w} + z\overline{w} + \overline{z}w$. Here $z\overline{z} = r^2$ and $w\overline{w} = s^2$. The number $\overline{z}w$ is the conjugate of $z\overline{w}$, so the last two terms add to $2\operatorname{Re}(z\overline{w})$. By @eq:polar-conjugate and @thm:polar-product, $z\overline{w} = rs\big(\cos(\alpha - \beta) + i\sin(\alpha - \beta)\big)$, so $\operatorname{Re}(z\overline{w}) = rs\cos(\alpha - \beta)$.

This is $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v}$ with @thm:dot-cosine of Chapter 3, since $\alpha - \beta$ is an angle between the arrows of $z$ and $w$.
:::

::: hint exr:polar-arctan-sum
Since $\operatorname{Re}(2 + i) > 0$, $\arg(2 + i) = \arctan\frac{1}{2}$. Then use @exr:polar-arg-sum-rule.
:::

::: solution exr:polar-arctan-sum
$(2 + i)(3 + i) = 6 + 2i + 3i + i^2 = 5 + 5i$, so $\arg\big((2 + i)(3 + i)\big) = \pi/4$. Both factors have a positive real part, with $\arg(2 + i) = \arctan\frac{1}{2}$ and $\arg(3 + i) = \arctan\frac{1}{3}$. By @exr:polar-arg-sum-rule, $\arctan\frac{1}{2} + \arctan\frac{1}{3} = \arg(5 + 5i) = \frac{\pi}{4}$.
:::

::: hint exr:polar-napoleon
Let the corners $a$, $b$, $c$ go round counterclockwise, and let $v = \cos\left(-\frac{\pi}{3}\right) + i\sin\left(-\frac{\pi}{3}\right)$. The outer triangle on the side $ab$ has the third corner $a + v(b - a)$, and its centre is the mean of its three corners. Compute the three centres, and test the condition of @exr:polar-equilateral-test for two sides of their triangle. The facts $v^2 = v - 1$ and $v^3 = -1$ help.
:::
