---
title: Solutions
---

## Check yourself

::: answer chk:rrt-integer
1. An integer root divides 6, so it is one of $\pm 1$, $\pm 2$, $\pm 3$ and $\pm 6$. The values at $-1$, 2 and 3 are $-1 - 4 - 1 + 6 = 0$, $8 - 16 + 2 + 6 = 0$ and $27 - 36 + 3 + 6 = 0$. So the roots are $-1$, 2 and 3, and there are no others, since the degree is 3. In fact $x^3 - 4x^2 + x + 6 = (x + 1)(x - 2)(x - 3)$.
2. No. An integer root divides the constant term $-10$, and 4 does not divide $-10$.
3. An integer root is one of $\pm 1$ and $\pm 3$. The values are $f(1) = 3$, $f(-1) = 3$, $f(3) = 27$ and $f(-3) = -21$. None is 0.
:::

::: answer chk:rrt-theorem
1. The numerator divides 2 and the denominator divides 3, so the candidates are $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ and $\pm\frac{2}{3}$. The value at $\frac{1}{3}$ is $\frac{3}{27} - \frac{1}{9} + 2 - 2 = 0$. Grouping gives $3x^3 - x^2 + 6x - 2 = x^2(3x - 1) + 2(3x - 1) = (3x - 1)\left(x^2 + 2\right)$. The factor $x^2 + 2$ has no root, so $\frac{1}{3}$ is the only rational root.
2. The numerator divides 10 and the denominator divides 6. So $\frac{5}{3}$ and $\frac{5}{6}$ can be roots. The fraction $\frac{2}{5}$ cannot, since 5 does not divide 6, and $\frac{1}{4}$ cannot, since 4 does not divide 6.
3. The polynomial is monic, so by @cor:rrt-monic a rational root is $\pm 1$. But $f(1) = 1 + 3 + 7 - 1 = 10$ and $f(-1) = 1 + 3 - 7 - 1 = -4$.
:::

::: answer chk:rrt-search
1. The candidates are $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ and $\pm\frac{2}{3}$. The value at $-1$ is $-3 - 4 + 5 + 2 = 0$. Synthetic division by $x + 1$ gives $3, -7, 2, 0$, and $3x^2 - 7x + 2 = (3x - 1)(x - 2)$. So $3x^3 - 4x^2 - 5x + 2 = (x + 1)(3x - 1)(x - 2)$, with the roots $-1$, $\frac{1}{3}$ and 2.
2. No coefficient is negative, so by @prop:rrt-positive (a) there is no positive root.
3. The candidates are $\pm 1$ and $\pm 2$, with the values $f(1) = -1$, $f(-1) = 5$, $f(2) = 2$ and $f(-2) = 2$. There is no rational root, so by @prop:rrt-cubic-factor there is no such product.
:::

::: answer chk:rrt-irrational
1. $\sqrt{12}$ is irrational, since $9 < 12 < 16$. $\sqrt[3]{27} = 3$ is rational. $\sqrt[3]{30}$ is irrational, since $27 < 30 < 64$. $\sqrt[4]{16} = 2$ is rational.
2. From $x - 1 = \sqrt{3}$ we get $(x - 1)^2 = 3$, so $1 + \sqrt{3}$ is a root of $x^2 - 2x - 2$. First proof: the candidates are $\pm 1$ and $\pm 2$, with the values $-3$, 1, $-2$ and 6, so there is no rational root. Second proof: $\sqrt{3}$ is irrational by @thm:rrt-roots, and by @prop:rrt-sum-rational the sum with 1 is irrational.
3. $\sqrt{3} \cdot \sqrt{12} = \sqrt{36} = 6$ is rational. But $\sqrt{3} + \sqrt{12} = \sqrt{3} + 2\sqrt{3} = 3\sqrt{3}$ is irrational by @prop:rrt-sum-rational.
:::

::: answer chk:rrt-cubics
1. $(t + 1)^3 - 3(t + 1)^2 + 4(t + 1) - 2 = t^3 + t$. Its only real root is $t = 0$, since $t^3 + t = t\left(t^2 + 1\right)$. So $x = 1$ is a root, and the only real root.
2. $D = 2^2 + (-2)^3 = -4 < 0$, so the theorem does not apply. The candidates are $\pm 1$, $\pm 2$ and $\pm 4$, and $8 - 12 + 4 = 0$, so 2 is a root.
3. $\left(1 + \sqrt{2}\right)^3 = 1 + 3\sqrt{2} + 6 + 2\sqrt{2} = 7 + 5\sqrt{2}$, and in the same way $\left(1 - \sqrt{2}\right)^3 = 7 - 5\sqrt{2}$. Here $D = 49 + 1 = 50$ and $\sqrt{50} = 5\sqrt{2}$. So the formula gives $\left(1 + \sqrt{2}\right) + \left(1 - \sqrt{2}\right) = 2$. Check: $8 + 6 - 14 = 0$.
:::

## Exercises

::: solution exr:rrt-integer-candidates
(a) The candidates are $\pm 1$, $\pm 2$, $\pm 3$ and $\pm 6$. The values at 1, 3 and $-2$ are $1 - 2 - 5 + 6 = 0$, $27 - 18 - 15 + 6 = 0$ and $-8 - 8 + 10 + 6 = 0$. So the roots are 1, 3 and $-2$, and the polynomial is $(x - 1)(x - 3)(x + 2)$.

(b) The candidates are $\pm 1$, $\pm 2$ and $\pm 4$. The values at 1, 2 and $-2$ are 0. So the roots are 1, 2 and $-2$. Grouping confirms this: $x^2(x - 1) - 4(x - 1) = (x - 1)(x - 2)(x + 2)$.
:::

::: solution exr:rrt-list
(a) The candidates are $\pm 1$, $\pm 3$, $\pm\frac{1}{2}$ and $\pm\frac{3}{2}$. None of the eight values is 0. For example, $f(1) = 4$ and $f\left(-\frac{3}{2}\right) = -\frac{9}{4}$. There is no rational root.

(b) The candidates are $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ and $\pm\frac{2}{3}$. The roots are $-2$ and $\frac{1}{3}$, and $3x^2 + 5x - 2 = (x + 2)(3x - 1)$.

(c) The candidates are $\pm 1$, $\pm\frac{1}{2}$ and $\pm\frac{1}{4}$. A root would have $x^3 = \frac{1}{4}$. The cubes of the candidates are $\pm 1$, $\pm\frac{1}{8}$ and $\pm\frac{1}{64}$, so there is no rational root.
:::

::: solution exr:rrt-check-root
(a) $3 \cdot \frac{8}{27} - 2 \cdot \frac{4}{9} + 3 \cdot \frac{2}{3} - 2 = \frac{8}{9} - \frac{8}{9} + 2 - 2 = 0$. Grouping gives $x^2(3x - 2) + (3x - 2) = (3x - 2)\left(x^2 + 1\right)$.

(b) The fraction $\frac{3}{2}$ is in lowest terms, and its denominator 2 does not divide the leading coefficient 3.
:::

::: solution exr:rrt-factor
The candidates are $\pm 1$, $\pm 2$ and $\pm\frac{1}{2}$. The value at 2 is $16 - 12 - 6 + 2 = 0$. Synthetic division by $x - 2$ gives $2, 1, -1, 0$, and $2x^2 + x - 1 = (2x - 1)(x + 1)$. So $2x^3 - 3x^2 - 3x + 2 = (x - 2)(x + 1)(2x - 1)$.
:::

::: solution exr:rrt-no-rational
(a) The polynomial is monic, so the only candidates are $\pm 1$. The values are $f(1) = 3$ and $f(-1) = -1$.

(b) $f(-1) = -1 < 0$ and $f(0) = 1 > 0$. The graph has no gaps, so it crosses the $x$-axis between $-1$ and 0. By (a), this root is irrational.
:::

::: solution exr:rrt-sqrt-irrational
The number $\sqrt{5}$ is a root of the monic polynomial $x^2 - 5$. By @cor:rrt-monic, a rational root is one of $\pm 1$ and $\pm 5$. Their squares are 1 and 25, not 5. So $\sqrt{5}$ is irrational. In the same way, $\sqrt[3]{3}$ is a root of $x^3 - 3$, whose candidates are $\pm 1$ and $\pm 3$. Their cubes are $\pm 1$ and $\pm 27$, not 3.
:::

::: solution exr:rrt-solve-cubic
The candidates are $\pm 1$, $\pm 3$, $\pm\frac{1}{2}$ and $\pm\frac{3}{2}$. The value at $-1$ is $-2 - 5 + 4 + 3 = 0$. Synthetic division by $x + 1$ gives $2, -7, 3, 0$, and $2x^2 - 7x + 3 = (2x - 1)(x - 3)$. The solutions are $-1$, $\frac{1}{2}$ and 3.
:::

::: solution exr:rrt-quartic
The polynomial is monic, so the candidates are the divisors of 6. The value at 1 is $1 + 1 - 7 - 1 + 6 = 0$, and synthetic division gives the quotient $g(x) = x^3 + 2x^2 - 5x - 6$. Here $g(1) = -8$, but $g(-1) = -1 + 2 + 5 - 6 = 0$. Division by $x + 1$ gives $x^2 + x - 6 = (x + 3)(x - 2)$. So
$$ x^4 + x^3 - 7x^2 - x + 6 = (x - 1)(x + 1)(x - 2)(x + 3), $$
with the roots 1, $-1$, 2 and $-3$.
:::

::: solution exr:rrt-mixed
The candidates are $\pm 1$ and $\pm 3$. The values at $\pm 1$ are $1 - 4 + 3 = 0$, and the values at $\pm 3$ are $81 - 36 + 3 = 48$. With $y = x^2$ the polynomial is $y^2 - 4y + 3 = (y - 1)(y - 3)$. So $x^4 - 4x^2 + 3 = (x - 1)(x + 1)\left(x^2 - 3\right)$. The real roots are $\pm 1$, which are rational, and $\pm\sqrt{3}$, which are irrational by @thm:rrt-roots.
:::

::: solution exr:rrt-fractions-coeff
Multiply by 2: the polynomial $2x^3 + x^2 - 5x + 2$ has the same roots. Its candidates are $\pm 1$, $\pm 2$ and $\pm\frac{1}{2}$. The value at 1 is $2 + 1 - 5 + 2 = 0$. Synthetic division gives $2, 3, -2, 0$, and $2x^2 + 3x - 2 = (2x - 1)(x + 2)$. The roots are 1, $\frac{1}{2}$ and $-2$.
:::

::: solution exr:rrt-parameter
The polynomial is monic, so a rational root is an integer that divides 2: one of $\pm 1$ and $\pm 2$. At 1 the value is $3 + k$, at $-1$ it is $1 - k$, at 2 it is $10 + 2k$, and at $-2$ it is $-6 - 2k$. These are 0 for $k = -3$, $k = 1$, $k = -5$ and $k = -3$. So $k \in \{-5, -3, 1\}$, with the root 2 for $k = -5$, the roots 1 and $-2$ for $k = -3$, and the root $-1$ for $k = 1$.
:::

::: solution exr:rrt-depress
(a) $(t - 1)^3 + 3(t - 1)^2 - 2 = \left(t^3 - 3t^2 + 3t - 1\right) + \left(3t^2 - 6t + 3\right) - 2 = t^3 - 3t$.

(b) $t^3 - 3t = t\left(t^2 - 3\right)$ has the roots 0 and $\pm\sqrt{3}$. With $x = t - 1$, the solutions are $-1$ and $-1 \pm \sqrt{3}$.
:::

::: solution exr:rrt-irrational-sum
(a) $\left(1 + \sqrt{2}\right)^2 - 2\left(1 + \sqrt{2}\right) - 1 = 3 + 2\sqrt{2} - 2 - 2\sqrt{2} - 1 = 0$.

(b) The candidates of the monic polynomial $x^2 - 2x - 1$ are $\pm 1$, with the values $-2$ and 2. So there is no rational root, and $1 + \sqrt{2}$ is irrational. Second proof: $\sqrt{2}$ is irrational, and by @prop:rrt-sum-rational the sum of $\sqrt{2}$ and the rational number 1 is irrational.
:::

::: solution exr:rrt-cardano-clean
Here $\frac{q}{2} = -13$ and $\frac{p}{3} = 3$, so $D = 169 + 27 = 196$ and $\sqrt{D} = 14$. The formula gives
$$ t_0 = \sqrt[3]{13 + 14} + \sqrt[3]{13 - 14} = \sqrt[3]{27} + \sqrt[3]{-1} = 3 - 1 = 2. $$
Check: $8 + 18 - 26 = 0$. Since $D > 0$, by @prop:rrt-one-root 2 is the only real root. Directly: $t^3 + 9t - 26 = (t - 2)\left(t^2 + 2t + 13\right)$, and the quadratic has the discriminant $4 - 52 < 0$.
:::

::: solution exr:rrt-parity
(a) Write $f(x) = \sum a_kx^k$. Then $f(a) - f(b) = \sum a_k\left(a^k - b^k\right)$. By the hint, each difference $a^k - b^k$ is $a - b$ times an integer. So $a - b$ divides the sum.

(b) Let $r$ be an integer. If $r$ is even, then $r - 0$ is even, and by (a) it divides $f(r) - f(0)$. So $f(r) - f(0)$ is even, and $f(r)$ is odd like $f(0)$. If $r$ is odd, then $r - 1$ is even, and in the same way $f(r)$ is odd like $f(1)$. An odd number is not 0, so $r$ is not a root.

(c) $f(0) = 7$ and $f(1) = 11$ are odd. By (b) there is no integer root.
:::

::: hint exr:rrt-cardano-sum
Let $u = \sqrt[3]{2 + \sqrt{5}}$ and $v = \sqrt[3]{2 - \sqrt{5}}$. Then $u^3 + v^3 = 4$ and $uv = \sqrt[3]{4 - 5} = -1$. For $t = u + v$ we get $t^3 = u^3 + v^3 + 3uv\,t = 4 - 3t$, so $t$ is a root of $t^3 + 3t - 4$. This is $(t - 1)\left(t^2 + t + 4\right)$, and the quadratic has no real root, since $1 - 16 < 0$. So $t = 1$.
:::

::: hint exr:rrt-monic-trick
(a) $4f(x) = 8x^3 + 4x^2 + 4x - 4 = (2x)^3 + (2x)^2 + 2(2x) - 4$.

(b) The polynomial in $y$ is monic, so a rational root divides 4. The value at $y = 1$ is $1 + 1 + 2 - 4 = 0$, and $y^3 + y^2 + 2y - 4 = (y - 1)\left(y^2 + 2y + 4\right)$, where the quadratic has no real root. So $y = 1$, and $x = \frac{1}{2}$ is the only rational root of $f$. Indeed $f(x) = (2x - 1)\left(x^2 + x + 1\right)$.

(c) For $f(x) = a_nx^n + \cdots + a_0$, multiply by $a_n^{n-1}$. The term $a_kx^k$ becomes $a_ka_n^{n-1-k}\,(a_nx)^k$, and the leading term becomes $(a_nx)^n$. So with $y = a_nx$ we get a monic polynomial in $y$ with integer coefficients. Its rational roots are integers, and the rational roots of $f$ are these integers divided by $a_n$.
:::

::: hint exr:rrt-negative-d
(a) The root 4 and the quotient $x^2 + 4x + 1$ give the roots 4 and $-2 \pm \sqrt{3}$, as in @ex:rrt-negative-d.

(b) $(2 + i)^3 = 8 + 12i + 6i^2 + i^3 = 8 + 12i - 6 - i = 2 + 11i$. Change $i$ into $-i$ for the second one.

(c) Here $-\frac{q}{2} = 2$, so the formula gives $\sqrt[3]{2 + 11i} + \sqrt[3]{2 - 11i}$. By (b) we can take $(2 + i) + (2 - i) = 4$, the rational root.
:::

::: hint exr:rrt-sum-sqrt
Let $\alpha = \sqrt{2} + \sqrt{5}$. Then $\alpha^2 = 7 + 2\sqrt{10}$, so $\left(\alpha^2 - 7\right)^2 = 40$, and $\alpha$ is a root of $x^4 - 14x^2 + 9$. The candidates are $\pm 1$, $\pm 3$ and $\pm 9$, with the values $-4$, $-36$ and 5436. So there is no rational root, and $\alpha$ is irrational.
:::

::: solution exr:rrt-theodorus
(a) For all $n$ from 2 to 17 except 4, 9 and 16, that is, for $n = 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17$.

(b) By @thm:rrt-roots, $\sqrt{n}$ is an integer or irrational. It is an integer exactly when $n$ is a square. The only squares from 2 to 17 are 4, 9 and 16.

(c) Suppose that $\sqrt{3} = \frac{p}{q}$ with coprime whole numbers $p$ and $q$. Then $p^2 = 3q^2$, so the prime 3 divides $p \cdot p$, and by @prop:prm-euclid it divides $p$. Write $p = 3k$. Then $9k^2 = 3q^2$, so $q^2 = 3k^2$, and in the same way 3 divides $q$. So 3 is a common divisor of $p$ and $q$, a contradiction.

(d) From $p^2 = 4q^2$ we get $p = 2k$ and then $q^2 = k^2$, and nothing forces $q$ to be even. Indeed $\sqrt{4} = \frac{2}{1}$.
:::
