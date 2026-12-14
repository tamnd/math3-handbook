---
title: Linear equations
---

Look at the equation $5x - 3 = 2x + 9$ in @fig:bot-form. Each side is a [[linear-expression|linear expression]]: a number times $x$, plus a number. So four numbers fix the equation: the two [[coefficient|coefficients]] of $x$ and the two [[constant-term|constant terms]].

::: figure fig:bot-form {fig=s11-bot-form width=0.5}
The equation $5x - 3 = 2x + 9$ has the form $ax + b = cx + d$. The boxes show the four numbers $a = 5$, $b = -3$, $c = 2$ and $d = 9$.
:::

Every equation of this chapter has this form. We give it a name.

::: definition def:bot-linear-equation (Linear equation)
A **linear equation** in the unknown $x$ is an equation of the form $ax + b = cx + d$, where $a$, $b$, $c$ and $d$ are numbers. We also call an equation linear when it takes this form after you simplify each side.
:::

::: lean def:bot-linear-equation
:::

The word "linear" comes from "line". In @sec:tables-and-graphs you see that each side of a linear equation gives a straight line on a graph.

::: example ex:bot-linear (Linear equations)
Each equation is linear. We write the four numbers $a$, $b$, $c$, $d$.

- $3x + 4 = x + 10$: $a = 3$, $b = 4$, $c = 1$, $d = 10$.
- $7 - 2x = x + 1$: write the left side as $-2x + 7$. Then $a = -2$, $b = 7$, $c = 1$, $d = 1$.
- $4x = 20$: $a = 4$, $b = 0$, $c = 0$, $d = 20$. The right side has $0 \cdot x$.
- $\frac{x}{2} + 1 = 5$: $a = \frac{1}{2}$, $b = 1$, $c = 0$, $d = 5$.
- $2(x + 3) = x + 8$: [[expand]] the bracket to get $2x + 6 = x + 8$. Then $a = 2$, $b = 6$, $c = 1$, $d = 8$.
:::

Not every equation is linear. The equation $x^2 = 2x$ has a square of the unknown, and no move of this chapter removes it. @fig:bot-square-table shows its two sides for some numbers.

::: figure fig:bot-square-table {fig=s11-bot-square-table width=0.7}
The two sides of $x^2 = 2x$ agree at $x = 0$ and at $x = 2$. This equation has two solutions, so it is not linear.
:::

::: example ex:bot-not-linear (Equations that are not linear)
- $x^2 = 2x$ has the square $x^2$. Its solutions are $0$ and $2$.
- $\frac{1}{x} = 4$ has the unknown in a denominator. Its solution is $\frac{1}{4}$, but the equation is not of the form $ax + b = cx + d$.
- $3x + 4$ is not an equation at all. It is an expression, with no sign "$=$".
:::

## One solution

The balance method works for every linear equation with $a \ne c$, that is, with different numbers of unknowns on the two sides. It gives exactly one solution, and we can write it with the four numbers.

::: proposition prop:bot-one-solution (One solution when the coefficients differ)
Let $a$, $b$, $c$, $d$ be numbers with $a \ne c$. Then the equation $ax + b = cx + d$ has exactly one solution, the number $x = \frac{d - b}{a - c}$.
:::

::: proof
We do the moves of the balance method with letters. Take $cx$ from both sides. You get $(a - c)x + b = d$, because $ax - cx = (a - c)x$. Take $b$ from both sides: $(a - c)x = d - b$. The number $a - c$ is not zero, so we may divide both sides by it: $x = \frac{d - b}{a - c}$. Each move gives an equivalent equation. So the first equation and the last one have the same solution set. The last equation has exactly one solution, so the first one has exactly one solution too.
:::

::: lean prop:bot-one-solution
:::

For $3x + 4 = x + 10$ the formula gives $x = \frac{10 - 4}{3 - 1} = \frac{6}{2} = 3$, which matches the balance. You do not need to learn the formula. It shows that the method always ends, and that the answer can be a fraction or a negative number.

::: example ex:bot-negative (A negative solution)
Solve $2x + 9 = 5x + 15$.

Step 1. Take $2x$ from both sides: $9 = 3x + 15$.

Step 2. Take 15 from both sides: $-6 = 3x$.

Step 3. Divide both sides by 3: $x = -2$.

Step 4. Check: $2 \cdot (-2) + 9 = 5$ and $5 \cdot (-2) + 15 = 5$.
:::

A balance cannot show a negative number of marbles, but the symbols can. From now on we trust the symbols, and we use the balance as a picture of the rule "the same on both sides".

What if $a = c$? Then the unknowns go from both sides at once, and you get an equation with no unknown, such as $5 = 2$ or $4 = 4$. Chapter 12 shows what such an equation tells you.

::: pitfall pit:bot-linear-look (A square that goes away)
The equation $x(x + 1) = x^2 + 5$ is not linear, because both sides have the square $x^2$. Do not give up on it. Expand the left side: $x^2 + x = x^2 + 5$. Take $x^2$ from both sides: $x = 5$. This is an equivalent linear equation, so the only solution is $5$. Check: $5 \cdot 6 = 30$ and $25 + 5 = 30$.
:::

::: check chk:bot-linear
1. Write the four numbers $a$, $b$, $c$, $d$ of $6 - x = 3x + 2$.
2. Which of these equations are linear: $2x + 1 = x$, $x^2 + 1 = 10$, $3(x - 1) = 2x$?
3. Use the formula of @prop:bot-one-solution for $4x + 1 = x + 7$. Then check your answer.
:::
