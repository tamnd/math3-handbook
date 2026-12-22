---
title: 2-factors
---

A regular graph of even degree can have an odd number of vertices, and then it has no 1-factor. A 2-factor has no such obstacle. Petersen proved that every regular graph of even degree has a 2-factor. His idea joins Euler circuits to Kőnig's theorem.

## Petersen's 2-factor theorem

::: theorem thm:fctr-petersen-two-factor (Petersen's 2-factor theorem) {lean="none: needs Euler tours and Kőnig's theorem on regular bipartite graphs; the proof is long"}
Let $k \ge 1$. Every $2k$-regular graph has a 2-factor.
:::

::: proof
Every vertex of $G$ has even degree, so each component of $G$ has an Euler circuit by @thm:euler-trail. Walk along these circuits and orient each edge in the direction of the walk. Each pass through a vertex enters it once and leaves it once, and this holds also at the start, since the circuit is closed. So each vertex has $k$ arcs out and $k$ arcs in.

Build a bipartite graph $H$ with two copies $v^+$ and $v^-$ of each vertex $v$. For each arc from $u$ to $v$, join $u^+$ to $v^-$. Each vertex of $H$ has degree $k$, so $H$ has a perfect matching $N$ by @cor:match-regular.

For each vertex $u$, the matching $N$ contains one edge $u^+ v^-$ and one edge $w^+ u^-$. They come from an arc $u v$ out of $u$ and an arc $w u$ into $u$. These are different edges of $G$: if they were the same edge, then $v = w$, and the edge $uv$ would carry two arcs, one in each direction. So the edges of $G$ that come from $N$ give each vertex degree exactly 2. They form a 2-factor.
:::

@fig:fctr-euler-split follows the proof on the octahedron, and @fig:fctr-two-factor shows the result.

::: figure fig:fctr-euler-split {fig=d3-fctr-euler-split width=0.8}
Left: the octahedron, a 4-regular graph, with the Euler circuit $0\,1\,3\,5\,1\,2\,3\,4\,5\,0\,2\,4\,0$ as arrows. Right: the graph $H$ with an edge $u^+ v^-$ for each arrow from $u$ to $v$. It is 2-regular, and the thick edges form a perfect matching of it.
:::

::: figure fig:fctr-two-factor {fig=d3-fctr-two-factor width=0.4}
The perfect matching of @fig:fctr-euler-split sends $0 \to 2 \to 4 \to 0$ and $1 \to 3 \to 5 \to 1$, so the 2-factor is the two triangles (solid). The other edges form the hexagon $0\,1\,2\,3\,4\,5$ (dashed), a second 2-factor.
:::

::: corollary cor:fctr-two-factorable (Regular graphs of even degree) {lean="none: rests on Petersen's 2-factor theorem"}
Every $2k$-regular graph with $k \ge 1$ is 2-factorable.
:::

::: proof
Induction on $k$. Take a 2-factor $F$ by @thm:fctr-petersen-two-factor. Then $G - F$ is $2(k - 1)$-regular. For $k = 1$ it has no edges. For $k \ge 2$ it is 2-factorable by induction, and $F$ completes the factorization.
:::

## The algorithm

The proof is an algorithm, and the code reuses two programs of D1.

::: algorithm alg:fctr-two-factor (A 2-factor from an Euler circuit)
1. find an Euler circuit of each component with @alg:hierholzer
2. for each step from $u$ to $v$ of a circuit, add the edge $u^+ v^-$ to a bipartite graph $H$
3. find a perfect matching $N$ of $H$ with @alg:bipartite-matching
4. return the edges $uv$ of $G$ with $u^+ v^- \in N$
:::

This is the function `TwoFactor` of `examples/D3/factors`. The left side of $H$ holds the vertices $u^+$ and the right side the vertices $v^-$.

```go file=examples/D3/factors/factors.go region=twofactor
n := g.N()
b := matching.Graph{L: n, R: n, Adj: make([][]int, n)}
for _, comp := range components(g) {
    local := make(map[int]int, len(comp)) // the number of each vertex inside its component
    for i, v := range comp {
        local[v] = i
    }
    var edges [][2]int
    for _, e := range g.Edges() {
        if i, ok := local[e[0]]; ok {
            edges = append(edges, [2]int{i, local[e[1]]})
        }
    }
    walk := euler.Circuit(len(comp), edges)
    for s := 0; s+1 < len(walk); s++ { // the step u -> v of the circuit
        u, v := comp[walk[s]], comp[walk[s+1]]
        b.Adj[u] = append(b.Adj[u], v)
    }
}
matchL, _, _ := matching.Max(b)
factor := make([][2]int, n)
for u, v := range matchL {
    factor[u] = [2]int{u, v} // u leaves by the edge uv
}
return factor
```

The Euler circuit and the bipartite matching take time proportional to $nm$ at most, by D1. The function `TwoFactorization` calls `TwoFactor` $k$ times and removes each factor, as in @cor:fctr-two-factorable. The test builds 300 random $2k$-regular graphs as unions of random Hamiltonian cycles, some with two components. It checks that the factors are 2-regular and partition the edges.

## Hamiltonian decompositions

The best 2-factorization uses only Hamiltonian cycles.

::: definition def:fctr-hamiltonian-decomposition (Hamiltonian decomposition)
A **Hamiltonian decomposition** of a graph is a 2-factorization in which each 2-factor is a Hamiltonian cycle.
:::

::: lean def:fctr-hamiltonian-decomposition
:::

The complete graph $K_{2k+1}$ is $2k$-regular, and Walecki found a Hamiltonian decomposition of it in the 1880s. Place $2k$ vertices on a circle and one vertex $\infty$ at the center. A zigzag of parallel chords through the circle, closed through $\infty$, is a Hamiltonian cycle. Its $k$ rotations use each edge once, as in @fig:fctr-walecki.

::: figure fig:fctr-walecki {fig=d3-fctr-walecki width=0.85}
Walecki's decomposition of $K_7$ into three Hamiltonian cycles, with 6 in the role of $\infty$. Cycle $i$ goes from 6 to $i$, zigzags across the hexagon along parallel chords to $i + 3$, and returns to 6. The vertex 6 sits off the center, so that no diameter passes through it.
:::

::: theorem thm:fctr-walecki (Walecki) {lean="none: Mathlib has no Hamiltonian decompositions; the explicit construction is long"}
For every $k \ge 1$ the complete graph $K_{2k+1}$ has a Hamiltonian decomposition.
:::

::: proof
Take the vertices $\infty$ and $0, 1, \dots, 2k - 1$, with arithmetic modulo $2k$. For $i = 0, \dots, k - 1$ let $P_i$ be the path
$$ i,\ i + 1,\ i - 1,\ i + 2,\ i - 2,\ \dots,\ i - (k - 1),\ i + k . $$
It visits $i + j$ for $0 \le j \le k$ and $i - j$ for $1 \le j \le k - 1$. These are $2k$ different numbers modulo $2k$, so $P_i$ is a Hamiltonian path of the vertices $0, \dots, 2k - 1$, with ends $i$ and $i + k$. Its edges are $\{i + j, i - j\}$, with sum $2i$, and $\{i - j, i + j + 1\}$, with sum $2i + 1$. Let $C_i$ be $P_i$ closed by the edges $\infty i$ and $\infty (i + k)$, a Hamiltonian cycle.

An edge $ab$ with $a, b \ne \infty$ lies in $P_i$ only when $a + b \equiv 2i$ or $a + b \equiv 2i + 1$. The pairs $\{2i, 2i + 1\}$ for $i = 0, \dots, k - 1$ are disjoint, so no edge lies in two paths. An edge $\infty a$ lies in $C_i$ only when $a \equiv i$ or $a \equiv i + k$, which holds for one $i$. So the cycles are edge-disjoint. They have $k(2k + 1)$ edges together, which is the number of edges of $K_{2k+1}$. So they partition the edges.
:::

The chords with the same sum $a + b$ are parallel in the drawing, which explains the zigzags of @fig:fctr-walecki.

::: algorithm alg:fctr-walecki (Walecki's construction)
1. number the vertices $0, 1, \dots, 2k$, with $2k$ in the role of $\infty$
2. for $i = 0, \dots, k - 1$, return the cycle $2k,\ i,\ i + 1,\ i - 1,\ \dots,\ i + k$, with the other vertices modulo $2k$
:::

```go file=examples/D3/factors/factors.go region=walecki
m := 2 * k
cycles := make([][]int, k)
for i := 0; i < k; i++ {
    c := []int{m, i} // the extra vertex, then the zigzag from i
    for j := 1; j < k; j++ {
        c = append(c, (i+j)%m, (i-j+m)%m)
    }
    cycles[i] = append(c, (i+k)%m)
}
return cycles
```

The test checks for $k = 1, \dots, 15$ that each cycle is Hamiltonian and that the cycles use each edge once. It also checks the round robin of D1 for $K_2, K_4, \dots, K_{20}$ in the same way.

::: check chk:fctr-two-factors
1. In @fig:fctr-euler-split, find another perfect matching of $H$. Which 2-factor does it give?
2. Let $k = 1$, so that $G$ is a union of disjoint cycles. What is the graph $H$ of the proof, and which 2-factor does the proof return?
3. Write down the cycle $C_1$ of Walecki's construction for $k = 3$, and compare it with @fig:fctr-walecki.
:::
