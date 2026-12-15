---
title: The formula
---

We start from the end of Chapter 7. Let $a \ne 0$. By @prop:cs-equivalent, the equation $ax^2 + bx + c = 0$ has the same solutions as
$$ \left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$
The left side is a square, and the right side is a number. So @prop:cs-shifted-square applies. The only work left is to write the square root of the right side in a good form.

## Deriving the formula

Put $D = b^2 - 4ac$. Suppose $D \ge 0$. The square root of the right side is
$$ \sqrt{\frac{D}{4a^2}} = \frac{\sqrt{D}}{\sqrt{4a^2}} = \frac{\sqrt{D}}{2|a|}, $$
by the rule for the root of a quotient (@prop:surd-quotient) and the rule $\sqrt{t^2} = |t|$ with $t = 2a$ (@prop:surd-sqrt-square). So the solutions are
$$ x + \frac{b}{2a} = \pm\frac{\sqrt{D}}{2|a|}. $$
The absolute value does no harm. If $a > 0$, then $2|a| = 2a$. If $a < 0$, then $2|a| = -2a$, and the sign only swaps the two numbers of the pair $\pm$. In both cases the pair of numbers $\pm\frac{\sqrt{D}}{2|a|}$ is the pair $\pm\frac{\sqrt{D}}{2a}$. So
$$ x = -\frac{b}{2a} \pm \frac{\sqrt{D}}{2a} = \frac{-b \pm \sqrt{D}}{2a}. $$

::: definition def:qf-formula (Quadratic formula)
The **quadratic formula** for the equation $ax^2 + bx + c = 0$ with $a \ne 0$ is
$$ x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}. $$ {#eq:qf-formula}
The sign $\pm$ gives two numbers, one with $+$ and one with $-$.
:::

We collect the steps as a theorem. Each step was an equivalence, so the formula gives all the roots and only the roots.

::: theorem thm:qf-formula (The quadratic formula)
Let $a$, $b$ and $c$ be numbers with $a \ne 0$, and let $b^2 - 4ac \ge 0$. Then the roots of $ax^2 + bx + c = 0$ are
$$ x_1 = \frac{-b + \sqrt{b^2 - 4ac}}{2a} \quad\text{and}\quad x_2 = \frac{-b - \sqrt{b^2 - 4ac}}{2a}, $$
and the equation has no other roots.
:::

::: proof
Put $D = b^2 - 4ac$, so $D \ge 0$.

| Step | Reason |
|---|---|
| $ax^2 + bx + c = 0$ | the given equation |
| $\iff \left(x + \frac{b}{2a}\right)^2 = \frac{D}{4a^2}$ | @prop:cs-equivalent |
| $\iff x + \frac{b}{2a} = \sqrt{\frac{D}{4a^2}}$ or $x + \frac{b}{2a} = -\sqrt{\frac{D}{4a^2}}$ | @prop:cs-shifted-square, since $\frac{D}{4a^2} \ge 0$ |
| $\iff x + \frac{b}{2a} = \frac{\sqrt{D}}{2a}$ or $x + \frac{b}{2a} = -\frac{\sqrt{D}}{2a}$ | $\sqrt{\frac{D}{4a^2}} = \frac{\sqrt{D}}{2\lvert a\rvert}$, and $\pm\frac{1}{2\lvert a\rvert}$ is the pair $\pm\frac{1}{2a}$ |
| $\iff x = \frac{-b + \sqrt{D}}{2a}$ or $x = \frac{-b - \sqrt{D}}{2a}$ | subtract $\frac{b}{2a}$ |

The sign $\iff$ means that the two lines have the same solutions. So the solutions of the first line are exactly the two numbers of the last line.
:::

When $D = 0$, the two numbers $x_1$ and $x_2$ are the same number $-\frac{b}{2a}$, and the equation has only one root. Section 2 looks at this case and at the case $D < 0$. @fig:qf-steps collects the steps of the derivation.

::: figure fig:qf-steps {fig=s15-qf-steps width=1}
The derivation of the quadratic formula in five steps. Each arrow is a step that keeps the solutions: divide by $a$, move the constant term, add the square of half the coefficient of $x$, write the square, and take the square root.
:::

## Using the formula

To use the formula, first write the equation in the standard form $ax^2 + bx + c = 0$. Then read off $a$, $b$ and $c$ with their signs, compute $b^2 - 4ac$, and put the numbers into @eq:qf-formula.

::: example ex:qf-opening
Solve $2x^2 + 3x - 1 = 0$.

Here $a = 2$, $b = 3$, $c = -1$. So $b^2 - 4ac = 9 - 4 \cdot 2 \cdot (-1) = 9 + 8 = 17$, and
$$ x = \frac{-3 \pm \sqrt{17}}{4}. $$
This agrees with the solution of the opening.
:::

::: example ex:qf-whole
Solve $x^2 - 5x + 6 = 0$.

Here $a = 1$, $b = -5$, $c = 6$. So $b^2 - 4ac = 25 - 24 = 1$, and
$$ x = \frac{5 \pm 1}{2}, $$
so $x = 3$ or $x = 2$. Factoring gives the same roots faster: $x^2 - 5x + 6 = (x - 2)(x - 3)$.
:::

::: example ex:qf-simplify
Solve $3x^2 - 2x - 2 = 0$.

Here $b^2 - 4ac = 4 + 24 = 28$, and $\sqrt{28} = 2\sqrt{7}$. So
$$ x = \frac{2 \pm 2\sqrt{7}}{6} = \frac{1 \pm \sqrt{7}}{3}. $$
We divided the numerator and the denominator by 2. The numerator has two terms, and both are divided.
:::

::: example ex:qf-negative-a
Solve $-x^2 + 4x - 1 = 0$.

Here $a = -1$, $b = 4$, $c = -1$. So $b^2 - 4ac = 16 - 4 = 12$, and $\sqrt{12} = 2\sqrt{3}$. Then
$$ x = \frac{-4 \pm 2\sqrt{3}}{-2} = 2 \mp \sqrt{3}. $$
The roots are $2 - \sqrt{3}$ and $2 + \sqrt{3}$. We could also first multiply the equation by $-1$: $x^2 - 4x + 1 = 0$ has the same roots and a positive leading coefficient.
:::

The sign $\mp$ in the last example means "minus or plus". The pair is the same pair as with $\pm$, in the other order.

::: pitfall pit:qf-bar
The fraction bar of the formula stands under the whole numerator $-b \pm \sqrt{D}$. The form $x = -b \pm \frac{\sqrt{D}}{2a}$ is wrong. For $x^2 - 5x + 6 = 0$ it gives $5 \pm \frac{1}{2}$, and $5.5$ is not a root. On a calculator, put brackets around the numerator.
:::

::: pitfall pit:qf-signs
Read the signs with the coefficients. In $x^2 - 5x + 6 = 0$ the coefficient $b$ is $-5$, so $-b = 5$ and $b^2 = 25$. In $2x^2 + 3x - 1 = 0$ the coefficient $c$ is $-1$, so $-4ac = +8$. Most errors with the formula are errors of sign.
:::

## A check with decimals

The roots of an equation with surds are hard to check exactly. A check with decimals is fast. For $x = \frac{1 + \sqrt{7}}{3} \approx 1.2153$ in @ex:qf-simplify:
$$ 3 \cdot 1.2153^2 - 2 \cdot 1.2153 - 2 \approx 4.4309 - 2.4306 - 2 = 0.0003. $$
The result is near 0, as it must be. It is not exactly 0, because $1.2153$ is a rounded value.

::: check chk:qf-formula
1. Solve with the formula: (a) $x^2 + 4x - 21 = 0$ (b) $2x^2 - 5x + 1 = 0$ (c) $-3x^2 + x + 1 = 0$.
2. Write $5x = 2 - 3x^2$ in standard form, and solve it.
3. A student solves $x^2 + 3x - 4 = 0$ and writes $x = -3 \pm \frac{5}{2}$. Find the error, and give the roots.
4. Why does the formula need $a \ne 0$? What happens to it when $a = 0$?
:::
