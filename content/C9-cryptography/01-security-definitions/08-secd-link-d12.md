---
title: Polynomial time and the classes P and NP
---

## Polynomial time and the classes P and NP {#sec:secd-link-d12 link=D12}

This section links the chapter to the classes P and NP of D12, and the rest of the book does not depend on it. D12 calls a decision problem easy when an algorithm solves it in [[polynomial-time|polynomial time]] (@def:npc-class-p). Its class NP holds the problems whose yes-answers have short certificates that can be checked in polynomial time (@def:npc-class-np). Both notions count steps in a fixed model of computation. The usual models simulate each other with a polynomial loss of time, so @def:secd-efficient does not depend on the choice.

A cipher with short keys always meets NP. Let the keys have $\lambda$ bits and the messages $2\lambda$ bits. Given $c$ and $m$, is there a key $k$ with $\mathrm{Dec}(k, c) = m$? The key is a certificate, so the question is in NP. If $\mathrm{P} = \mathrm{NP}$, an adversary answers it in polynomial time. In the one-message game it draws $m_0$ and $m_1$ uniformly and answers $b' = 0$ if the answer for $(c, m_0)$ is yes. In the world $b = 0$ it is always right. In the world $b = 1$, $m_0$ is independent of $c$, and the $2^\lambda$ keys decrypt $c$ to at most $2^\lambda$ of the $2^{2\lambda}$ messages. So it is wrong with probability at most $2^{-\lambda}$. Its advantage is at least $\frac12 (1 - 2^{-\lambda})$. A proof that some cipher of this sort is secure would prove $\mathrm{P} \ne \mathrm{NP}$. This is why the proofs of this book start from assumptions.

The table compares the reductions of D12 (@def:npc-reduction) with those of this chapter.

| | Polynomial-time reduction | Security reduction |
| --- | --- | --- |
| from, to | from one decision problem to another | from one game to another |
| what it uses | a solver that is right on every input | an adversary with an advantage, on random inputs |
| what must be right | the answer, for each input | the law of the messages that the adversary sees |
| what is counted | polynomial time | time and loss of advantage |
| conclusion | hard in the worst case | hard on average, for the law of the game |

Could one build a cipher on an [[np-complete|NP-complete]] problem and use its hardness? The last line of the table shows the gap. NP-hardness says that no polynomial-time algorithm is right on all inputs, if $\mathrm{P} \ne \mathrm{NP}$. It allows that an algorithm is right on nearly all of them. A key is a random input, so a cipher needs a problem that is hard on average.

::: example ex:secd-average-case (An NP-complete problem that is easy on average)
To decide whether a graph has a [[coloring|coloring]] with 3 colors is NP-complete (@thm:ckl-colouring). Draw a graph with 4000 vertices, where each pair is an edge with probability $1/2$. Split the vertices into 1000 groups of four. A group has all its six edges with probability $2^{-6}$, and then no coloring with 3 colors exists. The groups are independent, so the probability that no group is of this sort is $(63/64)^{1000} = 1.45 \cdot 10^{-7}$. An algorithm that always says no is right except with at most this probability, and it does not look at the graph.
:::

So a hard problem for cryptography needs a law on its inputs. It also needs a way to draw an input together with its solution, because the owner of the key must hold the solution. One-way functions in Chapter 2 have both. For some problems a reduction leads from the worst case to the average. Chapter 6 shows this for logarithms in one fixed group, and Chapter 10 for lattices. No such reduction is known for an NP-complete problem.

::: check chk:secd-link-d12
1. The adversary of this section uses $\mathrm{P} = \mathrm{NP}$. Where does it fail for the one-time pad?
2. Somebody proves that breaking a cipher on every key is NP-hard. Why may the cipher still be useless?
3. Which part of @def:npc-class-np does the key play in the question about $c$ and $m$?
:::
