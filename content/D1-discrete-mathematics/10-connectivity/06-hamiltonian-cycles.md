---
title: Hamiltonian cycles
---

Euler's question asks for a round trip that uses each edge once. The same question for vertices asks for a round trip that visits each vertex once. It sounds like a twin of Euler's question, but it is much harder. No condition that a program can test fast is known, and the best general results give conditions that are enough but not needed.

## Hamilton's game

::: definition def:hamiltonian-cycle (Hamiltonian cycle)
A **Hamiltonian cycle** of a graph $G$ is a cycle that contains every vertex of $G$. A [Hamiltonian path]{.idx} is a path that contains every vertex. A graph with a Hamiltonian cycle is [Hamiltonian]{.idx}.
:::

::: lean def:hamiltonian-cycle
:::

In 1857 Hamilton invented a game, the Icosian game, on the corners of a dodecahedron. The player must find a round trip along the edges that visits all 20 corners. @fig:hamilton-dodecahedron shows the graph flat and one solution. The graphs $K_n$ and $C_n$ for $n \ge 3$ are Hamiltonian. The hypercube $Q_d$ for $d \ge 2$ is Hamiltonian too, by a list of binary words in which two neighbours differ in one place (@exr:conn-gray-code).

::: figure fig:hamilton-dodecahedron {fig=d1-hamilton-dodecahedron width=0.4}
The graph of the dodecahedron, with 20 vertices and 30 edges, each vertex of degree 3. The coloured edges form a Hamiltonian cycle.
:::

To show that a graph is Hamiltonian, give a cycle. To show that it is not, a search through all $n!$ orders of the vertices works for small $n$ only. For a few graphs a counting argument helps.

::: proposition prop:conn-hamilton-components (Removing vertices from a Hamiltonian graph)
Let $G$ be a Hamiltonian graph and $S$ a nonempty set of $k$ vertices. Then $G - S$, the graph without the vertices of $S$ and their edges, has at most $k$ components.
:::

::: proof
Let $C$ be a Hamiltonian cycle. Remove the $k$ vertices of $S$ from $C$. The cycle falls into at most $k$ pieces, each a path or empty, and these paths contain all vertices of $G - S$. Each path lies in one component of $G - S$, so there are at most $k$ components.
:::

::: lean prop:conn-hamilton-components
:::

So $K_{p,q}$ with $p < q$ is not Hamiltonian: the removal of the $p$ vertices of the smaller side leaves $q$ isolated vertices. A bipartite graph with an odd number of vertices is not Hamiltonian either, since a cycle alternates between the two sides and has an even length. The Petersen graph is not Hamiltonian, but neither test shows it. @exr:conn-petersen-hamilton gives a proof by cases.

Deciding whether a graph is Hamiltonian belongs to the class of problems called NP-complete. A fast algorithm for it would give fast algorithms for thousands of other problems, and nobody knows whether one exists. This is the P versus NP question, which a later volume treats.

## Dirac's theorem

A graph with many edges should be Hamiltonian. Dirac made this exact in 1952 [@dirac1952].

::: theorem thm:dirac (Dirac's theorem)
Let $G$ be a graph with $n \ge 3$ vertices and $\delta(G) \ge n/2$. Then $G$ is Hamiltonian.
:::

::: proof
Since $n/2 \ge (n - 1)/2$, $G$ is connected by @ex:conn-large-degree. Let $P = (v_1, \dots, v_k)$ be a longest path in $G$. Every neighbour of $v_1$ lies on $P$, since otherwise a longer path would start at that neighbour. The same holds for $v_k$. So $k \ge \delta(G) + 1 \ge n/2 + 1$, and $k \ge 3$ since $n \ge 3$.

Let $A$ be the set of $i \in \{1, \dots, k - 1\}$ with $v_1 v_{i+1} \in E$, and let $B$ be the set of $i \in \{1, \dots, k - 1\}$ with $v_i v_k \in E$. Then $\lvert A \rvert = \deg(v_1) \ge n/2$ and $\lvert B \rvert = \deg(v_k) \ge n/2$. Both are subsets of a set with $k - 1 < n$ elements, so they share an element $i$. For this $i$,
$$ C = (v_1, v_2, \dots, v_i, v_k, v_{k-1}, \dots, v_{i+1}, v_1) $$
is a cycle through all $k$ vertices of $P$, as @fig:dirac-rotation shows.

Suppose $k < n$. Since $G$ is connected, some vertex $w$ outside $C$ is adjacent to a vertex $v_j$ of $C$. Start at $w$, go to $v_j$, and then go around $C$ to the neighbour of $v_j$ on $C$ in one direction. This path has $k + 1$ vertices, which contradicts the choice of $P$. So $k = n$, and $C$ is a Hamiltonian cycle.
:::

::: lean thm:dirac
:::

::: figure fig:dirac-rotation {fig=d1-dirac-rotation width=0.75}
The step in the proof of Dirac's theorem. The longest path $v_1, \dots, v_k$ lies on the line. The edges $v_1 v_{i+1}$ and $v_i v_k$ replace the dashed edge $v_i v_{i+1}$, and the result is a cycle through all vertices of the path.
:::

The bound $n/2$ cannot go down. The graph $K_{k, k+1}$ has $n = 2k + 1$ vertices and $\delta = k = (n - 1)/2$, and it is not Hamiltonian by @prop:conn-hamilton-components. Ore found a stronger theorem with the same proof [@ore1960], and Bondy and Chvátal found one stronger again [@bondy1976]. @exr:conn-ore-closure takes you through both.

::: pitfall pit:conn-dirac-converse (Dirac's condition is not needed)
The theorem gives a condition that is enough, not one that is needed. The cycle $C_{100}$ is Hamiltonian and has $\delta = 2$. If a graph fails the condition of Dirac, you know nothing yet.
:::

::: check chk:conn-hamilton
1. Is $K_{3,3}$ Hamiltonian? Is $K_{3,4}$?
2. Does Dirac's theorem show that $Q_3$ is Hamiltonian? Is it?
3. A graph with 10 vertices has all degrees at least 5. Explain why it has a Hamiltonian path.
:::
