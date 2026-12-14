---
title: Checking answers
---

A solution of an equation is a number that makes the equation true. So there is a sure test for an answer: [[substitution|substitute]] it into the first equation and compute both sides. If the two sides have the same value, the answer is a solution. If they differ, the answer is wrong. @fig:und-check tests two answers of $2x + 7 = 19$ on a balance. Each box now holds the answer.

::: figure fig:und-check {fig=s11-und-check width=0.8}
(a) With 6 in each box, the left pan holds $2 \cdot 6 + 7 = 19$, and the scale is level. (b) With 13 in each box, the left pan holds $33$, and the scale tips.
:::

The answer 13 comes from an error: the learner added 7 to 19 instead of subtracting it, and got $2x = 26$. The check finds the error at once.

## Write the check in two parts

Write the left side and the right side as two separate computations. Do not start with an equation that you have not yet shown to be true.

::: example ex:und-check (Check two answers)
Is $x = 6$ a solution of $2x + 7 = 19$? Is $x = 13$?

For $x = 6$: the left side is $2 \cdot 6 + 7 = 12 + 7 = 19$. The right side is $19$. The two sides are equal, so $6$ is a solution.

For $x = 13$: the left side is $2 \cdot 13 + 7 = 26 + 7 = 33$. The right side is $19$. Since $33 \ne 19$, the number $13$ is not a solution.
:::

A check does more than find errors. When the check passes, you know that the number is a solution, whatever steps gave it. Each step of the balance method keeps the [[solution-set]], so the method finds every solution. The check confirms that you did the steps without an error.

::: example ex:und-check-fraction (Check a fraction)
Check that $x = \frac{3}{2}$ solves $4x + 1 = 7$. The left side is $4 \cdot \frac{3}{2} + 1 = 6 + 1 = 7$. The right side is $7$. So $\frac{3}{2}$ is a solution.
:::

## Guess, test and scale

A check also lets you solve some equations with a guess. Scribes in Egypt used this method more than 3500 years ago. Problem 24 of the Rhind papyrus asks for a quantity that, together with a quarter of itself, makes 15 (see the Notes). In our symbols the problem is $x + \frac{x}{4} = 15$.

::: example ex:und-false-position (Guess and scale)
Solve $x + \frac{x}{4} = 15$ with a guess.

1. Guess a number that is easy to divide by 4: guess $4$.
2. Test it: $4 + \frac{4}{4} = 4 + 1 = 5$. We want $15$, which is $3$ times $5$.
3. Scale the guess by $3$: $x = 3 \cdot 4 = 12$.
4. Check in the first equation: $12 + \frac{12}{4} = 12 + 3 = 15$.

The scaling works because each term of $x + \frac{x}{4}$ is a number times $x$. If you multiply $x$ by 3, the whole left side is multiplied by 3. This method is called false position, because the first guess is false on purpose.
:::

False position needs a left side in which every term is a number times $x$. For $2x + 7 = 19$ it fails: a guess of $x = 1$ gives $9$, but $x = 2$ gives $11$, not $18$. The term $7$ does not scale.

::: pitfall pit:und-check-last (Checking in the last line)
Some learners check the answer in the last line of their work. If the error came before that line, the check passes and the error stays. In the error above, $2x = 26$ gives $x = 13$, and $2 \cdot 13 = 26$ is true. Only the first equation shows that $13$ is wrong. Always check in the first equation.
:::

::: example ex:und-check-nonexample (A non-example: a check that proves nothing)
A learner checks $x = 13$ in $2x + 7 = 19$ and writes $2 \cdot 13 + 7 = 19$, then $33 = 19$, and stops. The first line is not a true statement, so it is not a check. Write the two sides separately, as in the example above, and compare their values.
:::

::: check chk:und-check
1. Is $x = 4$ a solution of $5x - 6 = 14$? Is $x = 2$?
2. A learner solves $3x - 4 = 11$ and gets $x = \frac{7}{3}$. Check the answer and find the error.
3. Solve $x + \frac{x}{2} = 12$ by guess and scale. Start with the guess $2$.
:::
