---
title: Conditional probability and Bayes's rule
---

A piece of information changes the probabilities. If you know that the sum of two dice is at least 10, then a 6 on the red die becomes more likely. Conditional probability makes this precise: we keep only the outcomes that agree with the information, and we scale their weights so that they add up to 1 again.

## Conditioning on an event

::: definition def:conditional-probability-finite (Conditional probability)
Let $B$ be an event with $\mathbb{P}(B) > 0$. The **conditional probability** of an event $A$ given $B$ is
$$ \mathbb{P}(A \mid B) = \frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)} . $$
:::

::: lean def:conditional-probability-finite
:::

In the uniform space this is a ratio of counts, $\mathbb{P}(A \mid B) = \lvert A \cap B \rvert / \lvert B \rvert$: the outcomes of $B$ form a new uniform space, and we count the outcomes of $A$ in it. For two dice, the event $B$ "the sum is at least 10" has the 6 outcomes $(4, 6), (5, 5), (6, 4), (5, 6), (6, 5), (6, 6)$. Three of them have a 6 on the red die, so the conditional probability of a red 6 is $3/6 = 1/2$, against $1/6$ without the information.

The function $A \mapsto \mathbb{P}(A \mid B)$ is again a probability on $\Omega$: it gives each outcome $\omega \in B$ the weight $p(\omega) / \mathbb{P}(B)$ and each other outcome the weight 0. So the rules of @prop:dp-rules hold for it.

Multiply the definition by $\mathbb{P}(B)$ and you get the multiplication rule $\mathbb{P}(A \cap B) = \mathbb{P}(B) \, \mathbb{P}(A \mid B)$. It computes the probability of two events in a row: the first event, and then the second given the first. A probability tree, as in @fig:conditional-tree, draws this rule.

::: figure fig:conditional-tree {fig=d1-conditional-tree width=0.85}
A probability tree for two draws without replacement from an urn with 3 red and 2 blue balls. Each edge carries a conditional probability given the path above it. The probability of a leaf is the product along its path, and the four leaves add up to 1. The second ball is red on the two marked leaves, with the total $6/20 + 6/20 = 3/5$.
:::

## The law of total probability

A partition of $\Omega$ into events $B_1, \dots, B_k$ splits each event $A$ into the disjoint pieces $A \cap B_i$. With the multiplication rule this gives the second main rule.

::: theorem thm:total-probability-finite (The law of total probability)
Let $B_1, \dots, B_k$ be events that are pairwise disjoint, with union $\Omega$ and $\mathbb{P}(B_i) > 0$ for each $i$. Then for each event $A$,
$$ \mathbb{P}(A) = \sum_{i=1}^{k} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i) . $$ {#eq:dp-total}
:::

::: proof
The sets $A \cap B_1, \dots, A \cap B_k$ are pairwise disjoint, and their union is $A \cap \Omega = A$. By part 2 of @prop:dp-rules and induction on $k$, $\mathbb{P}(A) = \sum_i \mathbb{P}(A \cap B_i)$. By the multiplication rule each term is $\mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$.
:::

::: lean thm:total-probability-finite
:::

In @fig:conditional-tree the partition is by the color of the first ball. The second ball is red with the probability $\mathbb{P}(\text{red}_2) = \frac{2}{4} \cdot \frac{3}{5} + \frac{3}{4} \cdot \frac{2}{5} = \frac{3}{5}$, the same as for the first ball. By symmetry this is no accident: each order of the five balls is equally likely, and the second place is as good as the first.

## Bayes's rule

Often we know $\mathbb{P}(A \mid B)$ and we want $\mathbb{P}(B \mid A)$. A test for an illness is checked on ill people, but a patient with a positive result wants to know whether she is ill. The two conditional probabilities are linked by Bayes's rule.

::: theorem thm:bayes-finite (Bayes's rule)
Let $B_1, \dots, B_k$ be as in @thm:total-probability-finite, and let $A$ be an event with $\mathbb{P}(A) > 0$. Then for each $j$,
$$ \mathbb{P}(B_j \mid A) = \frac{\mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)}{\sum_{i=1}^{k} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)} . $$
:::

::: proof
By the definition and the multiplication rule, $\mathbb{P}(B_j \mid A) = \mathbb{P}(A \cap B_j) / \mathbb{P}(A) = \mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j) / \mathbb{P}(A)$. Replace $\mathbb{P}(A)$ by the sum @eq:dp-total.
:::

::: lean thm:bayes-finite
:::

::: example ex:dp-test (A medical test)
An illness affects 1 percent of a population. A test is positive for 95 percent of the ill and for 5 percent of the healthy. A person tests positive. Let $I$ be the event "ill" and $T$ the event "positive". Then
$$ \mathbb{P}(I \mid T) = \frac{0.95 \cdot 0.01}{0.95 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.0095}{0.059} \approx 0.161 . $$
So a positive result means the illness with a probability of only about 16 percent. @fig:bayes-test shows why with counts: of 10000 people, 100 are ill and 95 of them test positive, but 495 of the 9900 healthy people test positive too.
:::

::: figure fig:bayes-test {fig=d1-bayes-test width=0.8}
The test of @ex:dp-test on 10000 people, as a table of counts. The column "positive" has $95 + 495 = 590$ people, and only 95 of them are ill, so $\mathbb{P}(I \mid T) = 95/590 \approx 0.161$.
:::

::: pitfall pit:dp-inverse (The two conditional probabilities)
$\mathbb{P}(T \mid I) = 0.95$ and $\mathbb{P}(I \mid T) \approx 0.16$ are different numbers. When an illness is rare, most positive results come from the many healthy people, even if the test is good. Do not swap the event and the condition.
:::

## The Monty Hall problem

A game show has three doors. A car is behind one of them, and a goat is behind each of the other two. You choose a door. The host, who knows where the car is, opens another door with a goat, and offers you the chance to switch to the third door. Should you switch? @fig:monty-hall draws the game as a tree.

::: figure fig:monty-hall {fig=d1-monty-hall width=0.9}
The Monty Hall game when you first choose door 1. The tree splits by the place of the car, then by the door that the host opens. Switching wins on the leaves where the car is behind door 2 or door 3, with the total probability $2/3$. Staying wins only when the car is behind door 1.
:::

Say that you choose door 1, and model the game as in @fig:monty-hall. The car is behind each door with the probability $1/3$. If it is behind door 1, the host opens door 2 or door 3 with the probability $1/2$ each. If it is behind door 2 or door 3, the host must open the other goat door. Switching wins exactly when your first door hides a goat, which has the probability $2/3$. Bayes's rule gives the same answer: given that the host opens door 3, the car is behind door 2 with the probability
$$ \frac{1 \cdot \frac{1}{3}}{\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + 0 \cdot \frac{1}{3}} = \frac{2}{3} . $$
The answer depends on the rules of the host. If the host opened a door at random and it happened to show a goat, switching would win with the probability $1/2$ only (@exr:dp-monty-random).

::: check chk:dp-conditional
1. Two dice are rolled and the sum is 8. What is the probability that both dice show 4?
2. In @fig:conditional-tree, find the probability that the first ball was red given that the second ball is red.
3. In @ex:dp-test, change the share of the ill to 10 percent. What is $\mathbb{P}(I \mid T)$ now?
:::
