---
title: Graph non-isomorphism
---

## The problem and the protocol

Graphs in this section are simple and have the vertices $1, \dots, n$ with $n \geq 1$. For a permutation $\pi$ of $\{1, \dots, n\}$ let $\pi(G)$ be the graph with the edges $\{\pi(u), \pi(v)\}$ for all edges $\{u, v\}$ of $G$. So $G \cong H$ if and only if $H = \pi(G)$ for some $\pi$.

The [[graph-non-isomorphism-problem|**graph non-isomorphism problem**]] is the set $\mathrm{GNI}$ of all pairs $\langle G_0, G_1 \rangle$ of graphs that are not isomorphic. The set of the pairs of isomorphic graphs is $\mathrm{GI}$. It is in $\mathrm{NP}$, with a permutation as the certificate. So $\mathrm{GNI} \in \mathrm{coNP}$. (A word that is not a pair of graphs is in neither set, and a machine finds this out in polynomial time.)

::: theorem thm:ipsp-gni (Goldreich, Micali, Wigderson) {lean="none: Mathlib has isomorphisms of graphs, but no interactive proofs"}
$\mathrm{GNI} \in \mathrm{IP}$. There is a verifier with two rounds that accepts each member with probability $1$ for some prover, and accepts each non-member with probability at most $\frac13$ for each prover.
:::

The protocol was published by O. Goldreich, S. Micali and A. Wigderson [@gmw1991].

::: proof
*The verifier.* If the numbers of vertices differ, it accepts without a question. If not, both graphs have the vertices $1, \dots, n$. In each of two rounds it chooses $b \in \{0, 1\}$ and a permutation $\pi$ at random, independent of everything before. It sends $H = \pi(G_b)$. It accepts if both answers are the right $b$.

A uniform permutation needs numbers that are uniform on $\{1, \dots, j\}$ for $j \leq n$. Fair coins do not give them exactly. We first assume that the verifier has such numbers, and return to the coins at the end.

*Completeness.* Let $G_0 \not\cong G_1$. Then $H \cong G_b$ and $H \not\cong G_{1-b}$. The honest prover looks through all permutations and answers with the only index $i$ for which $H \cong G_i$. This is $b$. Pairs with different numbers of vertices are members, and they are accepted.

*Soundness.* Let $G_0 \cong G_1$, so $G_1 = \sigma(G_0)$ for some $\sigma$. We claim that $H$ is independent of $b$. For each graph $K$
$$ \Pr[\pi(G_1) = K] = \Pr[(\pi \circ \sigma)(G_0) = K] = \Pr[\pi(G_0) = K] , $$
because $\pi \circ \sigma$ is uniform if $\pi$ is uniform. So $H$ has the same distribution for $b = 0$ and for $b = 1$, and after $H = K$ is known, $b$ is still $0$ or $1$ with probability $\frac12$ each.

Fix a prover, and fix all choices of the first round. In the second round the answer is a function of the first message and of $H$. The first message is fixed and $H$ is independent of $b$, so the answer is right with probability $\frac12$. The same holds in the first round. Together, both answers are right with probability $\frac14$.

*Coins.* The verifier makes the permutation by exchanges: for $j = n, \dots, 2$ it exchanges the entry at place $j$ with the entry at a random place $i \leq j$. It gets $i$ from a block of $\ell = 2 \lceil \log n \rceil + 5$ coins, read as a number, whose remainder modulo $j$ is $i - 1$. The remainders are not uniform only because of the last $2^\ell \bmod j$ blocks. These are fewer than $n$ blocks, and $2^\ell \geq 32 n^2$. If such a block comes up, the verifier accepts at once. In two rounds it needs fewer than $2n$ numbers, so this has probability at most $2n \cdot \frac{n}{32 n^2} = \frac{1}{16}$. If no such block comes up, all numbers are uniform and the proof above holds. So completeness is still $1$, and the soundness error is at most $\frac14 + \frac1{16} = \frac{5}{16} < \frac13$.
:::

::: example ex:ipsp-hexagon (A hexagon and two triangles)
Let $n = 6$, let $G_0$ be the cycle with six vertices, and let $G_1$ be two cycles with three vertices each. In both graphs each vertex has the degree $2$. The cycle has $12$ symmetries, so it has $\frac{720}{12} = 60$ copies. The two triangles have $2 \cdot 6 \cdot 6 = 72$ symmetries, so they have $\frac{720}{72} = 10$ copies. Each message is one of $70$ graphs. The prover looks for a triangle in $H$ and says $1$ if there is one.
:::

## What the prover must not see

The proof of soundness uses one fact about the prover: its answer is a function of messages that are independent of $b$. If the prover sees all coins, it reads $b$ and always wins. So the protocol is worthless with coins that are open to everybody. This does not say that $\mathrm{GNI}$ needs a secret. In @sec:ipsp-set-size another protocol for the same set has open coins, and it asks a different question: how many graphs $H$ are there?

The theorem shows that a set in $\mathrm{coNP}$ can have a short interactive proof. It says nothing about the other sets in $\mathrm{coNP}$, since the copy $H$ exists only for problems with symmetry. The sets in $\mathrm{coNP}$ that are complete need another method (@sec:ipsp-sum-check).

::: check chk:ipsp-non-isomorphism
1. Where does the proof use that $G_0$ and $G_1$ have the same vertices $1, \dots, n$?
2. The verifier puts both questions into one message and gets both answers at once. Is the error of a non-member with uniform permutations still $\frac14$?
3. The verifier chooses $b = 1$ with probability $\frac34$. What is the error of one round with uniform permutations?
:::
