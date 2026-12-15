---
title: From words to a letter
---

Ben says how he counts the sticks of a row of squares: "Take the number of squares. Multiply it by 3. Then add 1." This rule works for every row. @fig:ltr-words shows it for 1, 2 and 3 squares.

::: figure fig:ltr-words {fig=s8-ltr-words width=1}
Ben's rule for rows of 1, 2 and 3 squares. The number of squares changes, and the rule stays the same.
:::

In each sum of @fig:ltr-words, the parts $\times$ 3 and + 1 stay the same. Only the number of squares changes. So Ben writes the rule once, with a box for the number of squares:

$$\square \times 3 + 1.$$

To use the rule, put the number of squares in the box. For 4 squares: $4 \times 3 + 1 = 13$.

Mathematicians use a letter in place of the box. Ben chooses the letter $n$ for the number of squares. Then the number of sticks is

$$n \times 3 + 1, \quad \text{or} \quad 3 \times n + 1.$$

The letter $n$ is a number. It is the step number of the pattern, so it can be 1, 2, 3, 100 or any other step number. A rule that gives the count at any step from the step number is a **general rule** of the pattern.

::: example ex:ltr-crosses (Lan's crosses)
Lan's crosses of @sec:grw-steps have a middle tile and 4 arms of $n$ tiles at step $n$. In words: "multiply the step number by 4, and add 1". With a letter: $4 \times n + 1$.
:::

::: example ex:ltr-corners (Kim's corners)
Kim's corners have a corner dot and 2 arms of $n$ dots. The general rule is $2 \times n + 1$.
:::

A general rule is not the same as a step rule. The step rule of the sticks says "start at 4 and add 3 each time". It gives the next step from the step before it. The general rule $3 \times n + 1$ gives any step from its step number, without the steps before it.

::: pitfall pit:ltr-jump-only (The jump is not the whole rule)
Ben writes the rule of the sticks as "$+ 3$". This is only the jump of the list. It does not say where the list starts, and it does not give step 100 at once. The general rule $3 \times n + 1$ says both.
:::

::: check chk:ltr-words
1. Say the rule $5 \times n + 2$ in words.
2. Write the rule "multiply the step number by 6, and take away 1" with the letter $n$.
3. A row of triangles of sticks needs $2 \times n + 1$ sticks. How many sticks do 4 triangles need?
:::
