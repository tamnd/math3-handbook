---
title: Solutions
---

## Check yourself

::: answer chk:fta-polynomials
1. The degree is $2 + 1 = 3$, and the leading coefficient is $1 \cdot 2 = 2$.
2. $(1 + i)^2 - 2(1 + i) + 2 = 2i - 2 - 2i + 2 = 0$, so yes. Since $z^2 - 2z + 2 = (z - 1)^2 + 1 = (z - 1 - i)(z - 1 + i)$, so $q(z) = z - 1 + i$.
3. $z^3 + 4z = z(z^2 + 4) = z(z - 2i)(z + 2i)$.
:::

::: answer chk:fta-fundamental
1. $2 + i$, by @thm:fta-conjugate-roots.
2. The roots of $z^2 + 2z + 5$ are $-1 \pm 2i$, so $z^2 + 2z + 5 = (z + 1 - 2i)(z + 1 + 2i)$. Next, $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$, and $x^2 + 2x + 4$ has $b^2 - 4d = -12 < 0$.
3. No. The third root, counted with multiplicity, cannot be a root that is not real, because its conjugate would be a fourth root. So it is real. Then it is a third real root, or one of the two real roots has multiplicity $2$.
:::

::: answer chk:fta-winding
1. $M = |1| + |-3| = 4$ and $|a_2| = 1$. Any $R > 4$ works, for example $R = 5$.
2. $L = |a_1| + |a_2| = 0 + 1 = 1$, and $r L = 1 < 3 = |a_0|$. By @lem:fta-small the winding number is $0$.
3. Three, if no root lies on the two circles: $4$ roots inside $|z| = 2$, and $1$ of them inside $|z| = 1$.
:::

::: answer chk:fta-vieta
1. The sum is $-\frac{-2}{1} = 2$, and the product is $(-1)^4\,\frac{5}{1} = 5$.
2. $(z - 1)(z + 1)(z - 2i) = (z^2 - 1)(z - 2i) = z^3 - 2iz^2 - z + 2i$.
3. $b = -(3 + i + 1 - 2i) = -4 + i$ and $c = (3 + i)(1 - 2i) = 3 - 6i + i + 2 = 5 - 5i$.
:::

## Exercises

::: solution exr:fta-degree
(a) Degree $4$, leading coefficient $3$, constant term $2$. (b) $(z - i)^3 = z^3 - 3iz^2 - 3z + i$: degree $3$, leading coefficient $1$, constant term $i$. (c) The terms of degree $2$ cancel, so the polynomial is $5z - 1$: degree $1$, leading coefficient $5$, constant term $-1$. (d) $(2z + i)(iz - 1) = 2iz^2 - 3z - i$: degree $2$, leading coefficient $2i$, constant term $-i$.
:::

::: solution exr:fta-is-root
(a) $i^3 - i^2 + i - 1 = -i + 1 + i - 1 = 0$: yes. (b) $(1 + i)^2 = 2i$, and $2i - 2 - 2i + 2 = 0$: yes. (c) $(-1 + i)^2 = -2i$, and $-2i - 2 + 2i - 2 = -4$: no. (d) $(2i)^4 = 16$: yes.
:::

::: solution exr:fta-factor
(a) $(z - 3i)(z + 3i)$. (b) The discriminant is $-4$, with the square roots $\pm 2i$. So the roots are $\frac{4 \pm 2i}{2} = 2 \pm i$, and the factors are $(z - 2 - i)(z - 2 + i)$. (c) $z^4 - 16 = (z^2 - 4)(z^2 + 4) = (z - 2)(z + 2)(z - 2i)(z + 2i)$. (d) $z^3 + z^2 + z + 1 = (z + 1)(z^2 + 1) = (z + 1)(z - i)(z + i)$.
:::

::: solution exr:fta-conjugate-given
The coefficients are real, so $1 - 2i$ is a root by @thm:fta-conjugate-roots. The sum of the roots is $-\frac{-3}{1} = 3$, so the third root is $3 - (1 + 2i) - (1 - 2i) = 1$. Check: $1 - 3 + 7 - 5 = 0$.
:::

::: solution exr:fta-sum-product
(a) Sum $3 + i$, product $4$. (b) Sum $-\frac{-4}{2} = 2$, product $(-1)^3\,\frac{6}{2} = -3$. (c) Sum $0$, product $(-1)^5 \cdot (-1) = 1$.
:::

::: solution exr:fta-build-roots
(a) $(z - 2)(z - i)(z + i) = (z - 2)(z^2 + 1) = z^3 - 2z^2 + z - 2$.

(b) $(z - i)(z - 2 - i) = z^2 - (2 + 2i)\,z + i(2 + i) = z^2 - (2 + 2i)\,z + (-1 + 2i)$.

(c) With real coefficients, $-3i$ must be a root too. So the polynomial is $(z - 1)(z^2 + 9) = z^3 - z^2 + 9z - 9$.
:::

::: solution exr:fta-multiplicity
$1 - 3 + 2 = 0$. Write $z^3 - 3z + 2 = (z^3 - 1) - 3(z - 1) = (z - 1)(z^2 + z + 1 - 3) = (z - 1)(z^2 + z - 2)$, and $z^2 + z - 2 = (z - 1)(z + 2)$. So $z^3 - 3z + 2 = (z - 1)^2(z + 2)$. The root $1$ has multiplicity $2$, and $-2$ has multiplicity $1$. The sum $1 + 1 - 2 = 0$ agrees with $-\frac{a_2}{a_3} = 0$.
:::

::: solution exr:fta-real-sixth
The sixth roots of unity are $\pm 1$, $\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$ and $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. By @eq:fta-real-quadratic the first pair that is not real gives $x^2 - x + 1$, and the second gives $x^2 + x + 1$. So
$$ x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1). $$
:::

::: solution exr:fta-odd
(a) $x^4 + 1$, or $(x^2 + 1)^2$.

(b) By @cor:fta-real-factors, $5$ is the number of factors $x - r$ plus twice the number of quadratic factors. So the number of factors $x - r$ is odd: $1$, $3$ or $5$. Each factor $x - r$ gives one real root, counted with multiplicity, and the quadratic factors give none.
:::

::: solution exr:fta-symmetric
By @thm:fta-vieta, $z_1 + z_2 + z_3 = 2$, $z_1 z_2 + z_1 z_3 + z_2 z_3 = 3$ and $z_1 z_2 z_3 = 4$. As in @ex:fta-sum-squares, $z_1^2 + z_2^2 + z_3^2 = 2^2 - 2 \cdot 3 = -2$. The square of a real number is not negative, so if all three roots were real, the sum would be at least $0$.
:::

::: solution exr:fta-two-circles
For $r = 1$: $L = |a_1| + |a_2| = 1$ and $1 \cdot 1 < 2 = |a_0|$, so the winding number is $0$. For $R = 3$: $M = |a_0| + |a_1| = 2$, and $3 > 1$, $3 > 2$, so the winding number is $2$. The roots $\pm\sqrt{2}\,i$ have the modulus $\sqrt{2}$, between $1$ and $3$: no root lies inside the small circle, and both lie inside the large one.
:::

::: solution exr:fta-unity-vieta
The sum is $e_2$ for the roots of $z^5 - 1$. By @thm:fta-vieta it is $(-1)^2\,\frac{a_3}{a_5} = 0$.
:::

::: hint exr:fta-diagonals
Write $z^{n - 1} + z^{n - 2} + \dots + z + 1$ as a product of factors of degree $1$, and put $z = 1$.
:::

::: solution exr:fta-diagonals
Let $q(z) = z^{n - 1} + \dots + z + 1$. Then $z^n - 1 = (z - 1)\,q(z)$. For $k = 1, \dots, n - 1$ we have $(\omega^k - 1)\,q(\omega^k) = 0$ and $\omega^k \ne 1$, so $q(\omega^k) = 0$. Thus $q$ has the $n - 1$ different roots $\omega, \dots, \omega^{n - 1}$. It has degree $n - 1$ and the leading coefficient $1$, so by @cor:fta-linear-factors
$$ q(z) = (z - \omega)(z - \omega^2) \cdots (z - \omega^{n - 1}). $$
Put $z = 1$: $n = (1 - \omega)(1 - \omega^2) \cdots (1 - \omega^{n - 1})$. Take the modulus of both sides.
:::

::: hint exr:fta-equal
Look at the roots of $p - q$.
:::

::: solution exr:fta-equal
Let $d = p - q$. Its coefficients are the differences of the coefficients of $p$ and $q$, and $d(c) = 0$ for $n + 1$ different numbers $c$. Suppose that $d$ is not the zero polynomial. If $d$ is a constant, it is not $0$, and it has no roots. Otherwise $d$ has a degree between $1$ and $n$, and by @cor:fta-at-most-n it has at most $n$ roots. Both cases contradict the $n + 1$ roots. So $d$ is the zero polynomial, and $p$ and $q$ have the same coefficients.
:::

::: hint exr:fta-root-bound
Suppose that $|c|$ is larger than the bound, and use the first part of the proof of @lem:fta-large with $R = |c|$.
:::

::: solution exr:fta-root-bound
Let $R = |c|$, and suppose that $R > 1$ and $R > \frac{M}{|a_n|}$. The proof of @lem:fta-large gives $|p(c) - a_n c^n| < |a_n c^n|$. If $p(c) = 0$, this says $|a_n c^n| < |a_n c^n|$, which is false. So no root has a modulus larger than the bound. For $z^3 - z + 1$, $M = 1 + 1 = 2$ and the bound is $2$. The roots have the moduli $1.32$ and $0.87$.
:::

::: hint exr:fta-cubes
Each root satisfies $z_j^3 = z_j - 1$. For the second sum, write it with a common denominator.
:::

::: solution exr:fta-cubes
By @thm:fta-vieta, $e_1 = 0$, $e_2 = -1$ and $e_3 = (-1)^3 \cdot 1 = -1$. Add $z_j^3 = z_j - 1$ for $j = 1, 2, 3$: the sum of the cubes is $e_1 - 3 = -3$. Next,
$$ \frac{1}{z_1} + \frac{1}{z_2} + \frac{1}{z_3} = \frac{z_2 z_3 + z_1 z_3 + z_1 z_2}{z_1 z_2 z_3} = \frac{e_2}{e_3} = 1. $$
No root is $0$, because $e_3 \ne 0$.
:::

::: hint exr:fta-real-roots-pair
Use the last part of the proof of @cor:fta-real-factors twice: if a real polynomial is a real quadratic times $t$, then $t$ has real coefficients.
:::

::: solution exr:fta-real-roots-pair
Let $s(z) = (z - c)(z - \overline{c}) = z^2 - 2\operatorname{Re} c\; z + |c|^2$, a real quadratic. Write $p(z) = (z - c)^2\,q(z)$. By @thm:fta-conjugate-roots, $p(\overline{c}) = 0$. Since $\overline{c} \ne c$, the factor $(\overline{c} - c)^2$ is not $0$, so $q(\overline{c}) = 0$, and $q(z) = (z - \overline{c})\,q_1(z)$. So $p = s\,t$ with $t(z) = (z - c)\,q_1(z)$. As in the proof of @cor:fta-real-factors, $t$ has real coefficients. Now $t(c) = 0$, so $t(\overline{c}) = 0$ by @thm:fta-conjugate-roots, and in the same way $t = s\,t_1$ with real $t_1$. Thus $p = s^2\,t_1$, and the degree of $p$ is at least $4$.
:::

::: hint exr:fta-min-modulus
Put $z = c + h$ and multiply out: $p(c + h) = p(c) + b_k h^k + b_{k + 1}h^{k + 1} + \dots + b_n h^n$, where $b_k$ is the first coefficient after $p(c)$ that is not $0$. By Chapter 10 there is a number $u$ with $u^k = -\frac{p(c)}{b_k}$. Try $h = t\,u$ for a small real number $t > 0$.
:::

::: solution exr:fta-min-modulus
The polynomial $p(c + h)$ in the variable $h$ has the degree $n$ and the leading coefficient $a_n \ne 0$, so some $b_k$ with $k \ge 1$ is not $0$. Choose $u$ as in the hint. For $0 < t \le 1$,
$$ p(c + tu) = p(c) - p(c)\,t^k + t^{k + 1}\left(b_{k + 1}u^{k + 1} + b_{k + 2}u^{k + 2}\,t + \dots\right). $$
Let $C = |b_{k + 1}|\,|u|^{k + 1} + \dots + |b_n|\,|u|^n$. By the triangle inequality,
$$ |p(c + tu)| \le |p(c)|\,(1 - t^k) + C\,t^{k + 1} = |p(c)| - t^k\left(|p(c)| - C\,t\right). $$
If also $C\,t < |p(c)|$, the right side is less than $|p(c)|$. So $z = c + tu$ works for small $t$. With a theorem of N3 Real Analysis, $|p|$ has a smallest value on the plane. By this exercise that value is $0$, which gives @thm:fta-fundamental again.
:::

::: hint exr:fta-real-enough
The coefficient of $z^m$ in $p\,\overline{p}$ is $\sum_{j + k = m} a_j\,\overline{a_k}$. For the second part, use the proof of @thm:fta-conjugate-roots: $\overline{p}(c) = \overline{p(\overline{c})}$.
:::

::: solution exr:fta-real-enough
The conjugate of $\sum_{j + k = m} a_j\,\overline{a_k}$ is $\sum_{j + k = m} \overline{a_j}\,a_k$. This is the same sum with the names $j$ and $k$ exchanged. So each coefficient of $p\,\overline{p}$ is equal to its conjugate, and it is real.

Let $p$ have degree $n \ge 1$ and complex coefficients. Then $p\,\overline{p}$ has real coefficients and degree $2n \ge 1$, so it has a complex root $c$ by the assumption. Then $p(c)\,\overline{p}(c) = 0$. If $p(c) = 0$, we are done. Otherwise $\overline{p}(c) = 0$. Conjugate the terms as in the proof of @thm:fta-conjugate-roots: $\overline{p}(c) = \overline{p(\overline{c})}$. So $p(\overline{c}) = 0$, and $\overline{c}$ is a root of $p$.
:::
