---
title: The form ax = b
---

Every linear equation in this chapter ended in a short equation with the unknown on one side and a number on the other. Look at three of them: $3x = 12$, $0x = 5$ and $0x = 0$. @fig:how-axb shows them as scales. In the first, three boxes balance twelve units. In the last two, the left pan has no box at all, because $0x$ is $0$ for every $x$.

::: figure fig:how-axb {fig=s11-how-axb width=0.9}
Three equations of the form $ax = b$. (a) $3x = 12$ is level when each box weighs $4$. (b) $0x = 5$ has an empty left pan and $5$ units on the right, so it tips to the right for every $x$. (c) $0x = 0$ has two empty pans, so it is level for every $x$.
:::

The number $a$ in front of $x$ decides the case. If $a$ is not $0$, you can divide by it. If $a$ is $0$, the left side is $0$ for every number, and only $b$ is left to look at.

## The theorem

In the theorem, $a$ and $b$ are fixed numbers, and $x$ is the unknown.

::: theorem thm:how-ax-b (The three cases of ax = b)
Let $a$ and $b$ be numbers.

(a) If $a \ne 0$, the equation $ax = b$ has exactly one solution, $x = \frac{b}{a}$.

(b) If $a = 0$ and $b \ne 0$, the equation $ax = b$ has no solution.

(c) If $a = 0$ and $b = 0$, every number is a solution of $ax = b$.
:::

::: proof
(a) Let $a \ne 0$. Divide both sides of $ax = b$ by $a$. This is a move of Chapter 5 with a number that is not $0$, so it keeps the solution set. The new equation is $x = \frac{b}{a}$, and its only solution is $\frac{b}{a}$. So $ax = b$ has exactly this one solution. Check: $a \cdot \frac{b}{a} = b$.

(b) Let $a = 0$ and $b \ne 0$. For every number $x$, the left side is $0 \cdot x = 0$. The right side is $b$, which is not $0$. So the two sides differ for every number, and no number is a solution.

(c) Let $a = 0$ and $b = 0$. For every number $x$, the left side is $0 \cdot x = 0$, and the right side is $0$. So the sentence is true for every number, and the equation is an identity.
:::

::: lean thm:how-ax-b
:::

The three parts cover all pairs of numbers $a$ and $b$: either $a \ne 0$, or $a = 0$, and then either $b \ne 0$ or $b = 0$. @fig:how-decide puts the two questions in order.

::: figure fig:how-decide {fig=s11-how-decide width=0.7}
Two questions decide the solution set of $ax = b$. First ask whether $a \ne 0$. If it is not, ask whether $b = 0$.
:::

::: example ex:how-three-cases (The theorem on three equations)
Step 1. $-4x = 10$. Here $a = -4 \ne 0$, so the only solution is $x = \frac{10}{-4} = -\frac{5}{2}$.

Step 2. $0x = -7$. Here $a = 0$ and $b = -7 \ne 0$, so there is no solution.

Step 3. $0x = 0$. Here $a = 0$ and $b = 0$, so every number is a solution.
:::

::: pitfall pit:how-divide-by-a (Do not divide by a when a = 0)
From $0x = 5$, some learners write $x = \frac{5}{0}$. But $\frac{5}{0}$ is not a number. You may divide by $a$ only in case (a). When $a = 0$, look at $b$ and use case (b) or case (c).
:::

## Every linear equation comes to this form

A linear equation has a [[linear-expression|linear expression]] on each side. With the moves of Chapter 5 you can bring it to the form $ax = b$:

- expand the brackets and collect like terms on each side;
- take the term with $x$ on the right from both sides;
- take the number on the left from both sides.

Each move keeps the solution set. So the equation $ax = b$ at the end has the same solutions as the first equation, and the theorem tells you how many there are.

::: example ex:how-reduce (Three equations brought to ax = b)
Solve $5x - 2(x - 4) = x + 2$.

$$
\begin{aligned} 5x - 2(x - 4) &= x + 2 && \text{the equation} \\ 3x + 8 &= x + 2 && \text{Step 1: expand and collect} \\ 2x + 8 &= 2 && \text{Step 2: take } x \text{ from both sides} \\ 2x &= -6 && \text{Step 3: take } 8 \text{ from both sides} \end{aligned}
$$

Step 4: use the theorem. Here $a = 2$ and $b = -6$, so the only solution is $x = -3$. Check: $5 \cdot (-3) - 2 \cdot (-7) = -1$ and $-3 + 2 = -1$.

The same steps bring $3(x + 2) - x = 2x + 1$ to $0x = -5$, which has no solution. They bring $4(x - 1) + 2 = 2(2x - 1)$ to $0x = 0$, which is an identity. @fig:how-reduce lists the three results.
:::

::: figure fig:how-reduce {fig=s11-how-reduce width=0.85}
Three linear equations and the form $ax = b$ that the moves give. The numbers $a$ and $b$ decide the solutions.
:::

::: example ex:how-not-linear (Non-example: an equation that does not come to ax = b)
The equation $x^2 = 4$ is not linear, because it has the square of $x$. No move of Chapter 5 brings it to the form $ax = b$, and the theorem does not apply. It has two solutions, $-2$ and $2$, and a linear equation can never have exactly two.
:::

The last sentence follows from the theorem. A linear equation comes to $ax = b$, and $ax = b$ has one solution, none, or every number. So it can never have two or three solutions.

::: pitfall pit:how-collect-first (Collect before you decide)
In $3x + 2 = x + 2x + 2$ the two sides look different. But collect like terms on the right: $x + 2x = 3x$. Then the equation is $3x + 2 = 3x + 2$, an identity. Bring the equation to the form $ax = b$ before you decide how many solutions it has.
:::

::: check chk:how-form
1. Give the solution set of $7x = 0$, of $0x = 7$ and of $0x = 0$.
2. Bring $2(3x - 1) = 6x + 4$ to the form $ax = b$ and give its solution set.
3. Bring $4x - (x - 5) = 3x + 5$ to the form $ax = b$ and give its solution set.
4. Can a linear equation have exactly the two solutions $1$ and $2$? Give a reason.
:::
