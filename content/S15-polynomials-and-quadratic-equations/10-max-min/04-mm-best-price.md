---
title: The best price
---

A school club sells cups of juice at a fair. A high price brings much money for each cup, but few buyers. A low price brings many buyers, but little money for each cup. Somewhere between is the best price. We count money in coins.

## Revenue

From earlier fairs, the club knows: at the price $p$ coins per cup, it sells about $100 - 2p$ cups, for $0 \le p \le 50$. The money that comes in is the revenue, the price times the number of cups sold:
$$ R(p) = p(100 - 2p). $$

::: example ex:mm-revenue
Find the price with the greatest revenue.

The roots of $R$ are $0$ and $50$, so the vertex is at $p = 25$ by @prop:par-factored-axis. Here $a = -2 < 0$, so $R(25) = 25 \cdot 50 = 1250$ coins is the greatest revenue (@fig:mm-revenue, panel (a)). At this price the club sells 50 cups.
:::

::: figure fig:mm-revenue {fig=s15-mm-revenue width=1}
(a) The revenue $R(p) = p(100 - 2p)$, with its highest point $(25, 1250)$. (b) The profit $(p - 10)(100 - 2p)$, with its highest point $(30, 800)$. The cost of the juice moves the best price up.
:::

## Profit

The juice costs the club 10 coins per cup. The profit is the revenue minus the cost:
$$ G(p) = p(100 - 2p) - 10(100 - 2p) = (p - 10)(100 - 2p). $$

::: example ex:mm-profit
Find the price with the greatest profit.

The roots of $G$ are $10$ and $50$. At $p = 10$ each cup brings nothing, and at $p = 50$ nobody buys. The vertex is halfway: $p = 30$. The greatest profit is $G(30) = 20 \cdot 40 = 800$ coins, with 40 cups sold (@fig:mm-revenue, panel (b)).
:::

The cost of 10 coins per cup moved the best price from 25 to 30, up by half the cost. This is true in general.

::: proposition prop:mm-best-price (The best price)
Let $N > 0$, $k > 0$ and $0 \le c < \frac{N}{k}$. Suppose that at the price $p$ the sales are $N - kp$, and that each item costs $c$. Then the profit $(p - c)(N - kp)$ is greatest at the price
$$ p = \frac{1}{2}\left(c + \frac{N}{k}\right), $$
halfway between the cost and the price where the sales stop.
:::

::: proof
The profit is $-k(p - c)\left(p - \frac{N}{k}\right)$, a quadratic function with the leading coefficient $-k < 0$ and the roots $c$ and $\frac{N}{k}$. By @prop:par-factored-axis its vertex is at the mean of the roots, and by @thm:mm-quadratic-extreme the vertex gives the greatest value.
:::

For $c = 0$ the profit is the revenue, and the best price is $\frac{N}{2k}$. A cost $c$ adds $\frac{c}{2}$ to it. So the seller passes half of the cost on to the buyer, not all of it.

## Whole numbers of steps

::: example ex:mm-cinema
A cinema charges 50 coins for a ticket and has 300 visitors a day. A survey says that each rise of the price by 5 coins loses 20 visitors. The price changes only in steps of 5 coins. Which price gives the greatest revenue?

After $n$ steps, the price is $50 + 5n$ and the number of visitors is $300 - 20n$. The revenue is
$$ R(n) = (50 + 5n)(300 - 20n) = 100(10 + n)(15 - n). $$
The roots are $-10$ and $15$, so the vertex is at $n = 2.5$. But $n$ must be a whole number. The values at $n = 2$ and $n = 3$ are equally far from the axis, so they are equal: $100 \cdot 12 \cdot 13 = 100 \cdot 13 \cdot 12 = 15\,600$ coins. The prices 60 coins and 65 coins both give the greatest revenue (@fig:mm-cinema).
:::

::: figure fig:mm-cinema {fig=s15-mm-cinema width=0.8}
The revenue of the cinema after $n$ steps of 5 coins. Only whole $n$ are allowed (the dots). The vertex of the parabola is at $n = 2.5$, between two allowed steps with equal revenue.
:::

::: pitfall pit:mm-round
When the variable must be a whole number, do not round the vertex blindly. Compare the whole numbers on the two sides of the vertex. The one closer to the axis wins, and when both are equally close, both win.
:::

::: check chk:mm-best-price
1. At the price $p$, a shop sells $200 - 4p$ caps. Find the price with the greatest revenue, and the revenue.
2. The caps of question 1 cost the shop 20 coins each. Find the best price for the profit with @prop:mm-best-price.
3. A bus trip costs 30 coins for each of 20 students. For each extra student the price for everybody falls by 1 coin. How many students give the bus company the greatest revenue?
:::
