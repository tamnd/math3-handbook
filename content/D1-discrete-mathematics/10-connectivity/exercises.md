---
title: Exercises
---

::: exercise exr:conn-find-paths {level=1}
Use the graph of @fig:walk-trail-path.

1. List all paths from 1 to 4.
2. List all cycles, each once.
3. Find $d(1, 4)$ and the diameter of the graph.
:::

::: exercise exr:conn-components-count {level=1}
The graph $G$ has the vertices $2, 3, \dots, 15$, and $u$ and $v$ are adjacent when they have a common factor larger than 1. Find the components of $G$. Which edges would you add to make $G$ connected with as few new edges as possible?
:::

::: exercise exr:conn-distances {level=1}
Run breadth-first search on the hypercube $Q_3$ from the word $000$. How many vertices lie at each distance? How many words of $Q_d$ lie at distance $k$ from $00 \cdots 0$?
:::

::: exercise exr:conn-euler-given {level=1}
Which of these graphs have an Eulerian circuit, which have an Eulerian trail that is not closed, and which have neither? The graphs are $K_6$, $K_{2,5}$, the Petersen graph, the octahedron (6 vertices, each adjacent to all others but one), and the wheel $W_5$. The wheel is the cycle $C_5$ with one more vertex adjacent to all five.
:::

::: exercise exr:conn-min-degree-path {level=2}
Let $G$ be a graph with $\delta(G) \ge k \ge 1$.

1. Show that $G$ has a path of length $k$. (Hint: look at the last vertex of a longest path.)
2. Show that for $k \ge 2$ the graph $G$ has a cycle of length at least $k + 1$.
3. Show that both bounds are the best possible.
:::

::: exercise exr:conn-dominoes {level=2}
A set of dominoes has one piece for each pair $\{a, b\}$ of numbers from $0$ to $6$, with $a = b$ allowed, so 28 pieces. In a ring of dominoes, neighbouring pieces touch with equal numbers.

1. Model the set as a multigraph with loops on the vertices $0, \dots, 6$, and show that all 28 pieces fit in one ring.
2. For the set with the numbers $0$ to $5$, with 21 pieces, show that no ring and no single line uses all pieces.
3. What is the smallest number of lines that together use the 21 pieces?
:::

::: exercise exr:conn-two-regular {level=2}
Show that every 2-regular graph is a union of cycles with no common vertices. (Hint: show that each component is a cycle.)
:::

::: exercise exr:conn-bridge-even {level=2}
Let $G$ be a graph in which every vertex has an even degree. Show that $G$ has no bridge. (Hint: if $uv$ is a bridge, look at the component of $u$ in $G - uv$ and count its vertices of odd degree.)
:::

::: exercise exr:conn-gray-code {level=2}
A [Gray code]{.idx} of order $d$ is a list of all $2^d$ binary words of length $d$ in which each two neighbours, and also the last and the first, differ in exactly one place.

1. Show that for $d \ge 2$ a Gray code of order $d$ is a Hamiltonian cycle of $Q_d$.
2. From a Gray code $w_1, \dots, w_{2^d}$ of order $d$, build one of order $d + 1$: write $0 w_1, \dots, 0 w_{2^d}$ and then $1 w_{2^d}, \dots, 1 w_1$. Prove that it works, and write the code of order 3.
:::

::: exercise exr:conn-bfs-maze {level=2 compute=true}
Here is a maze. A `#` is a wall, and the other cells are open; you move between open cells that share a side.

```text
###########
#S..#.....#
#.#.#.###.#
#.#...#...#
#.#####.###
#...#...#.#
###.#.###.#
#...#.....#
#.#######.#
#........E#
###########
```

1. Build the graph with `Maze` from `examples/D1/bfs`, and find the length of a shortest way from `S` to `E` with `Path`.
2. How many open cells are there, and how many can you reach from `S`? Which open cell is farthest from `S`?
3. Use `Search` from `examples/D1/dfs` and follow the parents from `E` back to `S`. How long is this path? Why is it longer?
:::

::: exercise exr:conn-dirac-sharp {level=3}
Show that the bound of @thm:dirac is sharp for every $n \ge 3$: give a graph with $n$ vertices and $\delta = \lceil n/2 \rceil - 1$ that is not Hamiltonian. (Hint: for odd $n$, use two complete graphs with one common vertex; for even $n$, use @prop:conn-hamilton-components.)
:::

::: exercise exr:conn-petersen-hamilton {level=3}
Draw the Petersen graph as in Chapter 9, with the outer cycle $u_0, \dots, u_4$, the inner vertices $v_0, \dots, v_4$ with $v_i$ adjacent to $v_{i+2}$ (indices mod 5), and the spokes $u_i v_i$. Suppose that $C$ is a Hamiltonian cycle.

1. Show that $C$ uses an even number of spokes, so 2 or 4.
2. Suppose $C$ uses two spokes. Show that $C$ uses a path through all five outer vertices, whose ends are adjacent on the outer cycle, and the same for the inner vertices. Derive a contradiction.
3. Suppose $C$ uses all spokes but $u_0 v_0$. Show that $C$ must contain the edges $u_4 u_0$, $u_0 u_1$, $v_1 v_4$, and the spokes at $u_1$ and $u_4$, and derive a contradiction.
:::

::: exercise exr:conn-max-cut {level=3}
Show that every graph with $m$ edges has a bipartite subgraph with at least $m/2$ edges. (Hint: split the vertices into two sides. While some vertex has more neighbours on its own side than on the other, move it. Show that this stops, and look at each vertex at the end.)
:::

::: exercise exr:conn-hierholzer-compute {level=3 compute=true}
Use `Circuit` and `Trail` from `examples/D1/euler`.

1. Find an Eulerian circuit of $K_7$, a list of 22 vertices. Check with a program that each of the 21 pairs of vertices appears exactly once as two neighbours in the list.
2. Find a ring of all 28 dominoes of @exr:conn-dominoes.
3. Check with `Trail` that the multigraph of Königsberg has no Eulerian trail, and that a new bridge between two of the land areas $B$, $C$ and $D$ gives one.
:::

::: exercise exr:conn-ore-closure {level=4}
Let $G$ be a graph with $n \ge 3$ vertices.

1. Prove Ore's theorem [@ore1960]: if $\deg u + \deg v \ge n$ for each two vertices $u$ and $v$ that are not adjacent, then $G$ is Hamiltonian. (Hint: take a counterexample with as many edges as possible, so that $G + uv$ is Hamiltonian for each new edge $uv$, and copy the step of @fig:dirac-rotation.)
2. Bondy and Chvátal [@bondy1976] sharpen this. Show: if $u$ and $v$ are not adjacent, $\deg u + \deg v \ge n$, and $G + uv$ is Hamiltonian, then $G$ is Hamiltonian.
3. The closure of $G$ comes from $G$ by adding edges $uv$ with $\deg u + \deg v \ge n$, with the degrees of the current graph, as long as there is one. Show that $G$ is Hamiltonian if its closure is complete.
4. Give a graph to which the theorem of part 3 applies but Ore's theorem does not.
:::
