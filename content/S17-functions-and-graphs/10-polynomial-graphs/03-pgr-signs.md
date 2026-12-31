---
title: "Signs between the roots"
---

The roots cut the $x$-axis into intervals. In this section we prove that a factored polynomial keeps its sign on each of these intervals. Then a sign chart tells us where the graph lies above the axis and where it lies below. We also meet the fact behind all this: a polynomial cannot change its sign without a root.

## Quadratic factors without roots

Some polynomials have factors of degree 2 without real roots, such as $x^2 + 1$ or $x^2 - 2x + 5$. These factors never change sign.

::: proposition prop:pgr-quadratic-positive (A quadratic without roots)
Let $b^2 - 4c < 0$. Then $x^2 + bx + c > 0$ for every real $x$.
:::

::: proof
Complete the square, as in @prop:cs-general-form:
$$ x^2 + bx + c = \left(x + \frac b2\right)^2 + \frac{4c - b^2}{4}. $$
The square is at least 0, and the last fraction is positive. So the sum is positive.
:::

A quadratic $ax^2 + bx + c$ with a negative discriminant therefore has the sign of $a$ for every $x$: it is $a$ times a quadratic of the form in the proposition.

## The sign on each interval

::: theorem thm:pgr-sign-between (The sign between neighbouring roots)
Let
$$ p(x) = c\,(x - r_1)^{k_1} (x - r_2)^{k_2} \cdots (x - r_m)^{k_m} \, Q(x) $$
with $c \ne 0$, real roots $r_1 < r_2 < \dots < r_m$, and $Q$ a product of quadratics $x^2 + bx + d$ with $b^2 - 4d < 0$, or $Q = 1$. Then $p$ has constant sign on each of the intervals
$$ (-\infty, r_1), \; (r_1, r_2), \; \dots, \; (r_{m - 1}, r_m), \; (r_m, \infty). $$
On $(r_m, \infty)$ the sign is the sign of $c$. When we move to the left across $r_i$, the sign changes if $k_i$ is odd and stays if $k_i$ is even.
:::

::: proof
The factor $Q(x)$ is positive for every $x$, by @prop:pgr-quadratic-positive. Fix one of the intervals $I$. Each root $r_i$ lies outside $I$, so each factor $x - r_i$ is positive on all of $I$ or negative on all of $I$. A product of numbers with fixed signs has a fixed sign. So $p$ has constant sign on $I$.

For $x > r_m$ every factor $x - r_i$ is positive, so $p(x)$ has the sign of $c$. Now look at a root $r_i$ and the two intervals next to it. Every factor except $(x - r_i)^{k_i}$ has the same sign on both intervals, because its root is not between them. The factor $(x - r_i)^{k_i}$ is positive on the right of $r_i$. On the left it is negative when $k_i$ is odd and positive when $k_i$ is even. This proves the last statement.
:::

The theorem gives a fast method. Start at the right end with the sign of the leading coefficient. Walk to the left, and flip the sign at each root of odd multiplicity. We write the result as a sign chart: the $x$-axis with the roots marked, and a sign above each interval.

::: example ex:pgr-chart (A sign chart)
Make a sign chart of $p(x) = (x + 2)(x - 1)^2 (x - 3)$, and sketch its graph.

The roots are $-2$, 1 and 3, with the multiplicities 1, 2 and 1. The leading coefficient is 1. On $(3, \infty)$ the sign is $+$. Across 3 (odd) it flips: $-$ on $(1, 3)$. Across 1 (even) it stays: $-$ on $(-2, 1)$. Across $-2$ (odd) it flips: $+$ on $(-\infty, -2)$.

| $x$ | $x < -2$ | $-2 < x < 1$ | $1 < x < 3$ | $x > 3$ |
|---|---|---|---|---|
| sign of $p(x)$ | $+$ | $-$ | $-$ | $+$ |

The $y$-intercept is $p(0) = 2 \cdot 1 \cdot (-3) = -6$. @fig:pgr-signs shows the graph above the chart. It crosses at $-2$ and 3, and touches the axis from below at 1.
:::

::: figure fig:pgr-signs {fig=s17-pgr-signs width=0.8}
The graph of $y = (x + 2)(x - 1)^2 (x - 3)$ and its sign chart. The graph lies above the $x$-axis on the intervals marked $+$ and below it on the intervals marked $-$. At the double root 1 the sign does not change.
:::

We can also test one number in each interval, instead of walking. For $(x + 2)(x - 1)^2 (x - 3)$, the number 2 in $(1, 3)$ gives $4 \cdot 1 \cdot (-1) = -4$. By the theorem, one test number decides the sign of the whole interval.

::: example ex:pgr-chart-quadratic (A factor without roots)
Find where $p(x) = (x^2 + x + 1)(x - 2)(4 - x)$ is positive.

The discriminant of $x^2 + x + 1$ is $1 - 4 = -3 < 0$, so this factor is always positive. Write $4 - x = -(x - 4)$. Then $p(x) = -(x^2 + x + 1)(x - 2)(x - 4)$, with $c = -1$ and the simple roots 2 and 4. The signs from the right: $-$ on $(4, \infty)$, $+$ on $(2, 4)$, $-$ on $(-\infty, 2)$. So $p(x) > 0$ exactly for $2 < x < 4$.
:::

## No sign change without a root

@thm:pgr-sign-between needs a factored polynomial. What if we cannot factor? The following fact holds for every polynomial. It is a case of the intermediate value theorem of N1 (@thm:intermediate-value), and its proof needs ideas about the real numbers from that book.

::: theorem thm:pgr-ivt (Sign change gives a root)
Let $p$ be a polynomial and $a < b$. If $p(a)$ and $p(b)$ have opposite signs, then $p$ has a root between $a$ and $b$.
:::

We use this theorem without proof. For a polynomial that factors as in @thm:pgr-sign-between, it follows from that theorem. If there were no root between $a$ and $b$, then $a$ and $b$ would lie in the same interval or at its ends, and the signs would agree. S23 proves that every real polynomial factors in this way, with linear factors and quadratics without real roots, from the fundamental theorem of algebra (@thm:fta-fundamental).

::: example ex:pgr-ivt (Locating a root)
Show that $p(x) = x^3 - 2x - 5$ has a root between 2 and 3, and find it to one decimal place.

By the rational root theorem (@thm:rrt-rational-root) the only candidates are $\pm 1$ and $\pm 5$, and none of them is a root. So we cannot factor $p$ with rational roots. But $p(2) = 8 - 4 - 5 = -1 < 0$ and $p(3) = 27 - 6 - 5 = 16 > 0$. By @thm:pgr-ivt there is a root between 2 and 3. Now make the interval smaller: $p(2.1) = 9.261 - 4.2 - 5 = 0.061 > 0$. So the root lies between 2 and 2.1, and $p(2.09) \approx -0.051 < 0$ puts it between 2.09 and 2.1. To one decimal place, the root is 2.1. @fig:pgr-ivt shows the graph.
:::

::: figure fig:pgr-ivt {fig=s17-pgr-ivt width=0.6}
The graph of $y = x^3 - 2x - 5$ is below the $x$-axis at $x = 2$ and above it at $x = 3$, so it crosses the axis in between, near $x = 2.09$.
:::

Halving an interval again and again is the bisection method. Each step halves the interval that contains the root, so ten steps make it about a thousand times smaller.

::: pitfall pit:pgr-no-change (No sign change does not mean no root)
If $p(a)$ and $p(b)$ have the same sign, there may still be roots between them. For $p(x) = (x - 1)(x - 2)$ we have $p(0) = 2$ and $p(3) = 2$, both positive, but the roots 1 and 2 lie between 0 and 3. A double root, such as 1 for $(x - 1)^2$, never shows up as a sign change.
:::

::: check chk:pgr-signs
1. Make a sign chart of $x(x + 1)^2 (2 - x)$.
2. Find all $x$ with $(x^2 + 4)(x - 1)(x + 5) < 0$.
3. Show that $x^5 + x - 1$ has a root between 0 and 1. Why does it have no other real root? Hint: compare it with @ex:finv-sum-increasing.
:::
