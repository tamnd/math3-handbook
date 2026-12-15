---
title: Summary
---

1. When we learn that an event $B$ has happened, $B$ becomes the new sample space. For equally likely outcomes, the probability of $A$ given $B$ is $\frac{|A \cap B|}{|B|}$.
2. In general, the conditional probability of $A$ given $B$ is $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, for $P(B) > 0$. For a table of frequencies, divide the cell by the total of the condition.
3. With a fixed condition $B$, conditional probabilities obey all the rules of probability, such as $P(A^{c} \mid B) = 1 - P(A \mid B)$.
4. $P(A \mid B)$ is not $P(A \cap B)$. Ask what the whole is: the group of $B$, or everybody.
5. The multiplication rule is $P(A \cap B) = P(A) \cdot P(B \mid A)$. On a tree diagram, the second-stage branches carry conditional probabilities, and a path has the product of its branches.
6. For three events, $P(A \cap B \cap C) = P(A) \cdot P(B \mid A) \cdot P(C \mid A \cap B)$. Without replacement, the factors change from draw to draw.
7. For a partition $B_1, \dots, B_k$ of $\Omega$, the law of total probability gives $P(A) = \sum_i P(B_i) \cdot P(A \mid B_i)$: add the paths of the tree that end in $A$. It is a weighted mean, not a plain mean.
8. $P(A \mid B)$ and $P(B \mid A)$ are different numbers in general. They are linked by $P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A)$, and Chapter 10 builds Bayes' rule on this.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $P(A \mid B)$ | the conditional probability of $A$ given $B$ | @sec:cnd-definition |
