---
title: "A number for each outcome"
---

Roll a red die and a blue die. The sample space $\Omega$ of Chapter 7 has the 36 pairs $(r, b)$. In many games only one number matters: the sum $r + b$. The sum is not an outcome. It is a number that we compute from the outcome. The outcome $(2, 5)$ gives the sum 7, and the outcome $(6, 6)$ gives the sum 12.

## Random variables

::: definition def:rvr-variable (Random variable) {lean="none: the school name for a real function on a finite sample space, a measurable map to the reals in Mathlib"}
Let $\Omega$ be the sample space of an experiment. A **random variable** $X$ is a rule that gives a number $X(\omega)$ to each outcome $\omega$ in $\Omega$.
:::

We write random variables with capital letters, such as $X$, $Y$ and $S$. For the two dice, the sum is the random variable $S$ with $S(r, b) = r + b$. Other random variables on the same sample space are the larger number $M(r, b) = \max(r, b)$, the difference $D(r, b) = |r - b|$, and the number of sixes.

The name is not a good one. A random variable is not random, and it is not a variable. It is a fixed rule, a function on $\Omega$. Only the outcome is random. Each time we roll the dice, chance chooses the outcome $\omega$, and the rule gives the number $X(\omega)$.

::: example ex:rvr-coins (Four coins)
Toss four coins. The sample space has the $2^4 = 16$ strings of four letters H and T, all equally likely. Let $X$ be the number of heads. Then $X(\mathrm{HHTH}) = 3$, $X(\mathrm{TTTT}) = 0$ and $X(\mathrm{HTHT}) = 2$. The random variable $Y$, the number of tails, has $Y(\omega) = 4 - X(\omega)$ for each outcome $\omega$.
:::

## Events from a random variable

A random variable gives new events. The event "$X = 2$" is the set of the outcomes $\omega$ with $X(\omega) = 2$:
$$ \{X = 2\} = \{\omega \in \Omega : X(\omega) = 2\}. $$
For the four coins, it is the set $\{\mathrm{HHTT}, \mathrm{HTHT}, \mathrm{HTTH}, \mathrm{THHT}, \mathrm{THTH}, \mathrm{TTHH}\}$. A string with 2 heads is a choice of 2 places from 4, so the set has $\binom{4}{2} = 6$ elements, and $P(X = 2) = \frac{6}{16} = \frac{3}{8}$.

In the same way, "$X \ge 3$" is the event $\{\omega : X(\omega) \ge 3\}$, and "$X$ is odd" is the event $\{\omega : X(\omega) \text{ is odd}\}$. We drop the braces in a probability, and write $P(X = 2)$ and $P(X \ge 3)$.

::: example ex:rvr-sum (The sum of two dice)
For the sum $S$ of two dice, the event $S = 9$ is $\{(3, 6), (4, 5), (5, 4), (6, 3)\}$, so $P(S = 9) = \frac{4}{36} = \frac{1}{9}$. The event $S \ge 11$ is $\{(5, 6), (6, 5), (6, 6)\}$, so $P(S \ge 11) = \frac{3}{36} = \frac{1}{12}$.
:::

## New random variables from old ones

Random variables on the same sample space can be added and multiplied, outcome by outcome. If $X$ and $Y$ are random variables on $\Omega$, then $X + Y$ is the random variable with the value $X(\omega) + Y(\omega)$ at $\omega$. In the same way, $3X$, $X - 2$, $X^2$ and $XY$ are random variables. For the dice, let $R(r, b) = r$ be the number on the red die and $B(r, b) = b$ the number on the blue die. Then $S = R + B$.

::: example ex:rvr-game (A game at the fair)
A stall at a fair charges 3 to play. The player rolls two dice and wins 10 if the sum is at least 10. Let $W$ be the win and $G$ the gain, the win minus the price. Then $W = 10$ on the 6 outcomes with a sum of 10, 11 or 12, and $W = 0$ on the other 30 outcomes. The gain is the random variable $G = W - 3$. It has the value 7 on 6 outcomes and the value $-3$ on 30 outcomes.
:::

::: pitfall pit:rvr-value (A value is not an outcome)
Pia says: "The sum of two dice has 11 values, from 2 to 12, so $P(S = 7) = \frac{1}{11}$." The 11 values are not equally likely. The value 7 comes from 6 of the 36 equally likely outcomes, and the value 2 only from $(1, 1)$. So $P(S = 7) = \frac{6}{36} = \frac{1}{6}$ and $P(S = 2) = \frac{1}{36}$. To find $P(X = x)$, go back to the outcomes, and add the probabilities of the outcomes that give the value $x$.
:::

::: check chk:rvr-numbers
1. Two dice are rolled, and $D$ is the difference of the two numbers, the larger minus the smaller. Find $D(2, 5)$, $D(4, 4)$ and $D(6, 1)$. Write the event $D = 4$ as a set of outcomes.
2. Three coins are tossed, and $X$ is the number of heads minus the number of tails. What values can $X$ take? Find $P(X = 1)$.
3. A bag has 3 red and 2 blue balls. Two balls are drawn without putting the first one back. Let $X$ be the number of red balls drawn. List the outcomes as ordered pairs of balls and find $P(X = 1)$.
4. In @ex:rvr-game, write $G$ as $aW + b$, and find $P(G > 0)$.
:::
