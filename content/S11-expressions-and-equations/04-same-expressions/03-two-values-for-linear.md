---
title: Two values for linear expressions
---

A table cannot prove that two expressions are equivalent. For one kind of expression, a short table can. Recall that a [[linear-expression|linear expression]] is an expression that you can write as $ax + b$, with numbers $a$ and $b$. One value is not enough, even for linear expressions. @fig:sam-lines-meet shows $2x + 3$ and $x + 5$. They agree at $x = 2$, where both are $7$, and nowhere else.

::: figure fig:sam-lines-meet {fig=s11-sam-lines-meet width=0.6}
The points of $2x + 3$ and $x + 5$ lie on two straight lines. The lines meet at one point, $(2, 7)$. Away from $x = 2$ the values differ.
:::

Two values are enough. Here is the reason.

::: proposition prop:sam-two-values (Two values decide for linear expressions)
Let $a$, $b$, $c$ and $d$ be numbers. Suppose that $ax + b$ and $cx + d$ have the same value at $x = 0$ and the same value at $x = 1$. Then $a = c$ and $b = d$, so the two expressions are equivalent.
:::

::: proof
At $x = 0$ the first expression is $a \cdot 0 + b = b$ and the second one is $d$. They agree, so $b = d$. At $x = 1$ the values are $a + b$ and $c + d$. They agree, so $a + b = c + d$. Since $b = d$, we take the same number from both sides and get $a = c$. The two expressions have the same coefficient and the same number term, so they are the same expression. They have the same value for every $x$.
:::

::: lean prop:sam-two-values
:::

@fig:sam-curve gives a picture of the proposition. Only one straight line goes through two points. The picture is not a proof, but it shows why two points fix a line.

::: figure fig:sam-curve {fig=s11-sam-curve width=0.5}
The line $3x + 2$ and the curve $x^2 + 2x + 2$ both pass through $(0, 2)$ and $(1, 5)$. After $x = 1$ the curve leaves the line.
:::

::: example ex:sam-two-values (The two-value test)
Are $5(x - 1) + 2(3 - x)$ and $3x + 1$ equivalent?

Step 1. Check that both are linear. Expand the first one: $5x - 5 + 6 - 2x$. It has only terms in $x$ and number terms, so it is linear.

Step 2. Take $x = 0$. The first one is $5 \cdot (-1) + 2 \cdot 3 = 1$. The second one is $1$.

Step 3. Take $x = 1$. The first one is $5 \cdot 0 + 2 \cdot 2 = 4$. The second one is $3 + 1 = 4$.

Step 4. Both values agree, so by @prop:sam-two-values the expressions are equivalent. If you [[simplify]] the first one, you also get $3x + 1$.
:::

The test needs Step 1. If an expression is not linear, two values decide nothing.

::: example ex:sam-not-linear (The test fails for a square)
@fig:sam-curve-table compares $3x + 2$ with $x^2 + 2x + 2$. At $x = 0$ both are $2$. At $x = 1$ both are $5$. At $x = 2$ the first one is $8$ and the second one is $10$. The second expression has a term $x^2$, so it is not linear, and the proposition does not apply.
:::

::: figure fig:sam-curve-table {fig=s11-sam-curve-table width=0.65}
$3x + 2$ and $x^2 + 2x + 2$ agree in the framed columns, at $x = 0$ and $x = 1$. The other columns show that they are not equivalent.
:::

::: pitfall pit:sam-not-linear (Check that the expressions are linear)
Before you use two values, make sure that both expressions are linear. Expand the brackets and look for $x^2$, $x \cdot x$, or $x$ in a denominator. If you find one, the two-value test proves nothing. Use a proof with letters or look for a counterexample.
:::

::: remark rem:sam-any-two (Other pairs of values)
The values $0$ and $1$ make the arithmetic easy, but any two different numbers work. In @exr:sam-any-two-values you prove this for $x = 2$ and $x = 5$.
:::

::: check chk:sam-linear
1. Use the two-value test on $4(x + 2) - x$ and $3x + 8$.
2. The expressions $2x + 1$ and $x + 3$ agree at $x = 2$. Are they equivalent?
3. Why can you not use the two-value test on $x^2$ and $x$?
:::
