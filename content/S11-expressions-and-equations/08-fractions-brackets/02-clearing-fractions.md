---
title: Clearing the fractions
---

A third of a number and a quarter of the number make 7. What is the number? The equation is $\frac{x}{3} + \frac{x}{4} = 7$. @fig:fra-bar-thirds shows it as a [[bar-model|bar model]]. Cut the bar $x$ into 12 equal parts, because 12 is a multiple of 3 and of 4. A third of the bar is 4 parts, and a quarter is 3 parts. Together they are 7 parts, and they make 7, so each part is 1. The number is 12.

::: figure fig:fra-bar-thirds {fig=s11-fra-bar-thirds width=0.8}
The bar $x$ in 12 equal parts. The thick lines cut it into thirds. A third is 4 parts and a quarter is 3 parts, so $\frac{x}{3} + \frac{x}{4}$ is 7 parts. These 7 parts are 7, so one part is 1 and $x = 12$.
:::

The parts of the bar have a size of $\frac{x}{12}$. Counting in parts of a twelfth is the same as multiplying by 12. Do it with the equation: multiply both sides by 12. Each fraction becomes a whole multiple of $x$, as @fig:fra-times12 shows.

::: figure fig:fra-times12 {fig=s11-fra-times12 width=0.6}
Multiply each term of $\frac{x}{3} + \frac{x}{4} = 7$ by 12. Then $12 \cdot \frac{x}{3} = 4x$, $12 \cdot \frac{x}{4} = 3x$ and $12 \cdot 7 = 84$. The new equation has no fractions.
:::

The new equation is $4x + 3x = 84$, so $7x = 84$ and $x = 12$. Multiplying both sides by a number that is not 0 gives an equivalent equation, so the solutions do not change.

::: definition def:fra-clear (Clearing the fractions) {lean="none: a name for a step; the fact behind it is that multiplying both sides by a nonzero number gives an equivalent equation"}
To **clear the fractions** of an equation is to multiply both sides by a common multiple of all the denominators. You multiply every term on both sides. The new equation has no fractions and has the same solutions.
:::

Any common multiple works, but the least common multiple keeps the numbers small. For $\frac{x}{3} + \frac{x}{4} = 7$ you can also multiply by 24. Then you get $8x + 6x = 168$, and again $x = 12$.

::: example ex:fra-clear (Clear, expand, solve)
Solve $\frac{x + 1}{2} - \frac{x}{5} = 2$.

The denominators are 2 and 5. Their least common multiple is 10.

$$
\begin{aligned} \frac{x + 1}{2} - \frac{x}{5} &= 2 && \text{the equation} \\ 5(x + 1) - 2x &= 20 && \text{multiply every term by } 10 \\ 5x + 5 - 2x &= 20 && \text{expand the bracket} \\ 3x + 5 &= 20 && \text{collect like terms} \\ 3x &= 15 && \text{take away } 5 \\ x &= 5 && \text{divide by } 3 \end{aligned}
$$

Check: $\frac{5 + 1}{2} - \frac{5}{5} = 3 - 1 = 2$.
:::

## Every term, also the whole numbers

To clear the fractions you multiply each side, and each side is a sum of terms. So every term is multiplied, also a term without a fraction. @fig:fra-every-term shows why with $\frac{x}{2} + 3 = 5$. Two copies of the left side are $x + 6$, and two copies of the right side are 10.

::: figure fig:fra-every-term {fig=s11-fra-every-term width=0.85}
(a) The two sides of $\frac{x}{2} + 3 = 5$ as bars. (b) Two copies of each side. The left side doubles to $x + 6$, not $x + 3$. The right side doubles to $10$.
:::

::: pitfall pit:fra-every-term (Multiply every term)
To solve $\frac{x}{2} + 3 = 5$, some learners multiply the fraction by 2 and forget the 3. They write $x + 3 = 10$ and get $x = 7$. Check: $\frac{7}{2} + 3 = 6.5$, not 5. The right equation is $x + 6 = 10$, so $x = 4$. Check: $2 + 3 = 5$.
:::

## The fraction bar is a bracket

The fraction $\frac{x + 1}{2}$ is half of the whole sum $x + 1$. The fraction bar acts as a bracket round the numerator: $\frac{x + 1}{2} = \frac{1}{2}(x + 1)$. It is not $\frac{x}{2} + 1$. @fig:fra-numerator compares the two for $x = 6$.

::: figure fig:fra-numerator {fig=s11-fra-numerator width=0.7}
For $x = 6$, half of the bar $x + 1$ is $\frac{7}{2}$. The bar $\frac{x}{2} + 1$ is $3 + 1 = 4$. The two expressions have different values.
:::

When you clear the fractions, keep the bracket. Multiply $\frac{x - 3}{3}$ by 6 and you get $2(x - 3)$, which is $2x - 6$.

::: pitfall pit:fra-numerator (Keep the bracket round the numerator)
In $\frac{x}{2} - \frac{x - 3}{3} = 1$, multiply by 6. The second term becomes $-2(x - 3) = -2x + 6$. If you drop the bracket and write $-2x - 3$, or $-2x - 6$, the answer is wrong. Write the bracket first, then expand it. The right equation is $3x - 2x + 6 = 6$, so $x = 0$. Check: $0 - \frac{-3}{3} = 1$.
:::

## Equations, not expressions

You can multiply both sides of an equation, because both sides change in the same way. You cannot multiply an expression and keep its value.

::: example ex:fra-not-expression (Not for an expression)
The expression $\frac{x}{3} + 2$ has the value 3 for $x = 3$. If you "clear the fraction" and write $x + 6$, the value for $x = 3$ is 9. The expressions $\frac{x}{3} + 2$ and $x + 6$ are not equivalent. To simplify an expression with fractions, write it over one denominator: $\frac{x}{3} + 2 = \frac{x + 6}{3}$.
:::

::: check chk:fra-clear
1. Solve $\frac{x}{2} + \frac{x}{5} = 14$.
2. Solve $\frac{x}{3} - 1 = \frac{x}{4}$.
3. Solve $\frac{x - 4}{3} = 2$. What happens to the bracket round the numerator?
:::
