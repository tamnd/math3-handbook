---
title: Solutions
---

## Check yourself

::: answer chk:conn-walks
1. Yes: its six edges are in the graph and its first six vertices are different, so it is a cycle of length 6. The list $(2, 3, 4, 5, 2, 1)$ uses five different edges, so it is a trail, but it passes 2 twice, so it is not a path.
2. The vertex 6 is at the places 0 and 4. The cut leaves $(6, 5, 4)$, a path.
3. $(1, 2, 3, 1, 2, 3, 1)$ goes around the triangle twice. It has length 6, it is not a cycle, and the triangle is in it.
:::

::: answer chk:conn-components
1. The components have the vertex sets $\{1, 2, 3\}$, $\{4, 5\}$, $\{6, 7\}$ and $\{8\}$, so there are 4.
2. At least $20 - 15 = 5$ by @prop:conn-edges-components. Five is possible: the path $P_{16}$ has 15 edges, and 4 isolated vertices make 20 vertices.
3. Let $G$ be a graph that is not connected, and let $u$, $v$ be two vertices. If they lie in different components of $G$, then $uv$ is an edge of $\overline{G}$. If they lie in one component, take a vertex $w$ in another one. Then $uw$ and $wv$ are edges of $\overline{G}$. So $\overline{G}$ is connected, with diameter at most 2.
:::

::: answer chk:conn-bfs
1. From one vertex: 1 vertex at distance 0, 3 at distance 1 and 6 at distance 2. In the description of Chapter 9 by 2-subsets of $\{1, \dots, 5\}$, two subsets that share one element have three elements together, and the other two elements form a common neighbour. So all distances are at most 2, and the diameter is 2.
2. The queue becomes $(0)$, $(5, 1)$, $(1, 4)$, $(4, 2)$, $(2, 3)$, $(3)$. The distances do not change, but the path to 3 along parents is now $(0, 5, 4, 3)$.
3. A stack follows one route as far as it goes, and it may give a vertex the length of a long route. In $C_5$ with the vertices $0, \dots, 4$ in order, from 0 the stack takes 4 first, then 3, and 3 finds 2 with the value 3, but $d(0, 2) = 2$.
:::

::: answer chk:conn-dfs
1. Number the vertices $1, \dots, 5$ in order and start at 1. The search goes $1, 2, 3, 4, 5$, and the tree is a path. The edge $51$ is not in the tree, and it joins 5 to the root 1, its ancestor.
2. All $n - 1$ edges of $P_n$ are bridges, since $P_n$ has no cycle. No edge of $C_n$ is a bridge.
3. Each vertex except the root of its component has one tree edge to its parent, so there are $n - c$ tree edges.
:::

::: answer chk:conn-euler
1. $K_n$ for odd $n$, since then all degrees $n - 1$ are even. $K_{p,q}$ when $p$ and $q$ are both even, since the degrees are $q$ and $p$.
2. No: all 10 vertices of the Petersen graph have the odd degree 3. Yes: $Q_4$ is connected and 4-regular.
3. Two. One trail has two ends, and every vertex of odd degree must be an end, so one trail is not enough. Add two new edges that pair the four odd vertices. The result has an Eulerian circuit, and without the two new edges the circuit falls into two trails.
:::

::: answer chk:conn-hamilton
1. $K_{3,3}$ is Hamiltonian: with the sides $\{a_1, a_2, a_3\}$ and $\{b_1, b_2, b_3\}$, take $(a_1, b_1, a_2, b_2, a_3, b_3, a_1)$. $K_{3,4}$ is not: it is bipartite with 7 vertices.
2. No: $Q_3$ has $n = 8$ and $\delta = 3 < 4$. It is Hamiltonian all the same: $000, 001, 011, 010, 110, 111, 101, 100$ is a cycle.
3. $\delta \ge 5 = n/2$, so the graph has a Hamiltonian cycle by @thm:dirac. Remove one edge of the cycle to get a Hamiltonian path.
:::

::: answer chk:conn-bipartite
1. Yes, with the sides $\{1, 3, 5\}$ and $\{2, 4, 6\}$. All seven edges join the two sides.
2. No. With the edge $34$ removed, the triangle $1, 2, 3$ is still there.
3. In one way. Each walk changes sides at each step, so the side of each vertex is fixed by the side of one vertex $s$ and the parity of the distance from $s$. If you count the two sides in order, there are two ways.
:::

## Exercises

::: solution exr:conn-find-paths
1. $(1, 2, 3, 4)$, $(1, 2, 5, 4)$, $(1, 6, 5, 4)$ and $(1, 6, 5, 2, 3, 4)$.
2. $(1, 2, 5, 6, 1)$ and $(2, 3, 4, 5, 2)$ of length 4, and $(1, 2, 3, 4, 5, 6, 1)$ of length 6.
3. $d(1, 4) = 3$: the neighbours $2, 6$ of 1 and the neighbours $3, 5$ of 4 have nothing in common, so no path has length 2. The diameter is 3, reached by the pairs $1, 4$ and $3, 6$; every other pair has distance at most 2.
:::

::: solution exr:conn-components-count
The even numbers $2, 4, \dots, 14$ form one piece. The numbers 3, 9 and 15 join it through 6, the number 5 through 10, and 7 through 14. The numbers 11 and 13 have no multiple up to 15 other than themselves, so they are isolated. The components have the vertex sets $\{2, \dots, 10, 12, 14, 15\}$, $\{11\}$ and $\{13\}$. Each new edge lowers the number of components by at most 1, so two new edges are needed, and $\{2, 11\}$ and $\{2, 13\}$ are enough.
:::

::: solution exr:conn-distances
The layers are $\{000\}$, $\{100, 010, 001\}$, $\{110, 101, 011\}$ and $\{111\}$, with 1, 3, 3 and 1 vertices. In $Q_d$ the distance from $00 \cdots 0$ to a word is its number of 1s, so $\binom{d}{k}$ words lie at distance $k$.
:::

::: solution exr:conn-euler-given
$K_6$: all six degrees are 5, so neither. $K_{2,5}$: the two vertices of the small side have degree 5 and the others degree 2, so there is an Eulerian trail between the two, and no circuit. The Petersen graph: ten odd degrees, neither. The octahedron: all degrees are 4, so it has an Eulerian circuit. $W_5$: the five outer vertices have degree 3 and the centre has degree 5, so neither.
:::

::: solution exr:conn-min-degree-path
1. Let $(v_0, \dots, v_l)$ be a longest path. Every neighbour of $v_l$ is on the path, or the path would be longer. So $v_l$ has at least $k$ neighbours among $v_0, \dots, v_{l-1}$, and $l \ge k$.
2. Let $v_i$ be the neighbour of $v_l$ with the smallest index. Since $v_l$ has at least $k$ neighbours among $l$ vertices, $i \le l - k$. Then $(v_i, v_{i+1}, \dots, v_l, v_i)$ is a cycle of length $l - i + 1 \ge k + 1 \ge 3$.
3. In $K_{k+1}$ we have $\delta = k$, the longest path has length $k$, and the longest cycle has length $k + 1$.
:::

::: solution exr:conn-dominoes
1. Each piece $\{a, b\}$ is an edge from $a$ to $b$, and a double is a loop. Each vertex has 6 edges to the other vertices and one loop, so its degree is $6 + 2 = 8$. The multigraph is connected, so it has an Eulerian circuit by @thm:euler-trail. Neighbouring edges of the circuit share a vertex, which is the number on which the two pieces touch.
2. Now each degree is $5 + 2 = 7$, so all six vertices are odd. An Eulerian trail allows at most two, so there is no line and no ring.
3. Three. Each line is a trail, and each of the six odd vertices must be an end of a line, so two lines are not enough. Add the edges $01$, $23$, $45$. All degrees become even, and an Eulerian circuit without the three new edges falls into at most three lines.
:::

::: solution exr:conn-two-regular
Let $K$ be a component, and $(v_0, \dots, v_l)$ a longest path in $K$. The vertex $v_l$ has two neighbours, both on the path: $v_{l-1}$ and some $v_i$ with $i < l - 1$. If $i > 0$, then $v_i$ has the three neighbours $v_{i-1}$, $v_{i+1}$ and $v_l$, which is impossible. So $i = 0$, and $C = (v_0, \dots, v_l, v_0)$ is a cycle. Each vertex of $C$ has both its neighbours on $C$, so no edge leaves $C$. Since $K$ is connected, $K = C$.
:::

::: solution exr:conn-bridge-even
Suppose $uv$ is a bridge, and let $H$ be the component of $u$ in $G - uv$. Then $v$ is not in $H$. Every vertex of $H$ other than $u$ has the same degree in $H$ as in $G$, which is even, and $u$ has the degree $\deg(u) - 1$, which is odd. So $H$ has exactly one vertex of odd degree, against @thm:odd-degree-even.
:::

::: solution exr:conn-gray-code
1. The list contains every vertex of $Q_d$ once, and each two neighbours in it, the last and the first included, are adjacent in $Q_d$. For $d \ge 2$ the list has $2^d \ge 4$ entries, so it is a cycle through all vertices.
2. The new list contains each word of length $d + 1$ once. Inside each half, neighbours differ in one place, as in the old code. In the middle, $0 w_{2^d}$ and $1 w_{2^d}$ differ only in the first place, and so do the last word $1 w_1$ and the first word $0 w_1$. From the code $0, 1$ of order 1 we get $00, 01, 11, 10$ and then $000, 001, 011, 010, 110, 111, 101, 100$.
:::

::: solution exr:conn-bfs-maze
1. The shortest way has 20 steps.
2. There are 50 open cells, and all of them can be reached from `S`. Two cells are farthest, at distance 24: the dead end in row 5 and column 9, and the cell in row 7 and column 7. Rows and columns are counted from 0 at the top left.
3. With the order of the lists that `Maze` builds, the path along the parents of depth-first search has length 28. The depth-first tree records the first route that the search took to each cell, and nothing in the search makes this route short. The maze has rings of corridors, and the search goes the long way around one of them.
:::

::: solution exr:conn-dirac-sharp
For odd $n = 2k - 1$ with $k \ge 2$, take two copies of $K_k$ with one common vertex $w$. Each vertex other than $w$ has degree $k - 1 = (n - 1)/2 = \lceil n/2 \rceil - 1$. Without $w$ the graph has 2 components, more than 1, so it is not Hamiltonian by @prop:conn-hamilton-components. For even $n = 2k$ with $k \ge 2$, take $K_{k-1, k+1}$. Its smallest degree is $k - 1 = n/2 - 1$, and without the $k - 1$ vertices of the small side it has $k + 1$ components.
:::

::: solution exr:conn-petersen-hamilton
1. Each spoke on $C$ moves from the outer to the inner vertices or back. $C$ ends where it starts, so it moves an even number of times. It moves at least once, since it visits both kinds, and there are 5 spokes, so it uses 2 or 4.
2. The two spokes cut $C$ into a path through the five outer vertices and a path through the five inner ones. The outer path is the outer cycle without one edge $u_j u_{j+1}$, so its ends are $u_j$ and $u_{j+1}$. The spokes at these ends go to $v_j$ and $v_{j+1}$, the ends of the inner path. The inner vertices form the cycle $(v_0, v_2, v_4, v_1, v_3, v_0)$, so the ends of a path through all of them are adjacent. But $v_j$ and $v_{j+1}$ are not adjacent.
3. The vertex $u_0$ has the edges $u_4 u_0$, $u_0 u_1$ and its spoke, and $C$ does not use the spoke, so it uses the other two. In the same way $C$ uses $v_0 v_2$ and $v_0 v_3$. The vertex $u_1$ now has two edges of $C$, its spoke and $u_0 u_1$, so $u_1 u_2 \notin C$, and in the same way $u_3 u_4 \notin C$, $v_2 v_4 \notin C$ and $v_1 v_3 \notin C$. The vertex $v_1$ needs a second edge besides its spoke, and only $v_1 v_4$ is left. So $C$ contains $(u_0, u_1, v_1, v_4, u_4, u_0)$, a cycle of length 5, and $C$ would close after 5 vertices instead of 10.
:::

::: solution exr:conn-max-cut
For a split of the vertices into two sides, count the edges between the sides. A move of a vertex $v$ with $a$ neighbours on its own side and $b < a$ on the other side changes the count by $a - b \ge 1$. The count is at most $m$, so the moves stop. At the end, each vertex $v$ has at least $\deg(v)/2$ neighbours on the other side. Summing over $v$ counts each edge between the sides twice, so the number of such edges is at least $\frac{1}{2} \sum_v \deg(v)/2 = m/2$. These edges, with all vertices, form a bipartite subgraph.
:::

::: solution exr:conn-hierholzer-compute
1. With the order of edges of `Complete(7).Edges()`, `Circuit` gives
$$ (0, 6, 5, 4, 6, 3, 5, 2, 4, 3, 2, 6, 1, 5, 0, 4, 1, 3, 0, 2, 1, 0) . $$
The 21 pairs of neighbours are the 21 edges of $K_7$, each once.
2. One ring is $(0, 6, 6, 5, 5, 4, 4, 6, 3, 5, 2, 4, 3, 3, 2, 2, 6, 1, 5, 0, 4, 1, 3, 0, 2, 1, 1, 0, 0)$: the pieces are $06, 66, 65, \dots, 10, 00$.
3. In Königsberg all four degrees are odd, so `Trail` returns `nil`. A new bridge between $C$ and $D$ leaves $A$ and $B$ odd, and `Trail` returns a trail from one to the other.
:::

::: solution exr:conn-ore-closure
1. Suppose that $G$ satisfies the condition and is not Hamiltonian. Add edges between vertices that are not adjacent as long as the graph stays not Hamiltonian. Degrees only go up, so the condition still holds. The result $H$ is not $K_n$, because $K_n$ is Hamiltonian for $n \ge 3$. Take $u$ and $v$ that are not adjacent in $H$. The graph $H + uv$ has a Hamiltonian cycle, and the cycle uses $uv$, so $H$ has a Hamiltonian path $(u = v_1, v_2, \dots, v_n = v)$. Let $A$ be the set of $i \in \{1, \dots, n - 1\}$ with $v_1 v_{i+1} \in E(H)$, and $B$ the set of $i$ with $v_i v_n \in E(H)$, as in the proof of @thm:dirac. Then $\lvert A \rvert + \lvert B \rvert = \deg u + \deg v \ge n$, in a set of $n - 1$ elements, so some $i$ is in both. The cycle $(v_1, \dots, v_i, v_n, v_{n-1}, \dots, v_{i+1}, v_1)$ of @fig:dirac-rotation is a Hamiltonian cycle of $H$, a contradiction.
2. Take a Hamiltonian cycle of $G + uv$. If it does not use $uv$, it is a Hamiltonian cycle of $G$. If it uses $uv$, then $G$ has a Hamiltonian path from $u$ to $v$, and the count of part 1 with $\deg u + \deg v \ge n$ gives a Hamiltonian cycle of $G$.
3. Let $G = G_0, G_1, \dots, G_m$ be the graphs of the process, where $G_{j+1} = G_j + u_j v_j$ and $\deg u_j + \deg v_j \ge n$ in $G_j$. The last graph $G_m$ is complete, so it is Hamiltonian. If $G_{j+1}$ is Hamiltonian, then part 2, applied to $G_j$ and the edge $u_j v_j$, shows that $G_j$ is Hamiltonian. Going back from $j = m - 1$ to $j = 0$ shows that $G$ is Hamiltonian.
4. Take the cycle $(1, 2, 3, 4, 5, 1)$ with the chord $13$. The vertices 2 and 4 are not adjacent and $\deg 2 + \deg 4 = 4 < 5$, so Ore's theorem does not apply. The closure adds $14$ (degrees $3 + 2$), then $35$ (degrees $3 + 2$), then $24$ (degrees $2 + 3$), then $25$ (degrees $3 + 3$). The result is $K_5$, so part 3 applies.
:::
