---
title: Solutions
---

## Check yourself

::: answer chk:npt-lists
1. $7, 14, 21, 28, 35$, and $a_4 = 28$.
2. The primes are $2, 3, 5, 7, 11, \dots$, so $a_5 = 11$ and $n = 5$.
3. No. They have the same numbers, but their first terms are different, so they are different sequences.
4. With the index from 0, $a_n = 3^n$. With the index from 1, $a_n = 3^{n-1}$.
:::

::: answer chk:npt-formulas
1. $2, 7, 12, 17$, and $-1, \frac14, -\frac19, \frac1{16}$.
2. $a_n = 5n + 1$, and $a_n = \frac{1}{2^n}$.
3. $4n - 3 = 200$ gives $n = \frac{203}{4}$, so 200 is not a term. $4n - 3 = 201$ gives $n = 51$, so $201 = a_{51}$.
4. $a_{n+1} = (n + 1)^2 - (n + 1) = n^2 + n$, and $a_{2n} = 4n^2 - 2n$.
:::

::: answer chk:npt-differences
1. The differences are $5, 7, 9, 11$, and the second differences are $2, 2, 2$.
2. Here $s = 2$. The numbers $a_n - n^2$ are $1, 3, 5, 7$, with the rule $2n - 1$. So $a_n = n^2 + 2n - 1$.
3. By @prop:npt-linear, $a_n = 30 - 4(n - 1) = 34 - 4n$, and $a_{20} = -46$.
4. By @prop:npt-quadratic they are all $2 \cdot 5 = 10$.
:::

::: answer chk:npt-many-rules
1. Doubling gives $2, 4, 8$, and adding 2 gives $2, 4, 6$.
2. $g(n) = 5 + (n - 1)(n - 2)(n - 3)$. Here $t \cdot 3! = 11 - 5$, so $t = 1$.
3. One region with 1 point, and two regions with 2 points.
4. No. The term 31 lies between $2^4 = 16$ and $2^5 = 32$, so it is not a power of 2.
:::

::: answer chk:npt-behaviour
1. $a_{n+1} - a_n = -3 < 0$, so the sequence is decreasing.
2. $\frac{a_{n+1}}{a_n} = \frac{3^{n+1}}{n + 2} \cdot \frac{n + 1}{3^n} = \frac{3n + 3}{n + 2} > 1$, since $3n + 3 > n + 2$.
3. The terms are $-1, 2, -3, 4, \dots$, so it is neither.
4. We need $\frac1n < 0.01$, that is $n > 100$. So from $n = 101$ on.
:::

## Exercises

::: solution exr:npt-first-terms
(a) $2, 5, 8, 11, 14$ (b) $2, 5, 10, 17, 26$ (c) $-1, 2, -3, 4, -5$ (d) $\frac12, \frac13, \frac14, \frac15, \frac16$
:::

::: solution exr:npt-find-formula
(a) $4n$ (b) $13 - 3n$ (c) $\frac{n}{n + 1}$ (d) $(-1)^n$ (e) $n^2 + 1$. Other rules can also fit these terms.
:::

::: solution exr:npt-step-formula
$7, 12, 17, 22, 27$. The differences are 5, so $a_n = 7 + 5(n - 1) = 5n + 2$, and $a_{50} = 252$.
:::

::: solution exr:npt-is-term
(a) $4n + 2 = 150$ gives $n = 37$, so $150 = a_{37}$. And $4n + 2 = 152$ gives $n = \frac{150}{4} = 37.5$, which is not a whole number, so 152 is not a term.

(b) $n^2 - n - 72 = (n - 9)(n + 8) = 0$ gives $n = 9$, so $72 = b_9$. Since $b_9 = 72$, $b_{10} = 90$ and the terms grow, 80 is not a term.
:::

::: solution exr:npt-table
Differences $1, 3, 5, 7, 9$, second differences $2, 2, 2, 2$. The numbers $a_n - n^2$ are $2, 0, -2, -4, \dots$, with the rule $4 - 2n$. So $a_n = n^2 - 2n + 4$.
:::

::: solution exr:npt-dots-line
The dots are $(1, 7)$, $(2, 4)$, $(3, 1)$, $(4, -2)$ and $(5, -5)$. They lie on the line $y = 10 - 3x$, with the slope $-3$, the common difference.
:::

::: solution exr:npt-up-down
(a) Decreasing: the differences are $-2$. (b) Decreasing: $(n + 1)^2 > n^2$, so $\frac{1}{(n+1)^2} < \frac{1}{n^2}$. (c) Neither: $-3, -4, -3, 0$. (d) Increasing: $\frac{n-1}{n} = 1 - \frac1n$, and $\frac1n$ decreases.
:::

::: solution exr:npt-sticks
Differences $6, 9, 12$, second differences 3. The numbers $a_n - \frac32 n^2$ are $\frac32, 3, \frac92, 6$, with the rule $\frac32 n$. So $a_n = \frac{3n(n + 1)}{2}$, and the side 10 needs 165 sticks.
:::

::: solution exr:npt-three
The differences are 5 and 9, and the second difference is 4, so $p = 2$. The numbers $a_n - 2n^2$ are $0, -1, -2$, with the rule $1 - n$. With the system: $p + q + r = 2$, $4p + 2q + r = 7$, $9p + 3q + r = 16$ give $3p + q = 5$ and $5p + q = 9$, so $p = 2$, $q = -1$, $r = 1$. Both ways, $a_n = 2n^2 - n + 1$ and $a_{10} = 191$.
:::

::: solution exr:npt-cubes
(a) $1, 8, 27, 64, 125, 216$; differences $7, 19, 37, 61, 91$; second differences $12, 18, 24, 30$; third differences $6, 6, 6$.

(b) $(n + 1)^3 - n^3 = 3n^2 + 3n + 1$. By @prop:npt-quadratic with $p = q = 3$, its differences are $6n + 6$. These have the differences 6 by @prop:npt-linear.
:::

::: solution exr:npt-pancake
Differences $2, 3, 4$, second differences 1. The numbers $a_n - \frac12 n^2$ are $\frac32, 2, \frac52, 3$, with the rule $\frac n2 + 1$. So $a_n = \frac{n^2 + n + 2}{2}$, and 10 cuts give 56 pieces.
:::

::: solution exr:npt-hundred
Take $f(n) = n^2$ with $f(5) = 25$ in @prop:npt-any-next. We need $t \cdot 24 = 75$, so $g(n) = n^2 + \frac{25}{8}(n - 1)(n - 2)(n - 3)(n - 4)$.
:::

::: solution exr:npt-big-term
For 990 the discriminant of $n^2 - 3n - 990 = 0$ is $9 + 3960 = 3969 = 63^2$, so $n = \frac{3 + 63}{2} = 33$ and $990 = a_{33}$. For 1000 it is $4009$, which lies between $63^2$ and $64^2$. So $n$ is not a whole number, and 1000 is not a term.
:::

::: solution exr:npt-towards-two
(a) $a_{n+1} - a_n = \frac{2n + 3}{n + 4} - \frac{2n + 1}{n + 3} = \frac{(2n + 3)(n + 3) - (2n + 1)(n + 4)}{(n + 3)(n + 4)} = \frac{5}{(n + 3)(n + 4)} > 0$.

(b) $2 - a_n = \frac{2n + 6 - 2n - 1}{n + 3} = \frac{5}{n + 3} > 0$.

(c) We need $\frac{5}{n + 3} < 0.01$, that is $n + 3 > 500$. So from $n = 498$ on.
:::

::: solution exr:npt-ratios
(a) The ratio is $\frac{n + 1}{3n}$, and $n + 1 < 3n$ for every $n \ge 1$. So the sequence decreases from the first term on.

(b) The ratio is $\frac{2}{n + 1}$. It is 1 for $n = 1$, so $a_1 = a_2 = 2$, and it is less than 1 for $n \ge 2$. The sequence decreases from the second term on.
:::

::: solution exr:npt-no-quadratic
The differences of $2^n$ are $2^{n+1} - 2^n = 2^n$, and so the second differences are $2^n$ again: $2, 4, 8, \dots$ They are not constant. By @prop:npt-quadratic, every formula $pn^2 + qn + r$ has the constant second differences $2p$. So no such formula gives $2^n$.
:::

::: hint exr:npt-third
Take away $\frac s6 n^3$. By @exr:npt-cubes its third differences are $s$, so the rest has the third differences 0. Then its second differences are constant. Use @thm:npt-second.
:::

::: hint exr:npt-hexagons
The difference $a_{n+1} - a_n$ is the new ring, with $6n$ dots. So the second differences are all 6. Use @thm:npt-second and the terms $a_1 = 1$ and $a_2 = 7$.
:::

::: hint exr:npt-sums
The differences of $(S_n)$ are $S_{n+1} - S_n = a_{n+1}$. For $a_n = n$, the sums start $1, 3, 6$.
:::
