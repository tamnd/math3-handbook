---
title: "Several causes"
---

In the medical test, there were two causes for a positive result: the illness, or a mistake of the test on a healthy person. Often there are more than two causes. A faulty phone can come from one of three factories, and a car can be behind one of three doors. Bayes' rule works in the same way for any partition.

## The rule for a partition

::: theorem thm:bay-general (Bayes' rule for a partition)
Let $A_1, A_2, \dots, A_k$ be a partition of the sample space with $P(A_i) > 0$ for each $i$, and let $B$ be an event with $P(B) > 0$. Then for each $j$,
$$ P(A_j \mid B) = \frac{P(B \mid A_j) \cdot P(A_j)}{P(B \mid A_1) \cdot P(A_1) + P(B \mid A_2) \cdot P(A_2) + \dots + P(B \mid A_k) \cdot P(A_k)}. $$
:::

::: proof
By @thm:cnd-swap, $P(A_j \mid B) \cdot P(B) = P(B \mid A_j) \cdot P(A_j)$. By the law of total probability (@thm:cnd-total), $P(B)$ is the sum in the denominator. Divide by $P(B)$.
:::

The rule of @thm:bay-rule is the case $k = 2$, with the partition $A$ and $A^{c}$. In a tree, each $A_i$ is a branch of the first stage. The numerator is the path through $A_j$ to $B$, and the denominator is the sum of all the paths that end in $B$. The answers for $j = 1, \dots, k$ have the same denominator, so they add up to 1.

::: example ex:bay-phones (Three factories)
A shop sells phones from three factories. Factory 1 makes 50% of the phones, factory 2 makes 30%, and factory 3 makes 20%. The share of faulty phones is 1% for factory 1, 2% for factory 2 and 5% for factory 3. A customer brings back a faulty phone. Which factory is the most likely source?

The paths to "faulty" have the probabilities
$$ 0.5 \cdot 0.01 = 0.005, \qquad 0.3 \cdot 0.02 = 0.006, \qquad 0.2 \cdot 0.05 = 0.010, $$
with the sum $P(\text{faulty}) = 0.021$. So
$$ P(\text{factory } 1 \mid \text{faulty}) = \frac{5}{21}, \qquad P(\text{factory } 2 \mid \text{faulty}) = \frac{6}{21} = \frac{2}{7}, \qquad P(\text{factory } 3 \mid \text{faulty}) = \frac{10}{21}. $$
Factory 3 makes the fewest phones, but it is the most likely source of a faulty phone.
:::

## The three doors

A game show has three closed doors. A car is behind one door, and a goat is behind each of the other two. You choose door 1. The host knows where the car is. He always opens one of the two other doors with a goat behind it, and he chooses at random when both of them hide a goat. Say that he opens door 3. Then he offers you a change to door 2. Should you change?

Many people say that the two closed doors are now equally likely. Bayes' rule says otherwise.

::: example ex:bay-doors (Change the door)
Let $C_i$ be the event "the car is behind door $i$", with $P(C_i) = \frac{1}{3}$ for each $i$. Let $H$ be the event "the host opens door 3". The host's rule gives the tree of @fig:bay-doors:

- if the car is behind door 1, he chooses door 2 or door 3 at random, so $P(H \mid C_1) = \frac{1}{2}$;
- if the car is behind door 2, he must open door 3, so $P(H \mid C_2) = 1$;
- if the car is behind door 3, he cannot open it, so $P(H \mid C_3) = 0$.

The denominator of @thm:bay-general is $\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + 0 \cdot \frac{1}{3} = \frac{1}{2}$. So
$$ P(C_1 \mid H) = \frac{\frac{1}{6}}{\frac{1}{2}} = \frac{1}{3}, \qquad P(C_2 \mid H) = \frac{\frac{1}{3}}{\frac{1}{2}} = \frac{2}{3}. $$
If you change to door 2, you win the car with probability $\frac{2}{3}$. If you keep door 1, you win with probability $\frac{1}{3}$.
:::

::: figure fig:bay-doors {fig=s21-bay-doors width=0.8}
The tree of the three doors, after you choose door 1. The first stage puts the car behind door 1, 2 or 3, each with probability one third. The second stage is the door that the host opens. The two paths that end in "the host opens door 3" have the probabilities one sixth and one third, so the car is behind door 2 twice as often as behind door 1.
:::

A count gives the same answer. Play the game 600 times. The car is behind door 1 about 200 times, and the host opens door 3 in about 100 of these. The car is behind door 2 about 200 times, and the host opens door 3 in all of them. So among the about 300 games in which the host opens door 3, the car is behind door 2 in about 200.

::: pitfall pit:bay-host (The rule of the host matters)
The answer $\frac{2}{3}$ uses the rule of the host: he knows where the car is, and he always shows a goat. Suppose instead that a host who does not know opens door 2 or door 3 at random, and a goat happens to be behind it. Then $P(H \mid C_1) = \frac{1}{2}$ and $P(H \mid C_2) = \frac{1}{2}$, and now $P(C_1 \mid H) = P(C_2 \mid H) = \frac{1}{2}$. The same picture on the stage can mean different things. Before you use Bayes' rule, write down how the evidence was made.
:::

::: check chk:bay-causes
1. In @ex:bay-phones, a phone is not faulty. Find the probability that it comes from factory 3.
2. Three boxes hold coins. Box 1 has two gold coins, box 2 has one gold coin and one silver coin, and box 3 has two silver coins. You choose a box at random and take a coin at random from it. The coin is gold. Find the probability that the other coin in the box is gold too.
3. In the game of the three doors with four doors, you choose door 1, and the host, who knows, opens one of doors 2, 3 and 4 with a goat at random. Say that he opens door 4. Find $P(C_1 \mid H)$ and $P(C_2 \mid H)$.
:::
