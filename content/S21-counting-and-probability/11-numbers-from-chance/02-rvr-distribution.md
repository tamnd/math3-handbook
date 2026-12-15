---
title: "The table of a random variable"
---

For many questions, we do not need to know which outcome happened. We only need to know how likely each value of the random variable is. These probabilities fit in a short table.

## The distribution

::: definition def:rvr-distribution (Probability distribution) {lean="none: the school form of the law of a random variable with finitely many values, PMF.map in Mathlib"}
Let $X$ be a random variable with the different values $x_1, x_2, \dots, x_k$. The **probability distribution** of $X$ is the list of the values together with their probabilities $P(X = x_1), P(X = x_2), \dots, P(X = x_k)$.
:::

We often write the distribution as a table with two rows, or draw it as a bar chart with a bar of height $P(X = x)$ over each value $x$. For the four coins of @ex:rvr-coins, the number $X$ of heads takes the value $k$ on $\binom{4}{k}$ of the 16 outcomes:

| $x$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $P(X = x)$ | $\frac{1}{16}$ | $\frac{4}{16}$ | $\frac{6}{16}$ | $\frac{4}{16}$ | $\frac{1}{16}$ |

The numerators 1, 4, 6, 4 and 1 are row 4 of Pascal's triangle.

::: example ex:rvr-dice-table (The sum of two dice)
The sum $S$ of two dice takes the values 2 to 12. The value $s$ comes from the outcomes $(r, s - r)$ with both numbers from 1 to 6. For $s \le 7$ there are $s - 1$ of them, and for $s \ge 7$ there are $13 - s$. So
$$ P(S = s) = \frac{6 - |s - 7|}{36} \quad \text{for } s = 2, 3, \dots, 12. $$
@fig:rvr-dice shows the bars. They rise from $\frac{1}{36}$ to $\frac{6}{36}$ at $s = 7$ and fall again.
:::

::: figure fig:rvr-dice {fig=s21-rvr-dice width=0.8}
The distribution of the sum of two dice. The bars have the heights $\frac{1}{36}, \frac{2}{36}, \dots, \frac{6}{36}, \dots, \frac{1}{36}$, and the chart is symmetric about the sum 7.
:::

::: theorem thm:rvr-sum-one (The probabilities add up to 1)
Let $X$ be a random variable with the different values $x_1, \dots, x_k$. Then each $P(X = x_i)$ is at least 0, and
$$ P(X = x_1) + P(X = x_2) + \dots + P(X = x_k) = 1. $$
:::

::: proof
Each outcome $\omega$ gives exactly one value $X(\omega)$, so it is in exactly one of the events $\{X = x_1\}, \dots, \{X = x_k\}$. So these events are mutually exclusive, and their union is $\Omega$. By the addition rule (@thm:eql-model-rules), the sum of their probabilities is $P(\Omega) = 1$. Each probability is at least 0 by the same theorem.
:::

The theorem gives a check for each table: the probabilities must add up to 1. It also lets us find one missing probability from the others.

::: example ex:rvr-aces (Aces in two cards)
Two cards are dealt from a shuffled deck of 52. Let $A$ be the number of aces. There are $\binom{52}{2} = 1326$ equally likely pairs of cards. A pair with no ace is a choice of 2 cards from the 48 other cards, so there are $\binom{48}{2} = 1128$ such pairs. A pair with two aces is a choice of 2 aces from 4, in $\binom{4}{2} = 6$ ways. A pair with one ace has $4 \cdot 48 = 192$ choices. So

| $a$ | 0 | 1 | 2 |
| --- | --- | --- | --- |
| $P(A = a)$ | $\frac{1128}{1326}$ | $\frac{192}{1326}$ | $\frac{6}{1326}$ |

The check: $1128 + 192 + 6 = 1326$.
:::

## Probabilities from the distribution

The probability of an event such as $X \ge 3$ or "$X$ is even" is the sum of the probabilities of the values that make the event happen. For the four coins, $P(X \ge 3) = \frac{4}{16} + \frac{1}{16} = \frac{5}{16}$ and $P(X \text{ is even}) = \frac{1 + 6 + 1}{16} = \frac{1}{2}$. For the sum of two dice, $P(S \le 4) = \frac{1 + 2 + 3}{36} = \frac{1}{6}$.

::: example ex:rvr-max (The larger number)
For two dice, let $M$ be the larger of the two numbers, with $M(r, r) = r$. The event $M \le m$ says that both numbers are at most $m$, so it has $m^2$ outcomes. The event $M = m$ is the event $M \le m$ without the event $M \le m - 1$. So
$$ P(M = m) = \frac{m^2 - (m - 1)^2}{36} = \frac{2m - 1}{36} \quad \text{for } m = 1, \dots, 6. $$
The probabilities are $\frac{1}{36}, \frac{3}{36}, \frac{5}{36}, \frac{7}{36}, \frac{9}{36}$ and $\frac{11}{36}$, and the numerators add up to $36$.
:::

::: pitfall pit:rvr-same (The same table, different random variables)
For the four coins, the number $X$ of heads and the number $Y = 4 - X$ of tails have the same table: both take each value $k$ with the probability $\binom{4}{k}/16$. But $X$ and $Y$ are different random variables. At the outcome HHHH, $X = 4$ and $Y = 0$. A distribution tells how likely each value is. It does not tell which outcome gives which value, and it does not tell how two random variables are linked.
:::

::: check chk:rvr-distribution
1. A die is rolled twice, and $N$ is the number of sixes. Make the table of the distribution of $N$, and check that the probabilities add up to 1.
2. A random variable $X$ takes the values 1, 2, 3 and 4 with the probabilities 0.1, 0.3, 0.4 and $p$. Find $p$ and $P(X \ge 2)$.
3. Use the table of @ex:rvr-dice-table to find $P(S \text{ is a prime number})$.
4. For two dice, let $L$ be the smaller of the two numbers. Find $P(L \ge m)$, and then $P(L = m)$, for $m = 1, \dots, 6$.
:::
