---
title: The search for rational roots
---

Find all the rational roots of
$$ f(x) = 2x^4 - x^3 - 8x^2 + x + 6. $$
The numerator of a root divides 6 and the denominator divides 2. So there are twelve candidates: $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$, $\pm\frac{1}{2}$ and $\pm\frac{3}{2}$. We could compute twelve values of a polynomial of degree 4. But after the first root we can divide, and the quotient has a smaller degree. Its values are easier to compute, and it has fewer roots left to find. In this section we organize the search in this way.

## Candidate roots

::: definition def:rrt-candidate (Candidate root)
Let $f(x) = a_nx^n + \cdots + a_0$ be a polynomial with integer coefficients, with $n \ge 1$, $a_n \ne 0$ and $a_0 \ne 0$. A **candidate root** of $f$ is a number $\frac{p}{q}$ or $-\frac{p}{q}$, where $p$ is a positive divisor of $a_0$ and $q$ is a positive divisor of $a_n$.
:::

By @thm:rrt-rational-root, each rational root of $f$ is a candidate root. Different pairs can give the same candidate, such as $\frac{2}{2} = \frac{1}{1}$, and we list each number once.

Two facts make the search shorter. The first one tells us which candidates we still need after a division.

::: proposition prop:rrt-quotient (The roots of the quotient)
Let $f(x) = (x - a)\,g(x)$. Then each root of $g$ is a root of $f$, and each root of $f$ other than $a$ is a root of $g$.
:::

::: proof
If $g(b) = 0$, then $f(b) = (b - a) \cdot 0 = 0$. If $f(b) = 0$ and $b \ne a$, then $(b - a)\,g(b) = 0$ with $b - a \ne 0$. By the zero-product property (@thm:zp-zero-product), $g(b) = 0$.
:::

So after we find a root $a$ and divide, we test the candidates of $f$ on the quotient $g$. We skip the candidates that already failed for $f$, since a root of $g$ is a root of $f$. If $a$ is an integer, then $g$ also has integer coefficients, by @prop:pdiv-integer.

The second fact removes all the positive or all the negative candidates in some cases.

::: proposition prop:rrt-positive (Signs of the coefficients)
Let $f$ be a polynomial that is not the zero polynomial.

(a) If no coefficient of $f$ is negative, then $f$ has no positive root.

(b) If no coefficient of $f(-x)$ is negative, then $f$ has no negative root.
:::

::: proof
(a) Let $x > 0$. Each term $a_kx^k$ is a product of a number $a_k \ge 0$ and a number $x^k > 0$, so it is not negative. At least one coefficient $a_k$ is positive, and its term is positive. So $f(x) > 0$, and $x$ is not a root.

(b) Let $g(x) = f(-x)$. By (a), $g$ has no positive root. If $b < 0$ were a root of $f$, then $g(-b) = f(b) = 0$, and $-b > 0$ would be a positive root of $g$.
:::

To find $f(-x)$, change the sign of each coefficient of an odd power. For example, if $f(x) = 6x^3 - 11x^2 + 6x - 1$, then
$$ f(-x) = -6x^3 - 11x^2 - 6x - 1. $$
Here all the coefficients are negative. So $-f(-x)$ has no negative coefficient, and it has the same roots as $f(-x)$. Thus $f$ has no negative root. In general, $f$ has no negative root when the signs of its coefficients alternate, from the leading coefficient down to the constant term, with no coefficient 0.

## Two searches

::: example ex:rrt-search-cubic (A cubic with three fractions)
Find the roots of $f(x) = 6x^3 - 11x^2 + 6x - 1$.

The numerator divides 1 and the denominator divides 6. So the candidates are $\pm 1$, $\pm\frac{1}{2}$, $\pm\frac{1}{3}$ and $\pm\frac{1}{6}$. The signs of the coefficients alternate, so by @prop:rrt-positive there is no negative root. Four candidates are left, as in @fig:rrt-search.

We test 1: $6 - 11 + 6 - 1 = 0$. Synthetic division by $x - 1$ gives the bottom row $6, -5, 1, 0$. So
$$ f(x) = (x - 1)\left(6x^2 - 5x + 1\right) = (x - 1)(2x - 1)(3x - 1). $$
The roots are 1, $\frac{1}{2}$ and $\frac{1}{3}$. The candidate $\frac{1}{6}$ is not a root.
:::

::: figure fig:rrt-search {fig=s17-rrt-search width=0.8}
The candidates for $6x^3 - 11x^2 + 6x - 1$. The signs of the coefficients alternate, so the four negative candidates are removed. Of the positive candidates, 1, $\frac{1}{2}$ and $\frac{1}{3}$ are roots, and $\frac{1}{6}$ is not.
:::

::: example ex:rrt-search-quartic (The quartic of the opening)
Now return to $f(x) = 2x^4 - x^3 - 8x^2 + x + 6$ with its twelve candidates.

The value at 1 is $2 - 1 - 8 + 1 + 6 = 0$. Synthetic division of the coefficients $2, -1, -8, 1, 6$ by $x - 1$ gives the bottom row $2, 1, -7, -6, 0$. So
$$ f(x) = (x - 1)\,g(x), \qquad g(x) = 2x^3 + x^2 - 7x - 6. $$
We test 1 again, now in $g$: $g(1) = 2 + 1 - 7 - 6 = -10$, so 1 is not a root of $g$. Next we test $-1$: $g(-1) = -2 + 1 + 7 - 6 = 0$. Synthetic division of $2, 1, -7, -6$ by $x + 1$ gives $2, -1, -6, 0$. So
$$ g(x) = (x + 1)\left(2x^2 - x - 6\right) = (x + 1)(x - 2)(2x + 3). $$
The last step is the factoring of a quadratic, from S15. Together,
$$ 2x^4 - x^3 - 8x^2 + x + 6 = (x - 1)(x + 1)(x - 2)(2x + 3). $$
The roots are 1, $-1$, 2 and $-\frac{3}{2}$. @fig:rrt-quotient compares the graphs of $f$ and $g$.
:::

::: figure fig:rrt-quotient {fig=s17-rrt-quotient width=1}
(a) The graph of $f(x) = 2x^4 - x^3 - 8x^2 + x + 6$ crosses the $x$-axis at $-\frac{3}{2}$, $-1$, 1 and 2. (b) The quotient $g(x) = 2x^3 + x^2 - 7x - 6$ after the division by $x - 1$ keeps the three other roots.
:::

The steps of the search are these:

1. If the constant term is 0, take out the factor $x$ as often as possible.
2. List the candidates. Remove the positive or the negative ones with @prop:rrt-positive, if possible.
3. Test the candidates, the integers first, since their values are easier to compute.
4. For each root $a$, divide by $x - a$ with synthetic division, and continue with the quotient. Test the root $a$ again in the quotient.
5. When the quotient is a quadratic, use the factoring or the formula of S15.

## When the search finds nothing

If no candidate is a root, then the polynomial has no rational root. For a cubic, this says more.

::: proposition prop:rrt-cubic-factor (A cubic without rational roots)
Let $f$ be a polynomial of degree 3 with rational coefficients and no rational root. Then $f$ is not a product of two polynomials of degree at least 1 with rational coefficients.
:::

::: proof
Suppose that $f = gh$, where $g$ and $h$ have rational coefficients and degrees at least 1. By @prop:poly-degree-product, the two degrees add up to 3. So one of them is 1, say $g(x) = cx + d$ with rational $c \ne 0$ and $d$. Then $-\frac{d}{c}$ is rational, and $f\left(-\frac{d}{c}\right) = 0 \cdot h\left(-\frac{d}{c}\right) = 0$. This is a rational root of $f$, a contradiction.
:::

::: example ex:rrt-no-rational (A non-example: the search finds nothing)
Let $f(x) = x^3 - 2$. The candidates are $\pm 1$ and $\pm 2$, with the values
$$ f(1) = -1, \qquad f(-1) = -3, \qquad f(2) = 6, \qquad f(-2) = -10. $$
No candidate is a root, so the search ends without a factor. By @prop:rrt-cubic-factor, $x^3 - 2$ is not a product of polynomials of smaller degree with rational coefficients. The real root $\sqrt[3]{2}$ is irrational. For this polynomial the method only shows that no rational root exists.
:::

::: pitfall pit:rrt-repeated (A root can come back)
Let $f(x) = x^3 - 3x - 2$. The candidates are $\pm 1$ and $\pm 2$, and $f(-1) = -1 + 3 - 2 = 0$. Synthetic division of $1, 0, -3, -2$ by $x + 1$ gives $1, -1, -2, 0$, so the quotient is $x^2 - x - 2$. If we cross $-1$ off the list after the first success, we may miss that the quotient has the root $-1$ again: $x^2 - x - 2 = (x + 1)(x - 2)$. So
$$ x^3 - 3x - 2 = (x + 1)^2(x - 2). $$
Always test a root again in the quotient. Chapter 10 shows that the graph touches the axis at such a repeated root.
:::

::: check chk:rrt-search
1. Find all the rational roots of $3x^3 - 4x^2 - 5x + 2$, and factor it.
2. Why has $x^5 + 3x^3 + x + 7$ no positive root?
3. Show that $x^3 - 4x + 2$ is not a product of two polynomials of smaller degree with rational coefficients.
:::
