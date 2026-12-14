---
title: The value of an expression
---

The expression $3n + 2$ is like a machine. A number goes in, the machine multiplies it by 3 and adds 2, and a number comes out. @fig:let-machine puts 5 into the machine: $5 \cdot 3 = 15$, then $15 + 2 = 17$.

::: figure fig:let-machine {fig=s11-let-machine width=0.6}
The expression $3n + 2$ as a machine with two steps. When $5$ goes in, $17$ comes out: $17$ is the value of $3n + 2$ for $n = 5$.
:::

::: definition def:let-value (Substitution and value) {lean="none: a word of school algebra; in Lean the value is a computation"}
To **substitute** a number for a letter is to write the number in every place where the letter stands. When you substitute a number for each letter of an expression and compute, the number you get is the **value of an expression** for those numbers.
:::

So the value of $3n + 2$ for $n = 5$ is $17$, and its value for $n = 10$ is $32$. An expression has many values, one for each number that you substitute. The expression $7$ has the same value for every $n$.

## Substitute with brackets

When you substitute, write the number in brackets. The brackets keep the number together, and they matter most for negative numbers and for powers. Then compute in the usual order: brackets, powers, multiplication and division, addition and subtraction.

::: example ex:let-value-steps (A value in named steps)
Find the value of $2a^2 - 3a + 1$ for $a = 4$ and for $a = -2$.

For $a = 4$:

$$
\begin{aligned} 2a^2 - 3a + 1 &= 2 \cdot (4)^2 - 3 \cdot (4) + 1 && \text{substitute with brackets} \\ &= 2 \cdot 16 - 3 \cdot 4 + 1 && \text{powers first} \\ &= 32 - 12 + 1 && \text{then products} \\ &= 21 && \text{then sums, from left to right} \end{aligned}
$$

For $a = -2$:

$$
\begin{aligned} 2a^2 - 3a + 1 &= 2 \cdot (-2)^2 - 3 \cdot (-2) + 1 && \text{substitute with brackets} \\ &= 2 \cdot 4 + 6 + 1 && \text{powers and products} \\ &= 15 && \text{then sums} \end{aligned}
$$

Cover the right side of each line and redo the steps on paper.
:::

An expression can have more than one letter. Then you need a number for each letter.

::: example ex:let-two-letters (Two letters)
The perimeter of a rectangle with sides $a$ and $b$ is $2a + 2b$. For $a = 7$ and $b = 4$ the value is $2 \cdot 7 + 2 \cdot 4 = 14 + 8 = 22$. For $a = 2.5$ and $b = 1.5$ it is $5 + 3 = 8$.
:::

## Powers come before products

In $2n^2$ the power belongs only to $n$, not to $2n$. So $2n^2$ means $2 \cdot n \cdot n$. To square $2n$, you write brackets: $(2n)^2 = 2n \cdot 2n$. @fig:let-powers shows the difference for $n = 3$.

::: figure fig:let-powers {fig=s11-let-powers width=0.6}
For $n = 3$: $2n^2$ is two squares of $9$ small squares, $18$ in all. $(2n)^2$ is one square of side $6$, with $36$ small squares.
:::

::: pitfall pit:let-digits (3n is not a row of digits)
For $n = 5$ the value of $3n$ is $3 \cdot 5 = 15$, not $35$. The short form $3n$ hides a sign for times. When you substitute, put the sign back: $3n = 3 \cdot (5)$.
:::

::: pitfall pit:let-minus-square (A negative number needs brackets)
For $x = -3$, the value of $x^2$ is $(-3)^2 = 9$. If you write $-3^2$ without brackets, the order of operations squares the 3 first and gives $-9$. Always substitute with brackets.
:::

::: pitfall pit:let-equals-chain (The sign "=" is not "the next result is")
To find $3n + 2$ for $n = 5$, some learners write $3 \cdot 5 = 15 + 2 = 17$. Read it from the start: it says that $3 \cdot 5$ is equal to $17$, which is false. The sign "$=$" says that the expressions on its two sides have the same value. It does not mean "and the answer is". Write each step as a new expression that is equal to the one before: $3 \cdot 5 + 2 = 15 + 2 = 17$. Here each "$=$" is true.
:::

::: check chk:let-value
1. Find the value of $4x - 7$ for $x = 3$ and for $x = -1$.
2. Find the value of $5n^2$ and of $(5n)^2$ for $n = 2$.
3. Find the value of $ab - a$ for $a = 6$ and $b = 3$.
4. Is the line $2 \cdot 4 = 8 + 1 = 9$ true? Write it correctly.
:::
