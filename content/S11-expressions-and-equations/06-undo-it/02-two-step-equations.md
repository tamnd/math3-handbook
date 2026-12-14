---
title: Two-step equations
---

In the equation $3x + 5 = 20$, two steps were done to $x$. First $x$ was multiplied by 3, then 5 was added. The result is 20. @fig:und-machine shows the two steps as machines. The top row runs forward. The bottom row runs back, from 20 to $x$.

::: figure fig:und-machine {fig=s11-und-machine width=0.6}
(a) Forward, $x$ goes into "times 3" and then into "add 5", and 20 comes out. (b) Back, 20 goes into "subtract 5" first and then into "divide by 3", and 5 comes out. (c) The same work as one line.
:::

To go back, you undo the last step first. Think of shoes and socks. In the morning you put on socks, then shoes. In the evening you take off the shoes first, then the socks. An equation works the same way: the step that was done last is the step that you undo first.

::: algorithm alg:und-two-step (Solve a two-step equation)
1. Find the steps that were done to the unknown, in their order. Use the order of operations.
2. Undo the last step: do its inverse operation to both sides.
3. Undo the step before it in the same way.
4. Check the answer in the first equation.
:::

Each step in the algorithm adds the same number to both sides or multiplies both sides by the same number that is not 0. By @thm:bal-moves, each step keeps the solution set. So the last line, $x = 5$, has the same solution as the first equation.

::: example ex:und-two-step (Solve 3x + 5 = 20)
The steps forward are "times 3", then "add 5". Undo "add 5" first.

$$
\begin{aligned} 3x + 5 &= 20 && \text{the equation} \\ 3x &= 15 && \text{subtract 5 from both sides} \\ x &= 5 && \text{divide both sides by 3} \end{aligned}
$$

Check: $3 \cdot 5 + 5 = 15 + 5 = 20$.
:::

A bar model shows the same two steps. In @fig:und-bar-two, three equal parts and a part of 5 make 20. Take the 5 away, and the three parts make 15. Cut 15 into three equal parts, and each part is 5.

::: figure fig:und-bar-two {fig=s11-und-bar-two width=0.55}
(a) Three parts $x$ and a part $5$ make $20$. (b) Without the $5$, the three parts make $15$. (c) One of three equal parts of $15$ is $5$.
:::

::: example ex:und-two-step-minus (Solve 2x - 7 = 15)
The steps forward are "times 2", then "subtract 7". Undo "subtract 7" first.

$$
\begin{aligned} 2x - 7 &= 15 && \text{the equation} \\ 2x &= 22 && \text{add 7 to both sides} \\ x &= 11 && \text{divide both sides by 2} \end{aligned}
$$

Check: $2 \cdot 11 - 7 = 22 - 7 = 15$.
:::

::: example ex:und-two-step-divide (Solve x/4 + 3 = 8)
The steps forward are "divide by 4", then "add 3". Undo "add 3" first.

$$
\begin{aligned} \frac{x}{4} + 3 &= 8 && \text{the equation} \\ \frac{x}{4} &= 5 && \text{subtract 3 from both sides} \\ x &= 20 && \text{multiply both sides by 4} \end{aligned}
$$

Check: $20 \div 4 + 3 = 5 + 3 = 8$.
:::

## Brackets change the order

Brackets tell you which step comes first. In $\frac{x + 3}{2} = 9$, the fraction bar works like a bracket around $x + 3$. So the steps forward are "add 3" first, then "divide by 2". Now the division is the last step, and you undo it first.

::: example ex:und-brackets (Solve (x + 3)/2 = 9)
$$
\begin{aligned} \frac{x + 3}{2} &= 9 && \text{the equation} \\ x + 3 &= 18 && \text{multiply both sides by 2} \\ x &= 15 && \text{subtract 3 from both sides} \end{aligned}
$$

Check: $(15 + 3) \div 2 = 18 \div 2 = 9$.
:::

::: example ex:und-not-two-step (A non-example: x on both sides)
The equation $3x + 5 = x + 9$ has the unknown on both sides. No single row of machines takes $x$ to a known number, so you cannot undo it step by step from a number. Chapter 7 shows how to solve it.
:::

::: pitfall pit:und-order (Undoing in the wrong order)
To solve $3x + 5 = 20$, some learners divide by 3 first: $20 \div 3 = \frac{20}{3}$, then $\frac{20}{3} - 5 = \frac{5}{3}$. This undoes the first step before the last one. @fig:und-order compares the two orders. Only the right order passes the check.
:::

::: figure fig:und-order {fig=s11-und-order width=0.75}
(a) Subtract 5 first, then divide by 3: the answer 5 gives 20 in the check. (b) Divide by 3 first, then subtract 5: the answer $\frac{5}{3}$ gives 10 in the check, not 20.
:::

::: check chk:und-two-step
1. Solve $4x + 1 = 29$.
2. Solve $5x - 12 = 23$.
3. Solve $\frac{x}{3} - 2 = 4$.
4. Which step do you undo first in $\frac{x - 6}{5} = 2$? Solve it.
:::
