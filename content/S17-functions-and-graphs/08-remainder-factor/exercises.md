---
title: Exercises
---

::: exercise exr:rft-remainder-basic {level=1}
Find the remainder without a division.

(a) $x^3 - 2x + 5$ by $x - 2$ (b) $x^3 - 2x + 5$ by $x + 1$ (c) $x^4 + x^3 + x^2 + x + 1$ by $x - 1$ (d) $2x^3 - x + 4$ by $2x - 1$
:::

::: exercise exr:rft-factor-check {level=1}
Let $p(x) = x^3 - 3x + 2$.

(a) Compute $p(1)$, $p(-1)$, $p(2)$ and $p(-2)$.

(b) Which of $x - 1$, $x + 1$, $x - 2$ and $x + 2$ are factors of $p$?

(c) Factor $p$ completely.
:::

::: exercise exr:rft-root-count {level=1}
(a) Can a polynomial of degree 4 have five different roots? Explain.

(b) Give a polynomial of degree 3 with exactly one root, and a polynomial of degree 4 with exactly two roots.

(c) A polynomial $p$ is 0 or has a degree at most 2, and $p(1) = p(2) = p(5) = 0$. What is $p$?
:::

::: exercise exr:rft-compare {level=1}
Find the numbers $a$, $b$ and $c$ with $a(x - 1)^2 + b(x - 1) + c = 3x^2 - 5x + 3$ for every $x$. Check your answer at $x = 2$.
:::

::: exercise exr:rft-factor-cubic {level=1}
Factor $x^3 + 2x^2 - 5x - 6$. Hint: try the numbers $\pm 1$ and $\pm 2$.
:::

::: exercise exr:rft-interpolate-line {level=1}
Find the interpolating polynomial.

(a) For the points $(0, 0)$, $(1, 1)$ and $(2, 4)$.

(b) For the points $(1, 2)$, $(2, 5)$ and $(3, 10)$.
:::

::: exercise exr:rft-find-k {level=2}
(a) The polynomial $x^3 + kx^2 - x + 2$ leaves the remainder 4 on division by $x + 2$. Find $k$.

(b) For which $k$ is $x - 1$ a factor of $x^3 + kx^2 - x + 2$?
:::

::: exercise exr:rft-two-unknowns {level=2}
The polynomial $x^3 + ax^2 + bx - 6$ is divisible by $x - 1$ and by $x + 2$. Find $a$ and $b$, and factor the polynomial completely.
:::

::: exercise exr:rft-two-remainders {level=2}
A polynomial $p$ leaves the remainder 2 on division by $x - 1$ and the remainder $-1$ on division by $x + 2$. Find its remainder on division by $(x - 1)(x + 2)$.
:::

::: exercise exr:rft-powers {level=2}
(a) Show that $x + 1$ is a factor of $x^5 + 1$, and find the quotient.

(b) Is $x + 1$ a factor of $x^6 + 1$? Explain.

(c) Prove that $8^n - 1$ is divisible by 7 for each whole number $n \ge 1$. Hint: $x^n - 1 = (x - 1)\,q(x)$, and use @prop:pdiv-integer.
:::

::: exercise exr:rft-horizontal {level=2}
Let $p(x) = x^3 - 3x$.

(a) Find the points where the line $y = 0$ meets the graph of $p$.

(b) Show that $x^3 - 3x - 2 = (x + 1)^2(x - 2)$. How many times does the line $y = 2$ meet the graph?

(c) Explain why no horizontal line meets the graph four times.
:::

::: exercise exr:rft-shift-form {level=2}
Write $x^3 - 2x + 1$ in powers of $x - 1$, that is, as $a(x - 1)^3 + b(x - 1)^2 + c(x - 1) + d$. What does the number $d$ tell you about the factor $x - 1$?
:::

::: exercise exr:rft-partial {level=2}
(a) Find $A$ and $B$ with $\dfrac{2}{x^2 - 1} = \dfrac{A}{x - 1} + \dfrac{B}{x + 1}$ for all $x \ne 1, -1$.

(b) Use (a) to compute $\dfrac{2}{2^2 - 1} + \dfrac{2}{3^2 - 1} + \cdots + \dfrac{2}{10^2 - 1}$.
:::

::: exercise exr:rft-sequence {level=2}
A sequence starts $2, 5, 10, 17, 26$, for the positions $n = 1, 2, 3, 4, 5$.

(a) Find the polynomial of degree at most 2 through the first three points $(1, 2)$, $(2, 5)$ and $(3, 10)$.

(b) Does it fit the other two terms?

(c) Give a second polynomial that fits all five terms and gives a different sixth term.
:::

::: exercise exr:rft-sum-coefficients {level=3}
(a) Show that the sum of the coefficients of a polynomial $p$ is $p(1)$.

(b) Let $p(x) = \left(x^2 - x + 1\right)^{10}$. Find the sum of all its coefficients, and the sum of the coefficients of the even powers $x^0, x^2, x^4, \ldots$.
:::

::: exercise exr:rft-three-values {level=3}
A polynomial $p$ of degree 3 has the leading coefficient 1, and $p(1) = 1$, $p(2) = 2$, $p(3) = 3$. Find $p(4)$.
:::

::: exercise exr:rft-periodic {level=3}
A polynomial $p$ has $p(x + 1) = p(x)$ for every number $x$. Prove that $p$ is a constant.
:::

::: exercise exr:rft-big-remainder {level=3}
Find the remainder of $x^{100}$ on division by $x^2 - 3x + 2$.
:::

::: exercise exr:rft-no-quadratic {level=3}
Show that no polynomial of degree at most 2 goes through the four points $(0, 0)$, $(1, 1)$, $(2, 4)$ and $(3, 10)$. Then find the interpolating polynomial for these four points.
:::

::: exercise exr:rft-girard {level=4 source=oconnor2010}
In 1629 Albert Girard wrote about the equation $x^4 = 4x^3 + 7x^2 - 34x + 24$, with the four roots 1, 2, $-3$ and 4.

(a) Show that the four numbers are roots, and write $x^4 - 4x^3 - 7x^2 + 34x - 24$ as a product of four factors of degree 1. Why are there no other roots?

(b) Compute the sum of the roots, the sum of the products of two roots, the sum of the products of three roots, and the product of all four roots. Compare with the coefficients.

(c) Prove the pattern for each polynomial $(x - a)(x - b)(x - c)(x - d)$.
:::

## Talk about it

1. Your friend says: "To find a remainder, I put the root of the divisor into the polynomial." When is this correct, and when is it not enough?
2. The remainder theorem and the factor theorem: which one is a special case of the other? Explain in your own words.
3. A machine gives you the values of a secret polynomial of degree at most 5. How many values do you need to know the polynomial? Why are fewer values not enough?
4. Project: Mark $n$ points on a circle and join each pair with a segment, so that no three segments meet at one point inside. Count the parts of the disc for $n = 1, 2, 3, 4, 5$, and then for $n = 6$. Compare with @pit:rft-next-term.
