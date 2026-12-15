---
title: Exercises
---

::: exercise exr:rvr-diff {level=1}
Two dice are rolled, and $D$ is the larger number minus the smaller number, with $D = 0$ for a double. Make the table of the distribution of $D$, and find $E(D)$.
:::

::: exercise exr:rvr-missing {level=1}
A random variable $X$ takes the values 0, 1, 2 and 3 with the probabilities 0.1, 0.3, $p$ and 0.2. Find $p$, $P(X \ge 2)$, $E(X)$, $\operatorname{Var}(X)$ and the standard deviation of $X$.
:::

::: exercise exr:rvr-spinner {level=1}
A spinner has three parts. It stops on part 1 with the probability $\frac{1}{2}$ and pays 1, on part 2 with the probability $\frac{1}{3}$ and pays 3, and on part 3 with the probability $\frac{1}{6}$ and pays 12. Find the expected win. A game costs 4. Find the expected gain of a player per game.
:::

::: exercise exr:rvr-scale {level=1}
A random variable $X$ has $E(X) = 4$ and $\operatorname{Var}(X) = 9$. Find $E(3X - 2)$, $\operatorname{Var}(3X - 2)$, the standard deviation of $3X - 2$, and $E(X^2)$.
:::

::: exercise exr:rvr-four-faces {level=1}
A die with four faces shows 1, 2, 3 or 4, each with the probability $\frac{1}{4}$. Find the mean, the variance and the standard deviation of the number that it shows.
:::

::: exercise exr:rvr-red {level=1}
A bag has 3 red and 2 blue balls. Two balls are drawn without putting the first one back, and $X$ is the number of red balls drawn. Make the table of the distribution of $X$ and find $E(X)$. Then find $E(X)$ again with two indicator variables.
:::

::: exercise exr:rvr-max-var {level=2}
Find the variance and the standard deviation of the larger number $M$ of two dice. Use @ex:rvr-max and @ex:rvr-max-mean.
:::

::: exercise exr:rvr-insurance {level=2}
A company sells a policy for 50. With the probability 0.02 it pays 2000 to the holder, and otherwise it pays nothing. Find the mean and the standard deviation of the profit of the company on one policy. The company sells 1000 such policies, and the payments are independent. Find the mean and the standard deviation of the total profit.
:::

::: exercise exr:rvr-same-mean {level=2}
Game A pays 10 with the probability $\frac{1}{2}$. Game B pays 100 with the probability $\frac{1}{20}$. Otherwise each game pays nothing. Show that the two games have the same expected win, and compare their standard deviations.
:::

::: exercise exr:rvr-heads-pairs {level=2}
A coin is tossed 10 times. Find the expected number of places where a head follows a head. For example, HHHTH has two such places.
:::

::: exercise exr:rvr-birthday {level=2}
A class has 23 pupils, and each birthday is one of 365 equally likely days, independent of the others. Find the expected number of pairs of pupils who have the same birthday. Compare the answer with @thm:eql-birthday.
:::

::: exercise exr:rvr-bridge {level=2}
A hand of 13 cards is dealt from a deck of 52. Find the expected number of aces, of hearts, and of picture cards (jacks, queens and kings) in the hand.
:::

::: exercise exr:rvr-boxes {level=2}
Five balls are thrown into 5 boxes, each ball into a random box, independent of the others. Find the expected number of empty boxes.
:::

::: exercise exr:rvr-own-var {level=3}
In @ex:rvr-own-cards, show that $\operatorname{Var}(X) = 1$ for each $n \ge 2$. Check the answer for $n = 5$ with the numbers 44, 45, 20, 10, 0 and 1.
:::

::: exercise exr:rvr-best-guess {level=3}
Let $X$ be a random variable and $c$ a number. Prove that
$$ E\big((X - c)^2\big) = \operatorname{Var}(X) + \big(E(X) - c\big)^2. $$
Which number $c$ makes the mean squared distance of $X$ from $c$ smallest?
:::

::: exercise exr:rvr-two-indicators {level=3}
Let $A$ and $B$ be events with $P(A) = p$ and $P(B) = q$. Prove that
$$ \operatorname{Var}(I_A + I_B) = p(1 - p) + q(1 - q) + 2\big(P(A \cap B) - pq\big). $$
Check the rule for one coin, with $A$ the event "heads" and $B$ the event "tails".
:::

::: exercise exr:rvr-records {level=4}
The numbers $1, 2, \dots, n$ are put in a row in a random order. A number is a record if it is larger than all the numbers before it in the row. The first number is always a record. Prove that the expected number of records is $1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$. Check the rule for $n = 3$ with a list of the 6 orders.
:::

::: exercise exr:rvr-chebyshev {level=4}
(a) Let $X$ be a random variable with no negative values, and let $a > 0$. Prove that $P(X \ge a) \le \frac{E(X)}{a}$.

(b) Let $X$ have the standard deviation $\sigma > 0$, and let $k > 0$. Use (a) for the random variable $\big(X - E(X)\big)^2$ to prove that
$$ P\big(|X - E(X)| \ge k\sigma\big) \le \frac{1}{k^2}. $$

(c) For the sum $S$ of two dice, compare the two sides of (b) for $k = 2$.
:::

## Talk about it

1. Why is the name "random variable" a strange one? Find a better name, and explain your choice.
2. The expected number of pupils with their own card is 1 for every class size. The probability that exactly one pupil gets their own card is less than $\frac{1}{2}$. How can both statements be true?
3. Two investments have the same expected gain, but one has a much larger standard deviation. Which would you choose for money that you need next year? For money that you need in 40 years?
4. Project. Number 10 cards from 1 to 10. Shuffle them, deal them in a row, and count the cards in their own places. Do this 50 times, or share the work in a class. Find the mean and the standard deviation of your 50 counts, and compare them with the values 1 and 1 of @ex:rvr-own-cards and @exr:rvr-own-var.
