---
title: Seven shuffles
---

How many times must you shuffle a deck of 52 cards? To answer, we need a model of the shuffle and a measure of the distance between a law on the $52!$ orders and the uniform law.

The model is the riffle shuffle that Section 4.5 defines. Cut the deck near the middle and let the two packets fall into each other. The measure is the [[total-variation-distance|total variation distance]] of P1 (@def:total-variation). It is the largest difference between the probabilities that the two laws give to one event. After $k$ shuffles of a deck in a known order the distance to the uniform law is:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| distance | 1.000 | 1.000 | 1.000 | 1.000 | 0.924 | 0.614 | 0.334 | 0.167 | 0.085 | 0.043 |

These values are not simulated. The state space has $52! \approx 8 \cdot 10^{67}$ elements, so no program can hold the law. A formula of Bayer and Diaconis in Section 4.5 reduces the sum over all orders to a sum of 52 terms, and a program evaluates it in exact fractions.

::: figure fig:mixt-opening {fig=p4-mixt-opening width=1.0}
The table as a graph. The dashed line at $\frac14$ is the level that the chapter uses to say that a chain is mixed.
:::

@fig:mixt-opening shows the plan of the chapter in one curve. For four shuffles nothing seems to happen. The drop comes between 5 and 8 shuffles. After it the distance halves with each further shuffle. "Seven shuffles are enough" is a statement about this drop, and it depends on the level that we accept. With the level $\frac12$ the answer is 7, with $\frac14$ it is 8, and with $0.05$ it is 10.

What does the distance $0.334$ after 7 shuffles mean for a player? For each event $B$, such as "the first card is an ace", the probabilities of $B$ under the two laws differ by at most $0.334$, and some event reaches this difference. For most simple events the difference is much smaller. The total variation distance is a strict judge, since it looks at the worst event.

## The questions

A shuffle is a Markov chain on the set of orders, and its stationary law is uniform. The same question belongs to every finite irreducible aperiodic chain: after how many steps is the law of $X_t$ close to $\pi$, from the worst start?

The theorem of P1 gives $d_{TV}(\mu P^t, \pi) \le C \alpha^t$ with constants $C$ and $\alpha < 1$ that depend on the chain (@thm:markov-convergence). For one fixed chain this looks like a complete answer. But its constants come from the smallest entry of a power of $P$, and for a deck of cards they are useless. We need bounds with numbers in them, and we want to know how they grow with the size of the problem: with the number $n$ of cards, or with the length of a cycle.

In such questions the number of states is large, but the chain has much structure. The chapter uses the structure in four ways.

1. Run two copies of the chain on one probability space and wait until they meet (Section 4.3).
2. Find a random time at which the state is exactly stationary (Sections 4.4 and 4.5).
3. Find the eigenvalues of the transition matrix (Section 4.6).
4. Look for a set of states that the chain leaves only rarely (Section 4.7).

The first two bound the distance from above. The last one proves that a chain is slow, and the eigenvalues do both.

::: check chk:mixt-opening
1. How many shuffles bring the distance of the table below $0.1$?
2. A shuffled deck is used for a game that you win with probability $0.5$ if the deck is uniform. Between which bounds is your chance to win after 8 shuffles?
3. After one riffle shuffle at most $2^{52}$ orders are possible. Why does this prove that the distance after one shuffle is almost 1?
:::
