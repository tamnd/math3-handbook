---
title: Is it enough?
---

Sometimes you do not need the exact answer. You need to know if there is enough money, enough seats or enough time. Then you can round on purpose, up or down.

## Too much and too little

An estimate that is more than the exact answer is an **overestimate**. An estimate that is less than the exact answer is an **underestimate**.

Look at @fig:est4-round-up. To estimate $46 \times 25$, you can round both numbers up, to 50 and 30. The rectangle 46 by 25 fits inside the rectangle 50 by 30. So $50 \times 30 = 1500$ is an overestimate. You can also round both numbers down, to 40 and 20. The rectangle 40 by 20 fits inside the rectangle 46 by 25. So $40 \times 20 = 800$ is an underestimate.

::: figure fig:est4-round-up {fig=s4-est4-round-up width=0.9}
Two ways to round $46 \times 25$. (a) Both numbers up: the rectangle 46 by 25 fits inside the rectangle 50 by 30, so 1500 is too much. (b) Both numbers down: the rectangle 40 by 20 fits inside the rectangle 46 by 25, so 800 is too little.
:::

::: proposition prop:est4-up-down (Round up for too much, round down for too little)
Round every number of a sum or a product up. Then the estimate is an overestimate, or it is exact. Round every number down. Then the estimate is an underestimate, or it is exact.
:::

::: proof (Why it works)
For a sum, each round number is at least as big as the number that it replaces. So the sum of the round numbers is at least as big as the exact sum. For a product, use @prop:est4-between: if both numbers get bigger, the product gets bigger. Rounding down works in the same way, with smaller numbers.
:::

When you round one number up and the other down, as in $50 \times 20$, you cannot tell at once if the estimate is too much or too little.

## Enough money, enough seats

Look at @fig:est4-enough. It shows two questions.

::: figure fig:est4-enough {fig=s4-est4-enough width=0.95}
(a) 19 tickets at 48 cost less than $20 \times 50 = 1000$, so 1000 is enough money. (b) 7 classes of 62 children are more than $7 \times 60 = 420$, so 400 seats are not enough.
:::

::: example ex:est4-enough (Enough or not enough)
(a) A class wants 19 tickets for a show. A ticket costs 48. The class has 1000. Is that enough? (b) 7 classes of 62 children come to the hall. The hall has 400 seats. Are there enough seats?

*Answer.* (a) Round both numbers up: $20 \times 50 = 1000$. That is an overestimate, so the tickets cost at most 1000. The money is enough. The exact cost is $19 \times 48 = 912$. (b) Round 62 down: $7 \times 60 = 420$. That is an underestimate, so there are at least 420 children. That is more than 400, so the seats are not enough. The exact number is $7 \times 62 = 434$.
:::

To show that you have enough, use an overestimate of what you need. To show that you do not have enough, use an underestimate of what you need.

## Two steps, one estimate

Many questions have more than one step, as in S3, Chapter 11. You can estimate each step and then put the estimates together. To show that there is enough, round every number up.

A class plans a trip. The bus costs 1850. There are 28 children, and a ticket for the museum costs 45. The class has 3500. Is that enough? @fig:est4-trip shows the cost.

::: figure fig:est4-trip {fig=s4-est4-trip width=0.85}
The cost of the trip. Rounded up, the bus is 1900 and the tickets are $30 \times 50 = 1500$, so the trip costs at most 3400. The exact cost is $1850 + 1260 = 3110$. Both bars end before 3500.
:::

Round the bus up to 1900. Round 28 up to 30 and 45 up to 50, so the tickets cost at most $30 \times 50 = 1500$. The trip costs at most $1900 + 1500 = 3400$, and 3400 is less than 3500. So the money is enough, and you did not need the exact cost. The exact cost is $1850 + 28 \times 45 = 1850 + 1260 = 3110$.

If the class had only 3300, the overestimate 3400 would not decide. Then you need a nearer estimate or the exact cost. Here the exact cost 3110 shows that 3300 is enough too.

::: pitfall pit:est4-wrong-round (Rounding the wrong way)
Ben asks if 500 is enough for 12 books at 43 each. He rounds 43 down to 40: $12 \times 40 = 480$, and 480 is less than 500. So he says "enough". But 480 is an underestimate, so the cost can be more than 500. In fact $12 \times 43 = 516$, and 500 is not enough.
:::

::: check chk:est4-enough
1. Is $30 \times 70 = 2100$ an overestimate or an underestimate of $27 \times 68$?
2. Juice boxes cost 39 each. Is 400 enough for 9 juice boxes?
3. A bus has 52 seats. Are 6 buses enough for 290 children?
:::
