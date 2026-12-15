---
title: Solutions
---

## Check yourself

::: answer chk:rft-remainder
1. By $x - 2$: $16 - 12 + 5 = 9$. By $x + 2$: the value at $-2$ is also $16 - 12 + 5 = 9$, since only even powers appear.
2. The value at $-1$: $1 + 1 + 1 = 3$.
3. The root of $3x - 2$ is $\frac{2}{3}$, and $3 \cdot \frac{4}{9} - \frac{2}{3} + 2 = \frac{4}{3} - \frac{2}{3} + 2 = \frac{8}{3}$.
4. The value at 2 is $4 + 2k - 3 = 1 + 2k$. From $1 + 2k = 7$ we get $k = 3$.
:::

::: answer chk:rft-factor
1. The value at 2 is $8 - 12 + 4 = 0$, so $x - 2$ is a factor. The value at $-1$ is $-1 - 3 + 4 = 0$, so $x + 1$ is a factor too. In fact $x^3 - 3x^2 + 4 = (x + 1)(x - 2)^2$.
2. The value at 1 is $1 - 7 + 6 = 0$. Synthetic division by $x - 1$ gives the bottom row $1, 1, -6, 0$, so $x^3 - 7x + 6 = (x - 1)\left(x^2 + x - 6\right) = (x - 1)(x - 2)(x + 3)$.
3. The value at 1 is $1 + k + k - 6 = 2k - 5$. It is 0 for $k = \frac{5}{2}$ only.
4. By @cor:rft-distinct-roots, $(x - 3)(x + 1) = x^2 - 2x - 3$ is a factor.
:::

::: answer chk:rft-at-most-n
1. At most six. For example, $x^6 + 1$ has no root, since $x^6 + 1 \ge 1$.
2. $x^3 - 4x = x(x - 2)(x + 2)$, with the roots 0, 2 and $-2$. The degree is 3, so by @thm:rft-at-most-n there are no more.
3. It has four roots, more than 3. By @cor:rft-zero, $p$ is the zero polynomial.
4. No. By @cor:rft-horizontal the line meets the graph of a cubic at most three times.
:::

::: answer chk:rft-identity
1. Comparing the coefficients of $x^2$: $a = 1$. At $x = 2$: $c = 4 - 2 + 1 = 3$. The coefficients of $x$ give $-4a + b = -1$, so $b = 3$.
2. Yes: they are 0 or of a degree at most 4 and agree at five numbers, so they are equal by @thm:rft-identity. Four numbers are not enough. For example, $x^4$ and $x^4 + x(x - 1)(x - 2)(x - 3)$ agree at 0, 1, 2, 3 and are different.
3. We need $3 = A(x + 3) + Bx$. At $x = 0$: $A = 1$. At $x = -3$: $3 = -3B$, so $B = -1$.
:::

::: answer chk:rft-interpolate
1. The line through the two points has the slope $\frac{10 - 4}{3 - 1} = 3$, so it is $y = 4 + 3(x - 1) = 3x + 1$.
2. Start with 3. Then $3 + bx$ with $3 + b = 2$ gives $b = -1$. Then $3 - x + c\,x(x - 1)$ with $3 - 2 + 2c = 3$ gives $c = 1$. The polynomial is $3 - x + x(x - 1) = x^2 - 2x + 3$.
3. The polynomial $2x - 1$. It has the degree 1, which is at most 3, and it takes the right values, so by the uniqueness in @thm:rft-interpolation it is the interpolating polynomial.
4. The two points have the same first coordinate and different second coordinates. A polynomial has only one value at 2.
:::

## Exercises

::: solution exr:rft-remainder-basic
(a) $8 - 4 + 5 = 9$. (b) $-1 + 2 + 5 = 6$. (c) $1 + 1 + 1 + 1 + 1 = 5$. (d) By @cor:rft-linear, the value at $\frac{1}{2}$: $2 \cdot \frac{1}{8} - \frac{1}{2} + 4 = \frac{1}{4} - \frac{1}{2} + 4 = \frac{15}{4}$.
:::

::: solution exr:rft-factor-check
(a) $p(1) = 1 - 3 + 2 = 0$, $p(-1) = -1 + 3 + 2 = 4$, $p(2) = 8 - 6 + 2 = 4$, $p(-2) = -8 + 6 + 2 = 0$.

(b) By the factor theorem, $x - 1$ and $x + 2$ are factors, and $x + 1$ and $x - 2$ are not.

(c) By @cor:rft-distinct-roots, $(x - 1)(x + 2) = x^2 + x - 2$ is a factor. Long division gives $x^3 - 3x + 2 = \left(x^2 + x - 2\right)(x - 1)$, so $p(x) = (x - 1)^2(x + 2)$.
:::

::: solution exr:rft-root-count
(a) No. By @thm:rft-at-most-n it has at most four different roots.

(b) For example, $x^3 + x = x\left(x^2 + 1\right)$ has the root 0 only, and $x^4 - 1 = (x - 1)(x + 1)\left(x^2 + 1\right)$ has the roots 1 and $-1$ only.

(c) It has three roots, more than 2. By @cor:rft-zero, $p$ is the zero polynomial.
:::

::: solution exr:rft-compare
Expand: $a(x - 1)^2 + b(x - 1) + c = a\,x^2 + (b - 2a)\,x + (a - b + c)$. By @thm:rft-identity, $a = 3$, $b - 2a = -5$ and $a - b + c = 3$. So $a = 3$, $b = 1$ and $c = 1$. Check at $x = 2$: the left side is $3 + 1 + 1 = 5$, and the right side is $12 - 10 + 3 = 5$.
:::

::: solution exr:rft-factor-cubic
Let $p(x) = x^3 + 2x^2 - 5x - 6$. Then $p(-1) = -1 + 2 + 5 - 6 = 0$. Synthetic division by $x + 1$ gives the bottom row $1, 1, -6, 0$, so $p(x) = (x + 1)\left(x^2 + x - 6\right) = (x + 1)(x - 2)(x + 3)$.
:::

::: solution exr:rft-interpolate-line
(a) Add one point at a time. Start with 0. Then $bx$ with $b = 1$. Then $x + c\,x(x - 1)$ with $2 + 2c = 4$, so $c = 1$. The polynomial is $x + x(x - 1) = x^2$.

(b) Start with 2. Then $2 + b(x - 1)$ with $2 + b = 5$, so $b = 3$. Then $2 + 3(x - 1) + c(x - 1)(x - 2)$ with $2 + 6 + 2c = 10$, so $c = 1$. The polynomial is $2 + 3(x - 1) + (x - 1)(x - 2) = x^2 + 1$.
:::

::: solution exr:rft-find-k
(a) The remainder is the value at $-2$: $-8 + 4k + 2 + 2 = 4k - 4$. From $4k - 4 = 4$ we get $k = 2$.

(b) The value at 1 must be 0: $1 + k - 1 + 2 = k + 2 = 0$, so $k = -2$.
:::

::: solution exr:rft-two-unknowns
By the factor theorem, the values at 1 and $-2$ are 0:
$$ 1 + a + b - 6 = 0, \qquad -8 + 4a - 2b - 6 = 0. $$
So $a + b = 5$ and $2a - b = 7$. Adding gives $3a = 12$, so $a = 4$ and $b = 1$. The polynomial $x^3 + 4x^2 + x - 6$ has the factor $(x - 1)(x + 2) = x^2 + x - 2$, and long division gives the quotient $x + 3$. So $x^3 + 4x^2 + x - 6 = (x - 1)(x + 2)(x + 3)$.
:::

::: solution exr:rft-two-remainders
The divisor has the degree 2, so $p(x) = (x - 1)(x + 2)\,q(x) + cx + d$. By the remainder theorem, $p(1) = 2$ and $p(-2) = -1$. At 1 and $-2$ the product is 0, so $c + d = 2$ and $-2c + d = -1$. Subtracting gives $3c = 3$, so $c = 1$ and $d = 1$. The remainder is $x + 1$.
:::

::: solution exr:rft-powers
(a) The value at $-1$ is $-1 + 1 = 0$, so $x + 1$ is a factor. Synthetic division by $x + 1$ of $1, 0, 0, 0, 0, 1$ gives the bottom row $1, -1, 1, -1, 1, 0$. The quotient is $x^4 - x^3 + x^2 - x + 1$.

(b) No. The value at $-1$ is $1 + 1 = 2$, which is not 0.

(c) The value of $x^n - 1$ at 1 is 0, so $x^n - 1 = (x - 1)\,q(x)$. The divisor $x - 1$ is monic and all coefficients are integers, so by @prop:pdiv-integer the quotient $q$ has integer coefficients. At $x = 8$: $8^n - 1 = 7\,q(8)$, and $q(8)$ is an integer.
:::

::: solution exr:rft-horizontal
(a) $x^3 - 3x = x\left(x^2 - 3\right)$ is 0 at 0, $\sqrt{3}$ and $-\sqrt{3}$. The points are $(0, 0)$, $(\sqrt{3}, 0)$ and $(-\sqrt{3}, 0)$.

(b) $(x + 1)^2(x - 2) = \left(x^2 + 2x + 1\right)(x - 2) = x^3 - 3x - 2$. The line $y = 2$ meets the graph where $x^3 - 3x - 2 = 0$, that is, at $x = -1$ and $x = 2$. So it meets the graph twice.

(c) The degree is 3, so by @cor:rft-horizontal each horizontal line meets the graph at most three times.
:::

::: solution exr:rft-shift-form
Put $t = x - 1$, so $x = t + 1$. Then
$$ (t + 1)^3 - 2(t + 1) + 1 = t^3 + 3t^2 + 3t + 1 - 2t - 2 + 1 = t^3 + 3t^2 + t. $$
By @thm:rft-identity, $a = 1$, $b = 3$, $c = 1$ and $d = 0$. The number $d$ is the value at 1. Since $d = 0$, the factor theorem says that $x - 1$ is a factor: $x^3 - 2x + 1 = (x - 1)\left((x - 1)^2 + 3(x - 1) + 1\right)$.
:::

::: solution exr:rft-partial
(a) We need $2 = A(x + 1) + B(x - 1)$. By @thm:rft-identity this holds at every $x$. At $x = 1$: $2 = 2A$, so $A = 1$. At $x = -1$: $2 = -2B$, so $B = -1$.

(b) By (a), $\frac{2}{n^2 - 1} = \frac{1}{n - 1} - \frac{1}{n + 1}$. In the sum for $n = 2, \ldots, 10$, each $\frac{1}{k}$ with $3 \le k \le 9$ appears once with $+$ and once with $-$. What is left is
$$ 1 + \frac{1}{2} - \frac{1}{10} - \frac{1}{11} = \frac{72}{55}. $$
:::

::: solution exr:rft-sequence
(a) By @exr:rft-interpolate-line (b), the polynomial is $x^2 + 1$.

(b) Yes: $4^2 + 1 = 17$ and $5^2 + 1 = 26$.

(c) For example, $x^2 + 1 + (x - 1)(x - 2)(x - 3)(x - 4)(x - 5)$. The product is 0 at the first five positions, so the five terms are the same. At 6 the value is $37 + 120 = 157$, not $37$.
:::

::: solution exr:rft-sum-coefficients
(a) For $p(x) = a_nx^n + \cdots + a_1x + a_0$ we get $p(1) = a_n + \cdots + a_1 + a_0$, because each power of 1 is 1.

(b) The sum of all coefficients is $p(1) = 1^{10} = 1$. At $-1$, each even power keeps its sign and each odd power changes it. So $p(1) + p(-1)$ is twice the sum $E$ of the coefficients of the even powers. Here $p(-1) = 3^{10} = 59049$, so $E = \frac{1 + 59049}{2} = 29525$.
:::

::: hint exr:rft-three-values
Look at $q(x) = p(x) - x$. It has the degree 3, the leading coefficient 1 and the roots 1, 2, 3. By @cor:rft-distinct-roots, $q(x) = (x - 1)(x - 2)(x - 3)$. So $p(4) = 3 \cdot 2 \cdot 1 + 4 = 10$.
:::

::: solution exr:rft-periodic
From $p(x + 1) = p(x)$ we get $p(1) = p(0)$, $p(2) = p(1) = p(0)$, and by induction $p(k) = p(0)$ for each whole number $k \ge 0$. Let $q(x) = p(x) - p(0)$. Then $q$ has the roots $0, 1, 2, \ldots$, infinitely many. If $q$ were not the zero polynomial, it would have a degree $n$ and at most $n$ roots, by @thm:rft-at-most-n. So $q$ is the zero polynomial, and $p(x) = p(0)$ for every $x$.
:::

::: solution exr:rft-big-remainder
Since $x^2 - 3x + 2 = (x - 1)(x - 2)$, we write $x^{100} = (x - 1)(x - 2)\,q(x) + cx + d$. At $x = 1$: $c + d = 1$. At $x = 2$: $2c + d = 2^{100}$. So $c = 2^{100} - 1$ and $d = 2 - 2^{100}$. The remainder is
$$ \left(2^{100} - 1\right)x + 2 - 2^{100}. $$
:::

::: hint exr:rft-no-quadratic
By @exr:rft-interpolate-line (a), the only polynomial of degree at most 2 through the first three points is $x^2$ (uniqueness in @thm:rft-interpolation). At 3 it gives 9, not 10. For all four points, add a multiple of $x(x - 1)(x - 2)$: $x^2 + c\,x(x - 1)(x - 2)$ with $9 + 6c = 10$, so $c = \frac{1}{6}$. The result is $\frac{x^3 + 3x^2 + 2x}{6} = \frac{x(x + 1)(x + 2)}{6}$.
:::

::: solution exr:rft-girard
(a) Let $p(x) = x^4 - 4x^3 - 7x^2 + 34x - 24$. Then $p(1) = 1 - 4 - 7 + 34 - 24 = 0$, $p(2) = 16 - 32 - 28 + 68 - 24 = 0$, $p(-3) = 81 + 108 - 63 - 102 - 24 = 0$ and $p(4) = 256 - 256 - 112 + 136 - 24 = 0$. By @cor:rft-distinct-roots, $p(x) = (x - 1)(x - 2)(x + 3)(x - 4)\,s(x)$. Both sides have the degree 4 and the leading coefficient 1, so $s = 1$. By @thm:rft-at-most-n there are no other roots.

(b) The sum is $1 + 2 - 3 + 4 = 4$. The products of two roots give $2 - 3 + 4 - 6 + 8 - 12 = -7$. The products of three roots give $-6 + 8 - 12 - 24 = -34$. The product of all four is $-24$. These are 4, $-7$, $-34$ and $-24$. The coefficients of $x^3$, $x^2$, $x$ and 1 are these numbers with the signs $-, +, -, +$ in front.

(c) Expand $(x - a)(x - b)(x - c)(x - d)$. Each term chooses $x$ or minus a root from each factor. The terms with $x^3$ choose one root, so the coefficient of $x^3$ is $-(a + b + c + d)$. In the same way the coefficient of $x^2$ is the sum of the products of two roots. The coefficient of $x$ is minus the sum of the products of three, and the constant term is $abcd$. This is the pattern of (b), and @thm:vieta-formulas of S15 is its case of degree 2.
:::
