---
title: Conditional probability
---

Throw two fair dice, one red and one blue. The sample space is the set of 36 pairs $(r, b)$ with $r, b \in \{1, \dots, 6\}$, and each pair has probability $1/36$. Let $A$ be the event "the red die shows 6". Then $\mathbb{P}(A) = 6/36 = 1/6$.

Now a friend looks at the dice and tells you one fact: the sum is at least 10. Call this event $B$. It has six outcomes: $(4, 6)$, $(5, 5)$, $(6, 4)$, $(5, 6)$, $(6, 5)$ and $(6, 6)$. The outcomes outside $B$ are no longer possible, and the six outcomes in $B$ are still equally likely. Three of them have a red 6. So with the new knowledge, the chance of a red 6 is $3/6 = 1/2$, three times what it was.

@fig:cp-conditioning-zoom shows what happened. We threw away the outcomes outside $B$, and we scaled up the probabilities inside $B$ so that they add up to 1 again. The probability of $A$ in the new picture is the share of $B$ that $A$ covers: $\mathbb{P}(A \cap B)/\mathbb{P}(B) = (3/36)/(6/36) = 1/2$.

::: figure fig:cp-conditioning-zoom {fig=p1-conditioning-zoom width=1}
Conditioning as a zoom. (a) The 36 outcomes of two dice, with the event $B$ (sum at least 10) shaded and the event $A$ (red die 6) outlined. (b) Only $B$ is left, and each of its six outcomes has probability $1/6$. The three outcomes of $A \cap B$ have probability $1/2$.
:::

::: definition def:conditional-probability (Conditional probability)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space and let $B$ be an event with $\mathbb{P}(B) > 0$. For each event $A$, the **conditional probability** of $A$ given $B$ is
$$\mathbb{P}(A \mid B) = \frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)}.$$
:::

::: lean def:conditional-probability
:::

Read $\mathbb{P}(A \mid B)$ as "the probability of $A$ given $B$". The event $B$ is what we know. The definition does not say that $B$ comes before $A$ in time; it says only that we compute inside $B$.

::: example ex:cp-cards (A card from a deck)
Draw one card from a well shuffled deck of 52. Let $K$ be "the card is a king" and $F$ be "the card is a face card" (a jack, a queen or a king). There are 12 face cards and 4 kings, and each king is a face card. So $\mathbb{P}(K \cap F) = 4/52$, $\mathbb{P}(F) = 12/52$ and
$$\mathbb{P}(K \mid F) = \frac{4/52}{12/52} = \frac{1}{3}.$$
In the other order, $\mathbb{P}(F \mid K) = (4/52)/(4/52) = 1$: each king is a face card.
:::

The definition needs $\mathbb{P}(B) > 0$. When $\mathbb{P}(B) = 0$ the fraction is $0/0$, and the definition gives nothing.

::: example ex:cp-zero-condition (A condition of probability zero)
Pick a point $U$ uniform in $[0, 1]$, as in Chapter 1. The event $B = \{U = 1/2\}$ has probability $0$, so $\mathbb{P}(U \le 1/4 \mid U = 1/2)$ is not defined by @def:conditional-probability. The question still makes sense: if we know that $U = 1/2$, then $U \le 1/4$ is false. Chapter 8 gives a meaning to such conditions through conditional distributions. In this chapter each condition has positive probability.
:::

The most important fact about conditional probability is that it is a probability measure again. So everything that Chapter 1 proved about $\mathbb{P}$ holds for $\mathbb{P}(\,\cdot \mid B)$ too.

::: theorem thm:conditional-is-probability (Conditioning gives a probability measure)
Let $B$ be an event with $\mathbb{P}(B) > 0$. The function $Q$ on $\mathcal{F}$ given by $Q(A) = \mathbb{P}(A \mid B)$ is a probability measure on $(\Omega, \mathcal{F})$, and $Q(B) = 1$.
:::

::: proof
We check the axioms of Chapter 1. For each event $A$ we have $\mathbb{P}(A \cap B) \ge 0$, so $Q(A) \ge 0$. Next, $Q(\Omega) = \mathbb{P}(\Omega \cap B)/\mathbb{P}(B) = \mathbb{P}(B)/\mathbb{P}(B) = 1$.

For countable additivity, let $A_1, A_2, \dots$ be pairwise disjoint events. Then the events $A_1 \cap B, A_2 \cap B, \dots$ are pairwise disjoint too, and their union is $\left(\bigcup_i A_i\right) \cap B$. By countable additivity of $\mathbb{P}$,
$$Q\Big(\bigcup_{i=1}^{\infty} A_i\Big) = \frac{\mathbb{P}\big(\bigcup_i (A_i \cap B)\big)}{\mathbb{P}(B)} = \sum_{i=1}^{\infty} \frac{\mathbb{P}(A_i \cap B)}{\mathbb{P}(B)} = \sum_{i=1}^{\infty} Q(A_i).$$
So $Q$ is a probability measure. Finally $Q(B) = \mathbb{P}(B)/\mathbb{P}(B) = 1$.
:::

::: lean thm:conditional-is-probability
:::

So the rules of Chapter 1 hold given $B$. For example $\mathbb{P}(A^c \mid B) = 1 - \mathbb{P}(A \mid B)$, and $\mathbb{P}(A_1 \cup A_2 \mid B) \le \mathbb{P}(A_1 \mid B) + \mathbb{P}(A_2 \mid B)$. We can also condition a second time. If $C$ is an event with $\mathbb{P}(B \cap C) > 0$, then conditioning $Q$ on $C$ gives
$$Q(A \mid C) = \frac{Q(A \cap C)}{Q(C)} = \frac{\mathbb{P}(A \cap C \cap B)/\mathbb{P}(B)}{\mathbb{P}(C \cap B)/\mathbb{P}(B)} = \mathbb{P}(A \mid B \cap C).$$
To learn $B$ and then $C$ is the same as to learn $B \cap C$ at once.

::: example ex:cp-urn (Two draws from an urn)
An urn holds 3 red balls and 2 blue balls. We draw two balls, one after the other, without putting the first back. What is the probability that the second ball is red, given that the first is red?

Number the balls 1 to 5, with balls 1, 2 and 3 red. An outcome is an ordered pair of two different balls, so there are $5 \cdot 4 = 20$ outcomes, all equally likely. Let $R_1$ be "the first ball is red" and $R_2$ be "the second ball is red". The event $R_1$ has $3 \cdot 4 = 12$ outcomes, and $R_1 \cap R_2$ has $3 \cdot 2 = 6$. So
$$\mathbb{P}(R_2 \mid R_1) = \frac{6/20}{12/20} = \frac{1}{2}.$$
This agrees with the direct view: after a red ball is out, the urn holds 2 red and 2 blue balls, and half of them are red. In practice we often know such a conditional probability from the description of the experiment, and we use it to compute other probabilities. The next section does this.
:::

::: pitfall
$\mathbb{P}(A \mid B)$ and $\mathbb{P}(B \mid A)$ are different numbers. In @ex:cp-cards, $\mathbb{P}(K \mid F) = 1/3$ and $\mathbb{P}(F \mid K) = 1$. In the screening test of the opening, the probability of a positive test given the disease is $0.95$, and the probability of the disease given a positive test is about $0.28$. To mix up the two is the most common error with conditional probability, and @sec:cp-puzzles shows what it costs in a court of law.
:::

::: check chk:cp-conditioning
1. Two fair dice are thrown. Find the probability that both show the same number, given that the sum is 8.
2. A family has two children. Write B for a boy and G for a girl, older child first. Each of the four orders $\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}$ has probability $1/4$. Find the probability that both are girls, given that the first child is a girl.
3. Explain with @thm:conditional-is-probability why $\mathbb{P}(A \mid B) \le 1$ for every event $A$.
:::
