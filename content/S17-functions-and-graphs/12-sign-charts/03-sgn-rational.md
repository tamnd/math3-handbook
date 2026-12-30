---
title: Rational inequalities
---

For which $x$ is $\frac{6}{x} > x - 1$? In Section 2 we saw that we cannot multiply by $x$ without knowing its sign. In this section we never multiply by an expression of unknown sign. Instead, we move all the terms to one side and write them as one fraction. The sign of a fraction is the sign of a product, by @prop:sgn-quotient. So the sign chart of Section 1 does the rest.

## Rational inequalities

::: definition def:sgn-rat-ineq (Rational inequality)
A **rational inequality** is an inequality between two quotients of polynomials, with $<$, $>$, $\le$ or $\ge$, in which at least one denominator is not a constant. A polynomial counts as a quotient with the denominator 1. The domain of the inequality is the set of all $x$ at which no denominator is 0.
:::

For example, $\frac{6}{x} > x - 1$ and $\frac{2}{x - 1} \ge \frac{1}{x + 1}$ are rational inequalities. The domain of the first is all $x \ne 0$, and the domain of the second is all $x$ except $1$ and $-1$. A number outside the domain is never a solution, since one side has no value there.

::: proposition prop:sgn-rational (A quotient and a product)
Let $p$ and $q$ be polynomials, and let $x$ be a number with $q(x) \ne 0$. Then $\frac{p(x)}{q(x)}$ has the same sign as $p(x)q(x)$. So the solutions of $\frac{p(x)}{q(x)} > 0$ are the solutions of $p(x)q(x) > 0$. The solutions of $\frac{p(x)}{q(x)} \ge 0$ are the solutions of $p(x)q(x) \ge 0$ at which $q(x) \ne 0$. The same holds for $<$ and $\le$.
:::

::: proof
The first sentence is @prop:sgn-quotient with $a = p(x)$ and $b = q(x)$. If $q(x) = 0$, then $p(x)q(x) = 0$, so $x$ is not a solution of $p(x)q(x) > 0$, and it is not in the domain of $\frac{p(x)}{q(x)} > 0$ either. For $\ge$ we must remove these numbers by hand, since $p(x)q(x) = 0 \ge 0$ is true at them.
:::

So in a sign chart of $\frac{p(x)}{q(x)}$, the factors of $p$ and of $q$ get rows in the same way. The zeros of $p$ give 0 in the last row, and the zeros of $q$ give "undefined".

To solve a rational inequality, we use these steps.

1. Find the domain: the numbers at which no denominator is 0.
2. Move all the terms to the left side, so that the right side is 0.
3. Write the left side as one fraction $\frac{p(x)}{q(x)}$, with a common denominator.
4. Factor $p$ and $q$ completely.
5. Make a sign chart with the zeros of $p$ and of $q$.
6. Read the solution set. Add the zeros of $p$ only for $\ge$ and $\le$. Never add a zero of $q$.

::: example ex:sgn-rat-first (The inequality of the opening)
Solve $\frac{6}{x} > x - 1$.

The domain is $x \ne 0$. We move the terms and use the common denominator $x$:
$$ \frac{6}{x} - (x - 1) = \frac{6 - x^2 + x}{x} = \frac{-(x^2 - x - 6)}{x} = \frac{-(x - 3)(x + 2)}{x}. $$
So the inequality is $\frac{-(x - 3)(x + 2)}{x} > 0$. The zeros are $-2$, 0 and 3, all different, and the constant is $-1$.

| | $(-\infty, -2)$ | $-2$ | $(-2, 0)$ | $0$ | $(0, 3)$ | $3$ | $(3, \infty)$ |
|---|---|---|---|---|---|---|---|
| $-(x - 3)$ | $+$ | $+$ | $+$ | $+$ | $+$ | $0$ | $-$ |
| $x + 2$ | $-$ | $0$ | $+$ | $+$ | $+$ | $+$ | $+$ |
| $x$ | $-$ | $-$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| quotient | $+$ | $0$ | $-$ | undefined | $+$ | $0$ | $-$ |

The solution set is $(-\infty, -2) \cup (0, 3)$. As a test, at $x = -3$ the left side is $-2$ and the right side is $-4$, and $-2 > -4$ is true. @fig:sgn-compare shows the two graphs.
:::

::: figure fig:sgn-compare {fig=s17-sgn-compare width=0.8}
The graphs of $y = \frac{6}{x}$ and $y = x - 1$. They meet at $x = -2$ and $x = 3$. The graph of $\frac{6}{x}$ is above the line on $(-\infty, -2)$ and on $(0, 3)$, which are marked on the $x$-axis.
:::

::: example ex:sgn-rat-two (Two fractions)
Solve $\frac{2}{x - 1} \ge \frac{1}{x + 1}$.

The domain is $x \ne 1$ and $x \ne -1$. With the common denominator $(x - 1)(x + 1)$,
$$ \frac{2}{x - 1} - \frac{1}{x + 1} = \frac{2(x + 1) - (x - 1)}{(x - 1)(x + 1)} = \frac{x + 3}{(x - 1)(x + 1)}. $$
The zeros are $-3$, $-1$ and 1, all different, with the constant 1. By @prop:sgn-rational and @cor:sgn-alternate, the signs from right to left are $+$, $-$, $+$, $-$. So the quotient is positive on $(-3, -1)$ and on $(1, \infty)$, and 0 at $-3$. The numbers $-1$ and 1 are not in the domain. The solution set is
$$ [-3, -1) \cup (1, \infty). $$
@fig:sgn-rational shows the graph of the quotient.
:::

::: figure fig:sgn-rational {fig=s17-sgn-rational width=0.8}
The graph of $y = \frac{x + 3}{(x - 1)(x + 1)}$. It is 0 at $-3$ and has no value at $-1$ and at 1, where the dashed vertical lines are. It is above the $x$-axis on $(-3, -1)$ and on $(1, \infty)$.
:::

A factor can be in the numerator and in the denominator at once. We may cancel it, but its zero stays outside the domain.

::: example ex:sgn-rat-cancel (A cancelled factor)
Solve $\frac{x^2 - 1}{x - 1} > 0$.

The domain is $x \ne 1$. For $x \ne 1$ we have $\frac{x^2 - 1}{x - 1} = \frac{(x - 1)(x + 1)}{x - 1} = x + 1$. So the inequality says $x + 1 > 0$ and $x \ne 1$. The solution set is $(-1, 1) \cup (1, \infty)$. Chapter 11 shows that the graph of $\frac{x^2 - 1}{x - 1}$ is the line $y = x + 1$ with a hole at the point $(1, 2)$.
:::

When a denominator has no zero at all, it has a constant sign, and we may multiply by it. If this sign is negative, the inequality turns. For example, $x^2 + 1 > 0$ for every $x$. So $\frac{x}{x^2 + 1} \le \frac{1}{2}$ has the same solutions as $2x \le x^2 + 1$, that is, $(x - 1)^2 \ge 0$. Every real number is a solution.

::: example ex:sgn-rat-non (Non-example: a square root)
The inequality $\frac{\sqrt{x}}{x - 4} > 0$ is not a rational inequality, since $\sqrt{x}$ is not a polynomial. We cannot use the method of this section directly. But the sign rules still help. For $x > 0$ the number $\sqrt{x}$ is positive, so the quotient has the sign of $x - 4$. At $x = 0$ the quotient is 0, and for $x < 0$ it has no value. So the solution set is $(4, \infty)$. Section 4 treats square roots.
:::

::: pitfall pit:sgn-multiply (Never multiply by an unknown sign)
A common start for $\frac{6}{x} > x - 1$ is to multiply both sides by $x$. This gives $6 > x^2 - x$, that is, $(x - 3)(x + 2) < 0$, with the solution set $(-2, 3)$. This answer is wrong in three ways. It contains $x = -1$, where $-6 > -2$ is false. It contains $x = 0$, which is not in the domain. And it misses $x = -3$, which is a solution. The multiplication by $x$ is correct only for $x > 0$; for $x < 0$ it turns the order (@prop:ine-moves). Compare @ex:sgn-rat-first and @fig:sgn-compare.
:::

::: check chk:sgn-rational
1. Solve $\frac{x - 4}{x + 2} \le 0$.
2. Solve $\frac{1}{x} < 1$.
3. Solve $\frac{x + 1}{x - 3} \ge 2$.
:::
