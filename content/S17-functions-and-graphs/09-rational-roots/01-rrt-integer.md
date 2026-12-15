---
title: Integer roots
---

Look for the integer roots of $f(x) = x^3 - 7x - 6$. Suppose that an integer $r$ is a root. Then $r^3 - 7r - 6 = 0$, so
$$ r\left(r^2 - 7\right) = 6. $$
The number $r^2 - 7$ is an integer, so $r$ is a divisor of 6. The divisors of 6 are $\pm 1$, $\pm 2$, $\pm 3$ and $\pm 6$. Only these eight integers can be roots, and we test them:
$$ f(-1) = -1 + 7 - 6 = 0, \qquad f(-2) = -8 + 14 - 6 = 0, \qquad f(3) = 27 - 21 - 6 = 0. $$
So $-1$, $-2$ and 3 are roots. The degree is 3, so by @thm:rft-at-most-n there are no other roots, and $f(x) = (x + 1)(x + 2)(x - 3)$. @fig:rrt-integer shows the graph. In this section we make this argument work for each polynomial whose coefficients are integers.

::: figure fig:rrt-integer {fig=s17-rrt-integer width=0.8}
The graph of $f(x) = x^3 - 7x - 6$. The divisors of 6 from $-3$ to 3 are marked on the $x$-axis. The graph crosses the axis at $-2$, $-1$ and 3. At the divisor 2 the value is $f(2) = -12$, so 2 is not a root.
:::

## Polynomials with integer coefficients

In this chapter we use the letter $f$ for a polynomial. The letters $p$ and $q$ are for the numerator and the denominator of a fraction.

::: definition def:rrt-integer-poly (Polynomial with integer coefficients)
A **polynomial with integer coefficients** is a polynomial
$$ f(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0 $$
in which all the coefficients $a_n, a_{n-1}, \ldots, a_1, a_0$ are integers.
:::

For example, $2x^3 + 3x^2 - 8x + 3$, $x^2 - 2$ and $x^3 - 7x - 6$ have integer coefficients. The polynomials $x^2 - \frac{5}{2}x + 1$ and $x^2 - \sqrt{2}\,x$ do not.

A polynomial with rational coefficients is easy to change into one with integer coefficients. Multiply it by a common denominator of its coefficients. For example,
$$ 6\left(x^2 - \tfrac{5}{6}x + \tfrac{1}{6}\right) = 6x^2 - 5x + 1. $$
A number $a$ is a root of $f$ exactly when it is a root of $6f$, since $6f(a) = 0$ exactly when $f(a) = 0$. So the two polynomials have the same roots. Thus each result of this chapter also applies to polynomials with rational coefficients, after this first step.

The value of a polynomial with integer coefficients at an integer is an integer, since sums and products of integers are integers.

## The theorem on integer roots

The argument of the opening example works for every polynomial with integer coefficients. Move the constant term to one side, and take the factor $r$ out of the other terms.

::: theorem thm:rrt-integer (Integer roots divide the constant term)
Let $f(x) = a_nx^n + \cdots + a_1x + a_0$ be a polynomial with integer coefficients, with $n \ge 1$ and $a_0 \ne 0$. If an integer $r$ is a root of $f$, then $r$ divides $a_0$.
:::

::: proof
From $f(r) = 0$ we get
$$ a_0 = -\left(a_nr^n + a_{n-1}r^{n-1} + \cdots + a_1r\right) = -r\left(a_nr^{n-1} + a_{n-1}r^{n-2} + \cdots + a_1\right). $$
The number in the last bracket is an integer, since it is made from integers by sums and products. Call it $m$. Then $a_0 = -rm = r \cdot (-m)$, so $r$ divides $a_0$.
:::

The theorem needs $a_0 \ne 0$. If $a_0 = 0$, then 0 is a root, and $x$ is a factor: $f(x) = x\,g(x)$. Each integer divides 0, so the theorem would give no information. In this case we take out the factor $x$, as often as possible, and use the theorem for the quotient. For example, $x^4 - 3x^3 + 2x^2 = x^2\left(x^2 - 3x + 2\right)$, and the integer roots of the quotient divide 2.

::: example ex:rrt-integer-examples (Finding the integer roots)
(a) Let $f(x) = x^4 - 5x^2 + 4$. An integer root divides 4, so it is one of $\pm 1$, $\pm 2$ and $\pm 4$. Only even powers appear, so $f(-r) = f(r)$. Here $f(1) = 1 - 5 + 4 = 0$, $f(2) = 16 - 20 + 4 = 0$ and $f(4) = 256 - 80 + 4 = 180$. So the integer roots are $\pm 1$ and $\pm 2$. These are four roots of a polynomial of degree 4, so
$$ x^4 - 5x^2 + 4 = (x - 1)(x + 1)(x - 2)(x + 2). $$

(b) Let $f(x) = x^3 + 2x^2 + 3x + 6$. An integer root divides 6. All the coefficients are positive, so $f(r) > 0$ for each $r > 0$, and we test only the negative divisors. Here $f(-1) = -1 + 2 - 3 + 6 = 4$ and $f(-2) = -8 + 8 - 6 + 6 = 0$. Synthetic division by $x + 2$ gives
$$ x^3 + 2x^2 + 3x + 6 = (x + 2)\left(x^2 + 3\right). $$
The quotient $x^2 + 3$ is at least 3, so it has no root. So $-2$ is the only root.
:::

## When the list has no root

The list can contain no root at all. Then the polynomial has no integer root, but it can still have other roots.

::: example ex:rrt-no-integer (No integer root)
Let $f(x) = x^2 - 2$. An integer root divides 2, so it is one of $\pm 1$ and $\pm 2$. But
$$ f(\pm 1) = 1 - 2 = -1, \qquad f(\pm 2) = 4 - 2 = 2. $$
No value is 0, so $x^2 - 2$ has no integer root. The graph in @fig:rrt-no-integer still crosses the $x$-axis twice, at $\pm\sqrt{2}$. So $\sqrt{2}$ is not an integer. We knew this already, since $1 < \sqrt{2} < 2$. In Section 4 the same method proves much more: $\sqrt{2}$ is not a fraction either.
:::

::: figure fig:rrt-no-integer {fig=s17-rrt-no-integer width=0.8}
The parabola $y = x^2 - 2$. The values at the four candidates $\pm 1$ and $\pm 2$ are $-1$ and 2, so none of them is a root. The parabola crosses the $x$-axis at $\pm\sqrt{2}$, between the candidates.
:::

## The coefficients must be integers

::: example ex:rrt-not-integer-coeffs (A non-example: fractions in the coefficients)
Let $f(x) = x^2 - \frac{5}{2}x + 1$. Then $f(2) = 4 - 5 + 1 = 0$, so 2 is a root. But 2 does not divide the constant term 1. This does not contradict the theorem, because the coefficient $-\frac{5}{2}$ is not an integer.

To use the theorem, first multiply by 2. The polynomial $2x^2 - 5x + 2$ has the same roots and integer coefficients. Its constant term is 2, and 2 divides 2. In fact $2x^2 - 5x + 2 = (x - 2)(2x - 1)$. The second root $\frac{1}{2}$ is not an integer, so the theorem says nothing about it.
:::

::: pitfall pit:rrt-negative (Negative divisors)
The divisors of 6 are not only 1, 2, 3 and 6. The negative numbers $-1$, $-2$, $-3$ and $-6$ divide 6 too, and they are candidates. In @ex:rrt-integer-examples (b), the only root is $-2$. A list of the positive divisors misses it, and then we would wrongly conclude that there is no integer root.
:::

::: check chk:rrt-integer
1. List the integers that can be roots of $x^3 - 4x^2 + x + 6$. Then find all its roots.
2. Can 4 be a root of $x^3 + 5x - 10$? Answer without computing the value.
3. Show that $x^3 - x + 3$ has no integer root.
:::
