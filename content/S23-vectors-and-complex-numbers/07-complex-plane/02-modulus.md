---
title: The modulus
---

The point $z = a + bi$ has the distance $\sqrt{a^2 + b^2}$ from 0, by Pythagoras' theorem (@prop:coord-length). This distance is the size of a complex number.

::: definition def:plane-modulus (Modulus)
The **modulus** of the complex number $z = a + bi$ is the real number
$$ |z| = \sqrt{a^2 + b^2}. $$
It is the distance from $0$ to the point $z$, and the [[length>]] of the vector $(a, b)$.
:::

::: lean def:plane-modulus
:::

For example $|3 + 4i| = \sqrt{9 + 16} = 5$ (@fig:plane-modulus (a)), $|-5 + 12i| = 13$, $|-2i| = 2$ and $|1 + i| = \sqrt{2}$. For a real number $a = a + 0i$ the modulus is $\sqrt{a^2}$, the absolute value of $a$. So the symbol $|z|$ means the same thing as before when $z$ is real.

::: pitfall pit:plane-modulus-i (No $i$ under the root)
$|3 + 4i|$ is not $\sqrt{3^2 + (4i)^2} = \sqrt{9 - 16}$. The formula uses the imaginary part, which is the real number 4 (@pit:cx-imaginary-part). A modulus is never negative, and it is 0 only for $z = 0$.
:::

Complex numbers have no order (@pit:cx-no-order), but their moduli are real numbers and have one. So $|1 + 2i| < |3 + 4i|$ makes sense: the point $1 + 2i$ is nearer to 0. Many numbers have the same modulus. All points with $|z| = 5$ lie on the circle with centre 0 and radius 5.

## Rules of the modulus

::: proposition prop:plane-modulus-rules (Rules of the modulus)
For all complex numbers $z$ and $w$:

(a) $|z|^2 = z\overline{z}$;

(b) $|\overline{z}| = |z|$ and $|-z| = |z|$;

(c) $|zw| = |z|\,|w|$;

(d) $\left|\frac{z}{w}\right| = \frac{|z|}{|w|}$ if $w \ne 0$;

(e) $|\operatorname{Re} z| \le |z|$ and $|\operatorname{Im} z| \le |z|$.
:::

::: proof
Let $z = a + bi$. (a) By @prop:cx-conj-rules (b), $z\overline{z} = a^2 + b^2 = |z|^2$. (b) $\overline{z} = a - bi$ and $-z = -a - bi$, and the squares of $\pm a$ and $\pm b$ are $a^2$ and $b^2$.

(c) By (a) and @prop:cx-conj-rules (c), $|zw|^2 = zw\,\overline{zw} = z\overline{z}\,w\overline{w} = |z|^2 |w|^2$. Both $|zw|$ and $|z|\,|w|$ are not negative, so they are equal.

(d) By (c), $|w| \left|\frac{z}{w}\right| = \left|w \cdot \frac{z}{w}\right| = |z|$. Divide by $|w| > 0$.

(e) $a^2 \le a^2 + b^2$ and $b^2 \le a^2 + b^2$. Take square roots.
:::

::: lean prop:plane-modulus-rules
:::

Rule (c) saves work. Without expanding, $|(1 + 2i)^4| = |1 + 2i|^4 = (\sqrt{5})^4 = 25$. Check: $(1 + 2i)^2 = -3 + 4i$ and $(-3 + 4i)^2 = -7 - 24i$, and $\sqrt{49 + 576} = 25$. By rule (d), $\left|\frac{3 + 4i}{5 - 12i}\right| = \frac{5}{13}$.

::: example ex:plane-sqrt
Find the square roots of $8 - 6i$.

Let $(x + yi)^2 = 8 - 6i$. The parts give $x^2 - y^2 = 8$ and $2xy = -6$. Rule (c) gives a third equation: $|x + yi|^2 = |8 - 6i| = 10$, so $x^2 + y^2 = 10$. Add and subtract: $x^2 = 9$ and $y^2 = 1$. Since $xy = -3 < 0$, $x$ and $y$ have opposite signs. The square roots are $3 - i$ and $-3 + i$. Check: $(3 - i)^2 = 9 - 6i - 1 = 8 - 6i$.
:::

This is the faster way that @sec:quadratics promised: the modulus gives $x^2 + y^2$ at once, with no equation of degree 4.

## Distance

The arrow from the point $w$ to the point $z$ is the vector of $z - w$ (Section 1). Its length is the distance between the two points. So for $z = a + bi$ and $w = c + di$,
$$ \text{the distance between } z \text{ and } w = |z - w| = \sqrt{(a - c)^2 + (b - d)^2}. $$ {#eq:plane-distance}
This is the distance formula of Chapter 2 (@eq:coord-distance). Since $|w - z| = |-(z - w)| = |z - w|$, the order does not matter.

::: figure fig:plane-modulus {fig=s23-plane-modulus width=0.85}
(a) The modulus of $z = 3 + 4i$ is the hypotenuse of a right triangle with legs 3 and 4. (b) The distance between $z = 1 + 4i$ and $w = 5 + i$ is $|z - w| = |-4 + 3i| = 5$.
:::

## The triangle inequality

The three points $0$, $z$ and $z + w$ are the corners of a triangle, with sides of lengths $|z|$, $|w|$ and $|z + w|$ (@fig:plane-triangle). A side of a triangle is not longer than the sum of the other two sides, as Chapter 1 noted for vectors. With complex numbers we can prove this by computation.

::: theorem thm:plane-triangle (Triangle inequality)
For all complex numbers $z$ and $w$,
$$ |z + w| \le |z| + |w|. $$ {#eq:plane-triangle}
Equality holds exactly when $z = 0$, or when $w = tz$ for a real number $t \ge 0$.
:::

::: proof
By @prop:plane-modulus-rules (a) and @prop:cx-conj-rules (c),
$$ |z + w|^2 = (z + w)(\overline{z} + \overline{w}) = |z|^2 + |w|^2 + \overline{z}w + z\overline{w}. $$
The number $z\overline{w}$ is the conjugate of $\overline{z}w$, so the last two terms add to $2\operatorname{Re}(\overline{z}w)$. By rules (e), (c) and (b), $\operatorname{Re}(\overline{z}w) \le |\overline{z}w| = |z|\,|w|$. So
$$ |z + w|^2 \le |z|^2 + |w|^2 + 2|z|\,|w| = (|z| + |w|)^2, $$
and taking square roots gives @eq:plane-triangle. Equality holds exactly when $\operatorname{Re}(\overline{z}w) = |\overline{z}w|$, that is when $\overline{z}w$ is a real number $s \ge 0$. If $z \ne 0$, multiply $\overline{z}w = s$ by $z$: then $|z|^2 w = sz$, so $w = tz$ with $t = \frac{s}{|z|^2} \ge 0$. Conversely, $w = tz$ with $t \ge 0$ gives $\overline{z}w = t|z|^2 \ge 0$.
:::

::: lean thm:plane-triangle
:::

::: figure fig:plane-triangle {fig=s23-plane-triangle width=0.8}
(a) For $z = 3 + i$ and $w = 1 + 2i$, the side $|z + w| = 5$ is shorter than $|z| + |w| = \sqrt{10} + \sqrt{5} \approx 5.40$. (b) For $w = 2z$ the triangle is flat, and $|z + w| = |z| + |w|$.
:::

::: example ex:plane-triangle
Let $|z| = 2$. How large and how small can $|z + 3 - 4i|$ be?

By @thm:plane-triangle, $|z + (3 - 4i)| \le |z| + |3 - 4i| = 2 + 5 = 7$. Also $3 - 4i = (z + 3 - 4i) + (-z)$, so $5 \le |z + 3 - 4i| + 2$, and $|z + 3 - 4i| \ge 3$. Both bounds are reached: $z = \frac{2}{5}(3 - 4i)$ gives 7, and $z = -\frac{2}{5}(3 - 4i)$ gives 3.
:::

::: remark rem:plane-dot (The dot product inside a product)
Let $z = a + bi$ and $w = c + di$. Then
$$ \overline{z}w = (a - bi)(c + di) = (ac + bd) + (ad - bc)i. $$
The real part $ac + bd$ is the [[dot-product>|dot product]] of the vectors $(a, b)$ and $(c, d)$ (Chapter 3). So the arrows of $z \ne 0$ and $w \ne 0$ are perpendicular exactly when $\overline{z}w$ is purely imaginary. The imaginary part $ad - bc$ is the number of @eq:coord-parallel, so the arrows are parallel exactly when $\overline{z}w$ is real.
:::

::: check chk:plane-modulus
1. Compute $|6 - 8i|$, $|-7|$, $|5i|$ and $|2 + 3i|$.
2. Compute $|(3 - 4i)^3|$ and $\left|\frac{1 + i}{1 - i}\right|$ without expanding.
3. Find the distance between $2 - i$ and $-1 + 3i$.
4. Are the arrows of $2 + i$ and $-1 + 2i$ perpendicular?
:::
