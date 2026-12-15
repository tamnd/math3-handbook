---
title: Making a game fair
---

The class wants to charge 3 for a game at the spinner stall. Leo says that the price is fair, because a player can win 6, twice the price. Who gains in the long run, the players or the class?

## The fair price

::: definition def:fair-price (Fair price) {lean="none: the school name for the price of a game equal to the expectation of its win"}
The **fair price** of a game is the expected value of its win. A game with a price is fair when its price is the fair price.
:::

In each game the player pays the price and gets the win. When the win is more than the price, the player gains the difference, and when it is less, the player loses the difference. @fig:fair-level shows the gains and losses of the four parts of the spinner at two prices.

::: figure fig:fair-level {fig=s13-fair-level width=0.95}
The four equal parts of the spinner win 6, 2, 0 and 0, and a line marks the price. Above the line, a bar shows what the player gains over the price. Below the line, a gap shows what the player loses. (a) At the price 3 the gains add up to 3 and the losses to 7. (b) At the price 2 both add up to 4.
:::

::: proposition prop:fair-balance (Gains and losses balance at the fair price)
A game gives the wins $w_1, \ldots, w_k$ with the probabilities $p_1, \ldots, p_k$, and has the price $c$. Let $G$ be the sum of $p_i \times (w_i - c)$ over the wins above $c$, and $L$ the sum of $p_i \times (c - w_i)$ over the wins below $c$. Then $E = c + G - L$. So $G = L$ exactly when $c$ is the fair price.
:::

::: proof
Write each win with the price. A win above $c$ is $w_i = c + (w_i - c)$, a win below $c$ is $w_i = c - (c - w_i)$, and a win equal to $c$ is $c$. Multiply each of these by its probability $p_i$, and add them all. The parts with $c$ give $c \times (p_1 + \ldots + p_k) = c \times 1 = c$. The other parts give $G$ for the wins above $c$ and take away $L$ for the wins below $c$. So $E = c + G - L$. This is $c$ exactly when $G = L$.
:::

$G$ and $L$ are the expected gain and the expected loss of the player. Each part of the spinner has the probability $\tfrac{1}{4}$. At the price 3, $G = \tfrac{1}{4} \times 3$ and $L = \tfrac{1}{4} \times 7$, so the player loses $\tfrac{1}{4} \times 4 = 1$ per game on average. In 400 games the class takes 1200 and pays out about 800. At the price 2 the gains and losses balance, and the game is fair.

::: example ex:fair-raffle-price (An example: the price of the raffle)
The raffle of @ex:fair-raffle has the fair price 0.9. The school sells the tickets for 2 each. The 100 tickets bring 200, the prizes cost 90, and the school keeps 110. The raffle is not fair to the buyers, and that is its purpose: the money pays for a school trip.
:::

::: example ex:fair-top-prize (A non-example: the price and the top prize)
Leo compared the price 3 with the top prize 6. This comparison tells us nothing about fairness. A game that pays 1000 with the probability $\tfrac{1}{1000000}$, and nothing otherwise, has a top prize far above the price 1. But its fair price is only $\tfrac{1000}{1000000} = 0.001$.
:::

## Points for an unfair game

We can also make a game of two players fair with points. We call a game with points fair when the expected values of the points per game of the players are equal. When each win gives 1 point, this is the fair game of @sec:fair-game.

::: proposition prop:fair-points (Points that make a game fair)
In a game of two players, Mai wins with the probability $p$ and Leo with the probability $q$. Mai gets $a$ points for a win and Leo gets $b$ points. If $a : b$ is equivalent to $q : p$, then the game with points is fair.
:::

::: proof
Mai's points per game are $a$ with the probability $p$ and 0 otherwise, so their expected value is $p \times a$. In the same way, the expected value of Leo's points is $q \times b$. Since the ratios $a : b$ and $q : p$ are [[equivalent-ratios]], there is a number $t$ with $a = q \times t$ and $b = p \times t$. Then $p \times a = p \times q \times t = q \times b$.
:::

::: example ex:fair-make-product (Making the product game fair)
In the product game of @ex:fair-product, how many points should each player get for a win?

Step 1. Mai wins with $p = \tfrac{3}{4}$ and Leo with $q = \tfrac{1}{4}$.

Step 2. The ratio $q : p$ is $\tfrac{1}{4} : \tfrac{3}{4}$, which is equivalent to $1 : 3$. So Mai gets 1 point for a win and Leo gets 3 points.

Step 3. Check with the 36 pairs, each once. Mai wins 27 games and gets 27 points, and Leo wins 9 games and gets $9 \times 3 = 27$ points. Both expected values are $\tfrac{3}{4} \times 1 = \tfrac{1}{4} \times 3 = \tfrac{3}{4}$.
:::

::: pitfall pit:fair-scores (Fair does not mean equal scores)
The coin game at the start of @sec:fair-game is fair, but after 20 games Mai may have 13 points and Leo 7. Leo should not decide from a few games that the game is unfair. Fairness is about probabilities and expected values, and a few games do not show them.
:::

::: check chk:fair-price
1. A game pays 10 with the probability $\tfrac{1}{4}$, and nothing otherwise. Find its fair price.
2. A stall charges 2 for the die game of @ex:fair-die. Who gains in the long run, and how much per game on average?
3. Mai wins a game with the probability $\tfrac{2}{3}$ and Leo with $\tfrac{1}{3}$. Mai gets 1 point for a win. How many points should Leo get?
4. The class charges 3 for the spinner game. About how much does the class keep after 400 games?
:::
