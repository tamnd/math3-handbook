---
title: The order of operations
---

Now you know two rules: brackets first, and multiply and divide before you add and subtract. One question is left. What do you do when two signs are of the same kind?

## Three steps

Here is the whole agreement. We call it the **order of operations**.

1. Work out the part in brackets first.
2. Then multiply and divide, from left to right.
3. Then add and subtract, from left to right.

@fig:s4-ord-levels shows the order as a stair with three steps. Start at the top step. When there is nothing left to do on a step, go down to the next step. On the two lower steps, the arrows say "from left to right".

::: figure fig:s4-ord-levels {fig=s4-ord-levels width=0.8}
The order of operations as a stair. Step 1 is the brackets. Step 2 is multiply and divide. Step 3 is add and subtract. On steps 2 and 3, work from left to right.
:::

Multiply and divide are on the same step, so neither one goes first. Do them in the order in which you read them, from left to right. Do the same with add and subtract.

## Take away, then take away again

Ben has 20 cards. He gives 5 cards to Lan and then 3 cards to Kim. How many cards does he have now? The expression is $20 - 5 - 3$. Work from left to right:
$$20 - 5 - 3 = 15 - 3 = 12.$$
Ben has 12 cards. Look at @fig:s4-ord-hops. Ben goes back 5 from 20 and lands on 15. Then he goes back 3 and lands on 12.

::: figure fig:s4-ord-hops {fig=s4-ord-hops width=0.85}
Two hops back from 20: a hop of 5 to 15, then a hop of 3 to 12. One long hop back of 8 from 20 lands on 12 too.
:::

The long hop in @fig:s4-ord-hops shows one more thing. Ben gives away $5 + 3 = 8$ cards in all, and $20 - 8 = 12$ too. This is always so.

::: proposition prop:ord-take-two (Take away two numbers)
To take away one number and then another is the same as to take away their sum:
$$a - b - c = a - (b + c).$$
For example, $20 - 5 - 3 = 20 - (5 + 3) = 12$.
:::

::: proof (Why it works)
Look at the number line in @fig:s4-ord-hops. To take away $b$ is a hop back of $b$. Then to take away $c$ is a hop back of $c$ from the place where you landed. The two hops together go back $b + c$ in all. One hop back of $b + c$ from $a$ goes the same way and lands on the same number.
:::

::: pitfall pit:ord-add-first (Do not add first)
Lan works out $20 - 5 - 3$ like this: "$5 - 3 = 2$, and $20 - 2 = 18$." But her steps find $20 - (5 - 3)$. That is a different expression. Ben gives away 5 cards and then 3 more cards. He does not give away 5 and get 3 back. By @prop:ord-take-two, the value is $20 - (5 + 3) = 12$. In the same way, $20 - 5 + 3 = 15 + 3 = 18$, not $20 - 8 = 12$.
:::

## Divide, then multiply

The same rule holds for $\times$ and $\div$. Ben has 24 eggs in 4 equal boxes. He takes 2 boxes. How many eggs does he take? The expression is $24 \div 4 \times 2$. Work from left to right:
$$24 \div 4 \times 2 = 6 \times 2 = 12.$$
Each box has $24 \div 4 = 6$ eggs, and 2 boxes have 12 eggs.

If you multiply first, you find $4 \times 2 = 8$ and $24 \div 8 = 3$. That is the value of $24 \div (4 \times 2)$, a different expression. It does not fit the story: Ben takes more than 3 eggs.

::: example ex:ord-same-step (Signs on the same step)
Find the value of each expression.

1. $30 - 10 + 5$
2. $36 \div 6 \times 3$
3. $8 \times 5 \div 4$

*Answer.* Work from left to right in each one.

1. $30 - 10 + 5 = 20 + 5 = 25$.
2. $36 \div 6 \times 3 = 6 \times 3 = 18$.
3. $8 \times 5 \div 4 = 40 \div 4 = 10$.
:::

::: example ex:ord-all-steps (All three steps)
Find the value of $40 - 12 \div (5 - 2) \times 3$.

*Answer.* Step 1 is the brackets. Step 2 is divide, then multiply, from left to right. Step 3 is the subtraction.
$$40 - 12 \div (5 - 2) \times 3 = 40 - 12 \div 3 \times 3 = 40 - 4 \times 3 = 40 - 12 = 28.$$
:::

::: check chk:ord-rules
1. Find the value of $50 - 20 - 10$ and of $50 - 20 + 10$.
2. Find the value of $18 \div 3 \times 2$.
3. Find the value of $5 \times (8 - 2) \div 3$.
:::
