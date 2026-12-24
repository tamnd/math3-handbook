---
title: The limits of the theorem
---

Thomassen's theorem gives lists of size 5 for planar graphs, and the four color theorem gives 4 colors when all lists are equal. Can lists of size 4 be enough? Voigt showed in 1993 that they are not [@voigt1993]. Her example has 238 vertices. We give a smaller example built from a gadget in the style of Gutner [@gutner1996].

## A planar graph that is not 4-choosable

::: theorem thm:lcol-voigt (Voigt's theorem) {lean="none: needs an explicit planar graph with many vertices and a proof that it is planar"}
There is a planar graph that is not 4-choosable.
:::

The proof joins many copies of one small plane graph, the gadget. The gadget has two vertices $u$ and $v$ on its outer face, and it has no coloring when $u$ and $v$ have two given colors. @fig:lcol-voigt shows it.

::: figure fig:lcol-voigt {fig=d3-lcol-voigt width=0.9}
The gadget for the colors $a$ and $b$. The two triangles $x_1 x_2 x_3$ and $y_1 y_2 y_3$ are thick. Each vertex shows its list. When $u$ has the color $a$ and $v$ has the color $b$, the vertex $w$ takes 1 or 2. With $w = 1$ the left triangle keeps only the colors 3 and 4, and with $w = 2$ the right triangle keeps only 5 and 6.
:::

::: proof
Let $a$ and $b$ be two colors not in $\{1, \dots, 6\}$. The gadget $G_{a,b}$ has the vertices $u, v, w, x_1, x_2, x_3, y_1, y_2, y_3$ and these edges:

- the triangles $x_1 x_2 x_3$ and $y_1 y_2 y_3$;
- $w$ joined to $u$, $v$, $x_1$, $x_3$, $y_1$ and $y_3$;
- $u$ joined to $x_1$, $x_2$, $y_1$ and $y_2$;
- $v$ joined to $x_2$, $x_3$, $y_2$ and $y_3$.

The drawing in @fig:lcol-voigt shows that it is planar, with $u$ and $v$ on the outer face. The lists of the seven vertices other than $u$ and $v$ have size 4:
$$ L(w) = \{a, b, 1, 2\}, \quad L(x_1) = \{a, 1, 3, 4\}, \quad L(x_2) = \{a, b, 3, 4\}, \quad L(x_3) = \{b, 1, 3, 4\}, $$
and $L(y_i)$ is $L(x_i)$ with 1, 3, 4 replaced by 2, 5, 6.

We show that no $L$-coloring of $G_{a,b}$ gives $u$ the color $a$ and $v$ the color $b$. The vertex $w$ is adjacent to $u$ and $v$, so its color is 1 or 2. Let it be 1. The vertex $x_1$ is adjacent to $u$ and $w$, so it cannot take $a$ or 1. The vertex $x_2$ is adjacent to $u$ and $v$, so it cannot take $a$ or $b$. The vertex $x_3$ is adjacent to $v$ and $w$, so it cannot take $b$ or 1. Thus all three vertices of the triangle $x_1 x_2 x_3$ must take colors from $\{3, 4\}$, and this is not possible. If $w$ has the color 2, the same argument holds for the triangle $y_1 y_2 y_3$ with the colors 5 and 6.

Now let $P = \{7, 8, 9, 10\}$. For each of the 12 ordered pairs $(a, b)$ of different colors from $P$, take a copy of $G_{a,b}$. Glue all 12 copies at $u$ and at $v$, and add the edge $uv$. The result $H$ has $2 + 12 \cdot 7 = 86$ vertices. It is planar: draw each copy in its own region between $u$ and $v$, with the regions side by side, and draw the edge $uv$ in one more region. Give $u$ and $v$ the list $P$, and give the other vertices of each copy their lists from the gadget.

Every list of $H$ has size 4. In an $L$-coloring of $H$ the adjacent vertices $u$ and $v$ take two different colors $a$ and $b$ from $P$. Then the copy of $G_{a,b}$ has no coloring, as we showed. So $H$ is not 4-choosable.
:::

A search in `examples/D3/listcolor` confirms that the gadget has no coloring with $u = a$ and $v = b$, but has one with $u = b$ and $v = a$. So $H$ needs a copy for each ordered pair.

## Graphs without triangles

The graph $H$ has many triangles, and the argument needs them: each gadget ends in a triangle with two colors. Planar graphs without triangles have fewer edges, and they need shorter lists. Kratochvíl and Tuza noted the following bound [@kratochvil1994].

::: proposition prop:lcol-triangle-free (Planar graphs without triangles) {lean="none: needs Euler's formula for plane graphs, which Mathlib does not have"}
Every planar graph without triangles is 4-choosable.
:::

::: proof
Let $H$ be a subgraph of such a graph. It is planar and has no triangle. We show that $H$ has a vertex of degree at most 3. Take a component of $H$. If it has at most two vertices, its degrees are at most 1. Otherwise @prop:planar-edge-bound gives $m \le 2n - 4$ for it, so its degrees add up to at most $4n - 8 < 4n$, and some vertex has degree at most 3. So the graph is 3-degenerate (@def:vcol-degenerate), its coloring number is at most 4, and @prop:lcol-choice-bounds gives the claim.
:::

Voigt also found a planar graph without triangles that is not 3-choosable, so the bound 4 cannot be improved. By Grötzsch's theorem these graphs are 3-colorable, so here again lists need more colors.

## Orientations and the Alon-Tarsi theorem

A planar bipartite graph has no triangle, so it is 4-choosable. A third method gives lists of size 3 for it. The method uses directed graphs (@def:kcon-directed-graph).

::: definition def:lcol-orientation (Orientation)
An **orientation** of a graph $G$ is a directed graph $D$ on $V(G)$ that has, for each edge $uv$ of $G$, exactly one of the arcs $uv$ and $vu$, and no other arcs. We write $\deg^{+}_D(v)$ for the out-degree of $v$ in $D$.
:::

::: lean def:lcol-orientation
:::

The bound $\operatorname{ch}(G) \le \operatorname{col}(G)$ of @prop:lcol-choice-bounds uses an order of the vertices, and each vertex sees only the earlier ones. An orientation is a more general tool. Orient each edge from the later end to the earlier end. Then $\deg^{+}_D(v)$ is the number of earlier neighbours, and lists of size $\deg^{+}_D(v) + 1$ are enough. An orientation from an order has no directed cycle. Alon and Tarsi found a condition that allows directed cycles [@alon1992].

An [Eulerian subgraph]{.idx} of $D$ is a set $F$ of arcs in which each vertex is the tail of as many arcs as it is the head of. The empty set is one. Call $F$ even or odd as $|F|$ is even or odd.

::: theorem thm:lcol-alon-tarsi (Alon-Tarsi theorem) {lean="none: Mathlib has the Combinatorial Nullstellensatz, but the graph polynomial and the count of Eulerian subgraphs are a long proof"}
Let $D$ be an orientation of $G$, and let the number of even Eulerian subgraphs of $D$ differ from the number of odd ones. Let $L$ be a list assignment with $|L(v)| > \deg^{+}_D(v)$ for every vertex $v$. Then $G$ has an $L$-coloring.
:::

The proof studies the polynomial $\prod (x_u - x_v)$ over the arcs $uv$ of $D$. We do not give it here; it is in [@alon1992].

If $D$ has no directed cycle, then the empty set is its only Eulerian subgraph. There is one even one and no odd one, and the theorem gives the greedy bound again. For a bipartite graph, every Eulerian subgraph is a union of directed cycles with no common arcs, and each of them has even length. So every Eulerian subgraph is even, there are no odd ones, and the theorem applies to every orientation.

::: corollary cor:lcol-planar-bipartite (Planar bipartite graphs) {lean="none: needs Euler's formula for plane graphs and the Alon-Tarsi theorem"}
Every planar bipartite graph is 3-choosable.
:::

::: proof
Let $G$ be planar and bipartite. By the last paragraph it is enough to find an orientation with $\deg^{+}_D(v) \le 2$ for every vertex. A subgraph with $n'$ vertices has fewer than $2n'$ edges. To see this, apply @prop:planar-edge-bound to each component with at least three vertices, which has no triangle, and note that a smaller component has at most one edge. Thus every nonempty set $S$ of edges meets more than $|S|/2$ vertices. Now give each vertex two places. By @thm:hall there is a matching that sends each edge to a place at one of its ends, and we orient each edge away from that end. @exr:lcol-planar-bipartite asks for the details.
:::

::: check chk:lcol-voigt
1. In the gadget, let $u$ have the color $b$ and $v$ the color $a$. Find an $L$-coloring.
2. Why does the graph $H$ need the edge $uv$?
3. Show that the 4-cycle has an orientation with out-degrees at most 1, and use the Alon-Tarsi theorem to show that it is 2-choosable.
:::
