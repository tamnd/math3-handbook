---
title: "One base on both sides"
---

Some exponential equations need no new tool. The equation $2^x = 32$ has the solution $x = 5$, because $32 = 2^5$. In this section we turn this idea into a method and prove that it gives all the solutions.

## Exponential equations

::: definition def:xeq-equation (Exponential equation)
An **exponential equation** is an equation in which the unknown appears in an exponent, as in $2^x = 32$, $3 \cdot 2^x = 50$ or $4^x - 6 \cdot 2^x + 8 = 0$.
:::

The equation $x^2 = 9$ is not an exponential equation: there the unknown is the base. The difference matters. The equation $x^2 = 9$ has two solutions, $3$ and $-3$. The equation $2^x = 8$ has only one, because the function $x \mapsto 2^x$ is one-to-one.

## Compare the exponents

::: proposition prop:xeq-compare (Equal powers of one base)
Let $b > 0$ with $b \ne 1$. For all real numbers $s$ and $t$,
$$ b^s = b^t \quad \text{exactly when} \quad s = t. $$
:::

::: proof
If $s = t$, then $b^s = b^t$. Conversely, for $b > 1$ the function $x \mapsto b^x$ is one-to-one by @thm:expf-shape, so $b^s = b^t$ gives $s = t$. For $0 < b < 1$ we have $\frac{1}{b} > 1$ and $b^x = \left(\frac{1}{b}\right)^{-x}$. So $b^s = b^t$ gives $\left(\frac{1}{b}\right)^{-s} = \left(\frac{1}{b}\right)^{-t}$, then $-s = -t$, and so $s = t$.
:::

The base 1 is left out for a good reason: $1^s = 1^t$ for all $s$ and $t$. So the method is this. Write both sides as powers of one base $b \ne 1$, and then set the exponents equal. Each step gives an equivalent equation, so we lose no solution and we gain none.

::: example ex:xeq-four-eight
Solve $4^{x + 1} = 8^x$.

Both 4 and 8 are powers of 2: $4 = 2^2$ and $8 = 2^3$. By the law of the power,
$$ 4^{x + 1} = \left(2^2\right)^{x + 1} = 2^{2x + 2} \qquad \text{and} \qquad 8^x = \left(2^3\right)^x = 2^{3x}. $$
So the equation is $2^{2x + 2} = 2^{3x}$. By @prop:xeq-compare it is equivalent to $2x + 2 = 3x$, so $x = 2$. Check: $4^3 = 64$ and $8^2 = 64$. @fig:xeq-four-eight shows the two curves.
:::

::: figure fig:xeq-four-eight {fig=s18-xeq-four-eight width=0.65}
The curves $y = 4^{x + 1}$ and $y = 8^x$ meet at one point, $(2, 64)$. To the left of it the first curve is higher, and to the right the second.
:::

::: example ex:xeq-roots
Solve (a) $9^x = \frac{1}{27}$ and (b) $25^x = 5\sqrt{5}$.

(a) $9^x = 3^{2x}$ and $\frac{1}{27} = 3^{-3}$. So $2x = -3$ and $x = -\frac{3}{2}$.

(b) $25^x = 5^{2x}$ and $5\sqrt{5} = 5^1 \cdot 5^{1/2} = 5^{3/2}$, with a [[rational-exponent]] from Chapter 2. So $2x = \frac{3}{2}$ and $x = \frac{3}{4}$.
:::

::: example ex:xeq-quadratic-exponent
Solve $2^{x^2 - 3x} = \frac{1}{4}$.

Write $\frac{1}{4} = 2^{-2}$. Then $x^2 - 3x = -2$, so $x^2 - 3x + 2 = (x - 1)(x - 2) = 0$. The solutions are $x = 1$ and $x = 2$. Here the exponential equation has two solutions, because the exponent $x^2 - 3x$ takes the value $-2$ twice. @fig:xeq-quadratic-exponent shows this.
:::

::: figure fig:xeq-quadratic-exponent {fig=s18-xeq-quadratic-exponent width=0.65}
The curve $y = 2^{x^2 - 3x}$ and the line $y = \frac{1}{4}$. They meet at $x = 1$ and $x = 2$. The lowest point of the curve is at $x = \frac{3}{2}$, with the height $2^{-9/4} \approx 0.21$.
:::

::: pitfall pit:xeq-different-bases (Exponents of different bases)
Lan solves $4^{x + 1} = 8^x$ like this: "The two sides are equal, so the exponents are equal: $x + 1 = x$. This is false, so the equation has no solution." But @prop:xeq-compare needs one base on both sides. The bases 4 and 8 differ, and $4^3 = 8^2$ shows that unequal exponents can give equal powers. First write both sides with the base 2, as in @ex:xeq-four-eight.
:::

## Products and sums of powers

The laws of exponents often bring an equation into the form $b^s = b^t$.

::: example ex:xeq-product
Solve $2^x \cdot 4^{x - 1} = 32$.

The left side is $2^x \cdot 2^{2x - 2} = 2^{3x - 2}$, by the law of the product. The right side is $2^5$. So $3x - 2 = 5$ and $x = \frac{7}{3}$.
:::

::: example ex:xeq-common-factor
Solve $3^{x + 2} + 3^x = 90$.

Here a sum of powers stands on the left, and the law of the product does not apply to a sum. But $3^{x + 2} = 9 \cdot 3^x$, so the left side is $9 \cdot 3^x + 3^x = 10 \cdot 3^x$. The equation becomes $10 \cdot 3^x = 90$, so $3^x = 9 = 3^2$ and $x = 2$.
:::

Not every equation yields to this method. The equation $2^x = 5$ asks for the exponent that turns 2 into 5, and no simple power of 2 is equal to 5. By @thm:expf-range there is exactly one solution, between 2 and 3. The next section names it.

::: check chk:xeq-same-base
1. Solve $5^{2x - 1} = 125$ and $\left(\frac{1}{2}\right)^x = 16$.
2. Solve $27^x = 9^{x + 2}$.
3. Solve $3^{x^2} = 81$.
4. Solve $2^{x + 3} - 2^x = 56$.
:::
