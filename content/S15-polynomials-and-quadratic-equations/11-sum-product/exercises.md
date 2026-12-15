---
title: Exercises
---

::: exercise exr:vieta-read {level=1}
Compute the discriminant. If the roots exist, find their sum and their product without solving.

(a) $x^2 - 7x + 10 = 0$ (b) $2x^2 + 5x - 3 = 0$ (c) $x^2 + 4x - 1 = 0$ (d) $3x^2 - x + 2 = 0$
:::

::: exercise exr:vieta-mental {level=1}
Solve mentally, with two numbers of the right sum and product.

(a) $x^2 - 8x + 15 = 0$ (b) $x^2 + 3x - 28 = 0$ (c) $x^2 - x - 30 = 0$ (d) $x^2 + 11x + 24 = 0$
:::

::: exercise exr:vieta-other-root {level=1}
(a) The number 2 is a root of $x^2 - 11x + 18 = 0$. Find the other root with the product of the roots.

(b) Check that 2 is a root of $4x^2 + 3x - 22 = 0$, and find the other root.
:::

::: exercise exr:vieta-build {level=1}
Write a quadratic equation with integer coefficients and the given roots.

(a) $4$ and $-9$ (b) $\frac12$ and $3$ (c) $3 + \sqrt2$ and $3 - \sqrt2$ (d) the double root $-\frac13$
:::

::: exercise exr:vieta-numbers {level=1}
Find two numbers with the given sum and product, or show that there are none.

(a) sum 13, product 40 (b) sum 6, product 7 (c) sum 4, product 5 (d) sum $-1$, product $-12$
:::

::: exercise exr:vieta-one-root {level=1}
Solve with @prop:vieta-one-root.

(a) $7x^2 - 9x + 2 = 0$ (b) $3x^2 + 5x + 2 = 0$ (c) $x^2 - 2027x + 2026 = 0$ (d) $5x^2 + 4x - 1 = 0$
:::

::: exercise exr:vieta-symmetric {level=2}
Let $r$ and $s$ be the roots of $x^2 - 3x - 5 = 0$. Without the roots, find:

(a) $r^2 + s^2$ (b) $\frac1r + \frac1s$ (c) $(r - s)^2$ (d) $r^3 + s^3$ (e) $\frac{r}{s} + \frac{s}{r}$
:::

::: exercise exr:vieta-new-equation {level=2}
Let $r$ and $s$ be the roots of $x^2 - 4x + 2 = 0$. Write an equation with integer coefficients and the roots:

(a) $r + 1$ and $s + 1$ (b) $\frac1r$ and $\frac1s$ (c) $r^2$ and $s^2$
:::

::: exercise exr:vieta-signs {level=2}
Without solving, decide whether the equation has two positive roots, two negative roots, roots of opposite signs, or no roots.

(a) $x^2 - 9x + 13 = 0$ (b) $2x^2 + 7x + 4 = 0$ (c) $5x^2 - 2x - 9 = 0$ (d) $x^2 + 2x + 5 = 0$

For (c), which root is farther from 0?
:::

::: exercise exr:vieta-rectangle {level=2}
(a) A rectangle has the perimeter 50 cm and the area 150 cm$^2$. Find its sides.

(b) Is there a rectangle with the perimeter 20 cm and the area 30 cm$^2$? Explain with @prop:vieta-converse, and also with @prop:mm-square-largest.
:::

::: exercise exr:vieta-error {level=2}
Lan solved $3x^2 - 10x + 3 = 0$ and wrote the roots $3$ and $\frac13$. Minh solved $x^2 + 4x - 21 = 0$ and wrote the roots $7$ and $-3$. Check both answers with Vieta's formulas, and correct the wrong one.
:::

::: exercise exr:vieta-parameter-root {level=2}
The number $-\frac32$ is a root of $2x^2 + mx - 6 = 0$. Find $m$ and the other root.
:::

::: exercise exr:vieta-twice {level=2}
(a) Find $k$ such that one root of $x^2 - 9x + k = 0$ is twice the other.

(b) Find $k$ such that one root of $x^2 - 9x + k = 0$ is 5 more than the other.
:::

::: exercise exr:vieta-babylon {level=2 source=oconnor2000z}
An Old Babylonian tablet asks for a rectangle with the area 60 whose length is 7 more than its width. The scribe computes: half of 7 is 3.5; its square is 12.25; add 60 to get 72.25; its square root is 8.5. Then the length is $8.5 + 3.5$, and the width is $8.5 - 3.5$.

(a) Finish the computation, and check that the rectangle has the right area.

(b) Let the width be $w$. Explain each step of the scribe with @fig:vieta-babylon, or with the identity $w(w + 7) = (w + 3.5)^2 - 3.5^2$.

(c) Solve the same problem with @prop:vieta-converse, as in @ex:vieta-difference.
:::

::: exercise exr:vieta-power-sums {level=3}
Let $r$ and $s$ be the roots of $x^2 - x - 1 = 0$, with $r > s$, and let $p_n = r^n + s^n$.

(a) Show that $p_n = p_{n-1} + p_{n-2}$ for $n \ge 2$, and compute $p_1, p_2, \ldots, p_8$.

(b) Show that $-1 < s < 0$.

(c) Explain why $r^8$ is a little less than 47. Which whole number is nearest to $r^8$?
:::

::: exercise exr:vieta-relation {level=3}
For $m \ge 1$ let $r$ and $s$ be the roots of $x^2 - 2(m + 1)x + m^2 + 3 = 0$, as in @ex:vieta-parameter. Find an equation between $r$ and $s$ that does not contain $m$. Check it for $m = 2$.
:::

::: exercise exr:vieta-positive-roots {level=3}
Consider $(m - 1)x^2 + 2x + m + 3 = 0$ of @ex:vieta-opposite. Find all $m$ for which the equation has two different positive roots.
:::

::: exercise exr:vieta-integer-roots {level=3}
Find all integers $a$ for which both roots of $x^2 - ax + 2a = 0$ are integers (a double root counts). Hint: show that the roots $r$ and $s$ satisfy $(r - 2)(s - 2) = 4$.
:::

::: exercise exr:vieta-common-root {level=3}
Find all $m$ for which the equations $x^2 + mx + 1 = 0$ and $x^2 + x + m = 0$ have a common root. Find the common root.
:::

::: exercise exr:vieta-cubic {level=4}
Let $r$, $s$ and $q$ be numbers.

(a) Expand $(x - r)(x - s)(x - q)$. Deduce: if $x^3 + bx^2 + cx + d = (x - r)(x - s)(x - q)$ for every $x$, then
$$ r + s + q = -b, \qquad rs + rq + sq = c, \qquad rsq = -d. $$
(b) Check the formulas for $x^3 - 6x^2 + 11x - 6 = (x - 1)(x - 2)(x - 3)$.

(c) Show that $r^2 + s^2 + q^2 = b^2 - 2c$.

(d) Show that $x^3 - 3x^2 + 5x - 1$ is not a product $(x - r)(x - s)(x - q)$ with real numbers $r$, $s$ and $q$.
:::

## Talk about it

1. Vieta's formulas give the sum and the product of the roots, but not the roots. When is this enough? Find a question in this chapter that the formulas answer without the roots.
2. Explain to a classmate why the Babylonian method and the quadratic formula are the same method.
3. Why must the expressions in @prop:vieta-symmetric be symmetric? Could a formula with $S$ and $P$ give $r - s$?
4. In a problem with a parameter, a value of $m$ can satisfy the condition and still be wrong. How do you protect yourself against this error?
