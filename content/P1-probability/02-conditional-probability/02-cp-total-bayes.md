---
title: Total probability and Bayes's rule
---

In @ex:cp-urn we found $\mathbb{P}(R_2 \mid R_1) = 1/2$ by counting pairs. But we knew it before we counted: after one red ball is out, half of the balls are red. Often the description of an experiment gives conditional probabilities directly, and we want the plain probabilities. The definition turns around for this:
$$\mathbb{P}(A \cap B) = \mathbb{P}(B) \, \mathbb{P}(A \mid B) \quad \text{when } \mathbb{P}(B) > 0.$$
So $\mathbb{P}(R_1 \cap R_2) = \frac{3}{5} \cdot \frac{1}{2} = \frac{3}{10}$, which is the $6/20$ of the count. This is the multiplication rule. For more than two events we apply it again and again.

::: proposition prop:cp-multiplication-rule (The multiplication rule)
Let $A_1, \dots, A_n$ be events with $\mathbb{P}(A_1 \cap \dots \cap A_{n-1}) > 0$. Then
$$\mathbb{P}(A_1 \cap \dots \cap A_n) = \mathbb{P}(A_1) \, \mathbb{P}(A_2 \mid A_1) \, \mathbb{P}(A_3 \mid A_1 \cap A_2) \cdots \mathbb{P}(A_n \mid A_1 \cap \dots \cap A_{n-1}).$$
:::

::: proof
Each intersection $A_1 \cap \dots \cap A_k$ with $k \le n - 1$ contains $A_1 \cap \dots \cap A_{n-1}$, so it has positive probability by monotonicity, and every conditional probability in the formula is defined. We use induction on $n$. For $n = 1$ the formula says $\mathbb{P}(A_1) = \mathbb{P}(A_1)$. Suppose the formula holds for $n - 1$ events, and put $C = A_1 \cap \dots \cap A_{n-1}$. By the definition of $\mathbb{P}(A_n \mid C)$, we have $\mathbb{P}(C \cap A_n) = \mathbb{P}(C) \, \mathbb{P}(A_n \mid C)$. Replace $\mathbb{P}(C)$ by the product that the formula for $n - 1$ events gives.
:::

::: lean prop:cp-multiplication-rule
:::

::: example ex:cp-three-hearts (Three hearts)
Deal three cards from a shuffled deck. Let $H_k$ be "the $k$-th card is a heart". Before the first card there are 13 hearts among 52 cards. Given $H_1$, there are 12 hearts among 51 cards, and given $H_1 \cap H_2$ there are 11 among 50. So
$$\mathbb{P}(H_1 \cap H_2 \cap H_3) = \frac{13}{52} \cdot \frac{12}{51} \cdot \frac{11}{50} = \frac{1716}{132600} \approx 0.0129.$$
:::

## The law of total probability {#sec:cp-total-probability}

Often we cannot compute $\mathbb{P}(A)$ at once, but we can compute it in each of several cases. A [[partition]] of $\Omega$ into events is a finite or countable family $B_1, B_2, \dots$ of pairwise disjoint events whose union is $\Omega$. Exactly one of the cases $B_i$ happens. @fig:cp-total-probability shows an event $A$ cut by a partition into pieces $A \cap B_i$.

::: figure fig:cp-total-probability {fig=p1-total-probability width=0.8}
A partition $B_1, \dots, B_4$ of the sample space and an event $A$ (in the accent colour). The pieces $A \cap B_i$ are disjoint, so $\mathbb{P}(A)$ is the sum of their probabilities, and each piece has probability $\mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$.
:::

::: theorem thm:total-probability (The law of total probability)
Let $B_1, B_2, \dots$ be a finite or countable partition of $\Omega$ into events with $\mathbb{P}(B_i) > 0$ for each $i$. Then for every event $A$,
$$\mathbb{P}(A) = \sum_{i} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i).$$
:::

::: proof
The sets $A \cap B_i$ are pairwise disjoint, because the $B_i$ are. Their union is $A \cap \bigcup_i B_i = A \cap \Omega = A$. Countable additivity (or finite additivity, for a finite partition) gives $\mathbb{P}(A) = \sum_i \mathbb{P}(A \cap B_i)$, and $\mathbb{P}(A \cap B_i) = \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$ by the multiplication rule.
:::

::: lean thm:total-probability
:::

The series in the theorem has nonnegative terms, so its sum does not depend on the order of the terms (N1, Chapter 4). A partition may also contain events of probability $0$; we leave them out of the sum, because $\mathbb{P}(A \cap B_i) \le \mathbb{P}(B_i) = 0$ for them.

::: example ex:cp-random-number-of-rolls (A random number of rolls)
Toss a fair coin until the first head comes, and let $N$ be the number of tosses. Then roll a fair die $N$ times. What is the probability that no six appears?

Let $B_n = \{N = n\}$ for $n = 1, 2, \dots$. The first head comes at toss $n$ when the first $n - 1$ tosses are tails and toss $n$ is a head, so $\mathbb{P}(B_n) = 2^{-n}$ (@sec:cp-trials makes this precise). These events are disjoint, and their probabilities add up to $\sum_{n \ge 1} 2^{-n} = 1$, so the event that no head ever comes has probability $0$, and we may drop it. Given $B_n$, the die is rolled $n$ times, and the probability of no six is $(5/6)^n$. The law of total probability and the geometric series give
$$\mathbb{P}(\text{no six}) = \sum_{n=1}^{\infty} \Big(\frac{5}{6}\Big)^n \Big(\frac{1}{2}\Big)^n = \sum_{n=1}^{\infty} \Big(\frac{5}{12}\Big)^n = \frac{5/12}{1 - 5/12} = \frac{5}{7}.$$
Here the partition is infinite, and countable additivity is what makes the computation legal.
:::

## Bayes's rule {#sec:cp-bayes-rule}

The law of total probability goes from the causes $B_i$ to the effect $A$. Bayes's rule goes back from an observed effect to the probability of each cause.

::: theorem thm:bayes (Bayes's rule)
Let $B_1, B_2, \dots$ be a finite or countable partition of $\Omega$ into events of positive probability, and let $A$ be an event with $\mathbb{P}(A) > 0$. Then for each $j$,
$$\mathbb{P}(B_j \mid A) = \frac{\mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)}{\sum_i \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)}.$$
:::

::: proof
By the definition and the multiplication rule, $\mathbb{P}(B_j \mid A) = \mathbb{P}(A \cap B_j)/\mathbb{P}(A) = \mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)/\mathbb{P}(A)$. The law of total probability writes the denominator $\mathbb{P}(A)$ as the sum.
:::

::: lean thm:bayes
:::

With two cases, $B$ and $B^c$, the rule reads
$$\mathbb{P}(B \mid A) = \frac{\mathbb{P}(A \mid B) \, \mathbb{P}(B)}{\mathbb{P}(A \mid B) \, \mathbb{P}(B) + \mathbb{P}(A \mid B^c) \, \mathbb{P}(B^c)}.$$
The number $\mathbb{P}(B)$ is the probability of the cause before we see $A$, and $\mathbb{P}(B \mid A)$ is its probability after. Statisticians call them the prior and the posterior probability.

::: example ex:cp-screening (The screening test)
We now redo the opening with the rule. Let $D$ be "the person has the disease" and $T$ be "the test is positive". The data say $\mathbb{P}(D) = 0.02$, $\mathbb{P}(T \mid D) = 0.95$ and $\mathbb{P}(T \mid D^c) = 0.05$. @fig:cp-bayes-tree draws them as a tree: the first level splits by $D$, the second by $T$, and each leaf carries the product of the probabilities along its path. Then
$$\mathbb{P}(D \mid T) = \frac{0.95 \cdot 0.02}{0.95 \cdot 0.02 + 0.05 \cdot 0.98} = \frac{0.019}{0.019 + 0.049} = \frac{19}{68} \approx 0.279.$$
The counts of @fig:cp-natural-frequencies are these numbers times 1000. The prior $0.02$ is small, and the false alarms of the large healthy group outnumber the true alarms of the small sick group.
:::

::: figure fig:cp-bayes-tree {fig=p1-bayes-tree width=0.85}
The screening test as a tree. Each edge carries a conditional probability, and each leaf the probability of its path, by the multiplication rule. The two leaves with a positive test (in the accent colour) have probabilities $0.019$ and $0.049$; Bayes's rule divides the first by their sum.
:::

::: example ex:cp-three-coins (Which coin was it?)
A bag holds three coins: a fair coin, a coin with two heads, and a coin that shows heads with probability $3/4$. You take a coin at random and toss it once. It shows a head. What is the probability that you hold the coin with two heads?

Let $C_1, C_2, C_3$ be the three choices, each with probability $1/3$, and let $H$ be "the toss shows a head". Then $\mathbb{P}(H \mid C_1) = 1/2$, $\mathbb{P}(H \mid C_2) = 1$ and $\mathbb{P}(H \mid C_3) = 3/4$. Bayes's rule gives
$$\mathbb{P}(C_2 \mid H) = \frac{1 \cdot \frac{1}{3}}{\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + \frac{3}{4} \cdot \frac{1}{3}} = \frac{1}{\frac{1}{2} + 1 + \frac{3}{4}} = \frac{4}{9}.$$
The head moved the probability of the two headed coin from $1/3$ up to $4/9$, and that of the fair coin from $1/3$ down to $2/9$.
:::

::: pitfall
Do not forget the prior. A test with $\mathbb{P}(T \mid D) = 0.95$ is good at finding the disease, but $\mathbb{P}(D \mid T)$ also depends on $\mathbb{P}(D)$. If you leave out $\mathbb{P}(D)$, you cannot compute $\mathbb{P}(D \mid T)$ at all. A quick check: draw the tree, or write the counts for 1000 or 100000 people, and read the answer as a share of a group.
:::

::: check chk:cp-total-bayes
1. Urn 1 holds 2 red and 3 blue balls, urn 2 holds 4 red and 1 blue. Pick an urn with a fair coin, then draw one ball. Find the probability that the ball is red.
2. In question 1 the ball is red. Find the probability that it came from urn 2.
3. A disease has $\mathbb{P}(D) = 0.5$ in a group of patients with symptoms, and the test of @ex:cp-screening is used. Find $\mathbb{P}(D \mid T)$, and compare with $0.279$.
:::
