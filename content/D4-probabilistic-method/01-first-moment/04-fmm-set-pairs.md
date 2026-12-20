---
title: Random orders
---

The random object need not be a coloring. A uniformly random order of a finite set, that is, a random [[permutation]], has a simple property: the order it induces on any fixed subset is again uniform. This section uses it twice, for a theorem on pairs of sets and for an [[independent-set|independent set]] in a graph.

## Pairs of sets

Suppose that we have pairs $(A_1, B_1), \dots, (A_h, B_h)$ of finite sets with $A_i \cap B_i = \emptyset$ for each $i$, and $A_i \cap B_j \ne \emptyset$ for all $i \ne j$. How many pairs can there be when $|A_i| = a$ and $|B_i| = b$ for all $i$? Take any $a$-subset $A$ of $\{1, \dots, a + b\}$ and its complement $B$. These $\binom{a+b}{a}$ pairs qualify, since $A_i \cap B_j = \emptyset$ means $A_i \subseteq A_j$, which for sets of one size means $i = j$. Bollobás proved that no family does better [@bollobas1965].

::: theorem thm:fmm-set-pairs (Bollobás)
Let $(A_1, B_1), \dots, (A_h, B_h)$ be pairs of finite sets with $|A_i| = a$ and $|B_i| = b$ for all $i$. If $A_i \cap B_j = \emptyset$ exactly when $i = j$, then
$$
h \le \binom{a + b}{a}.
$$
:::

::: proof
Let $V$ be the union of all the sets $A_i$ and $B_i$, and choose a uniformly random order of $V$. Let $E_i$ be the event that every element of $A_i$ comes before every element of $B_i$ in this order.

The order induces a uniform order on the $a + b$ elements of $A_i \cup B_i$, which are distinct since $A_i \cap B_i = \emptyset$. Of the $(a + b)!$ orders of these elements, $a! \, b!$ put $A_i$ first. So
$$
P(E_i) = \frac{a! \, b!}{(a + b)!} = \binom{a + b}{a}^{-1}.
$$
Next, the events $E_i$ are disjoint. Let $i \ne j$, and choose $x \in A_i \cap B_j$ and $y \in A_j \cap B_i$. If $E_i$ holds, then $x \in A_i$ comes before $y \in B_i$. If $E_j$ holds, then $y \in A_j$ comes before $x \in B_j$. Both cannot hold.

Let $X$ be the number of events $E_i$ that occur. Then $X \le 1$ in every outcome, so $\mathbb{E} X \le 1$. By @eq:fmm-mean-count,
$$
\frac{h}{\binom{a+b}{a}} = \sum_{i=1}^{h} P(E_i) = \mathbb{E} X \le 1.
$$
:::

Here the method runs the other way. We know the count is at most 1 everywhere, and the mean then bounds the number of events. @fig:fmm-set-pairs shows the sharp example with $a = 2$ and $b = 1$.

::: figure fig:fmm-set-pairs {fig=d4-fmm-set-pairs width=0.9}
The pairs $A_i = \{1, 2, 3\} \setminus \{i\}$ and $B_i = \{i\}$ for $i = 1, 2, 3$, and the six orders of $\{1, 2, 3\}$. In each order the event $E_i$ that all of $A_i$ comes before all of $B_i$ holds for exactly one $i$, the last element. Each $E_i$ holds in 2 of the 6 orders, so $P(E_i) = 1/3 = \binom{3}{2}^{-1}$.
:::

The proof never used that all $A_i$ have one size. If $|A_i| = a_i$ and $|B_i| = b_i$, the same argument gives
$$
\sum_{i=1}^{h} \binom{a_i + b_i}{a_i}^{-1} \le 1.
$$ {#eq:fmm-lym}
Take an antichain $\mathcal{F}$ of subsets of $\{1, \dots, n\}$, a family in which no set contains another, and the pairs $(A, \{1, \dots, n\} \setminus A)$ for $A \in \mathcal{F}$. Then $A \cap (\{1, \dots, n\} \setminus A')$ is empty exactly when $A \subseteq A'$, that is, when $A = A'$. So @eq:fmm-lym gives
$$
\sum_{A \in \mathcal{F}} \binom{n}{|A|}^{-1} \le 1,
$$
and since $\binom{n}{|A|} \le \binom{n}{\lfloor n/2 \rfloor}$, also $|\mathcal{F}| \le \binom{n}{\lfloor n/2 \rfloor}$. This is Sperner's theorem on antichains, with a proof of three lines.

## Independent sets by a random order

The bound of Caro and Wei (@thm:tur-caro-wei) says that a graph $G$ has an independent set of at least
$$
\sum_{v \in V(G)} \frac{1}{\deg v + 1}
$$
vertices, the [[caro-wei-bound|Caro-Wei bound]]. It has a proof by a random order of the vertices.

Choose a uniformly random order of $V(G)$, and let $I$ be the set of the vertices that come before all their neighbours. Two adjacent vertices cannot both come before each other, so $I$ is independent. A vertex $v$ lies in $I$ when it comes first among the $\deg v + 1$ vertices of its closed neighbourhood. The order on these vertices is uniform, so $P(v \in I) = 1/(\deg v + 1)$. By @eq:fmm-mean-count,
$$
\mathbb{E}|I| = \sum_{v} \frac{1}{\deg v + 1},
$$
and by @prop:dp-first-moment some order gives an independent set at least this large. Turán's theorem on the edges of graphs without a $K_{r+1}$ follows by passing to the complement, as in D3.

The two proofs share one fact: in a random order, a fixed set of $s$ elements has each of its $s!$ inner orders with probability $1/s!$. Chapter 11 turns the random order into an algorithm by fixing the elements one at a time.

::: check chk:fmm-set-pairs
1. In a random order of $\{1, \dots, 6\}$, what is the probability that $1$ and $2$ both come before $3$, $4$ and $5$?
2. Check the condition of @thm:fmm-set-pairs for the three pairs of @fig:fmm-set-pairs.
3. What is the Caro-Wei bound for the cycle $C_5$, and what is $\alpha(C_5)$?
:::
