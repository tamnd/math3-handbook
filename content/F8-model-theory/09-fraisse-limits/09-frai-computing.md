---
title: Computing with the random graph
---

The digits graph is a copy of $\mathfrak{R}$ that a program can use: the adjacency of two numbers is one look at a binary digit. This section computes witnesses in it, and then it looks for finite graphs that satisfy the extension axioms up to a given size. The package `randomgraph` has the programs, and its tests check each number of this section.

## Witnesses in the digits graph

::: algorithm alg:frai-witness (Smallest witness)
Input: disjoint finite sets $U$ and $V$ of natural numbers. Output: the smallest witness for $U$ and $V$ in the digits graph.

1. For $z = 0, 1, 2, \dots$ in turn: if $z \notin U \cup V$, $z$ is joined to each $u \in U$, and $z$ is joined to no $v \in V$, return $z$.

:::

The search ends, since the proof of @prop:frai-digits gives the witness $2^m + \sum_{u \in U} 2^u$. So the smallest witness is at most this number, and the search tests no number above it.

```go file=examples/F8/randomgraph/frai_graph.go region=witness
for z := 0; z < limit; z++ {
    if IsWitness(adj, z, U, V) {
        return z
    }
}
return -1
```

The table compares the smallest witness with the witness of the formula.

| $U$ | $V$ | smallest witness | formula |
|:---|:---|---:|---:|
| $\{0, 1\}$ | $\{2\}$ | $3$ | $11$ |
| $\{0, 1, 3\}$ | $\{2\}$ | $11$ | $27$ |
| $\{1, 2\}$ | $\{0, 3\}$ | $6$ | $22$ |
| $\{3, 5\}$ | $\{0, 1\}$ | $40$ | $104$ |

For the last row, a witness $z > 5$ has the digit $1$ at the places of $2^3$ and $2^5$, so $z \geq 2^3 + 2^5 = 40$. Below $5$ only $0$ and $2$ are joined to $5$, but $0$ lies in $V$, and $2$ is not joined to $3$. So the smallest witness can be far from $U \cup V$, but it is never larger than the formula.

## Finite graphs with the extension axioms

Say that a finite graph has the *extension property for $m$* if it satisfies each extension axiom for $k$ and $l$ with $k + l = m$. For a graph with at least $m$ vertices this gives the axioms with $k + l < m$ too. Indeed, add vertices to $V$ until $U \cup V$ has $m$ elements; a witness for the larger pair is a witness for the smaller pair.

If $f(n, m) < 1$ in @lem:frai-count, then some graph on $\{1, \dots, n\}$ has the extension property for $m$. So there are such graphs with $5$, $28$, $111$ and $363$ vertices for $m = 1, 2, 3, 4$. The proof of the lemma does not tell us which graph to take. A program can take a graph with random edges and test it, but there is also a graph that we can write down.

Let $q$ be a prime power with $q \equiv 1 \pmod{4}$, and let $\mathbb{F}_q$ be the field with $q$ elements. The *Paley graph* $P_q$ has the vertex set $\mathbb{F}_q$, and $a \neq b$ are joined if $a - b$ is a nonzero square. The relation is symmetric. The multiplicative group of $\mathbb{F}_q$ is cyclic of the order $q - 1$, which is divisible by $4$, so it has an element $i$ of the order $4$. Then $i^2 = -1$, and $-1$ is a square, so $b - a = -(a - b)$ is a square when $a - b$ is one. The squares are half of the nonzero elements, so each vertex has $(q - 1)/2$ neighbors, and $P_q$ has $q (q - 1)/4$ edges. @fig:frai-paley shows $P_{13}$.

::: figure fig:frai-paley {fig=f8-frai-paley width=0.6}
The Paley graph $P_{13}$. The vertices are the elements $0, 1, \dots, 12$ of $\mathbb{F}_{13}$, and $a$ and $b$ are joined if $a - b$ is one of the squares $1, 3, 4, 9, 10, 12$. It has $39$ edges, and each vertex has $6$ neighbors.
:::

To test the extension property for $m$, the program runs through all subsets $S$ with $m$ elements, all $2^m$ ways to cut $S$ into $U$ and $V$, and all candidates $z$. This is about $\binom{q}{m} 2^m q$ steps. For $\mathbb{F}_9$, $\mathbb{F}_{25}$ and $\mathbb{F}_{49}$ the program uses the numbers $a + b x$ with $a, b$ modulo $p$ and $x^2 = r$, where $r$ is the smallest number that is not a square modulo $p$.

The results for $m = 1$ and $m = 2$ are the following. The graph $P_5$, the $5$-cycle, has the extension property for $1$ but not for $2$: two adjacent vertices have no common neighbor. The graphs $P_9$, $P_{13}$, $P_{17}$ and $P_{25}$ have the extension property for $2$. So $P_9$ is the smallest Paley graph with it. It is the graph of the moves of a rook of Section 9.8. Indeed, with $x^2 = 2$ the nonzero squares of $\mathbb{F}_9$ are $1, 2, x, 2x$, so $a + b x$ and $c + d x$ are joined if $a = c$ or $b = d$, but not both. An exercise asks for the smallest Paley graph with the extension property for $3$.

Suppose that for each $m$ all large Paley graphs had the extension property for $m$. Then they would give a second proof that $\mathfrak{R}$ is pseudofinite. We do not prove this here; the program tests small $m$ only.

::: check chk:frai-computing

1. Check by hand that $40$ is a witness for $U = \{3, 5\}$ and $V = \{0, 1\}$ in the digits graph.
2. Why is $P_{13}$ not a graph with the extension property for $m = 13$?
3. Which numbers between $1$ and $12$ are squares modulo $13$?

:::
