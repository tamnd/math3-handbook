---
title: Go shopping
---

At the toy shop in @fig:money-shop, each thing has a price tag.

::: figure fig:money-shop {fig=s2-money-shop width=1}
A toy shop: a ball 46, a book 38, a kite 75 and a cap 29.
:::

Kim wants to buy the ball and the book. How much does she pay for both? Draw a bar, as in @fig:money-bar. The two prices are the parts, and the whole is missing. So she pays $46 + 38 = 84$.

::: figure fig:money-bar {fig=s2-money-bar width=0.8}
The ball and the book: the parts 46 and 38, and the whole ? on top.
:::

Kim has 90. Is that enough? 90 is more than 84, so it is enough. Her change is $90 - 84 = 6$.

::: proposition prop:money-enough (Enough money)
To pay for some things, add their prices. You have enough money if your money is the same as the total, or more than the total. What is left is your money minus the total.
:::

::: proof (Why it works)
Each thing costs its price, so all the things together cost the sum of the prices: the total. If your money is at least the total, you can give the total to the shop. What you keep is the rest of your money, the whole minus the part that you gave, so it is your money minus the total.
:::

::: example ex:money-estimate (Estimate first)
Ben has 100. Can he buy the kite and the cap? Estimate first: 75 is near 80 and 29 is near 30, so the total is near 110. That is more than 100. Then add exactly: $75 + 29 = 104$. It is more than 100, so Ben cannot buy both. He needs $104 - 100 = 4$ more.
:::

::: pitfall pit:money-enough-each (Each price is less, but the total is more)
Lan has 70. She says: "The ball is 46 and the cap is 29. Each one costs less than 70, so I can buy both." She is wrong: $46 + 29 = 75$, which is more than 70. Add the prices first, and then compare with your money.
:::

## Game: Shop

This is a game for two or more players. You need some real coins or paper coins and notes, paper for price tags, and some toys. One player is the shopkeeper. She writes a price on each toy, from 1 to 50. The other player buys a toy and pays with a note of 50. The shopkeeper counts up from the price and gives the change. The buyer checks that the price and the change make 50. In @fig:money-game the toy costs 23, and the shopkeeper gives back 20, 5 and 2, which make 27. Then swap roles.

::: figure fig:money-game {fig=s2-money-game width=1}
The game Shop. The price is 23. The buyer pays 50. The change is 20, 5 and 2, which make 27.
:::

::: check chk:money-shop
1. Use the prices in @fig:money-shop. How much do the book and the cap cost together?
2. Ben has 80. Can he buy the ball and the cap? How much is left, or how much more does he need?
3. Lan buys the kite with a note of 100. What is her change?
:::
