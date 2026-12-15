---
title: "The law of total probability"
---

A factory has three machines that make bolts. Machine 1 makes half of the bolts, machine 2 makes 30% and machine 3 makes 20%. Of the bolts of machine 1, 2% are faulty. For machine 2 the share is 3%, and for machine 3 it is 5%. A bolt is taken at random from the day's production. What is the probability that it is faulty? We know the answer for each machine. This section puts the three answers together.

## Splitting the sample space

::: definition def:cnd-partition (Partition) {lean="none: the school name for a finite family of pairwise disjoint events whose union is the whole sample space"}
Events $B_1, B_2, \dots, B_k$ are a partition of the sample space when they are mutually exclusive and their union is $\Omega$. Then each outcome lies in exactly one of them.
:::

The three machines give a partition: each bolt comes from exactly one machine. An event $B$ and its complement $B^{c}$ always give a partition with $k = 2$.

::: theorem thm:cnd-total (The law of total probability)
Let $B_1, \dots, B_k$ be a partition of $\Omega$, with $P(B_i) > 0$ for each $i$. Then for each event $A$,
$$ P(A) = P(B_1) \cdot P(A \mid B_1) + P(B_2) \cdot P(A \mid B_2) + \dots + P(B_k) \cdot P(A \mid B_k). $$
:::

::: proof
Each outcome of $A$ lies in exactly one $B_i$. So $A$ is the union of the events $A \cap B_1, \dots, A \cap B_k$, and these are mutually exclusive, because the $B_i$ are. By the addition rule,
$$ P(A) = P(A \cap B_1) + \dots + P(A \cap B_k). $$
By the multiplication rule, $P(A \cap B_i) = P(B_i) \cdot P(A \mid B_i)$ for each $i$.
:::

This is the **law of total probability**. In words: the probability of $A$ is a weighted mean of its conditional probabilities, and the weights are the probabilities of the parts. When the parts are only $B$ and $B^{c}$, it reads
$$ P(A) = P(B) \cdot P(A \mid B) + P(B^{c}) \cdot P(A \mid B^{c}). $$

## The tree of the law

In a tree diagram, the parts $B_1, \dots, B_k$ are the branches of the first stage, and $A$ is a result of the second stage. Each product $P(B_i) \cdot P(A \mid B_i)$ is a path that ends in $A$. The law adds these paths.

::: example ex:cnd-bolts (Faulty bolts)
For the bolts of the opening, @fig:cnd-total shows the tree. The paths that end in "faulty" give
$$ P(\text{faulty}) = 0.5 \cdot 0.02 + 0.3 \cdot 0.03 + 0.2 \cdot 0.05 = 0.010 + 0.009 + 0.010 = 0.029. $$
So 2.9% of all bolts are faulty.
:::

::: figure fig:cnd-total {fig=s21-cnd-total width=0.8}
The tree of the bolts. The first stage is the machine, with the probabilities 0.5, 0.3 and 0.2. The second stage is "faulty" or "good", with the conditional probabilities of each machine. The three paths that end in "faulty" have the probabilities 0.010, 0.009 and 0.010, and their sum is 0.029.
:::

A count of bolts gives the same number, and it is a good check. Think of 1000 bolts. Machine 1 makes 500, and 2% of them, 10 bolts, are faulty. Machine 2 makes 300, with 9 faulty. Machine 3 makes 200, with 10 faulty. So 29 of the 1000 bolts are faulty.

::: example ex:cnd-two-bags (A bag chosen by a die)
Bag 1 has 3 red and 1 blue counter. Bag 2 has 1 red and 2 blue counters. Roll a die. On 1 or 2, take a counter from bag 1, and else from bag 2. Find the probability of a red counter.

The partition is "bag 1" and "bag 2", with the probabilities $\frac{1}{3}$ and $\frac{2}{3}$. So
$$ P(\text{red}) = \frac{1}{3} \cdot \frac{3}{4} + \frac{2}{3} \cdot \frac{1}{3} = \frac{1}{4} + \frac{2}{9} = \frac{17}{36} \approx 0.47. $$
The counters are not equally likely. A red counter of bag 2 is taken more often than a red counter of bag 1, so we cannot count the 7 counters.
:::

::: example ex:cnd-second-heart (The second card)
Two cards are drawn without replacement. Find the probability that the second card is a heart.

Split by the first card: a heart, or not a heart. Given a heart, 12 of the 51 cards left are hearts. Given another card, 13 of the 51 are hearts. So
$$ P(\text{second is a heart}) = \frac{13}{52} \cdot \frac{12}{51} + \frac{39}{52} \cdot \frac{13}{51} = \frac{156 + 507}{2652} = \frac{663}{2652} = \frac{1}{4}. $$
This is the same as for the first card, as @ex:eql-second-card found by symmetry.
:::

::: pitfall pit:cnd-plain-mean (A mean without weights)
The faulty shares of the three machines are 2%, 3% and 5%. Their plain mean is $\frac{2 + 3 + 5}{3} \approx 3.3\%$, but the right answer is 2.9%. The plain mean treats the three machines as if they made the same number of bolts. The law of total probability weights each share with the probability of its part. The plain mean is right only when the parts are equally likely.
:::

::: check chk:cnd-total
1. On 60% of the school days it is dry. The bus is late on 10% of the dry days and on 30% of the wet days. Find the probability that the bus is late on a given day.
2. A coin is tossed. On heads, a die is rolled, and on tails, two dice are rolled. Find the probability of at least one six.
3. In @ex:cnd-two-bags, change the rule: take from bag 1 on an even number. Find the probability of red.
4. In a class, 40% of the pupils are in the chess club. Of the club members, 75% like puzzles, and of the others, 50%. What share of the class likes puzzles?
:::
