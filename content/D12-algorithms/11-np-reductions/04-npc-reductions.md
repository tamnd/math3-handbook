---
title: Polynomial-time reductions
---

## Reductions

A reduction solves one problem with an algorithm for another. Chapter 9 reduced bipartite matching to maximum flow. This chapter uses the simplest form of reduction: a translation of instances that keeps the answer.

::: definition def:npc-reduction (Polynomial-time reduction)
A **polynomial-time reduction** from a decision problem $A$ to a decision problem $B$ is a function $f: \{0, 1\}^* \to \{0, 1\}^*$ that a machine computes in polynomial time, such that for all $x$
$$
x \in A \iff f(x) \in B .
$$
If one exists, write $A \le_p B$.
:::

::: lean def:npc-reduction
:::

@fig:npc-reduction draws the definition. To prove that $f$ is a reduction, three things must be shown: $f$ takes polynomial time; a yes instance goes to a yes instance; and a no instance goes to a no instance. The last is often shown in the contrapositive form: if $f(x) \in B$, then $x \in A$. The reduction does not need to know whether $x \in A$. It only builds $f(x)$.

::: figure fig:npc-reduction {fig=d12-npc-reduction width=0.85}
A reduction $f$ from $A$ to $B$. It sends each yes instance of $A$ to a yes instance of $B$, shaded, and each no instance to a no instance. It need not be one to one or onto.
:::

$A \le_p B$ says that $A$ is not harder than $B$, up to a polynomial. The two rules below make this exact.

::: theorem thm:npc-reduction-transitive (Reductions compose) {lean="none: the proof composes two machines, and Mathlib has no composition of machines with several stacks"}
If $A \le_p B$ and $B \le_p C$, then $A \le_p C$.
:::

::: proof
Let $f$ and $g$ be the reductions, computed in at most $p(n)$ and $q(n)$ steps on inputs of length $n$, with polynomials $p$ and $q$ with nonnegative coefficients. A machine writes at most one symbol in each step, so $|f(x)| \le |x| + p(|x|)$. Compute $g(f(x))$ by running the first machine and then the second. This takes at most $p(n) + q(n + p(n))$ steps, a polynomial in $n = |x|$. And $x \in A \iff f(x) \in B \iff g(f(x)) \in C$.
:::

::: proposition prop:npc-p-closed (P and NP are closed under reductions) {lean="none: the proof composes two machines, and Mathlib has no composition of machines with several stacks"}
Let $A \le_p B$. If $B \in \mathrm{P}$, then $A \in \mathrm{P}$. If $B \in \mathrm{NP}$, then $A \in \mathrm{NP}$.
:::

::: proof
Let $f$ be the reduction. If a machine decides $B$ in polynomial time, then computing $f(x)$ and running that machine on it decides $A$, with the time bound of the proof of @thm:npc-reduction-transitive. If $V$ and $p$ form a verifier for $B$, let $V'(x, y) = V(f(x), y)$, with the polynomial $p'(n) = p(n + r(n))$, where $r$ bounds the time of $f$ and both polynomials have nonnegative coefficients. Then $x \in A$ if and only if $f(x) \in B$, if and only if some $y$ with $|y| \le p(|f(x)|) \le p'(|x|)$ has $V(f(x), y) = 1$.
:::

So if $A \le_p B$ and $A$ is not in P, then $B$ is not in P. Reductions transfer hardness forward and algorithms backward.

## Independent sets, cliques and covers

The first reductions come from D1. A set $S$ of vertices is independent in $G$ when no two of its vertices are adjacent. In the complement $\overline G$, two distinct vertices are adjacent exactly when they are not adjacent in $G$ (@def:complement-graph). So $S$ is independent in $G$ if and only if $S$ is a clique of $\overline G$.

::: proposition prop:npc-independent-clique (Independent set and clique)
The map $(G, k) \mapsto (\overline G, k)$ is a polynomial-time reduction from INDEPENDENT-SET to CLIQUE, and also from CLIQUE to INDEPENDENT-SET.
:::

::: proof
$G$ has an independent set of $k$ vertices if and only if $\overline G$ has a clique of $k$ vertices, by the remark above. The complement of the complement is $G$, so the same holds with the roles exchanged. Flipping the entries of the adjacency matrix off the diagonal takes $O(n^2)$ steps.
:::

::: lean prop:npc-independent-clique
:::

@fig:npc-complement shows an example. The Go function is one line.

::: figure fig:npc-complement {fig=d12-npc-complement width=0.8}
Left: a graph $G$, the 6-cycle with one chord, and the independent set $\{0, 2, 4\}$. Right: the complement $\overline G$, in which the same set is a triangle. Both are the largest of their kind, of size 3.
:::

```go file=examples/D12/np/reduce.go region=reduce-independent-clique
return g.Complement(), k
```

A [[vertex-cover|vertex cover]] of $G$ is a set $C$ of vertices that meets every edge (@def:vertex-cover). Let VERTEX-COVER be the set of the pairs $(G, k)$ such that $G$ has a vertex cover of at most $k$ vertices.

::: proposition prop:npc-cover-independent (Vertex cover and independent set)
A set $S$ of vertices of $G$ is independent if and only if $V \setminus S$ is a vertex cover. So $(G, k) \mapsto (G, n - k)$ is a polynomial-time reduction from INDEPENDENT-SET to VERTEX-COVER, and back, where $n$ is the number of vertices.
:::

::: proof
$S$ is independent if and only if no edge has both ends in $S$, that is, every edge has an end in $V \setminus S$. So $G$ has an independent set of $k$ vertices if and only if it has a vertex cover of $n - k$ vertices. A cover of fewer vertices can be made larger by adding vertices, so "at most $n - k$" gives the same answer. The map computes $n - k$ and copies $G$.
:::

::: lean prop:npc-cover-independent
:::

The tests check both propositions on all graphs with at most 6 vertices, by a search through all subsets.

## Hamiltonian paths and cycles

A Hamiltonian path of $G$ is a path that passes through every vertex once. Let HAM-PATH be the set of the graphs that have one. A path is a cycle without its closing edge, so a new vertex can close it.

::: proposition prop:npc-path-cycle (Hamiltonian path and cycle) {lean="none: the proof turns a Hamiltonian path into a cycle through the new vertex and back, and it is long"}
For a graph $G$ with $n \ge 2$ vertices, let $G^+$ be $G$ with a new vertex $z$ joined to all vertices of $G$. Then $G$ has a Hamiltonian path if and only if $G^+$ has a Hamiltonian cycle. So HAM-PATH $\le_p$ HAM-CYCLE.
:::

::: proof
If $v_1, \dots, v_n$ is a Hamiltonian path of $G$, then $z, v_1, \dots, v_n, z$ is a Hamiltonian cycle of $G^+$, since $z$ is adjacent to $v_1$ and to $v_n$. It has $n + 1 \ge 3$ vertices. Conversely, a Hamiltonian cycle of $G^+$ passes through $z$ once, as $\dots, v_1, z, v_n, \dots$. Remove $z$ and its two edges. What is left is a path through all vertices of $G$, with edges of $G$ only.

For the reduction, let $f(G) = G^+$ when $n \ge 2$. A graph with at most one vertex has a Hamiltonian path, the empty path or the single vertex, and $f$ sends it to a fixed yes instance, the triangle. Building $G^+$ takes $O(n^2)$ steps.
:::

```go file=examples/D12/np/reduce.go region=reduce-path-cycle
n := len(g)
h := NewGraph(n+1, nil)
for u := 0; u < n; u++ {
    copy(h[u], g[u])
    h[u][n], h[n][u] = true, true // the new vertex n sees every vertex
}
return h
```

@fig:npc-path-cycle shows the construction. A reduction in the other direction, from cycles to paths, also exists, and it needs more care. Chapter 12 proves that both problems are NP-complete, and then each reduces to the other by @thm:npc-complete-in-p.

::: figure fig:npc-path-cycle {fig=d12-npc-path-cycle width=0.7}
A graph $G$ on the vertices 0 to 4, with the Hamiltonian path 0, 1, 2, 3, 4 in the accent colour. Vertex 0 has one neighbour, so $G$ has no Hamiltonian cycle. The new vertex $z$ is joined to all vertices by dashed edges, and the edges $z0$ and $z4$ close the path into a Hamiltonian cycle of $G^+$.
:::

::: check chk:npc-reductions
1. What does the reduction of @prop:npc-independent-clique produce for the complete graph $K_4$ and $k = 2$? Is the answer yes?
2. A graph has 10 vertices, and its largest independent set has 4 vertices. What is the size of its smallest vertex cover?
3. Why does @prop:npc-path-cycle fail for a graph with one vertex without the special case?
:::
