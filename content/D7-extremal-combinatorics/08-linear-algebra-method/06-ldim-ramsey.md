---
title: Ramsey graphs that we can write down
---

## The problem {#sec:ldim-ramsey}

The Ramsey number $R(t, t)$ is the least $N$ such that each graph with $N$ vertices has a [[clique]] or an [[independent-set|independent set]] with $t$ vertices. A random graph shows that $R(t, t) > 2^{t/2}$ for each $t \ge 3$ (@thm:erdos-lower-bound). The proof shows that such graphs exist, but it gives no rule for the edges. Can we write down a graph with many vertices and with only small cliques and independent sets?

A first try is a disjoint union of $t - 1$ cliques with $t - 1$ vertices each. It has $(t-1)^2$ vertices, and no clique and no independent set with $t$ vertices. To get more than a power of $t$ is hard. The theorem of Frankl and Wilson does it.

::: theorem thm:ldim-ramsey (An explicit Ramsey graph)
Let $p$ be a prime. Let $G_p$ be the graph whose vertices are the subsets of $[p^3]$ with $p^2 - 1$ elements, where two different sets $A$ and $B$ are adjacent exactly when $\lvert A \cap B \rvert \equiv -1 \pmod p$. Then $G_p$ has $\binom{p^3}{p^2-1}$ vertices, and each clique and each independent set of $G_p$ has at most $\binom{p^3}{p-1}$ vertices.
:::

::: proof
Let $k = p^2 - 1$. For two different $k$-sets the size of the intersection is one of $0, 1, \dots, p^2 - 2$.

*Cliques.* In a clique the sizes that occur are congruent to $-1$ modulo $p$. In the range from 0 to $p^2 - 2$ these are $p - 1, 2p - 1, \dots, (p-1)p - 1$, so there are $p - 1$ of them. All are smaller than $k$. By @thm:ldim-ray-chaudhuri-wilson with $s = p - 1$ a clique has at most $\binom{p^3}{p-1}$ vertices.

*Independent sets.* In an independent set the sizes that occur are not congruent to $-1$ modulo $p$. So their classes are in $L = \{0, 1, \dots, p - 2\}$, a set of $p - 1$ classes. The size $k = p^2 - 1$ is congruent to $-1$, so its class is not in $L$. Also $p - 1 \le k$. By @thm:ldim-frankl-wilson an independent set has at most $\binom{p^3}{p-1}$ vertices.
:::

The two halves use the two theorems of the last section. In a clique there are few sizes, and in an independent set there are many sizes in few classes. @fig:ldim-ramsey shows this split for $p = 3$.

::: figure fig:ldim-ramsey {fig=d7-ldim-ramsey width=1}
The case $p = 3$: sets with 8 elements in $[27]$. The scale shows the possible sizes of an intersection, and 8 is the size of the sets. The two sizes 2 and 5 make an edge. They are $\equiv -1 \pmod 3$, as 8 is. The other six sizes make no edge, and they lie in the two classes 0 and 1. So each of the two theorems applies with $s = 2$, and both bounds are $\binom{27}{2} = 351$.
:::

::: example ex:ldim-ramsey-three (Numbers for $p = 2$ and $p = 3$)
For $p = 3$ the graph has $\binom{27}{8} = 2\,220\,075$ vertices, and no clique and no independent set has more than 351 vertices. The union of cliques with the same bound has only $351^2 = 123\,201$ vertices.

For $p = 2$ the vertices are the 56 triples in $[8]$, and two triples are adjacent if they have exactly one common element. The bound is 8. The program of @sec:ldim-computing finds that the largest clique has 7 vertices, and the largest independent set has 8. The seven lines of a Fano plane are such a clique. The four triples in $\{1, 2, 3, 4\}$ and the four triples in $\{5, 6, 7, 8\}$ are such an independent set: two triples have 2 or 0 common elements.
:::

## How fast does it grow?

Let $t = \binom{p^3}{p-1}$ and $N = \binom{p^3}{p^2-1}$. For $1 \le b \le a$ we have $(a/b)^b \le \binom{a}{b} \le (e a/b)^b$. So as $p \to \infty$,

$$ \log t = (2 + o(1)) \, p \log p, \qquad \log N = (1 + o(1)) \, p^2 \log p . $$ {#eq:ldim-growth}

From the first formula $\log \log t = (1 + o(1)) \log p$, so $p = (\frac12 + o(1)) \log t / \log \log t$. Put this into the second formula:

$$ \log N = \Bigl( \tfrac14 + o(1) \Bigr) \frac{(\log t)^2}{\log \log t} . $$ {#eq:ldim-ramsey-growth}

So $N$ grows faster than each fixed power of $t$. This disproves the guess that a graph with $t^2$ or $t^3$ vertices is the best that a rule can give. But the random graph is still much better. For it $\log N$ grows like a constant times $t$, and here $\log N$ is about the square of $\log t$. Later constructions from computer science come closer to the random graph, and we do not treat them.

::: pitfall pit:ldim-explicit (What explicit means)
The theorem is not a new bound for $R(t, t)$, because the random graph gives a larger one. Its value is the rule. Given two sets, we can decide in at most $p^3$ steps if they are adjacent, without a table of the graph. A list of all graphs on $N$ vertices in some order also gives a good graph after a long search, but not a rule of this kind.
:::

::: check chk:ldim-ramsey
1. For $p = 5$, which sizes of the intersection make an edge, and how many vertices of a clique are allowed?
2. Why does @thm:ldim-ray-chaudhuri-wilson give a poor bound for the independent sets if we use it directly?
3. In $G_2$ the seven lines of a Fano plane in $[7]$ are a clique. Can we add an eighth triple in $[8]$?
:::
