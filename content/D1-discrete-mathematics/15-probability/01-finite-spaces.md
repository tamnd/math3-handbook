---
title: Finite probability spaces
---

A random experiment has a set of possible results, and a probability tells how likely each result is. In this chapter the set of results is finite. Then a probability is a list of weights that add up to 1, and every question about it becomes a finite sum.

## Outcomes and events

We roll two dice, one red and one blue. A result of the experiment is a pair $(r, b)$ with $r, b \in \{1, \dots, 6\}$, so there are 36 possible results, as @fig:sample-space-dice shows. For fair dice each pair has the probability $1/36$.

::: definition def:finite-probability-space (Finite probability space)
A **finite probability space** is a finite nonempty set $\Omega$ together with a function $p \colon \Omega \to \mathbb{R}$ such that $p(\omega) \ge 0$ for each $\omega \in \Omega$ and

$$ \sum_{\omega \in \Omega} p(\omega) = 1 . $$

The elements of $\Omega$ are the outcomes, $\Omega$ is the sample space, and $p(\omega)$ is the weight of the outcome $\omega$.
:::

::: lean def:finite-probability-space
:::

::: definition def:event (Event)
An **event** is a subset $A \subseteq \Omega$. Its probability is the sum of the weights of its outcomes:

$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
:::

::: lean def:event
:::

The event $A$ happens when the outcome of the experiment lies in $A$. In @fig:sample-space-dice the event "the sum is 7" is the set $\{(1, 6), (2, 5), \dots, (6, 1)\}$ of six outcomes, so its probability is $6/36 = 1/6$. A single outcome $\omega$ gives the event $\{\omega\}$ with $\mathbb{P}(\{\omega\}) = p(\omega)$.

The language of events is the language of sets. "$A$ or $B$" is the union $A \cup B$, "$A$ and $B$" is the intersection $A \cap B$, and "not $A$" is the complement $A^c = \Omega \setminus A$. Two events are disjoint, or exclusive, when $A \cap B = \emptyset$, so that they cannot happen together.

## The uniform space

When all outcomes have the same weight, the weight is $1/\lvert \Omega \rvert$, and the probability of an event is a ratio of two sizes:

$$ \mathbb{P}(A) = \frac{\lvert A \rvert}{\lvert \Omega \rvert} . $$ {#eq:dp-uniform}

This is the uniform space on $\Omega$. Here a probability is a count, and the tools of Chapters 1 to 5 compute it.

::: example ex:dp-counting (Probabilities by counting)
1. A fair coin is tossed 10 times. The outcomes are the $2^{10}$ words of length 10 over $\{H, T\}$, all with the same weight. Exactly 5 heads occur in $\binom{10}{5} = 252$ of them, by @thm:count-subsets, so the probability is $252/1024 \approx 0.246$.
2. A hand of 5 cards is dealt from a deck of 52. The outcomes are the $\binom{52}{5} = 2\,598\,960$ hands. A flush, five cards of one suit, can be chosen in $4 \binom{13}{5} = 5148$ ways, so its probability is about $0.00198$.
3. The 8 people of a club sit at random in a row. The probability that two given people sit side by side is $2 \cdot 7! / 8! = 1/4$: glue the two into one block, which gives $7!$ orders of 7 blocks, and the pair has 2 inner orders.
:::

::: pitfall pit:dp-not-uniform (Outcomes that are not equally likely)
The sum of two dice takes the 11 values $2, \dots, 12$, but these values are not equally likely: the sum 2 comes from one outcome and the sum 7 from six. Before you divide two counts, check that you count outcomes of a uniform space. Here the uniform space is the 36 pairs of @fig:sample-space-dice, not the 11 sums.
:::

## The rules of probability

All rules for probabilities in a finite space follow from the fact that a sum over a union of two disjoint sets splits into two sums.

::: proposition prop:dp-rules (The rules for events)
Let $A$ and $B$ be events in a finite probability space.

1. $\mathbb{P}(\emptyset) = 0$, $\mathbb{P}(\Omega) = 1$ and $0 \le \mathbb{P}(A) \le 1$.
2. If $A$ and $B$ are disjoint, then $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$.
3. $\mathbb{P}(A^c) = 1 - \mathbb{P}(A)$.
4. If $A \subseteq B$, then $\mathbb{P}(A) \le \mathbb{P}(B)$.
5. $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$.
6. The union bound: $\mathbb{P}(A_1 \cup \dots \cup A_k) \le \mathbb{P}(A_1) + \dots + \mathbb{P}(A_k)$ for all events $A_1, \dots, A_k$.
:::

::: proof
Part 1: the empty sum is 0, the sum over $\Omega$ is 1 by @def:finite-probability-space, and a sum of nonnegative weights over $A \subseteq \Omega$ lies between 0 and the sum over $\Omega$. Part 2: when $A \cap B = \emptyset$, each outcome of $A \cup B$ lies in exactly one of $A$ and $B$, so the sum over $A \cup B$ splits into the sum over $A$ and the sum over $B$. Part 3 is part 2 for $A$ and $A^c$, whose union is $\Omega$. Part 4: $B$ is the disjoint union of $A$ and $B \setminus A$, and $\mathbb{P}(B \setminus A) \ge 0$.

Part 5: $A \cup B$ is the disjoint union of $A$ and $B \setminus A$, and $B$ is the disjoint union of $A \cap B$ and $B \setminus A$. By part 2, $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B \setminus A)$ and $\mathbb{P}(B) = \mathbb{P}(A \cap B) + \mathbb{P}(B \setminus A)$. Subtract the second equation from the first. Part 6 follows from part 5 by induction on $k$, since $\mathbb{P}(A \cap B) \ge 0$.
:::

::: lean prop:dp-rules
:::

Part 5 is the probability form of @prop:ie-two-sets, and the full inclusion and exclusion formula of @thm:inclusion-exclusion holds for probabilities with the same proof. The union bound looks weak, but Section 7 shows that it can prove that an object exists.

::: example ex:dp-complement (The complement)
What is the probability of at least one 6 in four rolls of a die? The complement, no 6 at all, has $5^4$ of the $6^4$ equally likely outcomes. So the answer is $1 - (5/6)^4 \approx 0.518$. A count of the outcomes with at least one 6 would need inclusion and exclusion; the complement avoids it.
:::

::: check chk:dp-spaces
1. Two dice are rolled. Find the probability that the two numbers differ, and the probability that the sum is at most 4.
2. A space has $\Omega = \{a, b, c\}$ with $p(a) = 1/2$ and $p(b) = 1/3$. What is $p(c)$, and what is $\mathbb{P}(\{a, c\})$?
3. Events $A$ and $B$ have $\mathbb{P}(A) = 0.6$ and $\mathbb{P}(B) = 0.7$. Show that $\mathbb{P}(A \cap B) \ge 0.3$.
:::
