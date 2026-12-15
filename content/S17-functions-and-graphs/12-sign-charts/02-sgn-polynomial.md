---
title: Polynomial inequalities
---

Solve $x^3 + 2x^2 \ge 5x + 6$. Neither side is a product, and the right side is not 0. So the first two steps are to bring all the terms to one side and to factor. Then a sign chart from Section 1 finishes the work. In this section we also meet factors that come more than once, and quadratic factors that have no root.

## Polynomial inequalities

::: definition def:sgn-poly-ineq (Polynomial inequality)
A **polynomial inequality** is an inequality of one of the forms
$$ f(x) > 0, \qquad f(x) \ge 0, \qquad f(x) < 0, \qquad f(x) \le 0, $$
where $f$ is a polynomial, or an inequality that becomes one of these forms when we subtract the same polynomial from both sides. Its solution set is the set of all real numbers $x$ that make it true.
:::

For example, $x^2 > 4$ is a polynomial inequality, since it becomes $x^2 - 4 > 0$. So is $x^3 + 2x^2 \ge 5x + 6$, and so is $x^4 + x^3 < x + 1$. By @prop:ine-moves, subtracting the same number from both sides does not change the solutions. So we can always move all the terms to the left side.

To solve a polynomial inequality, we use four steps.

1. Move all the terms to the left side, so that the right side is 0.
2. Factor the left side completely. The factor theorem (@thm:rft-factor) and the rational root theorem (@thm:rrt-rational-root) find the linear factors. Some quadratic factors have no root; we treat them below.
3. Make a sign chart of the factors.
4. Read the solution set from the last row. For $>$ and $<$, take the open intervals with the correct sign. For $\ge$ and $\le$, add the zeros.

::: example ex:sgn-poly-cubic (A cubic inequality)
Solve $x^3 + 2x^2 \ge 5x + 6$.

Step 1 gives $f(x) = x^3 + 2x^2 - 5x - 6 \ge 0$. The polynomial is monic with integer coefficients, so by @cor:rrt-monic a rational root divides $-6$. We test the divisors and find $f(-1) = -1 + 2 + 5 - 6 = 0$. Synthetic division of $1, 2, -5, -6$ by $x + 1$ gives $1, 1, -6, 0$, so
$$ f(x) = (x + 1)(x^2 + x - 6) = (x + 3)(x + 1)(x - 2). $$
The roots $-3$, $-1$ and 2 are different, and $c = 1$. By @cor:sgn-alternate, the signs from right to left are $+$, $-$, $+$, $-$. The solution set is $[-3, -1] \cup [2, \infty)$.
:::

## Repeated factors

When a factor comes more than once, we collect it in a power. Then
$$ f(x) = c(x - r_1)^{k_1}(x - r_2)^{k_2}\cdots(x - r_m)^{k_m}, $$
with different roots $r_1 < r_2 < \cdots < r_m$ and whole numbers $k_i \ge 1$. The exponent $k_i$ is the [[root-multiplicity|multiplicity]] of the root $r_i$ (@def:pgr-multiplicity). Chapter 10 studies multiplicity with graphs. Here we need only the sign of a power.

::: proposition prop:sgn-power (Odd and even powers)
Let $r$ be a number, and let $k \ge 1$ be a whole number.

1. If $k$ is odd, then $(x - r)^k$ is negative for $x < r$ and positive for $x > r$.
2. If $k$ is even, then $(x - r)^k > 0$ for every $x \ne r$.
:::

::: proof
The power $(x - r)^k$ is a product of $k$ factors, all equal to $x - r$. If $x > r$, no factor is negative, so the power is positive. If $x < r$, all $k$ factors are negative, and by @prop:sgn-product the power is negative for odd $k$ and positive for even $k$.
:::

::: theorem thm:sgn-multiplicity (The sign changes at odd powers)
Let
$$ f(x) = c(x - r_1)^{k_1}(x - r_2)^{k_2}\cdots(x - r_m)^{k_m}, $$
with $c \ne 0$, different roots $r_1 < r_2 < \cdots < r_m$, and whole numbers $k_i \ge 1$. Then $f(x)$ has a constant sign on each interval between two consecutive roots, and the sign of $c$ on $(r_m, \infty)$. At the root $r_i$ the sign changes when $k_i$ is odd, and it stays the same when $k_i$ is even.
:::

::: proof
When we write each power as a product of equal factors, $f$ has the form of @thm:sgn-constant. So $f$ has a constant sign on each interval, and the sign of $c$ on $(r_m, \infty)$. Now let $x$ lie in the interval to the left of $r_i$, and $y$ in the interval to the right of $r_i$. For $j \ne i$, the root $r_j$ is not between $x$ and $y$, so $x - r_j$ and $y - r_j$ have the same sign. Then by @prop:sgn-power, the powers $(x - r_j)^{k_j}$ and $(y - r_j)^{k_j}$ have the same sign too. For $j = i$ we have $x - r_i < 0 < y - r_i$. By @prop:sgn-power, $(x - r_i)^{k_i}$ and $(y - r_i)^{k_i}$ have opposite signs if $k_i$ is odd, and are both positive if $k_i$ is even. So $f(x)$ and $f(y)$ have opposite signs exactly when $k_i$ is odd.
:::

Chapter 10 shows the same fact with graphs in @thm:pgr-cross-touch: the graph crosses the $x$-axis at a root of odd multiplicity, and it touches the axis without crossing at a root of even multiplicity. @fig:sgn-multiplicity shows both cases.

::: example ex:sgn-poly-repeated (A repeated root)
Solve $x^3 - 3x - 2 > 0$ and $x^3 - 3x - 2 \le 0$.

In @pit:rrt-repeated of Chapter 9 we found $x^3 - 3x - 2 = (x + 1)^2(x - 2)$. The root 2 has the odd power 1, and the root $-1$ has the even power 2. On $(2, \infty)$ the sign is $+$. It changes at 2, so it is $-$ on $(-1, 2)$. It does not change at $-1$, so it is $-$ on $(-\infty, -1)$ too.

| | $(-\infty, -1)$ | $-1$ | $(-1, 2)$ | $2$ | $(2, \infty)$ |
|---|---|---|---|---|---|
| $(x + 1)^2$ | $+$ | $0$ | $+$ | $+$ | $+$ |
| $x - 2$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| product | $-$ | $0$ | $-$ | $0$ | $+$ |

The solution set of $x^3 - 3x - 2 > 0$ is $(2, \infty)$, and the solution set of $x^3 - 3x - 2 \le 0$ is $(-\infty, 2]$.
:::

::: figure fig:sgn-multiplicity {fig=s17-sgn-multiplicity width=0.95}
Left: the graph of $y = (x + 1)^2(x - 2)$. The sign does not change at the root $-1$ of power 2, and the graph touches the axis there. Right: the graph of $y = (x + 1)^3(x - 2)$. The sign changes at $-1$, and the graph crosses the axis there.
:::

::: pitfall pit:sgn-lost-point (A lost isolated solution)
Solve $(x - 1)^2(x + 2) \le 0$. The sign is $-$ on $(-\infty, -2)$, and $+$ on $(-2, 1)$ and on $(1, \infty)$. A common answer is $(-\infty, -2]$. But at $x = 1$ the value is 0, and $0 \le 0$ is true. The correct solution set is
$$ (-\infty, -2] \cup \{1\}. $$
For $\le$ and $\ge$, check every zero, also the zeros where the sign does not change.
:::

## Quadratic factors with no root

Some polynomials have factors of degree 2 that we cannot split, because they have no root. These factors do not change the sign.

::: proposition prop:sgn-no-root (A quadratic factor with no root)
Let $q(x) = ax^2 + bx + d$ with $a > 0$ and $b^2 - 4ad < 0$. Then $q(x) > 0$ for every $x$. So for each polynomial $g$, the inequalities $g(x)q(x) > 0$ and $g(x) > 0$ have the same solutions. The same is true with $<$, $\ge$ or $\le$ in place of $>$.
:::

::: proof
By @prop:par-sign of S15, $q(x)$ has the sign of $a$ for every $x$, so $q(x) > 0$. Now fix a number $x$. If $g(x) = 0$, then $g(x)q(x) = 0$. If $g(x) \ne 0$, then $g(x)q(x)$ has the sign of $g(x)$ by @prop:sgn-product. So $g(x)q(x)$ and $g(x)$ always have the same sign, and each of the four inequalities is true for one exactly when it is true for the other.
:::

If $a < 0$ and $b^2 - 4ad < 0$, then $q(x) < 0$ for every $x$. We write $q = -(-q)$ and move the minus sign into the constant $c$, as in @pit:sgn-reversed-factor.

::: example ex:sgn-poly-quartic (A factor with no root)
Solve $x^4 + x^3 < x + 1$.

Step 1 gives $x^4 + x^3 - x - 1 < 0$. We group the terms:
$$ x^4 + x^3 - x - 1 = x^3(x + 1) - (x + 1) = (x + 1)(x^3 - 1) = (x + 1)(x - 1)(x^2 + x + 1). $$
The factor $x^2 + x + 1$ has the discriminant $1 - 4 = -3 < 0$ and the leading coefficient 1. By @prop:sgn-no-root we can remove it. So the inequality has the same solutions as $(x + 1)(x - 1) < 0$, and by @prop:dom-two-factors the solution set is $(-1, 1)$. @fig:sgn-quartic shows the graph.
:::

::: figure fig:sgn-quartic {fig=s17-sgn-quartic width=0.8}
The graph of $y = x^4 + x^3 - x - 1$ is below the $x$-axis exactly on $(-1, 1)$. The dashed graph of $y = x^2 + x + 1$ stays above the axis, so this factor does not change the sign.
:::

::: example ex:sgn-not-polynomial (Non-example: a fraction)
The inequality $\frac{6}{x} > x - 1$ is not a polynomial inequality. When we move the terms to the left side, we get $\frac{6}{x} - x + 1 > 0$, and the left side is not a polynomial. To clear the fraction, we may want to multiply by $x$. But the result depends on the sign of $x$: for $x < 0$ the order turns (@prop:ine-moves). Section 3 gives a safe method for this inequality.
:::

::: check chk:sgn-polynomial
1. Solve $x^3 - 4x \le 0$.
2. Solve $(x - 2)^2(x + 1)^3(x - 5) > 0$.
3. Solve $(x^2 + 2x + 5)(x - 3) \ge 0$.
:::
