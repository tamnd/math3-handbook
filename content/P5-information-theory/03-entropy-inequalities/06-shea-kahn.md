---
title: Independent sets in regular bipartite graphs
---

An [[independent-set|independent set]] of a graph is a set of vertices with no edge between them (@def:col-clique-independent). The empty set is one. How many independent sets can a graph have?

Let us fix that each vertex has $d$ neighbours. The cube of @fig:shea-cube has 8 vertices and $d = 3$. A program finds 35 independent sets. The graph $K_{3,3}$ has only 6 vertices. Its independent sets are the subsets of one side, so there are $8 + 8 - 1 = 15$, since the empty set belongs to both sides. Two graphs with a different number of vertices need a common measure. For $N$ vertices we compare the numbers $i(G)^{1/N}$, where $i(G)$ is the number of independent sets. This is $35^{1/8} = 1.560$ for the cube and $15^{1/6} = 1.570$ for $K_{3,3}$.

::: figure fig:shea-cube {fig=p5-shea-cube width=0.6}
The cube graph with one of its 35 independent sets, the filled vertices. The two sides of the graph are drawn as circles and squares. Every edge joins a circle and a square.
:::

A disjoint union multiplies the counts: an independent set of the union is a choice of one in each part. So the measure $i(G)^{1/N}$ is the same for one block $K_{d,d}$ and for a union of many such blocks. The next theorem says that no regular bipartite graph beats these blocks.

::: theorem thm:shea-kahn (Independent sets in regular bipartite graphs) {lean="none: not in Mathlib"}
Let $d \ge 1$, and let $G$ be a bipartite graph with $N$ vertices in which each vertex has the degree $d$. Then
$$ i(G) \le \left( 2^{d+1} - 1 \right)^{N/(2d)} . $$ {#eq:shea-kahn}
Equality holds if $G$ is a disjoint union of graphs $K_{d,d}$.
:::

This is **Kahn's bound for independent sets**. The idea of the proof is to reveal a random independent set $I$ in two steps, first one side and then the other side.

::: proof
Let $A$ and $B$ be the two sides. Counting the edges from both sides gives $d |A| = d |B|$, so $|A| = |B| = \frac N2$. Let $I$ be a uniform random independent set. We see $I \cap A$ as the list of the bits that say for each $a \in A$ whether $a \in I$, and the same for $B$. The set $I$ is determined by $I \cap A$ and $I \cap B$. So
$$ \log i(G) = H(I) = H(I \cap A) + H(I \cap B \mid I \cap A) . $$ {#eq:shea-two-sides}

*The side $A$.* For $v \in B$ the neighbourhood $N(v)$ is a subset of $A$ with $d$ elements. Each $a \in A$ lies in exactly $d$ of these sets, one for each of its neighbours. Shearer's inequality gives
$$ H(I \cap A) \le \frac1d \sum_{v \in B} H(I \cap N(v)) . $$
Let $q_v = \mathbb{P}(I \cap N(v) = \emptyset)$, and let $E$ be the bit that says whether $I \cap N(v)$ is empty. $E$ is a function of $I \cap N(v)$, so the chain rule gives $H(I \cap N(v)) = H(E) + H(I \cap N(v) \mid E)$. If the set is empty, nothing is left to know. If it is not empty, it is one of $2^d - 1$ sets. So
$$ H(I \cap N(v)) \le h(q_v) + (1 - q_v) \log(2^d - 1) . $$
This also holds for $q_v = 0$ and for $q_v = 1$. For $d = 1$ the last logarithm is 0.

*The side $B$.* By subadditivity with a condition, $H(I \cap B \mid I \cap A)$ is at most the sum over $v \in B$ of the entropy of the bit "$v \in I$" given $I \cap A$. This entropy is a mean over the values $J$ of $I \cap A$. If $J$ contains a neighbour of $v$, then $v \notin I$ is sure, and the entropy is 0. If $J \cap N(v) = \emptyset$, the entropy of one bit is at most 1. The second case has the probability $q_v$. So $H(I \cap B \mid I \cap A) \le \sum_{v \in B} q_v$.

*Both sides.* Put the bounds into @eq:shea-two-sides, and write $q_v = \frac1d \, q_v \log 2^d$:
$$ \log i(G) \le \frac1d \sum_{v \in B} \left( h(q_v) + q_v \log 2^d + (1 - q_v) \log(2^d - 1) \right) . $$ {#eq:shea-kahn-sum}
Let $M = 2^d + (2^d - 1) = 2^{d+1} - 1$. Gibbs' inequality (@lem:entr-gibbs) for the law $(q_v, 1 - q_v)$ and the belief $(\frac{2^d}M, \frac{2^d - 1}M)$ says
$$ h(q_v) \le q_v \log \frac M{2^d} + (1 - q_v) \log \frac M{2^d - 1} . $$
So each bracket in @eq:shea-kahn-sum is at most $\log M$. The sum has $\frac N2$ terms, and $\log i(G) \le \frac N{2d} \log(2^{d+1} - 1)$.

*Equality.* The independent sets of $K_{d,d}$ are the subsets of one side, and there are $2^d + 2^d - 1$ of them. A disjoint union of $k$ such graphs has $N = 2dk$ vertices and $(2^{d+1} - 1)^k$ independent sets, and $k = \frac N{2d}$.
:::

@fig:shea-kahn shows the two cases at one vertex. A vertex $v \in B$ is useful for the entropy of the second step only if its neighbourhood is empty, and then the first step has lost entropy at $v$. The number $q_v$ says how the two steps share the entropy, and Gibbs' inequality finds the best share.

::: figure fig:shea-kahn {fig=p5-shea-kahn width=1.0 panels=2}
One vertex $v \in B$ with its $d = 3$ neighbours in $A$. Left: no neighbour is in $I$, which has the chance $q_v$. Then $v$ is free, and it has at most one bit of entropy. Right: at least one neighbour is in $I$. Then $v$ is not in $I$, and the neighbourhood has at most $2^3 - 1 = 7$ values.
:::

::: example ex:shea-kahn-numbers (Two graphs)
The 6-cycle has $d = 2$ and $N = 6$. The bound is $7^{3/2} = 18.52$, and the program counts 18 independent sets. The cube has $d = 3$ and $N = 8$, and the bound is $15^{4/3} = 36.99$ against 35.

Where does the cube lose? If $N(v)$ is empty, the vertex $v$ is free, and so are the subsets of a star with three rays. This gives $2 \cdot (2^3 + 1) = 18$ of the 35 sets. So $q_v = \frac{18}{35} = 0.514$, close to the best value $\frac8{15} = 0.533$. The two steps have $H(I \cap A) = 3.072$ and $H(I \cap B \mid I \cap A) = 2.057$, with the sum $\log 35 = 5.129$. The second step is exactly $4 q_v$, since each free vertex is a fair bit. Shearer's inequality bounds the first step by 3.151, and nearly all the loss is there.
:::

The function `IndependentSets` counts by a choice at one vertex $v$: either $v$ is not in the set, or it is, and then its neighbours are not. The number `free` has a bit for each vertex about which nothing is decided yet.

```go file=examples/P5/shearer/shearer.go region=independent
// IndependentSets counts the independent subsets of the set free, where
// near[v] is the neighbourhood of the vertex v. The empty set counts.
func IndependentSets(near []uint32, free uint32) int {
    if free == 0 {
        return 1
    }
    v := bits.TrailingZeros32(free)
    free &^= 1 << v
    return IndependentSets(near, free) + IndependentSets(near, free&^near[v])
}
```

## Regular graphs with odd cycles

Does the bound hold for a regular graph that is not bipartite? The proof used the two sides at the first step. For $K_4$, with $d = 3$, the number is $5$ and the bound is $15^{2/3} = 6.08$. For $C_5$ they are 11 and $7^{5/4} = 11.39$. Noga Alon and Jeff Kahn asked the question, and Yufei Zhao proved in 2010 that the answer is yes.

::: theorem thm:shea-zhao (Independent sets in regular graphs, stated) {lean="none: not in Mathlib"}
Let $d \ge 1$, and let $G$ be a graph with $N$ vertices in which each vertex has the degree $d$. Then $i(G) \le (2^{d+1} - 1)^{N/(2d)}$.
:::

Zhao's proof [@zhao2010] does not repeat the entropy argument. It compares $G$ with a bipartite graph that has two copies of each vertex of $G$. @exr:shea-zhao leads through this proof.

::: check chk:shea-kahn
1. Check the case $d = 1$ of @thm:shea-kahn directly.
2. For $G = K_{d,d}$, what is $q_v$, and why does each step of the proof hold with equality?
3. The proof uses Shearer's inequality for the sets $N(v)$ with $v \in B$. What would subadditivity give for $H(I \cap A)$, and which bound for $i(G)$ follows?
:::
