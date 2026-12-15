---
title: The mean win per game
---

The class runs a stall at the school fair with the spinner of @fig:fair-mean. The spinner has four equal parts. A player wins 6 on one part, 2 on another part, and nothing on the other two parts. Before the class can choose a price for a game, it must know how much the stall pays out per game in the long run.

## Many games

Think of 400 games. Each part comes up in about $\tfrac{1}{4}$ of the games, that is, about 100 times. So the stall pays about $100 \times 6 + 100 \times 2 + 200 \times 0 = 800$ in all. The mean win per game is the total of the wins divided by the number of games, about $800 \div 400 = 2$. The same number comes from the probabilities: $\tfrac{1}{4} \times 6 + \tfrac{1}{4} \times 2 + \tfrac{1}{2} \times 0 = 2$.

::: definition def:fair-expected (Expected value) {lean="none: the school form of the expectation of a random variable with finitely many values, as a sum of values times probabilities"}
Suppose that a game gives the different wins $w_1, w_2, \ldots, w_k$ with the probabilities $p_1, p_2, \ldots, p_k$, where $p_1 + p_2 + \ldots + p_k = 1$. The **expected value** of the win is
$$E = p_1 \times w_1 + p_2 \times w_2 + \ldots + p_k \times w_k.$$
:::

Each win is multiplied by its probability, and the products are added. For the stall, the wins 6, 2 and 0 have the probabilities $\tfrac{1}{4}$, $\tfrac{1}{4}$ and $\tfrac{1}{2}$, so $E = 2$. The next proposition links the expected value with the mean win of real games.

::: proposition prop:fair-mean (The mean win and the relative frequencies)
Play a game $n$ times. Suppose that the win $w_1$ comes $f_1$ times, the win $w_2$ comes $f_2$ times, and so on up to the win $w_k$, which comes $f_k$ times. Then the mean win per game is
$$\tfrac{f_1}{n} \times w_1 + \tfrac{f_2}{n} \times w_2 + \ldots + \tfrac{f_k}{n} \times w_k.$$
:::

::: proof
The $f_1$ games with the win $w_1$ pay $f_1 \times w_1$ together. In the same way, the games with the win $w_2$ pay $f_2 \times w_2$, and so on. So the total of all the wins is $f_1 \times w_1 + f_2 \times w_2 + \ldots + f_k \times w_k$. The mean win is this total divided by $n$. Dividing each term by $n$ gives the formula.
:::

The numbers $\tfrac{f_1}{n}, \ldots, \tfrac{f_k}{n}$ are the relative frequencies of the wins. In many games, each relative frequency settles down near the probability of its win (@sec:frq-settle). So the mean win per game settles down near the expected value. @fig:fair-mean shows a simulation of 400 games at the stall.

::: figure fig:fair-mean {fig=s13-fair-mean width=0.95}
The spinner of the stall, and the mean win per game after each of 400 games. A dashed line marks the expected value 2.
:::

After 10 games the mean win was 3, and after 50 games it was 1.36. In the 400 games the win 6 came 104 times, the win 2 came 92 times and the win 0 came 204 times. The total was $104 \times 6 + 92 \times 2 = 808$, so the mean win was $808 \div 400 = 2.02$, close to $E = 2$.

::: example ex:fair-die (An example: the number on a die)
A game pays the number on a die. Each of the wins 1 to 6 has the probability $\tfrac{1}{6}$, so
$$E = \tfrac{1}{6} \times 1 + \tfrac{1}{6} \times 2 + \ldots + \tfrac{1}{6} \times 6 = \tfrac{21}{6} = 3.5.$$
In many games the player wins about 3.5 per game. When the wins are equally likely, as here, the expected value is the mean of the possible wins.
:::

::: example ex:fair-not-weighted (A non-example: the mean of the possible wins)
For the stall, Leo takes the mean of the possible wins: $(6 + 2 + 0) \div 3 = \tfrac{8}{3}$. This is not the expected value, because the three wins are not equally likely. The win 0 comes twice as often as the win 6, so each win must be multiplied by its probability.
:::

## Finding an expected value

::: example ex:fair-raffle (A raffle)
The school sells 100 tickets of a raffle. One ticket wins 50, four tickets win 10 each, and the other tickets win nothing. Find the expected value of the win of one ticket.

Step 1. List the wins and their probabilities: 50 with $\tfrac{1}{100}$, 10 with $\tfrac{4}{100}$ and 0 with $\tfrac{95}{100}$. Check: $1 + 4 + 95 = 100$.

Step 2. Multiply each win by its probability: $\tfrac{1}{100} \times 50 = 0.5$, $\tfrac{4}{100} \times 10 = 0.4$ and $\tfrac{95}{100} \times 0 = 0$.

Step 3. Add the products: $E = 0.5 + 0.4 + 0 = 0.9$.

The prizes are worth $50 + 40 = 90$ together, and $90 \div 100 = 0.9$. The expected value shares the prizes equally among the tickets.
:::

::: pitfall pit:fair-one-game (The expected value is not the win of one game)
Mai says that with the die of @ex:fair-die she expects to win 3.5 in her next game. But no game pays 3.5. One ticket of the raffle wins 0, 10 or 50, never 0.9. The expected value tells us about the mean win of many games, not about the win of one game.
:::

::: check chk:fair-expected
1. A game pays 10 with the probability $\tfrac{1}{5}$, and nothing otherwise. Find the expected value of the win.
2. A coin is tossed. A head pays 4 and a tail pays 1. Find the expected value of the win.
3. A spinner has three equal parts that pay 3, 6 and 0. Find the expected value of the win.
4. Leo plays a game 50 times and wins 120 in all. Estimate the expected value of the win.
:::
