---
title: Bipartite graphs and odd cycles
---

Chapter 9 called a graph bipartite when its vertices split into two sides with every edge between the sides. To show that a graph is bipartite, give the two sides. To show that it is not, you need an obstacle, and this section shows that there is always a short one to give: a cycle of odd length.

## The theorem

Colour the two sides of a bipartite graph white and black. A walk changes the colour at each step, so a closed walk has an even number of steps. In particular, a bipartite graph has no odd cycle. The converse is the theorem of this section.

::: theorem thm:bipartite-odd-cycle (Bipartite graphs and odd cycles)
A graph is bipartite if and only if it has no cycle of odd length.
:::

::: proof
We showed "only if" above. For "if", suppose $G$ has no odd cycle. It is enough to split each component, since the sides of the components together give sides for $G$. So let $G$ be connected, and fix a vertex $s$. Put the vertices $v$ with $d(s, v)$ even on one side and those with $d(s, v)$ odd on the other.

Suppose an edge $uv$ has both ends on one side, so $d(s, u)$ and $d(s, v)$ have the same parity. Take a shortest path from $s$ to $u$, the edge $uv$, and a shortest path from $v$ back to $s$. This is a closed walk of length $d(s, u) + 1 + d(s, v)$, which is odd. By @prop:conn-odd-closed-walk it contains an odd cycle, a contradiction. So each edge joins the two sides, and $G$ is bipartite.
:::

::: lean thm:bipartite-odd-cycle
:::

The proof is an algorithm. Run breadth-first search from a vertex of each component, and give each vertex the parity of its distance as its colour. Then check each edge. If no edge joins two vertices of one colour, the colouring shows that $G$ is bipartite. If an edge $uv$ does, then $d(s, u) = d(s, v)$, since the distances of the ends of an edge differ by at most 1. Go up the search tree from $u$ and from $v$ until the two ways meet at a vertex $w$. The two tree paths and the edge $uv$ form a cycle of length $2(d(s, u) - d(s, w)) + 1$, which is odd. @fig:odd-cycle-bipartite shows both cases.

::: figure fig:odd-cycle-bipartite {fig=d1-odd-cycle-bipartite width=0.75}
Two colours by the parity of the distance from the top vertex 0, written next to each vertex; odd distances are hollow. Left: every edge joins a hollow and a filled vertex, so the graph is bipartite. Right: the chord joins two vertices at distance 1, and with the tree paths to 0 it closes the odd cycle in colour.
:::

The function `TwoColour` of `examples/D1/bfs` does this. It returns either a colouring with two colours or an odd cycle, in time proportional to $n + m$. Either answer can be checked by hand, which is a good property of an algorithm: the answer carries its own proof.

::: example ex:conn-bipartite-tests (Three graphs)
The hypercube $Q_d$ is bipartite: the words with an even number of 1s form one side. The Petersen graph is not: its outer five vertices form a cycle of length 5. The cycle $C_n$ is bipartite exactly when $n$ is even. In general, a graph with an odd cycle in it is not bipartite, whatever else it has, since a subgraph of a bipartite graph is bipartite.
:::

::: pitfall pit:conn-odd-closed-walk (An odd closed walk is enough)
To show that a graph is not bipartite, you may give any closed walk of odd length, by @prop:conn-odd-closed-walk. But you may not give a closed walk of even length as a proof that a graph is bipartite: $K_3$ has the closed walk $(1, 2, 1)$ of length 2 and is not bipartite.
:::

::: check chk:conn-bipartite
1. Is the graph of @fig:walk-trail-path bipartite? Give the two sides or an odd cycle.
2. Is $K_4$ with one edge removed bipartite?
3. A connected graph is bipartite. In how many ways can its vertices be split into two sides?
:::
