---
title: Higher degree, and equations from their roots
---

The zero-product property does not care about the degree of the factors. If we can write a polynomial of degree 3 or 4 as a product of factors of degree 1 or 2, then the method of Section 2 solves the equation "polynomial $= 0$". In the second part of this section, we turn the method around: we start from the roots and build the equation.

## Equations of degree three and four

::: example ex:zp-cubic
Solve $x^3 - 4x = 0$.

The common factor is $x$, and the rest is a difference of two squares:
$$ x^3 - 4x = x(x^2 - 4) = x(x - 2)(x + 2). $$
By @cor:zp-three-factors, $x = 0$ or $x - 2 = 0$ or $x + 2 = 0$. So the roots are $-2$, 0 and 2. @fig:zp-cubic shows them as the three points where the graph meets the $x$-axis.

A student who divides by $x$ at the start gets $x^2 = 4$ and loses the root 0, as in @pit:zp-divide.
:::

::: figure fig:zp-cubic {fig=s15-zp-cubic width=0.5}
The graph of $y = x^3 - 4x$ meets the $x$-axis at the three roots $-2$, 0 and 2.
:::

::: example ex:zp-grouping
Solve $x^3 - 2x^2 - 9x + 18 = 0$.

There is no common factor of all four terms, so we group the terms in pairs, as in Chapter 5:
$$ x^3 - 2x^2 - 9x + 18 = x^2(x - 2) - 9(x - 2) = (x^2 - 9)(x - 2) = (x - 3)(x + 3)(x - 2). $$
So the roots are 3, $-3$ and 2. Check $x = 2$: $8 - 8 - 18 + 18 = 0$.
:::

::: example ex:zp-quartic
Solve $x^4 - 5x^2 + 4 = 0$.

The polynomial has only even powers of $x$. Think of $x^2$ as one unknown $u$: then $u^2 - 5u + 4 = (u - 1)(u - 4)$. So
$$ x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4) = (x - 1)(x + 1)(x - 2)(x + 2). $$
A product of four factors is 0 exactly when one factor is 0. (Use @cor:zp-three-factors with the third factor $(x - 2)(x + 2)$, and then @thm:zp-zero-product again.) So the roots are $-2$, $-1$, 1 and 2. Chapter 8 returns to equations of this kind.
:::

A polynomial of degree 3 cannot always be factored with the tools of Chapter 5. When the factoring works, the zero-product property finishes the job. When it does not, we need other methods, and S17 gives them.

## From the roots to the equation

Now we turn the question around. Which quadratic equation has the roots 2 and $-5$? The zero-product property gives one at once:
$$ (x - 2)(x + 5) = 0. $$
Its roots are exactly 2 and $-5$. Expand it to get the standard form $x^2 + 3x - 10 = 0$. Each equation $a(x - 2)(x + 5) = 0$ with $a \ne 0$ has the same roots, for example $2x^2 + 6x - 20 = 0$. @fig:zp-given-roots shows three graphs of this kind for the roots 1 and 4.

::: proposition prop:zp-given-roots (The equation with given roots)
Let $r$, $s$ and $a$ be real numbers, with $a \ne 0$. The roots of the equation
$$ a(x - r)(x - s) = 0 $$
are exactly the numbers $r$ and $s$. This equation is quadratic, and its standard form is
$$ ax^2 - a(r + s)x + ars = 0. $$
:::

::: proof
First we find the roots. Since $a \ne 0$, @cor:zp-three-factors with the three factors $a$, $x - r$ and $x - s$ gives: the product is 0 exactly when $x - r = 0$ or $x - s = 0$, that is, exactly when $x = r$ or $x = s$.

Then we expand the product:

| Step | Reason |
|---|---|
| $(x - r)(x - s) = x^2 - sx - rx + rs$ | distributive law, four products |
| $= x^2 - (r + s)x + rs$ | collect the terms in $x$ |
| $a(x - r)(x - s) = ax^2 - a(r + s)x + ars$ | multiply each term by $a$ |

The coefficient of $x^2$ is $a \ne 0$, so the equation is quadratic.
:::

::: figure fig:zp-given-roots {fig=s15-zp-given-roots width=0.5}
The graphs of $y = a(x - 1)(x - 4)$ for $a = 1$ (solid), $a = \frac{1}{2}$ (dashed) and $a = -1$ (light). They all meet the $x$-axis at the same two roots, 1 and 4.
:::

::: example ex:zp-from-roots
(a) Find a quadratic equation with the roots $\frac{1}{2}$ and $-3$, and integer coefficients.

By @prop:zp-given-roots, $(x - \frac{1}{2})(x + 3) = 0$ has these roots. Take $a = 2$ to clear the fraction: $2(x - \frac{1}{2})(x + 3) = (2x - 1)(x + 3) = 2x^2 + 5x - 3$. So $2x^2 + 5x - 3 = 0$ works. This is the equation of @ex:zp-factor-2.

(b) Find a quadratic equation whose only root is 7.

Take $r = s = 7$: the equation $(x - 7)^2 = 0$, or $x^2 - 14x + 49 = 0$, has the single root 7.
:::

The standard form in @prop:zp-given-roots shows a pattern. When $a = 1$, the coefficient of $x$ is minus the sum of the roots, and the constant term is their product. In the example above, $-(2 + (-5)) = 3$ and $2 \cdot (-5) = -10$. Chapter 11 studies this pattern for every quadratic equation (@thm:vieta-factor).

The proposition also shows that an equation with given roots is not unique: each nonzero $a$ gives one. In @fig:zp-given-roots the curves are different, but they meet the $x$-axis at the same two points. In S17, the same idea builds polynomials of any degree $n$ from $n$ given roots, and it shows that such a polynomial has at most $n$ roots.

::: pitfall pit:zp-sign-of-root (The sign in the factor)
The root $r$ gives the factor $x - r$, with a minus sign. So the root $-5$ gives $x - (-5) = x + 5$, not $x - 5$. Check by putting the root into the factor: it must give 0.
:::

::: check chk:zp-higher
1. Solve $2x^3 - 18x = 0$.
2. Solve $x^3 + x^2 - 4x - 4 = 0$.
3. Find a quadratic equation in standard form with the roots 3 and $-4$.
4. Find a quadratic equation with integer coefficients and the roots $\frac{2}{3}$ and 1.
:::
