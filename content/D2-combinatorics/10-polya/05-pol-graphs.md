---
title: Graphs up to isomorphism
---

D1 counted the graphs on the vertex set $[n]$: there are $2^{\binom{n}{2}}$ of them, one for each set of pairs. Two graphs that differ only by the names of their vertices are [[graph-isomorphism|isomorphic]], and the count of graphs up to isomorphism is a harder problem. Pólya's theorem solves it with the right group.

## Graphs as colourings

Let $X_n$ be the set of the $\binom{n}{2}$ pairs $\{u, v\}$ of vertices in $[n]$. A graph on $[n]$ is a colouring of $X_n$ with two colours: a pair is an edge or it is not. A permutation $\sigma$ of $[n]$ moves the pairs by $\{u, v\} \mapsto \{\sigma(u), \sigma(v)\}$, and these permutations of $X_n$ form a permutation group $S_n^{(2)}$, the [pair group]{.idx}. Two graphs are isomorphic exactly when a relabelling $\sigma$ takes the edges of one to the edges of the other. So the graphs up to isomorphism are the orbits of the colourings of $X_n$ under $S_n^{(2)}$.

For $n \ge 3$, two different permutations of $[n]$ move the pairs in different ways, so the pair group has $n!$ elements and its cycle index is a mean over $S_n$. The cycles of $\sigma$ on the pairs depend only on the cycles of $\sigma$ on the vertices.

::: proposition prop:pol-pairs-cycle-index (The cycle index of the pair group) {lean="none: the cycles on pairs, long"}
Let $\sigma \in S_n$ have the cycle type $m$. Then $\sigma$ moves the pairs as follows.

1. A cycle of $\sigma$ of odd length $j$ gives $(j - 1)/2$ cycles of length $j$ on the pairs inside it.
2. A cycle of even length $j$ gives $j/2 - 1$ cycles of length $j$ and one cycle of length $j/2$ on the pairs inside it.
3. Two cycles of lengths $j$ and $l$ give $\gcd(j, l)$ cycles of length $\operatorname{lcm}(j, l)$ on the pairs with one vertex in each.

In particular $\sigma$ has
$$ c(m) = \sum_{j} m_j \Bigl\lfloor \frac{j}{2} \Bigr\rfloor + \sum_{j} j \binom{m_j}{2} + \sum_{j < l} m_j m_l \gcd(j, l) $$ {#eq:pol-pair-cycles}
cycles on the pairs.
:::

::: proof
Let $A = (a_0 \, a_1 \cdots a_{j-1})$ be a cycle of $\sigma$, with indices modulo $j$. A pair inside $A$ is $\{a_i, a_{i+t}\}$ with $1 \le t \le j - 1$, and $\sigma$ sends it to $\{a_{i+1}, a_{i+1+t}\}$. So $\sigma$ keeps the distance $\min(t, j - t)$ around the cycle. The $j$ pairs at distance $t < j/2$ form one cycle of length $j$, and there are $\lfloor (j - 1)/2 \rfloor$ such distances. For $j$ even, the $j/2$ pairs at distance $j/2$ form one cycle of length $j/2$, since $\sigma^{j/2}$ swaps the ends of each.

Let $B$ be a second cycle, of length $l$. A pair $\{a, b\}$ with $a \in A$ and $b \in B$ comes back to itself under $\sigma^s$ exactly when $\sigma^s(a) = a$ and $\sigma^s(b) = b$, since $\sigma^s(a)$ stays in $A$. That is when $j \mid s$ and $l \mid s$, so the cycle of the pair has length $\operatorname{lcm}(j, l)$. The $j l$ such pairs form $j l / \operatorname{lcm}(j, l) = \gcd(j, l)$ cycles. Count the pairs of cycles: $\binom{m_j}{2}$ pairs of two cycles of length $j$, each giving $j$ cycles, and $m_j m_l$ pairs with lengths $j < l$. Odd and even $j$ together give $\lfloor j/2 \rfloor$ cycles inside each cycle.
:::

For $n = 4$, the five cycle types of $S_4$ in @eq:pol-s3-s4 move the 6 pairs as follows. The identity gives $p_1^6$. A transposition $(1\,2)$ fixes $\{1, 2\}$ and $\{3, 4\}$ and swaps the other four pairs in two 2-cycles. Two disjoint transpositions do the same. A 3-cycle gives two 3-cycles, and a 4-cycle gives a 4-cycle and a 2-cycle. So
$$ Z(S_4^{(2)}) = \tfrac{1}{24} \bigl( p_1^6 + 9 p_1^2 p_2^2 + 8 p_3^2 + 6 p_2 p_4 \bigr) . $$ {#eq:pol-pairs-4}

## The count

::: theorem thm:pol-graph-count (Graphs up to isomorphism) {lean="none: rests on Pólya and the pair group"}
The number of graphs on $n$ vertices up to isomorphism is
$$ g_n = \sum_m \frac{2^{c(m)}}{z_m} , $$ {#eq:pol-graph-count}
summed over the cycle types $m$ of $S_n$, with $c(m)$ from @eq:pol-pair-cycles and $z_m$ from @lem:pol-cycle-type-count. The graphs with $j$ edges up to isomorphism are counted by the coefficient of $y^j$ in the cycle index of $S_n^{(2)}$ with $p_k = 1 + y^k$.
:::

::: proof
By @lem:pol-cycle-type-count, $n!/z_m$ permutations have the cycle type $m$, and each has $c(m)$ cycles on the pairs by @prop:pol-pairs-cycle-index. Apply @eq:pol-colour-count with $k = 2$ to the pair group, and @thm:pol-polya with the colours "no edge" and "edge" of weights $1$ and $y$.
:::

For $n = 4$, @eq:pol-pairs-4 at $p_k = 2$ gives $(64 + 144 + 32 + 24)/24 = 11$. With $p_k = 1 + y^k$ it gives
$$ 1 + y + 2 y^2 + 3 y^3 + 2 y^4 + y^5 + y^6 . $$
@fig:pol-graphs-4 draws the 11 graphs. The row of counts is symmetric, since the complement of a graph with $j$ edges has $6 - j$ edges.

::: figure fig:pol-graphs-4 {fig=d2-pol-graphs-4 width=1.0}
The 11 graphs on 4 vertices up to isomorphism, in columns by the number of edges, from 0 to 6. The column sizes $1, 1, 2, 3, 2, 1, 1$ are the coefficients of the inventory. The graphs with 3 edges are the triangle with an isolated vertex, the path and the star; they are coloured.
:::

The sum in @eq:pol-graph-count runs over the integer partitions of $n$, which are far fewer than the $n!$ permutations. @alg:pol-graph-count is the whole computation.

::: algorithm alg:pol-graph-count (Graphs up to isomorphism)
1. input: a number $n \ge 1$
2. $s \gets 0$
3. for each cycle type $m$ with $\sum_j j \, m_j = n$:
4. | $c \gets$ the number of cycles of @eq:pol-pair-cycles
5. | $s \gets s + 2^{c} / z_m$
6. return $s$
:::

The function `GraphCount` in `examples/D2/polya` runs the loop with exact rationals. The cycle types come from `Partitions`, and `PairType` finds the cycles on the pairs by @prop:pol-pairs-cycle-index:

```go file=examples/D2/polya/count.go region=graphcount
sum := new(big.Rat)
for _, m := range Partitions(n) {
    c := 0
    for _, x := range PairType(m) {
        c += x
    }
    pow := new(big.Int).Lsh(big.NewInt(1), uint(c))
    sum.Add(sum, new(big.Rat).SetFrac(pow, Z(m)))
}
```

The test compares the values for $n \le 10$ with the sequence A000088 of the OEIS, and compares them with a count by brute force for $n \le 6$. The brute force reduces each of the $2^{\binom{n}{2}}$ graphs to the least bit pattern over all relabellings, and counts the graphs that are already least.

## Growth and connected graphs

The first values of $g_n$ are
$$ 1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168 \qquad (n = 1, \dots, 10) . $$
The identity term of @eq:pol-graph-count is $2^{\binom{n}{2}}/n!$, and it is most of the sum. For $n = 10$ it is about $9{,}695{,}870$ against $12{,}005{,}168$, and the ratio tends to 1 as $n$ grows [@harary1973]. So most graphs on $n$ vertices have no symmetry except the identity, and their $n!$ labellings are all different.

A graph is the multiset of its connected components, and two graphs are isomorphic exactly when their multisets of components agree up to isomorphism. So the graphs are $\operatorname{MSET}$ of the connected graphs, with the size the number of vertices, and @thm:smb-multiset gives
$$ 1 + \sum_{n \ge 1} g_n x^n = \prod_{n \ge 1} \frac{1}{(1 - x^n)^{c_n}} , $$
where $c_n$ counts the connected graphs up to isomorphism. As for the rooted trees of Chapter 7, this finds each $c_n$ from $g_1, \dots, g_n$ and the earlier $c_j$. The values are $1, 1, 2, 6, 21, 112, 853, 11117, 261080, 11716571$. @fig:pol-graph-counts compares the two counts with the labelled count of D1.

::: figure fig:pol-graph-counts {fig=d2-pol-graph-counts width=0.85}
The number of graphs on $n$ vertices up to isomorphism, $g_n$, and of connected graphs, $c_n$, for $n = 1, \dots, 10$, on a log scale. The dashed curve is $2^{\binom{n}{2}}/n!$, the identity term. The three curves come together as $n$ grows.
:::

::: check chk:pol-graphs
1. Find the cycles on the pairs of the permutation $(1\,2\,3)(4\,5)$ of $[5]$.
2. Use @eq:pol-pairs-4 to count the graphs on 4 vertices with 3 edges.
3. Find $c_4$ from $g_1, \dots, g_4$, and list the 6 connected graphs on 4 vertices.
:::
