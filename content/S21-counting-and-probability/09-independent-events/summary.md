---
title: Summary
---

1. Two events $A$ and $B$ are independent when $P(A \cap B) = P(A) \cdot P(B)$. For $P(B) > 0$ this means $P(A \mid B) = P(A)$: the news of $B$ does not change the probability of $A$.
2. To test independence, compute $P(A)$, $P(B)$ and $P(A \cap B)$ and compare. A story is not a test: "the sum is 7" and "the red die shows 6" are independent, but "the sum is 8" and "the red die shows 6" are not.
3. If $A$ and $B$ are independent, so are $A$ and $B^{c}$, $A^{c}$ and $B$, and $A^{c}$ and $B^{c}$.
4. Mutually exclusive events with positive probabilities are never independent, because $P(A \cap B) = 0 < P(A) \cdot P(B)$. Exclusive events give the addition rule for "or", and independent events give the product rule for "and".
5. Events with probability 0 or 1 are independent of every event.
6. Three or more events are mutually independent when the product rule holds for every group of two or more of them. Independence in pairs is not enough.
7. In $n$ independent trials with success probability $p$, the probability of at least one success is $1 - (1 - p)^n$. This solves the problem of de Méré: 4 rolls of one die give about 0.518, and 24 rolls of two dice give about 0.491.
8. A coin does not remember its past. After a streak of heads, the probability of tails is still $\frac{1}{2}$.
9. Parts in series work with probability $p_1 p_2 \cdots p_n$, and parts in parallel with probability $1 - (1 - p_1) \cdots (1 - p_n)$. The formulas fail when one cause can make several parts fail.
