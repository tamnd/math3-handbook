---
title: Inverse operations
---

Walk 7 steps forward, then walk 7 steps back. You stand where you started. Numbers behave in the same way. Add 7 to 4 and you get 11. Take 7 away from 11 and you are back at 4. Multiply 6 by 3 and you get 18. Divide 18 by 3 and you are back at 6. @fig:und-pairs shows the two round trips.

::: figure fig:und-pairs {fig=s11-und-pairs width=0.6}
Two round trips. (a) Adding 7 takes 4 to 11, and taking 7 away brings 11 back to 4. (b) Multiplying by 3 takes 6 to 18, and dividing by 3 brings 18 back to 6.
:::

::: definition def:und-inverse (Inverse operation) {lean="none: a word for a pair of operations; the facts are in the proposition below"}
An operation that undoes another operation is its **inverse operation**. Adding a number and subtracting the same number are **inverse operations**. Multiplying by a number that is not $0$ and dividing by the same number are inverse operations.
:::

The inverse goes both ways. Subtracting 7 undoes adding 7, and adding 7 undoes subtracting 7. In the same way, dividing by 3 undoes multiplying by 3, and multiplying by 3 undoes dividing by 3.

::: proposition prop:und-undo (Inverse operations undo each other)
Let $x$ and $a$ be numbers. Then

$$
(x + a) - a = x \quad \text{and} \quad (x - a) + a = x.
$$

If $a \ne 0$, then also

$$
(x \cdot a) \div a = x \quad \text{and} \quad (x \div a) \cdot a = x.
$$
:::

::: proof
To subtract $a$ is to add $-a$. So $(x + a) - a = x + (a + (-a)) = x + 0 = x$. In the same way, $(x - a) + a = x + ((-a) + a) = x + 0 = x$. To divide by $a$ is to multiply by $\frac{1}{a}$, and this number exists because $a \ne 0$. So $(x \cdot a) \div a = x \cdot (a \cdot \frac{1}{a}) = x \cdot 1 = x$. In the same way, $(x \div a) \cdot a = x \cdot (\frac{1}{a} \cdot a) = x \cdot 1 = x$.
:::

::: lean prop:und-undo
:::

## Equations with one step

An [[equation]] such as $x + 7 = 12$ says that one step was done to the [[unknown]]: add 7. To find $x$, we undo the step. We do the inverse operation, subtract 7, on both sides. Chapter 5 proved that this move keeps the [[solution-set]] (@thm:bal-moves). So the new equation is one of the [[equivalent-equations]] of the first, and it has the same solution.

::: example ex:und-add (Undo an addition)
Solve $x + 7 = 12$.

$$
\begin{aligned} x + 7 &= 12 && \text{the equation} \\ x + 7 - 7 &= 12 - 7 && \text{subtract 7 from both sides} \\ x &= 5 && \text{compute both sides} \end{aligned}
$$

Check: $5 + 7 = 12$. The solution is $5$. Cover the right side and redo the steps on paper.
:::

On a number line, $x + 7 = 12$ says that a jump of 7 to the right from $x$ lands on 12. @fig:und-jump shows the jump, and the jump back.

::: figure fig:und-jump {fig=s11-und-jump width=0.7}
A jump of 7 to the right from $x$ lands on 12. The dashed jump of 7 to the left from 12 lands on $x = 5$.
:::

::: example ex:und-subtract (Undo a subtraction)
Solve $x - 4 = 9$.

$$
\begin{aligned} x - 4 &= 9 && \text{the equation} \\ x - 4 + 4 &= 9 + 4 && \text{add 4 to both sides} \\ x &= 13 && \text{compute both sides} \end{aligned}
$$

Check: $13 - 4 = 9$.
:::

The equation $4x = 28$ says that $x$ was multiplied by 4. The inverse is to divide by 4. @fig:und-bar-times shows why: four equal parts make 28, so one part is a quarter of 28.

::: figure fig:und-bar-times {fig=s11-und-bar-times width=0.6}
(a) Four equal parts $x$ make a bar of 28. (b) Cut the bar of 28 into 4 equal parts: one part is 7.
:::

::: example ex:und-multiply (Undo a multiplication)
Solve $4x = 28$.

$$
\begin{aligned} 4x &= 28 && \text{the equation} \\ 4x \div 4 &= 28 \div 4 && \text{divide both sides by 4} \\ x &= 7 && \text{compute both sides} \end{aligned}
$$

Check: $4 \cdot 7 = 28$.
:::

::: example ex:und-divide (Undo a division)
Solve $\frac{x}{5} = 3$.

$$
\begin{aligned} \frac{x}{5} &= 3 && \text{the equation} \\ \frac{x}{5} \cdot 5 &= 3 \cdot 5 && \text{multiply both sides by 5} \\ x &= 15 && \text{compute both sides} \end{aligned}
$$

Check: $15 \div 5 = 3$.
:::

## Multiplying by 0 has no inverse

Multiply any number by 0 and you get 0. So $1 \cdot 0$, $2 \cdot 0$, $3 \cdot 0$ and $4 \cdot 0$ all give 0. @fig:und-zero shows the four arrows that meet at 0.

::: figure fig:und-zero {fig=s11-und-zero width=0.45}
The numbers 1, 2, 3 and 4 all go to 0 when you multiply by 0. From 0 there is no single way back.
:::

::: example ex:und-zero (A non-example: times 0)
Multiplying by 0 is not undone by any operation. If an operation took 0 back to the start, it would have to give 1, 2, 3 and 4 at the same time. This is why we never divide by 0, and why both moves of Chapter 5 need a number that is not 0 when you multiply.
:::

::: pitfall pit:und-same-sign (Undo with the inverse, not with the same step)
To solve $x - 4 = 9$, some learners take away 4 again and write $x = 5$. But taking away 4 does not undo taking away 4: it takes away 8 in all. The inverse of "subtract 4" is "add 4", so $x = 13$. A check finds the error: $5 - 4 = 1$, not $9$.
:::

::: check chk:und-inverse
1. Name the inverse of each step: add 9, subtract 2, multiply by 6, divide by 10.
2. Solve $x + 15 = 40$ and $x - 8 = 3$.
3. Solve $6x = 54$ and $\frac{x}{7} = 4$.
4. Why is there no inverse of "multiply by 0"?
:::
