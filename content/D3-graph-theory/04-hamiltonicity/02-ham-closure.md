---
title: The closure
---

The proof of Ore's theorem adds edges until the graph is about to become Hamiltonian. Bondy and Chvátal turned this around [@bondy1976]. They add edges that cannot change the answer, and they look at the final graph.

## One edge at a time

The crossing lemma gives more than Ore's theorem. It says that one edge between two vertices with a large degree sum does not matter.

::: theorem thm:ham-closure (Bondy and Chvátal) {lean="none: rests on the crossing lemma"}
Let $G$ have $n \ge 3$ vertices, and let $u$ and $v$ be two vertices that are not adjacent, with $\deg(u) + \deg(v) \ge n$. Then $G$ is Hamiltonian if and only if $G + uv$ is Hamiltonian.
:::

::: proof
If $G$ is Hamiltonian, so is $G + uv$. Conversely, let $C$ be a Hamiltonian cycle of $G + uv$. If $C$ does not use $uv$, it is a Hamiltonian cycle of $G$. Otherwise $C - uv$ is a Hamiltonian path of $G$ from $u$ to $v$, and @lem:ham-crossing gives a Hamiltonian cycle of $G$.
:::

So we may add such edges, and then add more with the new degrees, as long as there is one.

::: definition def:ham-closure (Closure)
Let $G$ have $n$ vertices. Add an edge $uv$ between two vertices that are not adjacent with $\deg(u) + \deg(v) \ge n$, with the degrees in the current graph, as long as such a pair exists. The result is the **closure of a graph** $G$, written $\operatorname{cl}(G)$.
:::

::: lean def:ham-closure
:::

The definition depends on a choice of the order of the edges. The next proposition shows that the result does not.

::: proposition prop:ham-closure-unique (The closure is well defined) {lean="none: Mathlib has no Hamiltonian closure; the proof that it is unique is long"}
Every order of adding edges gives the same graph $\operatorname{cl}(G)$.
:::

::: proof
Let two orders add the edges $e_1, \dots, e_r$ and $f_1, \dots, f_s$, and let $G_1 = G + \{e_1, \dots, e_r\}$ and $G_2 = G + \{f_1, \dots, f_s\}$ be the final graphs. We show that every $e_i$ lies in $G_2$. If not, let $e_i = uv$ be the first one that does not. Then $G + \{e_1, \dots, e_{i-1}\}$ is a subgraph of $G_2$. In the first graph, $\deg(u) + \deg(v) \ge n$, since the first order added $uv$. Degrees in $G_2$ are at least as large, so $u$ and $v$ are not adjacent in $G_2$ and have a degree sum of at least $n$. Then the second order could add $uv$, and it did not stop. This is a contradiction. So $G_1 \subseteq G_2$, and $G_2 \subseteq G_1$ in the same way.
:::

Each step adds an edge with the condition of @thm:ham-closure, so the theorem passes along the whole chain.

::: corollary cor:ham-dirac-again (Closure criterion) {lean="none: rests on thm:ham-closure"}
A graph $G$ with $n \ge 3$ vertices is Hamiltonian if and only if $\operatorname{cl}(G)$ is Hamiltonian. In particular, $G$ is Hamiltonian if $\operatorname{cl}(G) = K_n$.
:::

Under Ore's condition, every pair that is not adjacent can be added at once, so $\operatorname{cl}(G) = K_n$. Ore's theorem and Dirac's theorem are special cases. @fig:ham-closure shows a graph for which neither applies, and its closure is still complete.

::: figure fig:ham-closure {fig=d3-ham-closure width=1.0}
The closure of a graph $G$ on 7 vertices. Each dot is labeled by its degree. (a) The graph $G$, with 11 edges. (b), (c), (d) Each round adds, in color, every pair that is not adjacent and has a degree sum of at least 7 in the previous panel. The rounds add 3, 4 and 3 edges, and the closure is $K_7$. So $G$ is Hamiltonian.
:::

## The algorithm

The closure is easy to compute. The function `Closure` of `examples/D3/hamilton` follows the definition.

::: algorithm alg:ham-closure (The closure)
1. copy $G$
2. repeat: for every pair $u, v$ that is not adjacent, add $uv$ if $\deg(u) + \deg(v) \ge n$
3. stop after a pass that adds no edge, and return the graph
:::

```go file=examples/D3/hamilton/hamilton.go region=closure
n := g.N()
c := graphs.New(n)
for _, e := range g.Edges() {
    _ = c.AddEdge(e[0], e[1])
}
for added := true; added; {
    added = false
    for u := 0; u < n; u++ {
        for v := u + 1; v < n; v++ {
            if !c.HasEdge(u, v) && c.Degree(u)+c.Degree(v) >= n {
                _ = c.AddEdge(u, v)
                added = true
            }
        }
    }
}
return c
```

A pass takes time proportional to $n^2$, and each pass except the last adds an edge, so the time is at most proportional to $n^4$. The test checks @cor:ham-dirac-again on 2000 random graphs with at most 10 vertices: the exact search of @sec:ham-algorithms finds a Hamiltonian cycle in $G$ exactly when it finds one in $\operatorname{cl}(G)$.

## Chvátal's condition

Ore's condition looks at pairs of vertices. Chvátal found a condition that looks only at the list of degrees [@chvatal1972b]. Sort the degrees of $G$ as $d_1 \le d_2 \le \dots \le d_n$.

::: theorem thm:ham-chvatal-degree (Chvátal's theorem) {lean="none: rests on the closure theorem and a long count of degrees"}
Let $G$ have $n \ge 3$ vertices and degrees $d_1 \le \dots \le d_n$. Suppose that for every $i$ with $1 \le i < n/2$,
$$ d_i \le i \implies d_{n-i} \ge n - i . $$
Then $G$ is Hamiltonian.
:::

::: proof
We show that $H = \operatorname{cl}(G)$ is complete. First, $G$ has no isolated vertex. If $d_1 = 0$, the condition for $i = 1$ gives $d_{n-1} \ge n - 1$, so two vertices are adjacent to all others, also to the isolated one. This is impossible.

Suppose that $H$ is not complete. Among the pairs of vertices that are not adjacent in $H$, choose $u, v$ with $\deg_H(u) + \deg_H(v)$ as large as possible, and with $\deg_H(u) \le \deg_H(v)$. Since $H$ is closed, $\deg_H(u) + \deg_H(v) \le n - 1$. Let $i = \deg_H(u)$. Then $1 \le i \le (n - 1)/2 < n/2$.

Every vertex $w \ne v$ that is not adjacent to $v$ has $\deg_H(w) \le \deg_H(u) = i$, by the choice of the pair. There are $n - 1 - \deg_H(v) \ge i$ such vertices. So at least $i$ vertices have degree at most $i$ in $H$, and so in $G$, since $G \subseteq H$. This gives $d_i \le i$, and the condition gives $d_{n-i} \ge n - i$.

In the same way, every vertex $w \ne u$ that is not adjacent to $u$ has $\deg_H(w) \le \deg_H(v) \le n - 1 - i$. There are $n - 1 - i$ such vertices. With $u$ itself, whose degree is $i \le n - 1 - i$, at least $n - i$ vertices have degree at most $n - 1 - i$ in $H$, and so in $G$. This gives $d_{n-i} \le n - 1 - i$, a contradiction. So $H = K_n$, and @cor:ham-dirac-again finishes the proof.
:::

@fig:ham-degree-sequence reads the condition off a plot of the degrees. A column $i$ that stays at or below the staircase $d = i$ needs a partner: the column $n - i$ must reach the height $n - i$.

::: figure fig:ham-degree-sequence {fig=d3-ham-degree-sequence width=0.7}
The degrees $2, 3, 3, 4, 6, 6, 7, 7, 8, 8$ of a graph on 10 vertices. The columns $3$ and $4$ do not rise above the dashed staircase, so the columns $7$ and $6$ must reach the heights $7$ and $6$, and they do. Every graph with these degrees is Hamiltonian. Ore's condition fails for each of them: the vertex of degree 2 is not adjacent to 7 vertices, and at least one of these has degree at most 7.
:::

The function `Chvatal` tests the condition in time proportional to $n \log n$, for the sorting.

```go file=examples/D3/hamilton/hamilton.go region=chvatal
d := g.Degrees()
slices.Sort(d)
n := len(d)
for i := 1; 2*i < n; i++ {
    if d[i-1] <= i && d[n-i-1] < n-i {
        return false
    }
}
return true
```

The test confirms that the closure of every graph that passes `Chvatal` is complete. The converse fails. The graph of @fig:ham-closure has the degrees $2, 3, 3, 3, 3, 4, 4$. For $i = 3$, $d_3 = 3$ and $d_4 = 3 < 4$, so Chvátal's condition fails, but the closure is complete.

Chvátal's condition is the best possible of its kind. If a sequence fails it, some graph whose degrees are at least as large term by term is not Hamiltonian [@chvatal1972b]. An earlier condition of Pósa [@posa1962] is a special case.

::: corollary cor:ham-posa (Pósa's theorem) {lean="none: rests on Chvátal's theorem"}
Let $G$ have $n \ge 3$ vertices. Suppose that for every $k$ with $1 \le k < (n - 1)/2$, fewer than $k$ vertices have degree at most $k$, and that at most $(n - 1)/2$ vertices have degree at most $(n - 1)/2$. Then $G$ is Hamiltonian.
:::

@exr:ham-posa derives it from @thm:ham-chvatal-degree.

::: check chk:ham-closure
1. Compute the closure of the path $P_4$ and of the cycle $C_5$.
2. Let $G$ be $K_{3,3}$ minus one edge. Compute $\operatorname{cl}(G)$.
3. Does the sequence $2, 2, 4, 4, 4, 4$ pass Chvátal's condition? Does $3, 3, 3, 3, 3, 3, 3, 3$?
:::
