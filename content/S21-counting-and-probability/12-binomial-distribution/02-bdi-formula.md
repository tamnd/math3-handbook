---
title: "The binomial formula"
---

In 4 rolls of a die, how likely are exactly 2 sixes? The sequence $SFFS$ has the probability $\frac{25}{1296}$, by @ex:bdi-sequence. But the two sixes can come in other places, and each place gives another sequence. To find the probability of 2 sixes, we count these sequences.

## Counting the sequences

A sequence of $n$ results with $k$ successes is fixed by the set of the $k$ places of the successes. So the number of such sequences is the number of subsets with $k$ elements of the $n$ places, which is the [[binomial-coefficient-school|binomial coefficient]] $\binom{n}{k}$ of @def:cmb-combination. @fig:bdi-sequences shows the 16 sequences for $n = 4$.

::: figure fig:bdi-sequences {fig=s21-bdi-sequences width=0.95}
The 16 sequences of 4 trials, in columns by the number $k$ of successes. The columns have $\binom{4}{k} = 1, 4, 6, 4, 1$ sequences. For a die with a six as the success, each sequence in column $k$ has the probability $\left(\frac{1}{6}\right)^k \left(\frac{5}{6}\right)^{4-k}$. The last row gives the total probability of each column.
:::

::: theorem thm:bdi-formula (The binomial formula)
Let $X$ be the number of successes in $n$ Bernoulli trials with the probability $p$ of success, and let $q = 1 - p$. Then for $k = 0, 1, \dots, n$,
$$ P(X = k) = \binom{n}{k} p^k q^{n-k}. $$
:::

::: proof
The event $X = k$ is the set of the sequences with $k$ successes. There are $\binom{n}{k}$ of them, and different sequences are different outcomes, so these events are mutually exclusive. By @thm:bdi-sequence each of them has the probability $p^k q^{n-k}$. Add the $\binom{n}{k}$ equal probabilities.
:::

::: definition def:bdi-binomial (Binomial distribution) {lean="none: the school form of PMF.binomial for n trials with the success probability p"}
The distribution of @thm:bdi-formula is the **binomial distribution** with the parameters $n$ and $p$. We write $\operatorname{Bin}(n, p)$ for it, and we say that $X$ has the distribution $\operatorname{Bin}(n, p)$.
:::

::: example ex:bdi-four (Sixes in four rolls)
Roll a die 4 times, and let $X$ be the number of sixes. Then $X$ has the distribution $\operatorname{Bin}(4, \frac{1}{6})$, and
$$ P(X = k) = \binom{4}{k} \frac{5^{4-k}}{6^4} = \binom{4}{k} \frac{5^{4-k}}{1296}. $$

| $k$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $P(X = k)$ | $\frac{625}{1296}$ | $\frac{500}{1296}$ | $\frac{150}{1296}$ | $\frac{20}{1296}$ | $\frac{1}{1296}$ |

The numerators add up to $625 + 500 + 150 + 20 + 1 = 1296$. Two sixes come with the probability $\frac{150}{1296} \approx 0.116$, six times the probability of the one sequence $SFFS$.
:::

::: example ex:bdi-free-throws (The opening question)
For 10 free throws with $p = 0.7$,
$$ P(X = 7) = \binom{10}{7} (0.7)^7 (0.3)^3 = 120 \cdot 0.0823543 \cdot 0.027 \approx 0.267. $$
The player makes at least 8 throws with the probability $P(X = 8) + P(X = 9) + P(X = 10) \approx 0.233 + 0.121 + 0.028 = 0.383$.
:::

## The probabilities add up to 1

The name of the distribution comes from the binomial theorem of Chapter 5. The numbers $P(X = k)$ are the terms of the expansion of $(q + p)^n$.

::: theorem thm:bdi-sum-one (The total is 1)
For every $n \ge 1$ and every $p$ with $0 \le p \le 1$,
$$ \sum_{k=0}^{n} \binom{n}{k} p^k q^{n-k} = 1. $$
:::

::: proof
Put $a = q$ and $b = p$ in @thm:bnt-binomial:
$$ \sum_{k=0}^{n} \binom{n}{k} q^{n-k} p^k = (q + p)^n = 1^n = 1. $$
:::

For $p = \frac{1}{2}$ each term is $\binom{n}{k} \frac{1}{2^n}$, and the theorem says again that row $n$ of Pascal's triangle adds up to $2^n$, as in @prop:bnt-row-sum.

## At least and at most

Many questions ask for at least or at most $k$ successes. Add the terms of the formula, or use the rule of the complement when the other side has fewer terms.

::: example ex:bdi-pepys (Six, twelve and eighteen dice)
Which is most likely: at least one six with 6 dice, at least two sixes with 12 dice, or at least three sixes with 18 dice? In each case the mean number of sixes is the number asked for. With 6 dice,
$$ P(X \ge 1) = 1 - \left(\frac{5}{6}\right)^6 \approx 0.665. $$
With 12 dice, the complement is 0 or 1 six:
$$ P(X \ge 2) = 1 - \left(\frac{5}{6}\right)^{12} - 12 \cdot \frac{1}{6} \left(\frac{5}{6}\right)^{11} \approx 1 - 0.112 - 0.269 = 0.619. $$
With 18 dice the same work with three terms gives about 0.597. So the first bet is the best. Samuel Pepys asked Isaac Newton this question, and Newton gave this answer [@mosteller1965].
:::

::: pitfall pit:bdi-coefficient (The forgotten coefficient)
The probability of 2 sixes in 4 rolls is not $\left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^2 = \frac{25}{1296}$. That number is the probability of one sequence, such as $SSFF$. The event "2 sixes" has $\binom{4}{2} = 6$ sequences, so its probability is $\frac{150}{1296}$. Before you use $p^k q^{n-k}$, ask whether the places of the successes are fixed.
:::

::: check chk:bdi-formula
1. Five coins are tossed. Find the probability of exactly 3 heads, and of at least 1 head.
2. A test has 8 questions, and a student knows each answer with the probability 0.9, independently. Find the probability that she knows all 8 answers, and that she knows at least 7 of them.
3. Make the table of $\operatorname{Bin}(3, 0.4)$, and check that the probabilities add up to 1.
4. Expand $(q + p)^3$, and show that its four terms are the four probabilities of $\operatorname{Bin}(3, p)$.
:::
