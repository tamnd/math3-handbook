---
title: "Trials with two results"
---

Toss a coin, and ask for heads. Roll a die, and ask for a six. Test a light bulb from a factory, and ask whether it works. Each of these experiments has many details, but we watch only one question with the answer yes or no. In this section we give such an experiment a name, repeat it, and find the probability of each sequence of answers.

## Bernoulli trials

::: definition def:bdi-trial (Bernoulli trial) {lean="none: the school name for one draw from PMF.bernoulli; Mathlib has the distribution, not a separate notion of a trial"}
A **Bernoulli trial** is an experiment with two results, called success and failure. The probability of success is a number $p$ with $0 \le p \le 1$, and the probability of failure is $q = 1 - p$.
:::

The words success and failure are only names. In a test of light bulbs, a broken bulb can be the success, because it is the result that we count. For a coin and the result heads, $p = \frac{1}{2}$. For a die and the result six, $p = \frac{1}{6}$ and $q = \frac{5}{6}$. For the player of the opening question, $p = 0.7$ and $q = 0.3$.

We repeat a Bernoulli trial $n$ times, and we ask three things of the repetitions:

1. the number $n$ of trials is fixed before the start;
2. each trial has the same probability $p$ of success;
3. the trials are independent: the result of one trial does not change the probabilities of the results of the others.

In Chapter 9, [[independent-trials>|independent trials]] are trials in which the probability of each sequence of results is the product of the probabilities of the single results. Trials with the three properties are called Bernoulli trials, after Jacob Bernoulli, whose book of 1713 studied them [@bernoulli1713]. A result of $n$ trials is a sequence such as $SFFS$, with an $S$ for each success and an $F$ for each failure. There are $2^n$ such sequences, by the multiplication principle.

::: example ex:bdi-which (Bernoulli trials or not)
(a) Ten coins are tossed, and heads is the success. These are 10 Bernoulli trials with $p = \frac{1}{2}$.

(b) Three cards are drawn from a deck, and each card is put back and the deck is shuffled before the next draw. A heart is the success. These are 3 Bernoulli trials with $p = \frac{1}{4}$.

(c) Three cards are drawn without putting them back. Now the trials are not independent. If the first card is a heart, the second card is a heart with the probability $\frac{12}{51}$, not $\frac{13}{51}$.

(d) A die is rolled until the first six comes. Here the number of trials is not fixed, so these are not $n$ Bernoulli trials for a fixed $n$.
:::

## The probability of one sequence

::: theorem thm:bdi-sequence (One sequence of results)
In $n$ Bernoulli trials with the probability $p$ of success, each sequence of results with $k$ successes and $n - k$ failures has the probability
$$ p^k q^{n-k}, \qquad q = 1 - p. $$
:::

::: proof
The trials are independent, so the probability of the sequence is the product of the probabilities of its $n$ results. The product has a factor $p$ for each $S$ and a factor $q$ for each $F$. So it is $p^k q^{n-k}$, in any order of the factors.
:::

The probability depends only on the number of successes, not on their places. Each sequence with $k$ successes has the same probability.

::: example ex:bdi-sequence (Two sixes in four rolls)
Roll a die 4 times, with a six as the success. The sequence $SFFS$ is the result "six, no six, no six, six". Its probability is
$$ \frac{1}{6} \cdot \frac{5}{6} \cdot \frac{5}{6} \cdot \frac{1}{6} = \left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^2 = \frac{25}{1296}. $$
The sequences $SSFF$ and $FSFS$ have the same probability $\frac{25}{1296}$.
:::

::: example ex:bdi-all (All and none)
The player of the opening question makes all 10 free throws with the probability $0.7^{10} \approx 0.028$. She misses all 10 with the probability $0.3^{10} \approx 0.000006$. By the rule of the complement, she makes at least one throw with the probability $1 - 0.3^{10} \approx 0.999994$.
:::

::: pitfall pit:bdi-not-back (Draws that change the bag)
Draws from a bag are Bernoulli trials only if each ball is put back before the next draw. Without putting the ball back, the probability of success changes from draw to draw, as in part (c) of @ex:bdi-which. For a large population and a small sample, the change is small. Polls of 1000 people from a country use this fact. But for a small bag, the change matters.
:::

::: check chk:bdi-trials
1. Which are Bernoulli trials? (a) 20 people are asked whether they are left-handed, each picked at random from a large town. (b) Two dice are rolled 5 times, and a double is the success. (c) The 4 aces are taken from a deck one by one, and an ace of hearts is the success.
2. A coin is tossed 6 times. Find the probability of the sequence $HHTHTT$, and of the sequence $HHHHHH$.
3. A die is rolled 3 times. Find the probability that the first two rolls are sixes and the third roll is not a six.
4. In 5 Bernoulli trials with $p = 0.2$, find the probability of the sequence $SFSFF$. How many sequences have the same probability?
:::
