---
title: Three kinds of equation
---

Take the three equations of the cards: $2x + 3 = 5$, $2x + 3 = 2x + 5$ and $2(x + 3) = 2x + 6$. Make a [[table-of-values|table of values]] for each side, as in @fig:how-tables. A column where the two rows agree gives a solution.

::: figure fig:how-tables {fig=s11-how-tables width=0.8}
Tables of values for the two sides of each equation, for $x = -1$ to $3$. The framed columns are the columns where the two sides agree. (a) One column agrees. (b) No column agrees. (c) Every column agrees.
:::

In table (a) the two rows agree only at $x = 1$. In table (b) the bottom row is always $2$ more than the top row. In table (c) the two rows are the same row. A table tests only a few numbers, so it suggests the answer but does not prove it. In this section we prove each case for every number.

## One solution and no solution

The equation $2x + 3 = 5$ is a [[linear-equation|linear equation]] of the usual kind. Take $3$ from both sides and divide both sides by $2$:

$$
\begin{aligned} 2x + 3 &= 5 && \text{the equation} \\ 2x &= 2 && \text{Step 1: take } 3 \text{ from both sides} \\ x &= 1 && \text{Step 2: divide both sides by } 2 \end{aligned}
$$

Each step keeps the [[solution-set|solution set]], so the solution set is $\{1\}$.

Now try the same moves on $2x + 3 = 2x + 5$. Take $2x$ from both sides. The unknown goes away, and the equation $3 = 5$ is left. This sentence is false, and it has no letter in it, so it is false for every number. The move kept the solution set, so the first equation is also false for every number.

::: example ex:how-never (No solution, in named steps)
Show that $3(x + 1) = 3x + 1$ has no solution.

$$
\begin{aligned} 3(x + 1) &= 3x + 1 && \text{the equation} \\ 3x + 3 &= 3x + 1 && \text{Step 1: expand the left side} \\ 3 &= 1 && \text{Step 2: take } 3x \text{ from both sides} \end{aligned}
$$

Step 3: read the result. The sentence $3 = 1$ is false for every number. The equations in the chain are [[equivalent-equations|equivalent equations]], so the first equation has the solution set $\{\ \}$.
:::

A graph shows the same thing. Draw the graph of each side, as in Chapter 7. A solution is the $x$ of a point where the two graphs meet. @fig:how-lines draws the graphs for the three equations of the cards.

::: figure fig:how-lines {fig=s11-how-lines width=0.95}
The graphs of the two sides. (a) The lines $y = 2x + 3$ and $y = 5$ meet at one point, $(1, 5)$. (b) The lines $y = 2x + 3$ and $y = 2x + 5$ have the same steepness, so they never meet. (c) The two sides give one and the same line.
:::

When the unknown has the same coefficient on both sides, the two lines have the same steepness. Then they never meet, or they are the same line.

## Every number

Now take $2(x + 3) = 2x + 6$. Expand the left side and you get $2x + 6 = 2x + 6$. The two sides are the same expression. So for every number $x$ the two sides have the same value, and every number solves the equation. @fig:how-area shows the reason as an area: a rectangle $2$ by $x + 3$ splits into the parts $2x$ and $6$.

::: figure fig:how-area {fig=s11-how-area width=0.45}
A rectangle of height $2$ and width $x + 3$. Its area is $2(x + 3)$, and it is also $2x + 6$, the sum of the two parts. This holds for every width $x$.
:::

::: definition def:how-identity (Identity)
An equation is an **identity** if every number is a solution of it. An equation is an identity exactly when its two sides are [[equivalent-expressions|equivalent expressions]].
:::

::: lean def:how-identity
:::

So $2(x + 3) = 2x + 6$ is an identity, and $x + x = 2x$ from Chapter 5 is an identity too. The solution set of an identity is the set of all numbers. To prove that an equation is an identity, change one side, step by step, into the other side with the laws of Chapter 3. Each step gives an equivalent expression.

::: example ex:how-identity-proof (An identity in named steps)
Show that $3(x - 2) + x = 4x - 6$ is an identity.

$$
\begin{aligned} 3(x - 2) + x &= 3x - 6 + x && \text{Step 1: expand the brackets} \\ &= 4x - 6 && \text{Step 2: collect like terms} \end{aligned}
$$

Step 3: compare. The left side is equivalent to $4x - 6$, which is the right side. So every number solves the equation. Test one number to be safe: for $x = 5$ the left side is $3 \cdot 3 + 5 = 14$ and the right side is $20 - 6 = 14$.
:::

If you move all the terms to one side, an identity becomes $0 = 0$. For example, take $2x + 6$ from both sides of $2x + 6 = 2x + 6$. The sentence $0 = 0$ is true for every number, so the solution set is the set of all numbers.

::: example ex:how-not-identity (Non-example: true for two numbers, not for all)
Is $x^2 = 3x - 2$ an identity? Test $x = 1$: $1 = 1$. Test $x = 2$: $4 = 4$. Both tests agree, but test $x = 0$: the left side is $0$ and the right side is $-2$. One number where the sides differ is a counterexample. So the equation is not an identity. Its solution set is $\{1, 2\}$, and it is not a linear equation.
:::

## The three kinds side by side

For a linear equation, these are the three kinds:

- one solution: the moves end at an equation such as $x = 1$;
- no solution: the moves end at a false sentence such as $3 = 5$, and the solution set is $\{\ \}$;
- every number: the moves end at a true sentence such as $0 = 0$, and the equation is an identity.

::: pitfall pit:how-zero-equals-zero (0 = 0 does not mean x = 0)
When the moves end at $0 = 0$, some learners write "$x = 0$". But the sentence $0 = 0$ says nothing about $x$. It is true for every number. Write "every number is a solution". For $2(x + 3) = 2x + 6$, the number $x = 4$ is a solution too: $14 = 14$.
:::

::: pitfall pit:how-false-sentence (A false sentence at the end is an answer)
When the moves end at $3 = 5$, you did not make a mistake, if each step is correct. The result tells you that the equation has no solution. Check your steps once, then write the solution set $\{\ \}$. Do not write $x = 0$: the number $0$ is not a solution of $2x + 3 = 2x + 5$, because $3 \ne 5$.
:::

::: pitfall pit:how-table-not-proof (A table that agrees is not a proof)
The equation $x^2 = 3x - 2$ agrees at $x = 1$ and at $x = 2$, but it is not an identity. A table can show that an equation is not an identity: one column that disagrees is enough. To show that it is an identity, you need a reason for every number, such as a chain of equivalent expressions.
:::

::: check chk:how-three-kinds
1. Say which kind each equation is: $4x - 1 = 7$, $4x - 1 = 4x + 7$, $4(x - 1) = 4x - 4$.
2. Prove that $5(x + 2) - 3x = 2x + 10$ is an identity.
3. A learner solves an equation and gets $0 = 0$, then writes $x = 0$. What is wrong?
4. Change one number in $6x + 2 = 6x + 9$ so that it becomes an identity.
:::
