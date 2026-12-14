---
title: Problems with limits
---

You have $50$ euros, and a concert ticket costs $7$ euros. How many tickets can you buy? For $n$ tickets you pay $7n$ euros, and you cannot pay more than you have. So $7n \le 50$. Divide by $7$: $n \le \frac{50}{7}$, which is about $7.14$. But you cannot buy $7.14$ tickets. The number of tickets is a whole number, so the answer is $7$ tickets. @fig:ine-tickets shows why $8$ tickets are too many.

::: figure fig:ine-tickets {fig=s11-ine-tickets width=0.8}
Seven tickets cost $49$ euros, and $49 \le 50$. Eight tickets cost $56$ euros, and $56 > 50$. The eighth ticket goes past the line at $50$.
:::

## Words for limits

A limit in words becomes a sign in symbols. Read each phrase with care.

| Words | Sign | Example | Symbols |
| --- | --- | --- | --- |
| at most | $\le$ | at most $8$ people | $p \le 8$ |
| no more than | $\le$ | no more than $20$ kilograms | $m \le 20$ |
| at least | $\ge$ | at least $18$ years old | $a \ge 18$ |
| less than | $<$ | less than $5$ euros | $c < 5$ |
| more than | $>$ | more than $100$ points | $s > 100$ |

A problem with a limit follows the steps of a [[model]]. Name the unknown, write the inequality, solve it, and then read the answer back in the story.

::: example ex:ine-lift (A lift)
A lift can carry at most $600$ kilograms. A worker of $80$ kilograms takes boxes of $25$ kilograms each. How many boxes can the worker take in one trip?

Step 1. Name the unknown. Let $b$ be the number of boxes.

Step 2. Write the inequality. The mass is $80 + 25b$, and it is at most $600$: $80 + 25b \le 600$.

Step 3. Solve. Take away $80$: $25b \le 520$. Divide by $25$: $b \le 20.8$.

Step 4. Read the answer in the story. The number of boxes is a whole number, so the worker can take at most $20$ boxes. Check: $80 + 25 \cdot 20 = 580 \le 600$, and $80 + 25 \cdot 21 = 605 > 600$.
:::

@fig:ine-lift shows the whole-number solutions as dots on the number line. The answer is not a ray here, because a part of a box makes no sense in the story.

::: figure fig:ine-lift {fig=s11-ine-lift width=0.85}
The whole numbers $b$ with $b \le 20.8$. The closed dots $0$ to $20$ are solutions. The open dots from $21$ are not. The bound $20.8$ is not a whole number.
:::

::: example ex:ine-phone (Two phone plans)
Plan A costs $20$ euros a month. Plan B costs $12$ euros a month, and $0.10$ euros for each minute of calls. For how many minutes is plan B cheaper?

Step 1. Let $m$ be the number of minutes in a month.

Step 2. Plan B is cheaper when $12 + 0.1m < 20$.

Step 3. Take away $12$: $0.1m < 8$. Multiply by $10$: $m < 80$.

Step 4. Plan B is cheaper for less than $80$ minutes a month. At $80$ minutes the two plans cost the same.
:::

::: example ex:ine-test (Points on a test)
Sam has $38$ points. Each correct answer in the last part gives $4$ points. Sam needs at least $60$ points to pass. How many correct answers does Sam need?

Step 1. Let $k$ be the number of correct answers.

Step 2. Write the inequality: $38 + 4k \ge 60$.

Step 3. Take away $38$: $4k \ge 22$. Divide by $4$: $k \ge 5.5$.

Step 4. The number $k$ is a whole number, and it must be at least $5.5$. The smallest whole number of this kind is $6$. Sam needs at least $6$ correct answers.
:::

Not every story with numbers gives an inequality. "Tickets cost $7$ euros and you pay $35$ euros; how many tickets do you buy?" has one exact answer. It gives the equation $7n = 35$, with the solution $n = 5$.

::: pitfall pit:ine-round (Round in the wrong direction)
A learner rounds $b \le 20.8$ to $21$ boxes, because $20.8$ is near $21$. But $21$ boxes are too heavy. For "at most", round down to the whole number below the bound. For "at least", as in $k \ge 5.5$, round up. Check the whole number you choose in the first inequality.
:::

::: check chk:ine-limits
1. Write in symbols: "the bag weighs no more than $23$ kilograms".
2. Pens cost $3$ euros each. How many pens can you buy with $20$ euros?
3. A club needs at least $45$ members. It has $29$ members and gets $3$ new members each week. After how many weeks does it have enough?
:::
