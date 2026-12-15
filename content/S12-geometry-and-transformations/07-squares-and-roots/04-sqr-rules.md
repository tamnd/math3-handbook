---
title: Rules for square roots
---

How do you find $\sqrt{36 \cdot 49}$? You can compute $36 \cdot 49 = 1764$ and look for its root. But there is a shorter way: $\sqrt{36} \cdot \sqrt{49} = 6 \cdot 7 = 42$, and $42^2 = 1764$. This is a case of a general rule.

## The root of a product

::: theorem thm:sqr-product (The root of a product)
Let $a \ge 0$ and $b \ge 0$. Then $\sqrt{ab} = \sqrt{a} \cdot \sqrt{b}$.
:::

::: proof
We use @thm:sqr-one-root: we show that $\sqrt{a} \cdot \sqrt{b}$ is 0 or positive and that its square is $ab$. Both roots are 0 or positive, so their product is 0 or positive. Its square is
$$
\left(\sqrt{a} \cdot \sqrt{b}\right)^2 = \sqrt{a} \cdot \sqrt{b} \cdot \sqrt{a} \cdot \sqrt{b} = \left(\sqrt{a}\right)^2 \cdot \left(\sqrt{b}\right)^2 = a \cdot b.
$$
There is only one number that is 0 or positive with the square $ab$, and this number is $\sqrt{ab}$. So $\sqrt{ab} = \sqrt{a} \cdot \sqrt{b}$.
:::

@fig:sqr-product shows the rule with tiles. A square of side 6 is 3 rows of 3 tiles, and each tile is a square of side 2. The area is $4 \cdot 9 = 36$, and the side is $2 \cdot 3 = 6$. So $\sqrt{4 \cdot 9} = \sqrt{4} \cdot \sqrt{9}$.

::: figure fig:sqr-product {fig=s12-sqr-product width=0.5}
Nine tiles of area 4 make a square of area $4 \cdot 9 = 36$. Its side is $2 \cdot 3 = 6$.
:::

The rule works in both directions. Read from left to right, it cuts a big root into small roots. Read from right to left, it joins two roots into one.

::: example ex:sqr-product (Use the rule for a product)
1. $\sqrt{1600} = \sqrt{16 \cdot 100} = \sqrt{16} \cdot \sqrt{100} = 4 \cdot 10 = 40$.
2. $\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$, although neither $\sqrt{2}$ nor $\sqrt{8}$ is a whole number.
3. $\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$. With $\sqrt{2} \approx 1.414$, this gives $\sqrt{50} \approx 7.07$.
4. $\sqrt{3^4 \cdot 7^2} = \sqrt{3^4} \cdot \sqrt{7^2} = 3^2 \cdot 7 = 63$, because $\left(3^2\right)^2 = 3^4$.
:::

The last case shows a test for square numbers. Write a whole number as a product of primes. If each prime comes an even number of times, the number is a square, and you can halve each exponent to find its root. For example, $576 = 2^6 \cdot 3^2$, so $\sqrt{576} = 2^3 \cdot 3 = 24$.

## The root of a quotient

::: proposition prop:sqr-quotient (The root of a quotient)
Let $a \ge 0$ and $b > 0$. Then $\sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$.
:::

::: proof
The number $\frac{\sqrt{a}}{\sqrt{b}}$ is 0 or positive, because $\sqrt{a} \ge 0$ and $\sqrt{b} > 0$. Its square is $\frac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \frac{a}{b}$. By @thm:sqr-one-root, it is $\sqrt{\frac{a}{b}}$.
:::

So $\sqrt{\frac{9}{25}} = \frac{3}{5}$, and $\sqrt{0.49} = \sqrt{\frac{49}{100}} = \frac{7}{10} = 0.7$.

## The root of a sum

There is no such rule for a sum. @fig:sqr-sum-not compares $\sqrt{9} + \sqrt{16}$ with $\sqrt{9 + 16}$. The squares of area 9 and 16 side by side have the sides $3 + 4 = 7$. One square of area $9 + 16 = 25$ has the side 5. So $\sqrt{9 + 16} = 5$, but $\sqrt{9} + \sqrt{16} = 7$.

::: figure fig:sqr-sum-not {fig=s12-sqr-sum-not width=0.75}
(a) The squares of area 9 and 16 have the sides 3 and 4, together 7. (b) The square of area 25 has the side 5, which is less than 7.
:::

::: pitfall pit:sqr-sum (The root of a sum)
The root of a sum is not the sum of the roots: $\sqrt{a + b}$ is not $\sqrt{a} + \sqrt{b}$. One example is enough to show that a rule is false, and $\sqrt{9 + 16} = 5 \ne 7$ is such an example. You will meet this error again in Chapter 9, with the sides of a right triangle (@pit:pyth-sum).
:::

## The equation x squared equals c

Which numbers $x$ have $x^2 = 4$? The numbers 2 and $-2$ do. @fig:sqr-equation shows the graph of $y = x^2$ and a line at the height $c$. The solutions of $x^2 = c$ are the places where the line meets the curve.

::: figure fig:sqr-equation {fig=s12-sqr-equation width=0.9}
(a) The line $y = 4$ meets the curve twice, at $x = -2$ and $x = 2$. (b) The line $y = 0$ touches it once, at $x = 0$. (c) The line $y = -1$ does not meet it.
:::

::: theorem thm:sqr-equation (The equation x squared equals c)
1. If $c > 0$, the equation $x^2 = c$ has exactly two solutions, $x = \sqrt{c}$ and $x = -\sqrt{c}$.
2. If $c = 0$, it has exactly one solution, $x = 0$.
3. If $c < 0$, it has no solution.
:::

::: proof
Let $c \ge 0$. If $x^2 = c$, then by @prop:sqr-root-abs, $|x| = \sqrt{x^2} = \sqrt{c}$. So $x = \sqrt{c}$ or $x = -\sqrt{c}$. Both numbers are solutions, because $\left(\sqrt{c}\right)^2 = c$ and $\left(-\sqrt{c}\right)^2 = c$. For $c > 0$ they are different, since $\sqrt{c} > 0$. For $c = 0$ both are 0. If $c < 0$, no number has the square $c$, by @prop:sqr-square-nonneg.
:::

::: example ex:sqr-equation (Solve equations with a square)
1. $x^2 = 81$ gives $x = 9$ or $x = -9$.
2. $2x^2 = 50$ gives $x^2 = 25$, so $x = 5$ or $x = -5$.
3. $x^2 + 7 = 3$ gives $x^2 = -4$. There is no solution.
4. A square tile has an area of $0.09\ \text{m}^2$. Its side $s$ solves $s^2 = 0.09$, so $s = 0.3$ or $s = -0.3$. A side is not negative, so the side is $0.3$ m, or 30 cm.
:::

::: check chk:sqr-rules
1. Compute $\sqrt{25 \cdot 64}$ and $\sqrt{3} \cdot \sqrt{12}$.
2. Compute $\sqrt{\frac{16}{81}}$ and $\sqrt{0.0025}$.
3. Is $\sqrt{36 + 64} = 6 + 8$? Compute both sides.
4. Solve $x^2 = 121$, $x^2 = 0$ and $3x^2 = -12$.
:::
