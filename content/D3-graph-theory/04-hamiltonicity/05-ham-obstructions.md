---
title: Proofs that no cycle exists
---

The theorems so far give sufficient conditions. To show that a graph has no Hamiltonian cycle, we need an argument that rules out every cycle. This section gives three such arguments: a count of the two sides of a bipartite graph, a case analysis, and a formula for plane graphs.

## Bipartite graphs

A cycle in a bipartite graph alternates between the two sides, so it has the same number of vertices on each side. A path has numbers that differ by at most one.

::: proposition prop:ham-bipartite-count
Let $G$ be bipartite with sides of sizes $a$ and $b$. If $G$ is Hamiltonian, then $a = b$. If $G$ is traceable, then $\lvert a - b \rvert \le 1$.
:::

::: lean prop:ham-bipartite-count
:::

The proposition is a special case of @thm:ham-tough-necessary. If $a < b$, the removal of the side with $a$ vertices leaves $b$ isolated vertices, so $t(G) \le a/b < 1$. The Herschel graph of @fig:ham-opening is the standard example. It has 11 vertices, 18 edges and sides of 5 and 6 vertices, so it has no Hamiltonian cycle. It is planar and 3-connected, so it is the graph of a polyhedron. It has a Hamiltonian path, in line with the proposition.

## The Petersen graph

The Petersen graph is not bipartite, and it is $4/3$-tough. The tests so far do not apply, and we use a case analysis. Number its vertices as in @fig:ham-petersen: the outer cycle is $u_0 u_1 u_2 u_3 u_4$, the inner vertices have $v_i$ adjacent to $v_{i+2}$, and the spokes are the edges $u_i v_i$. All indices are modulo 5.

::: theorem thm:ham-petersen {lean="none: D1 has the Petersen graph, but a check with decide is too slow and a proof by hand is long"}
The Petersen graph is not Hamiltonian.
:::

::: proof
Suppose that $C$ is a Hamiltonian cycle. The five spokes are all the edges between the outer and the inner vertices. A cycle crosses between the two sets an even number of times, and it must cross, so $C$ contains two or four spokes.

Suppose that $C$ contains two spokes. Then the outer vertices form one path of $C$, and this path is the outer cycle minus one edge $u_j u_{j+1}$. Its ends are $u_j$ and $u_{j+1}$, so $C$ contains the spokes $u_j v_j$ and $u_{j+1} v_{j+1}$. The inner vertices then form a path from $v_j$ to $v_{j+1}$ through all five of them. The inner graph is the 5-cycle $v_0 v_2 v_4 v_1 v_3$, and a path through all of its vertices has adjacent ends. But $v_j$ and $v_{j+1}$ are not adjacent. This is a contradiction.

Suppose that $C$ contains four spokes. The graph has a rotation that moves $u_i$ to $u_{i+1}$ and $v_i$ to $v_{i+1}$, so we can take $u_0 v_0$ to be the spoke not on $C$. Each vertex has degree 3 and degree 2 on $C$. So $C$ contains the edges $u_0 u_1$, $u_0 u_4$, $v_0 v_2$ and $v_0 v_3$. The vertex $u_1$ has the spoke $u_1 v_1$ and the edge $u_0 u_1$, so $u_1 u_2$ is not on $C$. In the same way, $v_3$ has its spoke and $v_0 v_3$, so $v_1 v_3$ is not on $C$. Then $v_1$ must use its other edge $v_1 v_4$. Now $C$ contains the edges $u_0 u_1$, $u_1 v_1$, $v_1 v_4$, $v_4 u_4$ and $u_4 u_0$, a cycle of length 5. A Hamiltonian cycle cannot contain a shorter cycle. This is a contradiction.
:::

::: figure fig:ham-petersen {fig=d3-ham-petersen width=0.5}
The case of four spokes, with $u_0 v_0$ not on the cycle. The solid edges are forced, and the colored ones close the 5-cycle $u_0 u_1 v_1 v_4 u_4$. The dashed edges are not on the cycle.
:::

The Petersen graph is close to Hamiltonian. The removal of any vertex leaves a Hamiltonian graph, and it is traceable (@exr:ham-petersen-minus and @exr:ham-petersen-path).

## Grinberg's formula

Let $G$ be a plane graph with a Hamiltonian cycle $C$. The cycle is a closed curve, and it splits the faces of $G$ into the faces inside $C$ and the faces outside $C$. Let $f'_k$ and $f''_k$ be the numbers of faces of length $k$ inside and outside.

::: theorem thm:ham-grinberg (Grinberg) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
If $C$ is a Hamiltonian cycle of a plane graph $G$, then
$$ \sum_{k \ge 3} (k - 2) (f'_k - f''_k) = 0 . $$
:::

::: proof
Let $n$ be the number of vertices. The edges of $G$ inside $C$ are chords of $C$; let $d'$ be their number. The chords do not cross, and each chord splits one region into two, so the inside of $C$ holds $d' + 1$ faces. Each edge of $C$ lies on one inside face, and each chord on two. So the inside faces have lengths that add up to $n + 2d'$. This gives
$$ \sum_k (k - 2) f'_k = (n + 2d') - 2(d' + 1) = n - 2 . $$
The same count applies outside $C$, with the outer face included, so $\sum_k (k - 2) f''_k = n - 2$. The difference is 0.
:::

We call the identity **Grinberg's formula** [@grinberg1968]. @fig:ham-grinberg checks it on the pentagonal prism. The formula is useful as a test: if no split of the faces into two sides satisfies it, then $G$ has no Hamiltonian cycle. Arithmetic modulo a small number often rules out all splits (@exr:ham-grinberg-mod3).

::: figure fig:ham-grinberg {fig=d3-ham-grinberg width=0.5}
Grinberg's formula on the pentagonal prism, with $n = 10$. Inside the colored cycle lie four faces of length 4, and $4 \cdot 2 = 8$. Outside lie one face of length 4 and two of length 5, and $2 + 3 + 3 = 8$.
:::

The formula has a history in a conjecture of Tait. Tait conjectured that every 3-regular, 3-connected planar graph is Hamiltonian; with that, the four color theorem would follow. Tutte found a counterexample with 46 vertices [@tutte1946]. His argument is a case analysis on a part of the graph through which no Hamiltonian cycle can pass in the needed way. Grinberg's formula gives short proofs for other counterexamples of this kind.

::: check chk:ham-obstructions
1. Show that the $3 \times 3$ grid, the graph with the vertices $(i, j)$ for $1 \le i, j \le 3$ and edges between points at distance 1, is not Hamiltonian.
2. In the proof of @thm:ham-petersen, why can $C$ not contain exactly one spoke, or all five?
3. The cube $Q_3$ is a plane graph with six faces of length 4. How many faces lie inside a Hamiltonian cycle?
:::
