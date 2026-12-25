---
title: Solutions
---

## Check yourself

::: answer chk:pdiv-long
1. The steps give $x$, with the running remainder $2x + 10$, and then 2, with the running remainder 0. The quotient is $x + 2$ and the remainder is 0.
2. The quotient is $x^2 + 3x + 2$ and the remainder is 5. Check: $(x - 1)\left(x^2 + 3x + 2\right) + 5 = x^3 + 2x^2 - x + 3$.
3. Each power needs its own column. Without the zeros, the $-8$ goes into a wrong column.
4. No. The part $x^2$ has the degree 2, which is not less than the degree 1 of $x + 1$. One more step of division gives $x^2 = (x + 1)(x - 1) + 1$, so $x^3 + 2x^2 = (x + 1)\left(x^2 + x - 1\right) + 1$.
:::

::: answer chk:pdiv-theorem
1. Yes: the remainder 0 is allowed. The quotient is $x$ and the remainder is 0, so $x^3 + x$ is divisible by $x^2 + 1$.
2. $\left(x^2 - 1\right)\left(x^2 + 1\right) = x^4 - 1$, so $x^4 + 3 = \left(x^2 - 1\right)\left(x^2 + 1\right) + 4$. So the quotient is $x^2 + 1$ and the remainder is 4.
3. By @prop:pdiv-quotient-degree, the degree is $7 - 3 = 4$ and the leading coefficient is $\frac{6}{2} = 3$.
4. Yes for $x^2 + 1$, since the degree 1 is less than 2. No for $x - 1$, since a remainder of a division by $x - 1$ is 0 or has the degree 0.
:::

::: answer chk:pdiv-synthetic
1. The top row is $1, 4, -3, -10$ and $a = 2$. The bottom row is $1$, $4 + 2 = 6$, $-3 + 12 = 9$, $-10 + 18 = 8$. The quotient is $x^2 + 6x + 9$ and the remainder is 8.
2. The number $-5$, since $x + 5 = x - (-5)$.
3. The top row is $2, 0, -1, 3$ and $a = -1$. The bottom row is $2, -2, 1, 2$. The quotient is $2x^2 - 2x + 1$ and the remainder is 2.
4. Divide by $x - \frac{1}{3}$: the bottom row is $3$, $5 + 1 = 6$, $-2 + 2 = 0$. So $Q = 3x + 6$ and $r = 0$. By @prop:pdiv-linear-divisor, the quotient by $3x - 1$ is $\frac{1}{3}Q = x + 2$, and the remainder is 0: $3x^2 + 5x - 2 = (3x - 1)(x + 2)$.
:::

::: answer chk:pdiv-fractions
1. $\frac{3}{x + 1}$ and $\frac{x^2}{x^3 - 1}$ are proper. $\frac{x + 1}{x + 3}$ is not, since the top and the bottom have the same degree. $\frac{5}{1}$ is not proper either: both degrees are 0.
2. $3x + 7 = 3(x + 2) + 1$, so $\frac{3x + 7}{x + 2} = 3 + \frac{1}{x + 2}$ for $x \ne -2$.
3. $x^3 + x = x\left(x^2 + 1\right) + 0$, so $\frac{x^3 + x}{x^2 + 1} = x$ for every $x$. The proper part is 0.
4. $\frac{2n + 3}{n + 1} = 2 + \frac{1}{n + 1}$. This is an integer exactly when $n + 1$ is 1 or $-1$, that is, $n = 0$ or $n = -2$. The values are 3 and 1.
:::

::: answer chk:pdiv-gcd
1. $x^2 + x - 2 = 1 \cdot \left(x^2 - 1\right) + (x - 1)$, and $x^2 - 1 = (x + 1)(x - 1) + 0$. So the gcd is $x - 1$.
2. With the same method: $x^2 - 5x + 6 = 1 \cdot \left(x^2 - 7x + 12\right) + (2x - 6)$, and $x^2 - 7x + 12 = (x - 3)(x - 4)$ is divisible by $2x - 6 = 2(x - 3)$. So the gcd is $x - 3$, and the only common root is 3.
3. True, by @prop:pdiv-common-roots: a common root would be a root of the gcd 1, which has no roots.
4. No. It is a common divisor of the largest degree, but it is not monic. The gcd is $x - 1$.
:::

## Exercises

::: solution exr:pdiv-long-basic
(a) $x^2 + 8x + 15 = (x + 3)(x + 5)$: the quotient is $x + 5$ and the remainder is 0.

(b) The steps give $x^2$, then $-2x$, then 3: the quotient is $x^2 - 2x + 3$ and the remainder is 1.

(c) Write $2x^3 + x^2 + 0x - 5$. The running remainders are $5x^2 + 0x - 5$, then $10x - 5$, then 15. The quotient is $2x^2 + 5x + 10$ and the remainder is 15.

(d) Write $x^3 + 0x^2 + 0x + 27$. The quotient is $x^2 - 3x + 9$ and the remainder is 0, so $x^3 + 27 = (x + 3)\left(x^2 - 3x + 9\right)$.
:::

::: solution exr:pdiv-synthetic-basic
(a) Top row $1, -4, 1, 6$, $a = 2$: bottom row $1, -2, -3, 0$. The quotient is $x^2 - 2x - 3$ and the remainder is 0.

(b) Top row $2, 0, -1, 0, 3$, $a = -1$: bottom row $2, -2, 1, -1, 4$. The quotient is $2x^3 - 2x^2 + x - 1$ and the remainder is 4.

(c) Top row $1, 0, 0, 0, 0, -1$, $a = 1$: bottom row $1, 1, 1, 1, 1, 0$. The quotient is $x^4 + x^3 + x^2 + x + 1$ and the remainder is 0.
:::

::: solution exr:pdiv-check
$(x - 1)\left(3x^2 + x + 2\right) = 3x^3 + x^2 + 2x - 3x^2 - x - 2 = 3x^3 - 2x^2 + x - 2$, and $-2 - 3 = -5$. The quotient is $3x^2 + x + 2$ and the remainder is $-3$. The reason is the uniqueness in @thm:pdiv-division, since $-3$ has the degree 0, less than 1.
:::

::: solution exr:pdiv-which-remainder
The divisor has the degree 2, so a remainder is 0 or has the degree 0 or 1. So (a), (b) and (d) can be remainders. (c) and (e) cannot.
:::

::: solution exr:pdiv-proper-form
(a) $x^2 + 3x + 5 = (x + 1)(x + 2) + 3$, so the fraction is $x + 2 + \dfrac{3}{x + 1}$.

(b) Synthetic division by $x - 3$ of $2, -1, 0$ gives $2, 5, 15$. So the fraction is $2x + 5 + \dfrac{15}{x - 3}$.

(c) $x^3 + 2 = \left(x^2 + 1\right)x + (2 - x)$, so the fraction is $x + \dfrac{2 - x}{x^2 + 1}$.
:::

::: solution exr:pdiv-degrees
(a) By @prop:pdiv-quotient-degree, the quotient has the degree $9 - 4 = 5$ and the leading coefficient $\frac{6}{3} = 2$.

(b) The remainder is 0 or has the degree 0, 1, 2 or 3.

(c) The degree 9 of $p$ is less than 10, so the quotient is 0 and the remainder is $p$.
:::

::: solution exr:pdiv-quadratic-divisor
(a) Write $x^4 + 2x^3 + 0x^2 - x + 1$. First $x^2$: subtract $x^4 + x^3 - x^2$ and get $x^3 + x^2 - x + 1$. Then $x$: subtract $x^3 + x^2 - x$ and get 1. The quotient is $x^2 + x$ and the remainder is 1. Check: $\left(x^2 + x - 1\right)\left(x^2 + x\right) + 1 = x^4 + 2x^3 - x + 1$.

(b) First $2x$: subtract $2x^3 + 2x^2 + 2x$ and get $-x^2 - 2x + 3$. Then $-1$: subtract $-x^2 - x - 1$ and get $-x + 4$. The quotient is $2x - 1$ and the remainder is $4 - x$.
:::

::: solution exr:pdiv-linear-divisor
(a) Divide by $x - \frac{1}{2}$: top row $4, -2, 6, -1$, bottom row $4, 0, 6, 2$. So $Q = 4x^2 + 6$ and $r = 2$. The quotient by $2x - 1$ is $\frac{1}{2}Q = 2x^2 + 3$, and the remainder is 2.

(b) Divide by $x + \frac{1}{2}$, with $a = -\frac{1}{2}$: top row $2, -3, 4$, bottom row $2, -4, 6$. So $Q = 2x - 4$ and $r = 6$. The quotient by $2x + 1$ is $x - 2$, and the remainder is 6.
:::

::: solution exr:pdiv-two-ways
Long division: the running remainders are $2x^2 + 3x + 5$, $x + 5$ and 4. Synthetic division with $a = -1$: top row $1, 3, 3, 5$, bottom row $1, 2, 1, 4$. Expansion: $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$, so $x^3 + 3x^2 + 3x + 5 = (x + 1)(x + 1)^2 + 4$. All three give the quotient $x^2 + 2x + 1$ and the remainder 4. The expansion is the fastest here, because the polynomial is close to a cube.
:::

::: solution exr:pdiv-find-k
(a) Top row $1, k, -4, 12$ and $a = 2$. The bottom row is $1$, $k + 2$, $-4 + 2(k + 2) = 2k$, and $12 + 4k$. The remainder $12 + 4k$ is 0 for $k = -3$.

(b) For $k = -3$ the bottom row is $1, -1, -6, 0$. So $x^3 - 3x^2 - 4x + 12 = (x - 2)\left(x^2 - x - 6\right) = (x - 2)(x - 3)(x + 2)$.
:::

::: solution exr:pdiv-integer-values
$n^2 + 2n + 5 = (n + 1)^2 + 4$, so for $n \ne -1$ the fraction is $n + 1 + \dfrac{4}{n + 1}$. It is an integer exactly when $n + 1$ divides 4, that is, $n + 1 \in \{1, -1, 2, -2, 4, -4\}$. So $n \in \{0, -2, 1, -3, 3, -5\}$. For $n = -1$ the fraction has no value.
:::

::: solution exr:pdiv-gcd-compute
(a) $x^3 - 1 = x\left(x^2 - 1\right) + (x - 1)$, and $x^2 - 1 = (x + 1)(x - 1) + 0$. The gcd is $x - 1$.

(b) $x^4 - 1 = (x - 2)\left(x^3 + 2x^2 + 2x + 1\right) + \left(2x^2 + 3x + 1\right)$. Next, $x^3 + 2x^2 + 2x + 1 = \left(\frac{1}{2}x + \frac{1}{4}\right)\left(2x^2 + 3x + 1\right) + \frac{3}{4}(x + 1)$. We replace $\frac{3}{4}(x + 1)$ by $x + 1$. Then $2x^2 + 3x + 1 = (x + 1)(2x + 1) + 0$. The gcd is $x + 1$.
:::

::: solution exr:pdiv-common-root
The difference is $\left(x^3 - 3x + 2\right) - \left(x^3 - x^2 - x + 1\right) = x^2 - 2x + 1$, so the first division has the quotient 1 and the remainder $x^2 - 2x + 1$. Next, $x^3 - x^2 - x + 1 = (x + 1)\left(x^2 - 2x + 1\right) + 0$. So the gcd is $x^2 - 2x + 1 = (x - 1)^2$. Its only root is 1, so by @prop:pdiv-common-roots the only common root is 1.
:::

::: solution exr:pdiv-close-line
(a) The gap is $\frac{2}{x - 1}$, which is positive for $x > 1$. It is less than $0.01$ exactly when $x - 1 > 200$, that is, $x > 201$.

(b) $\frac{2x + 3}{x + 1} - 2 = \frac{1}{x + 1}$, which is positive for $x > -1$. It is less than $0.001$ exactly when $x + 1 > 1000$, that is, $x > 999$.
:::

::: hint exr:pdiv-same-remainder
Write $p = d\,q_1 + r_1$ and $s = d\,q_2 + r_2$. Then $p - s = d\,(q_1 - q_2) + (r_1 - r_2)$, and $r_1 - r_2$ is 0 or has a degree less than the degree of $d$. By the uniqueness in @thm:pdiv-division, $r_1 - r_2$ is the remainder of $p - s$. So $p - s$ is divisible by $d$ exactly when $r_1 - r_2 = 0$.
:::

::: solution exr:pdiv-high-power
With $y = x^2$, the polynomial $x^{100} - 1 = y^{50} - 1$ is divisible by $y - 1 = x^2 - 1$. So $x^{100} = \left(x^2 - 1\right)Q(x) + 1$ for a polynomial $Q$. The remainder is 1. Then $x^{101} = \left(x^2 - 1\right)x\,Q(x) + x$, so the remainder of $x^{101}$ is $x$.
:::

::: solution exr:pdiv-find-ab
Long division of $x^4 + 0x^3 + ax^2 + 0x + b$ by $x^2 + x + 1$ gives the terms $x^2$, $-x$ and $a$ of the quotient, and the running remainders $-x^3 + (a - 1)x^2 + b$, then $ax^2 + x + b$, then $(1 - a)x + (b - a)$. The division leaves nothing exactly when $1 - a = 0$ and $b - a = 0$. So $a = 1$ and $b = 1$.
:::

::: solution exr:pdiv-combination
(a) $x^2 + 1 = (x + 1)(x - 1) + 2$. So $2 = \left(x^2 + 1\right) - (x - 1)(x + 1)$, and
$$ 1 = \tfrac{1}{2}\left(x^2 + 1\right) - \tfrac{1}{2}(x - 1)(x + 1). $$
So $u(x) = \frac{1}{2}$ and $v(x) = -\frac{1}{2}(x - 1)$ work.

(b) At a common root $a$, the left side of (a) would be $u(a) \cdot 0 + v(a) \cdot 0 = 0$, not 1.
:::

::: solution exr:pdiv-proper-bound
(a) $(|x| - 1)^2 \ge 0$ gives $x^2 - 2|x| + 1 \ge 0$, so $x^2 + 1 \ge 2|x|$. Divide by $2\left(x^2 + 1\right) > 0$: $\frac{|x|}{x^2 + 1} \le \frac{1}{2}$.

(b) For $x \ne 0$, $x^2 + 1 > x^2$, so $\frac{|x|}{x^2 + 1} < \frac{|x|}{x^2} = \frac{1}{|x|}$. For $|x| > 100$ this is less than $\frac{1}{100}$.
:::

::: solution exr:pdiv-cube-trick
Since $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$ and $y^k - 1$ is divisible by $y - 1$, each $x^{3k} - 1$ is divisible by $x^2 + x + 1$. Now write
$$ x^{100} = x\left(x^{99} - 1\right) + x, \quad x^{50} = x^2\left(x^{48} - 1\right) + x^2, \quad x^{10} = x\left(x^9 - 1\right) + x. $$
Since 99, 48 and 9 are multiples of 3, the brackets are divisible by $x^2 + x + 1$. So
$$ \begin{aligned} x^{100} + x^{50} + x^{10} + 1 &= (\text{a multiple of } x^2 + x + 1) + x + x^2 + x + 1 \\ &= (\text{a multiple of } x^2 + x + 1) + \left(x^2 + x + 1\right) + x. \end{aligned} $$
The remainder is $x$, since its degree 1 is less than 2.
:::
