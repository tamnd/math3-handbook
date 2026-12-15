---
title: Exercises
---

::: exercise exr:pdiv-long-basic {level=1}
Divide with long division. Give the quotient and the remainder.

(a) $x^2 + 8x + 15$ by $x + 3$ (b) $x^3 - 3x^2 + 5x - 2$ by $x - 1$ (c) $2x^3 + x^2 - 5$ by $x - 2$ (d) $x^3 + 27$ by $x + 3$
:::

::: exercise exr:pdiv-synthetic-basic {level=1}
Divide with synthetic division. Give the quotient and the remainder.

(a) $x^3 - 4x^2 + x + 6$ by $x - 2$ (b) $2x^4 - x^2 + 3$ by $x + 1$ (c) $x^5 - 1$ by $x - 1$
:::

::: exercise exr:pdiv-check {level=1}
Show by multiplication that $3x^3 - 2x^2 + x - 5 = (x - 1)\left(3x^2 + x + 2\right) - 3$. What are the quotient and the remainder of $3x^3 - 2x^2 + x - 5$ by $x - 1$? Why?
:::

::: exercise exr:pdiv-which-remainder {level=1}
Which of these polynomials can be the remainder of a division by $x^2 - 4$? Explain.

(a) $7$ (b) $3x - 1$ (c) $x^2$ (d) $0$ (e) $x^3 - x$
:::

::: exercise exr:pdiv-proper-form {level=1}
Write as a polynomial plus a proper algebraic fraction.

(a) $\dfrac{x^2 + 3x + 5}{x + 1}$ (b) $\dfrac{2x^2 - x}{x - 3}$ (c) $\dfrac{x^3 + 2}{x^2 + 1}$
:::

::: exercise exr:pdiv-degrees {level=1}
A polynomial $p$ of degree 9 with the leading coefficient 6 is divided by a polynomial $d$ of degree 4 with the leading coefficient 3.

(a) Give the degree and the leading coefficient of the quotient.

(b) Which degrees can the remainder have?

(c) What are the quotient and the remainder if instead $d$ has the degree 10?
:::

::: exercise exr:pdiv-quadratic-divisor {level=2}
Divide with long division. Check each result by multiplication.

(a) $x^4 + 2x^3 - x + 1$ by $x^2 + x - 1$ (b) $2x^3 + x^2 + 3$ by $x^2 + x + 1$
:::

::: exercise exr:pdiv-linear-divisor {level=2}
Divide with synthetic division and @prop:pdiv-linear-divisor.

(a) $4x^3 - 2x^2 + 6x - 1$ by $2x - 1$ (b) $2x^2 - 3x + 4$ by $2x + 1$
:::

::: exercise exr:pdiv-two-ways {level=2}
Divide $x^3 + 3x^2 + 3x + 5$ by $x + 1$ in three ways: with long division, with synthetic division, and with the expansion of $(x + 1)^3$. Which way is the fastest here?
:::

::: exercise exr:pdiv-find-k {level=2}
(a) Find the number $k$ such that $x^3 + kx^2 - 4x + 12$ is divisible by $x - 2$. Use synthetic division with the letter $k$.

(b) For this $k$, write the polynomial as a product of three factors of degree 1.
:::

::: exercise exr:pdiv-integer-values {level=2}
Find all integers $n$ such that $\dfrac{n^2 + 2n + 5}{n + 1}$ is an integer.
:::

::: exercise exr:pdiv-gcd-compute {level=2}
Find the greatest common divisor with the Euclidean algorithm.

(a) $x^3 - 1$ and $x^2 - 1$ (b) $x^4 - 1$ and $x^3 + 2x^2 + 2x + 1$
:::

::: exercise exr:pdiv-common-root {level=2}
Find the greatest common divisor of $x^3 - 3x + 2$ and $x^3 - x^2 - x + 1$, and their common roots.
:::

::: exercise exr:pdiv-close-line {level=2}
(a) For which $x > 1$ is the gap between $\dfrac{x^2 + 1}{x - 1}$ and $x + 1$ less than $0.01$?

(b) For which $x > -1$ is $\dfrac{2x + 3}{x + 1}$ within $0.001$ of 2?
:::

::: exercise exr:pdiv-same-remainder {level=3}
Let $d \ne 0$. Prove that $p$ and $s$ have the same remainder on division by $d$ exactly when $p - s$ is divisible by $d$.
:::

::: exercise exr:pdiv-high-power {level=3}
Find the remainder of $x^{100}$ on division by $x^2 - 1$, and the remainder of $x^{101}$ on division by $x^2 - 1$. Hint: $y^{50} - 1$ is divisible by $y - 1$.
:::

::: exercise exr:pdiv-find-ab {level=3}
Find the numbers $a$ and $b$ such that $x^4 + ax^2 + b$ is divisible by $x^2 + x + 1$.
:::

::: exercise exr:pdiv-combination {level=3}
(a) Find polynomials $u$ and $v$ with $u(x)\left(x^2 + 1\right) + v(x)\,(x + 1) = 1$. Use the division of $x^2 + 1$ by $x + 1$.

(b) Explain with (a) why $x^2 + 1$ and $x + 1$ have no common root.
:::

::: exercise exr:pdiv-proper-bound {level=3}
(a) Prove that $\left|\dfrac{x}{x^2 + 1}\right| \le \dfrac{1}{2}$ for every number $x$. Hint: $(|x| - 1)^2 \ge 0$.

(b) Prove that $\left|\dfrac{x}{x^2 + 1}\right| < 0.01$ for $|x| > 100$.
:::

::: exercise exr:pdiv-cube-trick {level=4 source=rusczyk2008}
Find the remainder of $x^{100} + x^{50} + x^{10} + 1$ on division by $x^2 + x + 1$. Hint: first show that $x^3 - 1$ is divisible by $x^2 + x + 1$, and then that $x^{3k} - 1$ is divisible by $x^2 + x + 1$ for every whole number $k \ge 1$.
:::

## Talk about it

1. Your friend says: "Long division of polynomials is long division of numbers without carrying." Find an example that supports this sentence.
2. Why does the remainder of a division by $x - a$ always come out as a number? Explain with degrees, and then with synthetic division.
3. Compare the division theorem for whole numbers and for polynomials. In each case, what makes the remainder "small"?
4. Project: Make a spreadsheet table that does synthetic division by $x - a$. Divide $x^5 - 1$, $x^6 - 1$ and $x^{10} - 1$ by $x - 1$. Which pattern do you see in the quotients?
