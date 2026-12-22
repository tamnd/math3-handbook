---
title: Dirac and Ore
---

D1 defined a Hamiltonian cycle as a cycle through all vertices (@def:hamiltonian-cycle). We name the graphs that have one, and the paths that do the same job without the return.

::: definition def:ham-hamiltonian-path (Hamiltonian paths and graphs)
A **Hamiltonian path** of a graph $G$ is a path that contains every vertex of $G$. A **Hamiltonian graph** is a graph with a Hamiltonian cycle. A **traceable graph** is a graph with a Hamiltonian path.
:::

::: lean def:ham-hamiltonian-path
:::

A Hamiltonian graph is traceable: remove one edge of the cycle. The converse fails. The path $P_n$ is traceable, and for $n \ge 3$ it has no cycle at all. The two questions are close, and one trick turns the second into the first. The *join* $G \vee K_1$ is the graph $G$ with one new vertex $y$ that is adjacent to every vertex of $G$.

::: proposition prop:ham-traceable (Paths from cycles)
A graph $G$ with at least two vertices is traceable if and only if $G \vee K_1$ is Hamiltonian.
:::

::: proof
Let $v_1, \dots, v_n$ be a Hamiltonian path of $G$. Then $y, v_1, \dots, v_n, y$ is a Hamiltonian cycle of $G \vee K_1$. Conversely, remove $y$ from a Hamiltonian cycle of $G \vee K_1$. What is left is a path through all vertices of $G$.
:::

::: lean prop:ham-traceable
:::

## The crossing argument

The proof of Dirac's theorem in D1 has one step that does the real work. A path through some vertices closes to a cycle through the same vertices when its two ends have many neighbours. We isolate this step.

::: lemma lem:ham-crossing (The crossing lemma) {lean="none: the crossing argument on a Hamiltonian path is long; the D1 proof of Dirac's theorem has about 200 lines"}
Let $G$ have $n \ge 3$ vertices, and let $v_1, \dots, v_n$ be a Hamiltonian path of $G$. If $v_1$ and $v_n$ are not adjacent and $\deg(v_1) + \deg(v_n) \ge n$, then $G$ is Hamiltonian.
:::

::: proof
Let $A$ be the set of indices $i$ with $v_1 v_{i+1} \in E(G)$, and let $B$ be the set of indices $i$ with $v_i v_n \in E(G)$. Every neighbour of $v_1$ is some $v_{i+1}$ with $1 \le i \le n - 2$, since $v_1 v_n$ is not an edge. In the same way, every neighbour of $v_n$ is some $v_i$ with $2 \le i \le n - 1$. So $A$ and $B$ are subsets of $\{1, \dots, n - 1\}$, with
$$ \lvert A \rvert + \lvert B \rvert = \deg(v_1) + \deg(v_n) \ge n > n - 1 . $$
So some index $i$ lies in both sets. Then $v_1 v_{i+1}$ and $v_i v_n$ are edges, and
$$ v_1, v_2, \dots, v_i, v_n, v_{n-1}, \dots, v_{i+1}, v_1 $$
is a Hamiltonian cycle.
:::

@fig:ham-crossing shows the count. The edges at $v_1$ go above the line and the edges at $v_n$ go below. Two of them cross over the same gap $v_i v_{i+1}$, and the cycle drops that gap.

::: figure fig:ham-crossing {fig=d3-ham-crossing width=0.8}
The crossing lemma for $n = 9$. The vertex $v_1$ has the neighbours $v_2, v_3, v_5, v_7, v_8$, so $A = \{1, 2, 4, 6, 7\}$. The vertex $v_9$ has the neighbours $v_3, v_4, v_6, v_8$, so $B = \{3, 4, 6, 8\}$. The index $4$ lies in both sets, and the cycle uses $v_1 v_5$ and $v_4 v_9$ in place of the dashed edge $v_4 v_5$.
:::

## Ore's theorem

Dirac asks for a large degree at every vertex. Ore saw that the proof only needs large degrees at the two ends of the path, and these ends are not adjacent [@ore1960].

::: theorem thm:ham-ore (Ore's theorem) {lean="none: rests on the crossing lemma"}
Let $G$ have $n \ge 3$ vertices, and suppose that $\deg(u) + \deg(v) \ge n$ for every two vertices $u$ and $v$ that are not adjacent. Then $G$ is Hamiltonian.
:::

::: proof
Suppose that $G$ is not Hamiltonian. Add edges to $G$ one by one as long as the graph stays non-Hamiltonian, and let $H$ be the final graph. Adding edges does not lower any degree, so $H$ satisfies the condition too. The complete graph $K_n$ is Hamiltonian, so $H \ne K_n$. Let $u$ and $v$ be two vertices that are not adjacent in $H$. By the choice of $H$, the graph $H + uv$ has a Hamiltonian cycle, and this cycle uses the edge $uv$. Remove the edge $uv$ from it. The result is a Hamiltonian path of $H$ from $u$ to $v$. Since $\deg_H(u) + \deg_H(v) \ge n$, @lem:ham-crossing shows that $H$ is Hamiltonian, a contradiction.
:::

Dirac's theorem follows: if every degree is at least $n/2$, then every pair has a degree sum of at least $n$. Ore's condition is weaker. Take $K_{n-1}$ with $n \ge 5$, and add a vertex $x$ adjacent to two of its vertices. A vertex $w$ that is not adjacent to $x$ has degree $n - 2$, so $\deg(x) + \deg(w) = n$. Ore's theorem applies, while Dirac's does not, since $\deg(x) = 2 < n/2$.

The bound $n$ cannot go down to $n - 1$. Take two complete graphs $K_{k+1}$ that share one vertex $w$. The graph has $n = 2k + 1$ vertices. Two vertices that are not adjacent lie in different blocks and have degree $k$ each, so the degree sum is $2k = n - 1$. The graph has a cut vertex $w$, and $G - w$ has two components, so $G$ has no Hamiltonian cycle by @prop:conn-hamilton-components. @exr:ham-ore-edges uses Ore's theorem to find the largest number of edges of a graph without a Hamiltonian cycle.

The same method gives Hamiltonian paths. If $\deg(u) + \deg(v) \ge n - 1$ for every two vertices that are not adjacent, then $G \vee K_1$ has $n + 1$ vertices, and the degree sums in it are at least $n + 1$. Ore's theorem and @prop:ham-traceable show that $G$ is traceable.

::: check chk:ham-ore
1. Does Ore's theorem apply to $K_{3,3}$? To $K_{3,4}$?
2. In the proof of @lem:ham-crossing, why can the index $i = n - 1$ not lie in $A$?
3. Add two vertices $x$ and $y$ to $K_5$, each adjacent to the same two vertices $a$ and $b$ of $K_5$. Does Ore's theorem apply? Is the graph Hamiltonian?
:::
