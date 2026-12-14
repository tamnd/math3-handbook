---
title: Solutions
---

## Check yourself

::: answer chk:cx-cubic
1. $p = 9$ and $q = 28$, so $\frac{q^2}{4} - \frac{p^3}{27} = 196 - 27 = 169$ and its square root is 13. The values of $t$ are $14 + 13 = 27$ and $14 - 13 = 1$, with the cube roots 3 and 1, so $x = 3 + 1 = 4$. Check: $64 = 36 + 28$.
2. For $x^3 = 6x + 2$ the number is $1 - 8 = -7$, which is negative. For $x^3 = 3x + 5$ it is $\frac{25}{4} - 1 = \frac{21}{4}$, which is positive. Only the first equation needs the square root of a negative number.
3. $1 + 2\sqrt{-1} + \left(\sqrt{-1}\right)^2 = 2\sqrt{-1}$.
:::

::: answer chk:cx-numbers
1. $-2$ and $5$; $7$ and $0$; $0$ and $-1$; $\frac{1}{2}$ and $-\frac{3}{2}$.
2. $0 + 4i$ and $-\frac{1}{3}i$ are purely imaginary, $\pi$ is real, and $2 - i$ is neither.
3. $2x = 6$ and $x + y = 1$, so $x = 3$ and $y = -2$.
:::

::: answer chk:cx-arithmetic
1. $2 + 3i$, $4 - 7i$, and $-3 + 15i + 2i - 10i^2 = 7 + 17i$.
2. $i^7 = i^4 i^3 = -i$, $i^{100} = (i^4)^{25} = 1$, and $i^{2027} = -i$ because $2027 = 4 \cdot 506 + 3$.
3. $(1 - i)^2 = 1 - 2i + i^2 = -2i$ and $(1 - i)^4 = (-2i)^2 = -4$.
:::

::: answer chk:cx-conjugate
1. $4 + 7i$, $3i$ and $6$.
2. $25 + 4 = 29$.
3. $\frac{(2 + 3i)(1 - i)}{2} = \frac{2 - 2i + 3i - 3i^2}{2} = \frac{5}{2} + \frac{1}{2}i$. Check: $\left(\frac{5}{2} + \frac{1}{2}i\right)(1 + i) = \frac{5}{2} + \frac{5}{2}i + \frac{1}{2}i - \frac{1}{2} = 2 + 3i$. And $\frac{1}{3 - 4i} = \frac{3 + 4i}{25}$.
:::

::: answer chk:cx-quadratics
1. $z = \pm 5i$, and $z = \pm i\sqrt{8} = \pm 2\sqrt{2}\,i$.
2. $D = 16 - 52 = -36$, so $z = \frac{-4 \pm 6i}{2} = -2 \pm 3i$.
3. The other solution is $2 + 5i$. The sum is 4 and the product is $4 + 25 = 29$, so $z^2 - 4z + 29 = 0$.
4. No. $\sqrt{-2} \cdot \sqrt{-8} = i\sqrt{2} \cdot i\sqrt{8} = i^2 \sqrt{16} = -4$.
:::

## Exercises

::: solution exr:cx-parts
(a) $6$ and $-1$, neither. (b) $-4$ and $0$, real. (c) $0$ and $7$, purely imaginary. (d) $\frac{2}{3}$ and $\frac{1}{3}$, neither. (e) $i^2 = -1$, so $-1$ and $0$, real. (f) $0$ and $0$, real. It is not purely imaginary, because its imaginary part is 0.
:::

::: solution exr:cx-compute
(a) $6 - 2i$. (b) $2 + 4i$. (c) $8 - 12i + 2i - 3i^2 = 11 - 10i$. (d) $1 + 4i + 4i^2 = -3 + 4i$. (e) $4 - i^2 = 5$. (f) $i - i^2 = 1 + i$. (g) $(1 + i)^2 (1 + i) = 2i(1 + i) = -2 + 2i$.
:::

::: solution exr:cx-powers
(a) $i^9 = i^8 \cdot i = i$. (b) $i^{15} = i^{12} \cdot i^3 = -i$. (c) $42 = 4 \cdot 10 + 2$, so $i^{42} = -1$. (d) $(-i)^5 = -i^5 = -i$. (e) Two full turns of the cycle, each with the sum $i - 1 - i + 1 = 0$, so the sum is 0. (f) $i^3 = -i$, and $\frac{1}{-i} = i$ because $(-i) \cdot i = 1$.
:::

::: solution exr:cx-conjugates
$\overline{z} = 2 + 5i$, $\overline{w} = -1 - 3i$, $z\overline{z} = 4 + 25 = 29$, $z + \overline{z} = 4$ and $z - \overline{z} = -10i$. Next, $zw = -2 + 6i + 5i - 15i^2 = 13 + 11i$, so $\overline{zw} = 13 - 11i$. Also $\overline{z}\,\overline{w} = (2 + 5i)(-1 - 3i) = -2 - 6i - 5i - 15i^2 = 13 - 11i$. The two are equal, as @prop:cx-conj-rules (c) says.
:::

::: solution exr:cx-solve-simple
(a) $\pm 4i$. (b) $\pm i\sqrt{7}$. (c) $\pm 3i$. (d) $D = 4 - 8 = -4$, so $z = \frac{-2 \pm 2i}{2} = -1 \pm i$.
:::

::: solution exr:cx-root-pitfall
(a) $\sqrt{-3} \cdot \sqrt{-12} = i\sqrt{3} \cdot i\sqrt{12} = i^2 \sqrt{36} = -6$, but $\sqrt{(-3)(-12)} = \sqrt{36} = 6$.

(b) $\sqrt{-3} \cdot \sqrt{12} = i\sqrt{36} = 6i$, and $\sqrt{-36} = 6i$. These agree.

(c) The rule fails in (a), because both numbers under the roots are negative, and the two factors $i$ give $i^2 = -1$.
:::

::: solution exr:cx-divide
(a) $\frac{(1 + 3i)(1 + i)}{2} = \frac{1 + i + 3i + 3i^2}{2} = \frac{-2 + 4i}{2} = -1 + 2i$. Check: $(-1 + 2i)(1 - i) = -1 + i + 2i - 2i^2 = 1 + 3i$.

(b) $\frac{(4 - 2i)(-i)}{i \cdot (-i)} = -4i + 2i^2 = -2 - 4i$.

(c) $\frac{5(2 + i)}{5} = 2 + i$.

(d) $\frac{(2 + i)(3 - 4i)}{25} = \frac{6 - 8i + 3i - 4i^2}{25} = \frac{10 - 5i}{25} = \frac{2}{5} - \frac{1}{5}i$.
:::

::: solution exr:cx-equal-solve
(a) $2x - y = 1$ and $x + y = 5$. Add: $3x = 6$, so $x = 2$ and $y = 3$.

(b) $x + yi = \frac{7 + 4i}{1 + 2i} = \frac{(7 + 4i)(1 - 2i)}{5} = \frac{7 - 14i + 4i - 8i^2}{5} = \frac{15 - 10i}{5} = 3 - 2i$, so $x = 3$ and $y = -2$.
:::

::: solution exr:cx-real-condition
$(1 + ti)(2 + i) = 2 + i + 2ti + ti^2 = (2 - t) + (1 + 2t)i$. It is real when $1 + 2t = 0$, that is $t = -\frac{1}{2}$, and then it is $\frac{5}{2}$. It is purely imaginary when $2 - t = 0$ and $1 + 2t \ne 0$, that is $t = 2$, and then it is $5i$.
:::

::: solution exr:cx-quadratics
(a) $D = 36 - 52 = -16$, so $z = \frac{6 \pm 4i}{2} = 3 \pm 2i$.

(b) $D = 4 - 12 = -8$, so $z = \frac{2 \pm i\sqrt{8}}{6} = \frac{1 \pm i\sqrt{2}}{3}$.

(c) $D = 1 - 4 = -3$, so $z = \frac{-1 \pm i\sqrt{3}}{2}$. The sum is $-1 = -\frac{b}{a}$, and the product is $\frac{1}{4} + \frac{3}{4} = 1 = \frac{c}{a}$.
:::

::: solution exr:cx-from-roots
(a) The other solution is $-1 - 4i$. The sum is $-2$ and the product is $1 + 16 = 17$, so $z^2 + 2z + 17 = 0$.

(b) The sum is 0 and the product is $-4i^2 = 4$, so $z^2 + 4 = 0$.

(c) No. With real coefficients, either both solutions are real, or the discriminant is negative and the solutions are conjugates. The number $i$ is not real, so the other solution must be $\overline{i} = -i$, not $1 + i$.
:::

::: solution exr:cx-sqrt
For $-5 + 12i$: $x^2 - y^2 = -5$ and $xy = 6$. With $y = \frac{6}{x}$ we get $x^4 + 5x^2 - 36 = 0$, so $(x^2 + 9)(x^2 - 4) = 0$ and $x^2 = 4$. The roots are $2 + 3i$ and $-2 - 3i$. Check: $(2 + 3i)^2 = 4 + 12i - 9 = -5 + 12i$.

For $2i$: $x^2 - y^2 = 0$ and $xy = 1$. So $y = x$ or $y = -x$, and $xy = 1 > 0$ excludes $y = -x$. Then $x^2 = 1$, and the roots are $1 + i$ and $-1 - i$. Check: $(1 + i)^2 = 2i$.
:::

::: solution exr:cx-false-proof
The third step, $\sqrt{-1} \cdot \sqrt{-1} = \sqrt{(-1)(-1)}$, is wrong. It uses the rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ with $a$ and $b$ both negative, and there the rule is false (@pit:cx-root-product). The correct value is $\sqrt{-1} \cdot \sqrt{-1} = i \cdot i = -1$.
:::

::: solution exr:cx-cardano-use
$p = 6$ and $q = 6$, so $\frac{q^2}{4} - \frac{p^3}{27} = 9 - 8 = 1$. The values of $t$ are $3 + 1 = 4$ and $3 - 1 = 2$, so $x = \sqrt[3]{4} + \sqrt[3]{2}$. Check: $uv = \sqrt[3]{8} = 2$, so $3uv = 6$, and $u^3 + v^3 = 4 + 2 = 6$. By the expansion of $(u + v)^3$ in Section 1, $x^3 = 3uv \cdot x + (u^3 + v^3) = 6x + 6$.
:::

::: solution exr:cx-bombelli-other
$x^3 - 15x - 4 = (x - 4)(x^2 + 4x + 1)$. The equation $x^2 + 4x + 1 = 0$ has $D = 16 - 4 = 12$, so $x = \frac{-4 \pm \sqrt{12}}{2} = -2 \pm \sqrt{3}$. These are the two other points where the graph of @fig:cx-opening crosses the $x$-axis, near $-3.73$ and $-0.27$.
:::

::: hint exr:cx-associative
Compute $zw$ first and multiply by $u$, then compute $wu$ first. Each part of the result is a sum of four products of three letters.
:::

::: solution exr:cx-associative
$zw = (ac - bd) + (ad + bc)i$, so
$$ (zw)u = (ace - bde - adf - bcf) + (acf - bdf + ade + bce)i. $$
$wu = (ce - df) + (cf + de)i$, so
$$ z(wu) = (ace - adf - bcf - bde) + (acf + ade + bce - bdf)i. $$
The real parts have the same four terms, and so do the imaginary parts.
:::

::: hint exr:cx-sqrt-general
For (a), the two real equations are $x^2 - y^2 = a$ and $2xy = b$. Compute $(x^2 + y^2)^2 = (x^2 - y^2)^2 + (2xy)^2$.
:::

::: solution exr:cx-sqrt-general
(a) $(x^2 + y^2)^2 = (x^2 - y^2)^2 + 4x^2 y^2 = a^2 + b^2$. Since $x^2 + y^2 \ge 0$, we get $x^2 + y^2 = \sqrt{a^2 + b^2}$.

(b) Add and subtract $x^2 - y^2 = a$:
$$ x^2 = \frac{\sqrt{a^2 + b^2} + a}{2}, \qquad y^2 = \frac{\sqrt{a^2 + b^2} - a}{2}. $$
Since $b \ne 0$, $\sqrt{a^2 + b^2} > |a|$, so both are positive. So there are two choices for $x$, and for each choice $y = \frac{b}{2x}$ is fixed. This gives exactly two square roots, $x + yi$ and $-x - yi$, and they are opposite. Each of them is a square root: its $x$ and $y$ satisfy $2xy = b$, and $x^2 - y^2 = a$ by the two formulas.

(c) For $3 + 4i$: $\sqrt{9 + 16} = 5$, so $x^2 = 4$ and $y^2 = 1$. With $x = 2$ we get $y = \frac{4}{4} = 1$. The roots are $\pm(2 + i)$, as in @ex:cx-sqrt-3-4i.
:::

::: hint exr:cx-complex-coefficients
Complete the square: $\left(z - \frac{3}{2}\right)^2 = \frac{-3 + 4i}{4}$. Find the square roots of $-3 + 4i$ as in @ex:cx-sqrt-3-4i.
:::

::: solution exr:cx-complex-coefficients
$z^2 - 3z + (3 - i) = \left(z - \frac{3}{2}\right)^2 - \frac{9}{4} + 3 - i$, so the equation is $\left(z - \frac{3}{2}\right)^2 = \frac{-3 + 4i}{4}$. For $(x + yi)^2 = -3 + 4i$ we need $x^2 - y^2 = -3$ and $xy = 2$, so $x^4 + 3x^2 - 4 = 0$, $(x^2 + 4)(x^2 - 1) = 0$, and the roots are $\pm(1 + 2i)$. So $z - \frac{3}{2} = \pm\frac{1 + 2i}{2}$, and $z = 2 + i$ or $z = 1 - i$. Check with Vieta: the sum is 3, and $(2 + i)(1 - i) = 2 - 2i + i - i^2 = 3 - i$. The solutions are not conjugates. @thm:cx-quadratic does not apply, because the coefficient $3 - i$ is not real.
:::

::: hint exr:cx-depress
For (c), expand only the terms with $y^2$. They come from $\left(y - \frac{b}{3}\right)^3$ and from $b\left(y - \frac{b}{3}\right)^2$.
:::

::: solution exr:cx-depress
(a) $(y + 2)^3 - 6(y + 2)^2 + 9(y + 2) - 4 = (y^3 + 6y^2 + 12y + 8) - (6y^2 + 24y + 24) + (9y + 18) - 4 = y^3 - 3y - 2$. So the equation is $y^3 = 3y + 2$.

(b) $p = 3$ and $q = 2$, so $\frac{q^2}{4} - \frac{p^3}{27} = 1 - 1 = 0$. Both values of $t$ are 1, so $y = 1 + 1 = 2$ and $x = 4$. Check: $64 - 96 + 36 - 4 = 0$.

(c) $\left(y - \frac{b}{3}\right)^3$ has the $y^2$ term $3 \cdot y^2 \cdot \left(-\frac{b}{3}\right) = -by^2$, and $b\left(y - \frac{b}{3}\right)^2$ has the $y^2$ term $by^2$. The terms $cx$ and $d$ give no $y^2$. So the $y^2$ terms cancel.
:::

::: hint exr:cx-conj-poly
By @prop:cx-conj-rules (c), the conjugate of a power is the power of the conjugate. The conjugate of a real number is the number itself.
:::

::: solution exr:cx-conj-poly
(a) By @prop:cx-conj-rules (c) and (d), $\overline{z^3} = \overline{z}^3$, $\overline{bz^2} = \overline{b}\,\overline{z}^2 = b\overline{z}^2$, $\overline{cz} = c\overline{z}$ and $\overline{d} = d$. The conjugate of a sum is the sum of the conjugates, so $\overline{p(z)} = \overline{z}^3 + b\overline{z}^2 + c\overline{z} + d = p(\overline{z})$.

(b) If $p(z) = 0$, then $p(\overline{z}) = \overline{0} = 0$.

(c) $(1 + i)^2 = 2i$ and $(1 + i)^3 = -2 + 2i$, so $p(1 + i) = (-2 + 2i) - 8i + (6 + 6i) - 4 = 0$. By (b), $1 - i$ is a solution too. The two give the factor $(z - 1 - i)(z - 1 + i) = z^2 - 2z + 2$, and $z^3 - 4z^2 + 6z - 4 = (z^2 - 2z + 2)(z - 2)$. The solutions are $1 + i$, $1 - i$ and $2$.
:::

::: hint exr:cx-z-squared-conj
Write $z = x + yi$ and compare the parts: $x^2 - y^2 = x$ and $2xy = -y$. The second equation gives $y = 0$ or $x = -\frac{1}{2}$. There are four solutions. In Chapter 10 three of them appear again.
:::
