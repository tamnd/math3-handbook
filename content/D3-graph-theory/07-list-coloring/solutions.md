---
title: Solutions
---

## Check yourself

::: answer chk:lcol-lists
1. For $K_n$, @prop:lcol-choice-bounds gives $n = \chi(K_n) \le \operatorname{ch}(K_n) \le \Delta + 1 = n$. For an odd cycle, $3 = \chi \le \operatorname{ch} \le \Delta + 1 = 3$.
2. If the graph has no edges, any lists of size 1 give a coloring. If it has an edge $uv$, the lists $L(u) = L(v) = \{1\}$ give none.
3. If $G - v$ is $k$-choosable, color it from the lists, and then color $v$: fewer than $k$ neighbours block at most $k - 1$ colors of $L(v)$. If $G$ is $k$-choosable, give $v$ any list of size $k$; a coloring of $G$ restricts to a coloring of $G - v$.
:::

::: answer chk:lcol-two-choosable
1. No vertex has degree 1, so the core is the whole graph. It contains a triangle, which has no coloring from the lists $\{1, 2\}$, so the graph is not 2-choosable.
2. The lists $\{1, 2\}$ on all five vertices admit no coloring, since $C_5$ is not 2-colorable. The lists $\{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 5\}, \{5, 1\}$ in order around the cycle all differ, and the colors $1, 2, 3, 4, 5$ form a coloring from them.
3. The vertex $v_{2n}$ is colored last, and it has two colored neighbours, $v_{2n-1}$ and $v_1$. If both colors of its list were blocked, it would have no color. With $c(v_1) \notin L(v_{2n})$, only $v_{2n-1}$ blocks a color.
:::

::: answer chk:lcol-degree
1. Let the path be $a b c$ with $L(a) = \{1\}$, $L(c) = \{2\}$ and $L(b) = \{1, 2\}$. Then $a$ and $c$ block both colors of $b$. The blocks of $P_3$ are two copies of $K_2$, which are complete, so $P_3$ is a Gallai tree, and the theorem allows bad lists.
2. $K_4 - e$ and the Petersen graph are 2-connected, not complete and not cycles, so they are degree-choosable. $K_4$ and $C_5$ are not: equal lists $\{1, 2, 3\}$ and $\{1, 2\}$ fail.
3. $G$ is 2-connected, so $G - u$ is connected. Otherwise a component of $G - u$ without $v$ would have no vertex with a spare color, and @lem:lcol-slack would not apply.
:::

::: answer chk:lcol-thomassen
1. The color of $v_1$ is known in advance, so we can avoid it. The color of $v_{k-1}$ is known only after the induction, and its list may be too short to lose $\gamma$ and $\delta$. It blocks at most one of them, and this is enough.
2. The statement is false otherwise. Take the 4-cycle $v_1 v_2 v_3 v_4$ with the chord $v_2 v_4$, give $v_1$ and $v_3$ the colors 1 and 2, and give $v_2$ and $v_4$ the list $\{1, 2, 3\}$. Both must take 3, but they are adjacent.
3. The outer cycle has no chord, so we remove $v_4$. Its neighbours in order are $v_1, z, v_3$. We keep $\gamma, \delta = 2, 3$ for $v_4$, so $z$ gets the list $\{1, 4, 5\}$. Now $G - v_4$ has the outer cycle $v_1 v_2 v_3 z$ and the chord $v_2 z$. The triangle $v_1 v_2 z$ gives $z$ the color 4. The triangle $v_2 v_3 z$ then gives $v_3$ the color 1 or 3, say 1. Last, $v_3$ blocks neither 2 nor 3, so $v_4$ takes 2. The coloring is $v_1, v_2, v_3, v_4, z = 1, 2, 1, 2, 4$.
:::

::: answer chk:lcol-voigt
1. Take $w = 1$, $x_1 = a$, $x_2 = 3$, $x_3 = b$, $y_1 = 5$, $y_2 = 6$ and $y_3 = 2$. The vertex $x_1$ is adjacent to $u$, whose color is now $b$, so it may take $a$. In the same way $x_3$ may take $b$.
2. Without the edge, $u$ and $v$ could take the same color. No gadget is made for such a pair, and then every gadget has a coloring.
3. Orient the 4-cycle around the cycle. Each vertex has out-degree 1. The Eulerian subgraphs are the empty set and the whole cycle, both even, and there are no odd ones. So lists of size 2 are enough.
:::

::: answer chk:lcol-galvin
1. The vertex 4 has no out-arc, so it is in every kernel. Then 3 is not in a kernel, since $3 \to 4$. The vertex 2 has its only arc to 3, so 2 is in the kernel, and 1 is not. The only kernel is $\{2, 4\}$.
2. At its end in $X$ an edge points to the edges with a larger color. No color is larger than $\Delta$.
3. A kernel of $D$ may contain a vertex whose list does not contain $\alpha$, and this vertex cannot take $\alpha$. Also, only the vertices that lose $\alpha$ need to lose an out-neighbour. These are the vertices of $S \setminus K$, so the kernel must absorb exactly them.
:::

## Exercises

::: solution exr:lcol-small
The values are $\operatorname{ch}(P_4) = \operatorname{ch}(K_{1,4}) = \operatorname{ch}(C_4) = 2$, $\operatorname{ch}(C_5) = 3$, $\operatorname{ch}(K_4) = 4$ and $\operatorname{ch}(W_4) = 3$, by @exr:lcol-trees, @prop:lcol-even-cycle and @chk:lcol-lists. For $W_4$, $\chi = 3$ gives the lower bound. For the upper bound, give the hub any color $\alpha$ of its list and remove $\alpha$ from the rim lists. Each rim list keeps at least 2 colors, and the rim is a 4-cycle, which is 2-choosable. `Choosable` confirms all values.
:::

::: solution exr:lcol-c4-lists
If $v_1 = 1$, then $v_4 = 4$, $v_3 = 3$ and $v_2 = 2$. If $v_1 = 2$, then $v_2 = 3$, $v_3 = 4$ and $v_4 = 1$. So there are two colorings.
:::

::: solution exr:lcol-kernel-small
The only kernel is $\{3, 5\}$: it is independent, and $1 \to 3$, $2 \to 3$ and $4 \to 5$. Without the arc $13$ there is no kernel. A vertex outside a kernel has its successor in the kernel, and a vertex in the kernel has its successor outside, since the kernel is independent. So the vertices alternate around the cycle, which is not possible for length 5.
:::

::: solution exr:lcol-k33
The lower bound is @thm:lcol-bipartite-not-choosable with $k = 2$, or @ex:lcol-k33. For the upper bound let the sides be $A = \{a_1, a_2, a_3\}$ and $B$, with lists of size 3. If two lists on $A$ share a color $\gamma$, give $\gamma$ to both and any color to the third vertex. Then $A$ uses at most 2 colors, and each vertex of $B$ has a free color. Otherwise the lists on $A$ are disjoint, and there are $27$ ways to color $A$. A vertex $b \in B$ is blocked only if the three colors on $A$ form the set $L(b)$. The lists on $A$ are disjoint, so at most one of the 27 colorings does this. So at most 3 colorings of $A$ are bad, and one of the others extends to $B$.
:::

::: solution exr:lcol-k24
@sec:lcol-two-choosable gives lists of size 2 on $K_{2,4}$ with no coloring, so $\operatorname{ch}(K_{2,4}) \ge 3$. Every subgraph of $K_{2,4}$ with a vertex on the large side has a vertex of degree at most 2, and a subgraph inside the small side has no edges. So the coloring number is at most 3, and $\operatorname{ch}(K_{2,4}) \le 3$. `BadLists` finds no bad lists for $K_{2,3}$, as @prop:lcol-k23 says.
:::

::: solution exr:lcol-trees
Every subgraph of a tree is a forest, and a forest with an edge has a vertex of degree 1. So the coloring number of a tree is 2, and $\operatorname{ch} \le 2$. A tree with an edge has $\chi = 2$, so $\operatorname{ch} = 2$. By @chk:lcol-lists a forest is 1-choosable exactly when it has no edges.
:::

::: solution exr:lcol-planar-bipartite
1. The bipartite graph has the edges of $G$ on one side and the places $(v, 1), (v, 2)$ on the other, and an edge $e$ is joined to the four places of its two ends. A set $S$ of edges has as neighbours the $2|V(S)|$ places of its ends, and $2|V(S)| \ge |S|$ by the hypothesis. So by @thm:hall there is a matching that covers every edge. Orient each edge away from the end whose place it gets. Each vertex has two places, so its out-degree is at most 2.
2. Let $F$ be an Eulerian subgraph that is not empty. Follow arcs of $F$ from a vertex until a vertex repeats. This gives a directed cycle in $F$. Removing its arcs keeps the balance at every vertex, so $F$ is a union of directed cycles with no common arcs. Each of them is a cycle of the bipartite graph, so it has even length, and $|F|$ is even.
:::

::: solution exr:lcol-acyclic-kernel
1. Follow arcs from any vertex. No vertex repeats, since there is no directed cycle, so the walk stops at a vertex with out-degree 0.
2. Let $Z$ be the set of vertices with out-degree 0, and $N$ the set of vertices with an arc into $Z$. Let $D'$ be $D$ without $Z$ and $N$. By induction $D'$ has a kernel $K'$. Then $Z \cup K'$ is a kernel of $D$. It is independent, since the vertices of $Z$ have no out-arcs and the vertices of $K'$ are not in $N$. A vertex of $N$ has an arc into $Z$, and the other vertices have an arc into $K'$.
3. An induced subgraph of $D$ has no directed cycle, so it has a kernel by part 2. Take an order with fewer than $\operatorname{col}(G)$ earlier neighbours at each vertex, and orient each edge from the later end to the earlier end. This orientation has no directed cycle, and its out-degrees are less than $\operatorname{col}(G)$. So @thm:lcol-kernel-coloring gives $\operatorname{ch}(G) \le \operatorname{col}(G)$.
:::

::: solution exr:lcol-even-cycle-kernel
Let the arcs be $v_i \to v_{i+1}$, with indices modulo $2n$. An induced subgraph on a proper subset of the vertices is a union of directed paths, so it has a kernel by @exr:lcol-acyclic-kernel. The whole cycle has the kernel $\{v_2, v_4, \dots, v_{2n}\}$: no arc joins two of these vertices, and each $v_{2i-1}$ has the arc to $v_{2i}$. All out-degrees are 1, so lists of size 2 are enough. For an odd cycle, an orientation with all out-degrees at most 1 has one arc out of each vertex, since the numbers of arcs and of vertices are equal. So it is the cyclic orientation, and it has no kernel by the argument of @exr:lcol-kernel-small.
:::

::: solution exr:lcol-precolor
We may take $G$ with at least three vertices. Add edges until $G$ is a plane triangulation $T$. A drawing can have any face as its outer face (Chapter 12 shows this), so we may take a face at $v$ as the outer face. Name its vertices $v_1 = v$, $v_2$ and $v_3$. Give $v_1$ the chosen color $\alpha$ and $v_2$ a color of $L(v_2) \setminus \{\alpha\}$, and apply @thm:lcol-thomassen. For an edge $uv$ with the colors $\alpha \ne \beta$, take as outer face one of the two faces of $T$ at the edge $uv$, and put $v_1 = u$ and $v_2 = v$.
:::

::: solution exr:lcol-many-sides
There are $k^k$ sets that contain one color from each $A_i$, and they are the lists of the large side. A coloring of the small side chooses $c(a_i) \in A_i$, and the set $\{c(a_1), \dots, c(a_k)\}$ is the list of some vertex $b$ of the large side. All colors of $L(b)$ are used on neighbours of $b$, so $b$ has no color.
:::

::: solution exr:lcol-thomassen-paper
The paper proves the statement of @thm:lcol-thomassen with the same two cases, and it reaches a general plane graph by adding edges, as in @thm:lcol-five-choosable.
:::

::: solution exr:lcol-voigt-paper
Voigt's graph has 238 vertices, and $H$ has 86. Both force a bad pair of colors on a few vertices and attach a gadget that fails for that pair.
:::

::: solution exr:lcol-galvin-paper
The paper follows @lem:lcol-stable-kernel and @thm:lcol-kernel-coloring. Two parallel edges get an arc in each direction, and the out-degrees stay at most $\Delta - 1$.
:::

::: solution exr:lcol-alon-tarsi-paper
If the coefficient of $x_1^{d_1} \cdots x_n^{d_n}$ in a polynomial of degree $d_1 + \dots + d_n$ is not zero, the polynomial is not zero on $S_1 \times \dots \times S_n$ when $|S_i| > d_i$. For $\prod (x_u - x_v)$ over the arcs, this coefficient is, up to sign, the number of even Eulerian subgraphs minus the number of odd ones.
:::
