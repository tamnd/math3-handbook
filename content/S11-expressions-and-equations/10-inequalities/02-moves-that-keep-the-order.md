---
title: Moves that keep the order
---

To solve an equation, you do the same thing to both sides. You can do the same with an inequality, but you must watch the sign. Start with the true sentence $2 < 5$. Add $3$ to both sides and you get $5 < 8$, which is true. @fig:ine-add shows why: adding $3$ moves both numbers $3$ steps to the right, so their order does not change.

::: figure fig:ine-add {fig=s11-ine-add width=0.7}
Adding $3$ moves $2$ to $5$ and moves $5$ to $8$. Both numbers move the same distance in the same direction, so the smaller number stays on the left.
:::

## Multiply by a negative number

Now multiply both sides of $2 < 5$ by $-1$. You get $-2$ and $-5$. On the number line, $-5$ lies to the left of $-2$, so $-2 > -5$. The order turned round. @fig:ine-mirror shows why. Multiplying by $-1$ reflects every number in the point $0$, as in a mirror. A mirror puts left on the right and right on the left.

::: figure fig:ine-mirror {fig=s11-ine-mirror width=0.8}
Multiplying by $-1$ sends $2$ to $-2$ and $5$ to $-5$. The number line is reflected in $0$. The number $5$ was to the right of $2$, and its image $-5$ is to the left of $-2$.
:::

@fig:ine-moves-table starts from $2 < 5$ and makes seven moves. The rows where the sign turns round are shaded. They are exactly the rows where you multiply or divide by a negative number.

::: figure fig:ine-moves-table {fig=s11-ine-moves-table width=0.7}
Seven moves on both sides of $2 < 5$. Adding, taking away, and multiplying or dividing by a positive number keep the sign. Multiplying or dividing by a negative number turns it round.
:::

::: proposition prop:ine-moves (Moves on an inequality)
Let $a < b$, and let $c$ be a number.

1. Then $a + c < b + c$ and $a - c < b - c$.
2. If $c > 0$, then $ac < bc$ and $\frac{a}{c} < \frac{b}{c}$.
3. If $c < 0$, then $ac > bc$ and $\frac{a}{c} > \frac{b}{c}$.

The same rules hold for $a \le b$, with $\le$ in place of $<$ and $\ge$ in place of $>$.
:::

::: proof
The sentence $a < b$ says that $b - a$ is a positive number, because $b$ is to the right of $a$. We use this test in each part.

Part 1. The difference $(b + c) - (a + c)$ is equal to $b - a$. It is positive, so $a + c < b + c$. Taking away $c$ is adding $-c$, so the same reason holds.

Part 2. The difference $bc - ac$ is equal to $(b - a)c$. This is a product of two positive numbers, so it is positive. Then $ac < bc$.

Part 3. Again $bc - ac = (b - a)c$. Now $b - a$ is positive and $c$ is negative, so the product is negative. Then $bc < ac$, which is the same as $ac > bc$.

Division by $c$ is multiplication by $\frac{1}{c}$. The number $\frac{1}{c}$ has the same sign as $c$, so division follows the same rules as multiplication.
:::

::: lean prop:ine-moves
:::

The proof uses the distributive law $bc - ac = (b - a)c$ and the rule for the sign of a product. For $c = -1$, Part 3 is the mirror of @fig:ine-mirror.

These moves change an inequality into an equivalent one, as the moves of [[equivalent-equations]] do for equations. Each move can be undone. Adding $3$ is undone by taking away $3$. Multiplying by $-2$ is undone by dividing by $-2$, and that turns the sign back.

::: example ex:ine-moves (Moves on a true sentence)
Start from $-1 < 4$. Do each move and write the new sentence.

Step 1. Add $6$: $5 < 10$. The sign stays.

Step 2. Multiply $-1 < 4$ by $2$: $-2 < 8$. The number $2$ is positive, so the sign stays.

Step 3. Multiply $-1 < 4$ by $-3$: $3$ and $-12$. The number $-3$ is negative, so turn the sign: $3 > -12$. This is true.
:::

One move is not on the list. You cannot multiply both sides by $0$. From $2 < 5$ you get $0$ and $0$, and $0 < 0$ is false. Multiplying by $0$ loses the information, and you cannot undo it.

::: pitfall pit:ine-negative (A negative divisor and a sign that does not turn)
This is the most common error with inequalities. Take $-3x < 12$. A learner divides by $-3$ and writes $x < -4$. Test $x = 0$: then $-3 \cdot 0 = 0 < 12$ is true, so $0$ is a solution. But $0 < -4$ is false, so the answer $x < -4$ is wrong. Dividing by $-3$ turns the sign. The correct answer is $x > -4$. When you multiply or divide by a negative number, turn the sign at the same step.
:::

::: check chk:ine-moves
1. From $3 < 7$, write the sentence you get when you multiply both sides by $-2$.
2. From $x \ge 4$, write the sentence you get when you divide both sides by $-4$.
3. Solve $-5x > 20$.
4. Does taking away $10$ from both sides of $-1 < 2$ turn the sign?
:::
