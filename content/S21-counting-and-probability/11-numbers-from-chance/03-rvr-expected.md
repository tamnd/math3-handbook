---
title: "The mean value of a random variable"
---

In S13, Chapter 10, you found the [[expected-value]] of a game: multiply each win by its probability, and add the products. A win is a random variable, so the same rule works for each random variable.

## The expected value

::: definition def:rvr-expected (The expected value of a random variable) {lean="none: the school form of the expectation of a random variable with finitely many values, a finite sum of values times probabilities"}
Let $X$ be a random variable with the different values $x_1, \dots, x_k$. The expected value of $X$ is
$$ E(X) = x_1 P(X = x_1) + x_2 P(X = x_2) + \dots + x_k P(X = x_k). $$
:::

The expected value is also called the mean or the expectation of $X$. As in S13, it is the mean value of $X$ in many repeats of the experiment: in $n$ repeats, the value $x_i$ comes about $n P(X = x_i)$ times, so the total of the values is about $n E(X)$.

::: example ex:rvr-die-mean (One die, four coins)
For one die, each number from 1 to 6 has the probability $\frac{1}{6}$, so $E(X) = \frac{1 + 2 + \dots + 6}{6} = \frac{21}{6} = 3.5$. For the number $X$ of heads in four coins, the table of @sec:rvr-distribution gives
$$ E(X) = 0 \cdot \frac{1}{16} + 1 \cdot \frac{4}{16} + 2 \cdot \frac{6}{16} + 3 \cdot \frac{4}{16} + 4 \cdot \frac{1}{16} = \frac{32}{16} = 2. $$
:::

## The balance point

Think of the bar chart as a thin board with weights: a weight $P(X = x_i)$ at the place $x_i$. The board balances on a point under $E(X)$. If the chart is symmetric about a value $c$, such as the chart of the sum of two dice about 7, then the board balances at $c$, so $E(S) = 7$. The values $c - d$ and $c + d$ have the same probability, and their products with it add up to $2c$ times that probability.

::: example ex:rvr-max-mean (The larger number)
For the larger number $M$ of two dice, @ex:rvr-max gives $P(M = m) = \frac{2m - 1}{36}$. So
$$ E(M) = \frac{1 \cdot 1 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11}{36} = \frac{161}{36} \approx 4.47. $$
The chart leans to the right, and the balance point is right of the middle value 3.5. @fig:rvr-balance shows it.
:::

::: figure fig:rvr-balance {fig=s21-rvr-balance width=0.8}
The distribution of the larger number $M$ of two dice as weights on a board. The board balances on the triangle under $E(M) = \frac{161}{36} \approx 4.47$.
:::

## A sum over the outcomes

We can also add over the outcomes, without the table of the distribution. This form is the one that we use in proofs.

::: theorem thm:rvr-outcomes (The expected value over the outcomes)
In a probability model with sample space $\Omega$ and the probabilities $p(\omega)$ of the outcomes,
$$ E(X) = \sum_{\omega \in \Omega} X(\omega)\, p(\omega). $$
:::

::: proof
Sort the outcomes by the value of $X$. The outcomes with $X(\omega) = x_i$ make the event $\{X = x_i\}$. Their terms in the sum are $x_i p(\omega)$, and they add up to $x_i P(X = x_i)$. Each outcome is in exactly one of these groups, so the sum over all the outcomes is $x_1 P(X = x_1) + \dots + x_k P(X = x_k) = E(X)$.
:::

For the sum of two dice, the theorem gives $E(S) = \frac{1}{36} \sum (r + b)$ over the 36 pairs. Each number from 1 to 6 is the first number of 6 pairs and the second number of 6 pairs, so the sum is $12 \cdot 21 = 252$, and $E(S) = \frac{252}{36} = 7$.

::: proposition prop:rvr-linear (Change of scale)
For each random variable $X$ and all numbers $a$ and $b$,
$$ E(aX + b) = aE(X) + b. $$
:::

::: proof
By @thm:rvr-outcomes, $E(aX + b) = \sum (aX(\omega) + b)\, p(\omega) = a \sum X(\omega)\, p(\omega) + b \sum p(\omega) = aE(X) + b$, because the numbers $p(\omega)$ add up to 1.
:::

::: example ex:rvr-game-mean (The fair game)
In @ex:rvr-game, the win $W$ is 10 with the probability $\frac{6}{36} = \frac{1}{6}$ and 0 otherwise. So $E(W) = \frac{10}{6} = \frac{5}{3}$, and the gain $G = W - 3$ has $E(G) = \frac{5}{3} - 3 = -\frac{4}{3}$. On average a player loses about 1.33 per game, and the stall gains it. A fair price is $\frac{5}{3} \approx 1.67$, the price that makes $E(G) = 0$.
:::

::: pitfall pit:rvr-square (The mean of the square)
Sam says: "$E(X) = 3.5$ for a die, so $E(X^2) = 3.5^2 = 12.25$." But by the definition,
$$ E(X^2) = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17. $$
@prop:rvr-linear works for $aX + b$ only. For other rules, such as $X^2$, find the values of the new random variable and use the definition again. Also note that $E(X)$ need not be a value of $X$: a die never shows 3.5.
:::

::: check chk:rvr-expected
1. Use your table from item 1 of @chk:rvr-distribution to find the expected number of sixes in two rolls of a die.
2. A random variable takes the values $-2$, 0 and 5 with the probabilities 0.5, 0.3 and 0.2. Find $E(X)$ and $E(4X - 1)$.
3. A ticket costs 2. It wins 100 with the probability 0.01, 10 with the probability 0.05, and nothing otherwise. Find the expected gain of a ticket.
4. For the aces $A$ in two cards (@ex:rvr-aces), find $E(A)$ and simplify the fraction.
:::
