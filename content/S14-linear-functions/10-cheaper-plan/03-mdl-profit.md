---
title: Cost, income and break-even
---

Hoa makes bracelets to sell at a school fair. The tools and the beads for a start cost 120. The string and the beads for each bracelet cost 3 more, and she sells each bracelet for 8. How many bracelets must she sell before she earns money?

## Cost and income

For $n$ bracelets, her cost is $C = 3n + 120$, and her income is $R = 8n$. Both are linear models. The cost has the fixed part 120 and the rate 3. The income has the start value 0 and the rate 8. She loses money while the cost is larger than the income, and she earns money when the income is larger.

::: definition def:mdl-break-even (Break-even point) {lean="none: the school name for the common point of the graph of a cost model and the graph of an income model"}
The **break-even point** of a cost model and an income model is the point where their lines meet. Its first coordinate is the number of items for which the income equals the cost, and its second coordinate is that amount.
:::

So the break-even point is the solution of the system $y = 3n + 120$, $y = 8n$, as in Chapter 6. Substitution, as in Chapter 7, gives $8n = 3n + 120$, so $5n = 120$ and $n = 24$. The break-even point is $(24, 192)$. @fig:mdl-profit shows the two lines.

::: figure fig:mdl-profit {fig=s14-mdl-profit width=0.65}
The cost $C = 3n + 120$ and the income $R = 8n$ for $n$ bracelets. They meet at the break-even point $(24, 192)$. To the left the cost line is higher, and the gap between the lines is a loss. To the right the income line is higher, and the gap is a profit.
:::

## The profit model

The profit is the income minus the cost. For Hoa it is $P = 8n - (3n + 120) = 5n - 120$. Each bracelet brings in $8 - 3 = 5$ more than it costs, and the fixed cost 120 must be paid back first.

::: proposition prop:mdl-profit (The break-even number)
A seller has the fixed cost $F$, the cost $c$ for each item and the price $p$ for each item, with $p > c$. Then the profit for $n$ items is
$$P = (p - c)n - F.$$
The profit is 0 for $n = \frac{F}{p - c}$, negative for fewer items, and positive for more items.
:::

::: proof
The income is $pn$ and the cost is $cn + F$. By @prop:mdl-sum, the profit is $pn - (cn + F) = (p - c)n - F$. The profit is 0 when $(p - c)n = F$, that is, when $n = \frac{F}{p - c}$, since $p - c \neq 0$. By @thm:mdl-cheaper with the income as the model with the larger rate $p$, the income is less than the cost for fewer items and more than the cost for more items.
:::

The number $p - c$ is the amount that each item adds to the profit. So the break-even number is the fixed cost divided by this amount.

::: example ex:mdl-bracelets (Hoa's bracelets)
Here $F = 120$, $c = 3$ and $p = 8$. The break-even number is $\frac{120}{8 - 3} = 24$. If Hoa sells 30 bracelets, her profit is $5 \times 30 - 120 = 30$. If she sells 20, her profit is $5 \times 20 - 120 = -20$, a loss of 20.
:::

::: example ex:mdl-no-profit (A non-example: a price that is too low)
Bao sells bracelets with the same costs as Hoa, but for 3 each. Each bracelet brings in exactly what it costs, so $p - c = 0$ and the proposition does not apply. His profit is $3n - (3n + 120) = -120$ for every $n$. The income line $y = 3n$ is parallel to the cost line, and they never meet. With a price below 3 the loss even grows with each bracelet. There is no break-even point.
:::

## Whole items

The break-even number is often not a whole number. A seller cannot sell a part of an item, so the answer is the next whole number.

::: example ex:mdl-juice (Juice at the fair)
A class sells cups of juice. The table and the jugs cost 100, the juice for each cup costs 2, and a cup sells for 5. How many cups must the class sell to make a profit?

Step 1. The profit for $n$ cups is $P = (5 - 2)n - 100 = 3n - 100$.

Step 2. The profit is 0 for $n = \frac{100}{3} = 33\tfrac{1}{3}$.

Step 3. The number of cups is a whole number. For $n = 33$ the profit is $99 - 100 = -1$, a loss. For $n = 34$ it is $102 - 100 = 2$.

So the class needs to sell at least 34 cups.
:::

::: pitfall pit:mdl-round (Rounding down)
Minh finds the break-even number $33\tfrac{1}{3}$ and answers 33 cups. But with 33 cups the class still loses 1. When the break-even number is not whole, round up: the profit is positive only after the break-even number. Check the answer and the whole number before it.
:::

::: check chk:mdl-profit
1. A shop has the fixed cost 200. Each item costs it 6, and it sells each item for 10. Find the break-even point.
2. Write the profit model of the shop in Question 1, and find the profit for 80 items.
3. A seller has the fixed cost 50, the cost 4 for each item, and the price 7. How many items must the seller sell to make a profit?
4. A concert hall costs 3000 to rent. Each ticket sells for 15, with no other costs. The hall has 150 seats. Can the concert break even? Explain.
:::
