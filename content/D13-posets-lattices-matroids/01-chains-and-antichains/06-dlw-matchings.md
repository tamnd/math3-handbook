---
title: Chains from matchings
---

A chain partition joins each element to at most one next element above it. A matching of a bipartite graph joins each vertex to at most one other vertex. This section makes the two pictures one. The link goes back to D. R. Fulkerson [@fulkerson1956]. The theorem of Kőnig then gives a second proof of Dilworth's theorem, and the search for a largest matching gives an algorithm whose answer comes with its own proof.

::: definition def:dlw-split-graph (Split graph of a poset) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset. Its *split graph* $S(P)$ is the [[bipartite-graph|bipartite graph]] with two copies of $P$ as its sides. It has a vertex $x^-$ on the left and a vertex $x^+$ on the right for each $x \in P$, and the edge $x^- y^+$ for each pair $x < y$ of $P$.
:::

The edges of $S(P)$ come from all pairs $x < y$, not only from the lines of the Hasse diagram. @pit:dlw-cover-edges shows what goes wrong otherwise. In graph theory, the words "split graph" also name a different class of graphs, those whose vertices split into a clique and an independent set. This chapter uses the words only in the sense of @def:dlw-split-graph.

::: proposition prop:dlw-split (Matchings and chain partitions) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a poset with $n$ elements.

1. A [[matching|matching]] of $S(P)$ with $m$ edges gives a chain partition of $P$ with $n - m$ chains.
2. A chain partition of $P$ with $k$ chains gives a matching of $S(P)$ with $n - k$ edges.

So the least size of a chain cover of $P$ is $n - \nu(S(P))$, where $\nu$ is the largest size of a matching.
:::

::: proof
For the first claim, let $M$ be a matching. For each edge $x^- y^+$ of $M$, call $y$ the *successor* of $x$ and $x$ the *predecessor* of $y$. Each element has at most one successor, since $x^-$ lies on at most one edge of $M$, and at most one predecessor, since $y^+$ lies on at most one edge. A successor is greater than its predecessor.

Call $x$ a *start* if it has no predecessor. The $m$ edges of $M$ give $m$ elements with a predecessor, so there are $n - m$ starts. From a start, follow successors as long as they exist. The elements grow strictly, so the walk stops, and it gives a chain $x_1 < x_2 < \dots < x_t$. Each element $y$ lies on the walk from exactly one start: follow predecessors down from $y$. They decrease strictly, so this walk ends at a start, and the walk up from that start passes through $y$, since successors and predecessors determine each other. So the $n - m$ walks form a chain partition.

For the second claim, let $C_1, \dots, C_k$ be a chain partition. Write each chain as $y_1 < y_2 < \dots < y_t$, and take the edges $y_q^- \, y_{q+1}^+$ for $q = 1, \dots, t - 1$. A vertex $y_q^-$ lies only on the edge to the next element of its chain, and $y_q^+$ only on the edge from the element before. So the edges form a matching. A chain with $t$ elements gives $t - 1$ edges, so the matching has $\sum_i (\lvert C_i \rvert - 1) = n - k$ edges.

The two claims give the last sentence, by @prop:dlw-partition for covers that are not partitions.
:::

Now the theorem of Kőnig in D1 (@thm:konig) says that a bipartite graph $G$ has $\nu(G) = \beta(G)$, where $\beta(G)$ is the least size of a [[vertex-cover|vertex cover]].

*Second proof of @thm:dlw-dilworth.* Let $P$ have $n$ elements, let $M$ be a largest matching of $S(P)$ with $m$ edges, and let $Q$ be a vertex cover with $m$ vertices. Let $A$ be the set of the elements $x$ such that neither $x^-$ nor $x^+$ lies in $Q$. Each vertex of $Q$ is a copy of one element, so at most $m$ elements have a copy in $Q$, and $\lvert A \rvert \ge n - m$. If $x < y$ in $A$, then the edge $x^- y^+$ has no end in $Q$, which is impossible. So $A$ is an antichain with at least $n - m$ elements. By @prop:dlw-split, $P$ has a chain partition with $n - m$ chains, and by @prop:dlw-easy, $\lvert A \rvert = n - m = w(P)$.

This proof is also an algorithm, since D1 finds both $M$ and $Q$.

::: algorithm alg:dlw-chain-cover (A least chain cover with a certificate)
Input: a poset $P$ with $n$ elements, as the relation $x < y$. Output: a chain partition of $P$ and an antichain with as many elements as the partition has chains.

1. Build the split graph $S(P)$.
2. Find a largest matching $M$ by augmenting paths (@alg:bipartite-matching).
3. Follow the successors from each start, as in the proof of @prop:dlw-split, and output the $n - \lvert M \rvert$ chains.
4. Let $Z$ be the set of the vertices that an alternating path reaches from a left vertex that no edge of $M$ covers. The vertex cover of @prop:match-cover-from-search is $Q = (\text{left vertices outside } Z) \cup (\text{right vertices in } Z)$.
5. Output the antichain of the elements $x$ with $x^- \in Z$ and $x^+ \notin Z$, which are the elements with no copy in $Q$.
:::

The algorithm is correct by @prop:dlw-split, by @prop:match-cover-from-search and by the second proof above. Each output proves itself: a reader checks that each part is a chain and that the antichain has no comparable pair, and @prop:dlw-easy does the rest. The function `ChainCover` of `examples/D13/chaincover` follows the steps. Steps 1 and 2 are the search for augmenting paths, with `next` and `prev` for the successors and the predecessors:

```go file=examples/D13/chaincover/chaincover.go region=matching
// The split graph has a left vertex x- and a right vertex y+ for each element, and the edge x- y+ when x < y.
// next[x] = y when x- y+ is in the matching, and prev[y] = x.
next, prev := make([]int, p.N), make([]int, p.N)
for i := range p.N {
    next[i], prev[i] = -1, -1
}
var augment func(x int, seen Set) bool
augment = func(x int, seen Set) bool {
    for y := range p.N {
        if !p.Less(x, y) || seen.Has(y) {
            continue
        }
        seen.Add(y)
        if prev[y] == -1 || augment(prev[y], seen) {
            next[x], prev[y] = y, x
            return true
        }
    }
    return false
}
for x := range p.N {
    augment(x, NewSet(p.N))
}
```

Step 3 walks up from each start:

```go file=examples/D13/chaincover/chaincover.go region=chains
for x := range p.N {
    if prev[x] != -1 {
        continue
    }
    c := []int{x}
    for next[c[len(c)-1]] != -1 {
        c = append(c, next[c[len(c)-1]])
    }
    chains = append(chains, c)
}
```

Steps 4 and 5 compute $Z$ by a second search and read the antichain:

```go file=examples/D13/chaincover/chaincover.go region=antichain
// Z is the set of vertices that an alternating path from an unmatched left vertex reaches. The least vertex
// cover is (left vertices outside Z) together with (right vertices in Z). The elements with neither copy in the
// cover form the antichain.
zl, zr := NewSet(p.N), NewSet(p.N)
var stack []int
for x := range p.N {
    if next[x] == -1 {
        zl.Add(x)
        stack = append(stack, x)
    }
}
for len(stack) > 0 {
    x := stack[len(stack)-1]
    stack = stack[:len(stack)-1]
    for y := range p.N {
        if p.Less(x, y) && !zr.Has(y) {
            zr.Add(y)
            if u := prev[y]; u != -1 && !zl.Has(u) {
                zl.Add(u)
                stack = append(stack, u)
            }
        }
    }
}
for x := range p.N {
    if zl.Has(x) && !zr.Has(x) {
        antichain = append(antichain, x)
    }
}
```

Each call of `augment` visits each right vertex at most once, so it takes at most $n^2$ steps. The $n$ calls take at most $n^3$ steps. The tests of the package check the output on the numbers 1 to 10 and 1 to 100. They also check it on the subsets of sets with at most 6 elements and on 1000 random posets.

::: example ex:dlw-split-ten (The split graph of the numbers 1 to 10)
The numbers 1 to 10 have 17 pairs $x < y$: nine above $1$, four above $2$, two above $3$, one above $4$ and one above $5$. So $S(P)$ has 17 edges. @fig:dlw-split shows the matching
$$ 1^- 2^+, \quad 2^- 4^+, \quad 3^- 6^+, \quad 4^- 8^+, \quad 5^- 10^+ $$
with five edges. The starts are $1, 3, 5, 7, 9$, and the walks are the five chains of @eq:dlw-five-chains. The five vertices $1^-, \dots, 5^-$ form a vertex cover, since each pair $x < y$ has $y \ge 2x$ and so $x \le 5$. The elements with no copy in the cover are $6, 7, 8, 9, 10$, the antichain of @sec:dlw-opening.
:::

::: figure fig:dlw-split {fig=d13-dlw-split width=0.8}
The split graph of the numbers 1 to 10. The left column has the vertices $x^-$ and the right column the vertices $x^+$. Thick edges form the matching with five edges. The ringed vertices $1^-, \dots, 5^-$ are a vertex cover.
:::

::: pitfall pit:dlw-cover-edges (Only the lines of the diagram are not sufficient)
Let $a < x$, $c < x$, $x < b$ and $x < d$, with the relations that follow. The width is $2$, and $\{a, x, b\}$, $\{c, d\}$ is a chain partition, since $c < x < d$ gives $c < d$. Suppose that the graph had only the edges $a^- x^+$, $c^- x^+$, $x^- b^+$ and $x^- d^+$ of the Hasse diagram. Then a matching would have at most one edge at $x^+$ and at most one edge at $x^-$. Such a matching has at most two edges, so it gives at least $5 - 2 = 3$ chains. The edge $c^- d^+$ of $S(P)$ comes from a pair that is not a line of the diagram.
:::

The way also goes back: Kőnig's theorem is the case of height 2 of Dilworth's theorem.

::: proposition prop:dlw-konig (Kőnig from Dilworth) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Dilworth's theorem for posets of height at most $2$ implies Kőnig's theorem: each bipartite graph $G$ has $\nu(G) = \beta(G)$.
:::

::: proof
Let $G$ have the sides $X$ and $Y$ and the vertex set $V = X \cup Y$. Order $V$ by $x < y$ when $x \in X$, $y \in Y$ and $xy$ is an edge. No element of $Y$ is below another element, so no relation $u < v < z$ exists, and the relation is transitive. So it is a poset of height at most $2$.

A chain is a single vertex or the two ends of an edge. So a chain partition with $k$ chains consists of $\lvert V \rvert - k$ disjoint edges, which form a matching, and of single vertices. Conversely, a matching with $m$ edges and the other vertices form a chain partition with $\lvert V \rvert - m$ chains. So the least size of a chain partition is $\lvert V \rvert - \nu(G)$.

An antichain is a set of vertices with no edge inside, an independent set. A set $A$ is independent exactly when $V \setminus A$ meets each edge, that is, when $V \setminus A$ is a vertex cover. So $w(V) = \lvert V \rvert - \beta(G)$. Dilworth's theorem says $\lvert V \rvert - \nu(G) = \lvert V \rvert - \beta(G)$.
:::

So the two theorems imply each other. @exr:dlw-hall derives the theorem of Hall in the same way.

::: check chk:dlw-matchings

1. How many edges has the split graph of a chain with four elements? How many edges has a largest matching, and what cover does it give?
2. What is the split graph of an antichain with $n$ elements, and what does @prop:dlw-split give for it?
3. In @ex:dlw-split-ten, the edges $1^- 3^+$, $3^- 9^+$, $2^- 6^+$, $5^- 10^+$, $4^- 8^+$ also form a matching. Which chains does it give?
:::
