---
title: Algorithms
---

No efficient test for a Hamiltonian cycle is known. The problem is NP-complete; it is one of Karp's 21 problems [@karp1972]. D12 Algorithms and D14 Computational Complexity explain what this means. So the sufficient conditions of this chapter cannot have a converse that is easy to check, unless P = NP. This section gives an exact algorithm that is much faster than a search through all orders, and a fast heuristic for dense graphs.

## Dynamic programming over subsets

A search through all orders of the vertices takes time proportional to $n!$. Bellman, and in the same year Held and Karp, gave a method based on sets [@bellman1962; @held1962]. Fix a vertex $0$. For a set $S$ that contains $0$ and a vertex $v \in S$, let $R(S, v)$ be true when some path from $0$ to $v$ has vertex set exactly $S$.

::: theorem thm:ham-held-karp (Bellman, Held and Karp) {lean="none: a statement about the running time of an algorithm"}
The value $R(\{0\}, 0)$ is true, and for $\lvert S \rvert \ge 2$ and $v \in S - \{0\}$,
$$ R(S, v) = \bigvee_{w \in S - \{v\},\ wv \in E} R(S - \{v\}, w) . $$
The graph $G$ with $n \ge 3$ is Hamiltonian if and only if $R(V, v)$ holds for some neighbour $v$ of $0$. The test takes time proportional to $2^n n^2$.
:::

::: proof
A path from $0$ to $v \ne 0$ with vertex set $S$ consists of a path from $0$ to a neighbour $w$ of $v$ with vertex set $S - \{v\}$, followed by the edge $wv$. This gives the recurrence. A Hamiltonian cycle through $0$ is a path from $0$ to a neighbour $v$ of $0$ through all vertices, together with the edge $v0$. There are $2^{n-1}$ sets $S$ and at most $n$ choices of $v$, and each value takes at most $n$ steps.
:::

The program computes the values forward. It stores, for each set $S$ as a bit mask, the set of the ends $v$ with $R(S, v)$ true as a second bit mask.

::: algorithm alg:ham-held-karp (Held-Karp)
1. put $R(\{0\}) = \{0\}$
2. for the sets $S$ that contain $0$, in increasing order of the masks: for each $v \in R(S)$ and each neighbour $w \notin S$ of $v$, add $w$ to $R(S \cup \{w\})$
3. return true when $R(V)$ contains a neighbour of $0$
:::

```go file=examples/D3/hamilton/hamilton.go region=heldkarp
reach := make([]uint32, 1<<n)
reach[1] = 1 // the path with the vertex 0 only
// the sets s that contain 0, in increasing order
for s := 1; s < 1<<n; s += 2 {
    for v := 0; v < n; v++ {
        if reach[s]>>v&1 == 0 {
            continue
        }
        for _, w := range g.Neighbors(v) {
            if s>>w&1 == 0 {
                reach[s|1<<w] |= 1 << w
            }
        }
    }
}
all := 1<<n - 1
end := -1
for _, v := range g.Neighbors(0) {
    if reach[all]>>v&1 == 1 {
        end = v // a Hamiltonian path from 0 to a neighbour of 0
    }
}
```

The order of the masks is correct, since $S \cup \{w\}$ is a larger number than $S$. @fig:ham-held-karp shows the table for a small graph. The function `HeldKarp` then walks back through the table to recover a cycle. The test compares it with a backtracking search on random graphs with at most 11 vertices. The same recurrence with lengths in place of truth values solves the [traveling salesman problem]{.idx} in time proportional to $2^n n^2$. For that problem, no algorithm with time $c^n$ for a constant $c < 2$ is known.

::: figure fig:ham-held-karp {fig=d3-ham-held-karp width=0.75}
The table $R$ for the 5-cycle $0 1 2 3 4$ with the chords $13$ and $24$. A row is a set $S$ that contains $0$, and a dot in column $v$ means that $R(S, v)$ holds. The last row contains the neighbours $1$ and $4$ of $0$, so the graph is Hamiltonian.
:::

## Pósa's rotations

For large dense graphs, a randomized search works well. Let $P = x_0 x_1 \dots x_k$ be a path with end $v = x_k$. If $v$ has a neighbour $x_i$ with $i < k - 1$, then
$$ x_0 \dots x_i \, x_k x_{k-1} \dots x_{i+1} $$
is a path on the same vertices with the new end $x_{i+1}$. This is a [rotation]{.idx}, as in the proof of Dirac's theorem in D1 (@fig:dirac-rotation). Pósa used rotations to show that random graphs with about $c\, n \log n$ edges are almost surely Hamiltonian [@posa1976].

::: algorithm alg:ham-posa (Pósa's heuristic)
1. start a path at a random vertex
2. repeat: let $v$ be the end of the path. If the path has all $n$ vertices and $v$ is adjacent to the start, return the cycle
3. pick a random neighbour $w$ of $v$. If $w$ is off the path, extend the path by $w$. If $w$ is on the path and not the vertex before $v$, rotate at $w$
4. stop after a fixed number of steps
:::

```go file=examples/D3/hamilton/hamilton.go region=posa
path := []int{rng.IntN(n)}
pos := make([]int, n) // pos[v] is the place of v on the path, or -1
for v := range pos {
    pos[v] = -1
}
pos[path[0]] = 0
for ; steps > 0; steps-- {
    v := path[len(path)-1]
    if len(path) == n && g.HasEdge(v, path[0]) {
        return path // the path closes to a Hamiltonian cycle
    }
    nb := g.Neighbors(v)
    if len(nb) == 0 {
        return nil
    }
    w := nb[rng.IntN(len(nb))]
    switch {
    case pos[w] < 0: // extend the path by w
        pos[w] = len(path)
        path = append(path, w)
    case pos[w] < len(path)-2: // rotate: reverse the part after w
        slices.Reverse(path[pos[w]+1:])
        for i := pos[w] + 1; i < len(path); i++ {
            pos[path[i]] = i
        }
    }
}
return nil
```

The heuristic can fail, so a result of nil proves nothing. When it returns a cycle, the cycle is correct, and the test checks it. On 200 random graphs with $n$ between 20 and 99 and edge probability $0.3$, the test asks for at least 190 cycles within $100 n^2$ steps. On the Petersen graph it must fail, by @thm:ham-petersen.

Why do rotations help? Fix the start $x_0$ of a longest path, and let $R$ be the set of the ends that rotations can reach. Pósa's lemma states that $\lvert N(R) \rvert \le 2 \lvert R \rvert - 1$ (@exr:ham-posa-lemma). In a graph where every small set has many neighbours, $R$ must be large. Then one of the many end pairs is likely to be an edge, which closes the path to a cycle.

::: check chk:ham-algorithms
1. How many values $R(S, v)$ does @thm:ham-held-karp use for $n = 20$? Compare with $19!$.
2. Rotate the path $1 2 3 4 5 6$ at the edge $6 3$. What is the new path?
3. Why does the heuristic skip the case where $w$ is the vertex before $v$?
:::
