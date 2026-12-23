---
title: The Cayley graph as a metric space
---

The word metric only knows distances that are whole numbers. In the plane or on a sphere you can also move along a shortest path and stop at each point of it. The Cayley graph gives a group this possibility: the group elements are its vertices, and the edges fill the gaps.

## Edges of length one

In A3 the Cayley graph of $G$ and $S$ has an arrow from $g$ to $gs$, labelled $s$, for each $g \in G$ and each $s \in S$ (@def:cos-cayley-graph). Now we make a space from it. We take one point for each $g \in G$ and one copy $e_{g,s}$ of $[0, 1]$ for each pair $(g, s)$, and we glue the start of $e_{g,s}$ to $g$ and its end to $gs$. This is a graph in the sense of @def:svk-graph, and we write $\mathrm{Cay}(G, S)$ for it.

Two cases need a remark. If $1 \in S$, there is a loop at each vertex. If $s$ has order $2$, then $e_{g,s}$ goes from $g$ to $gs$, and $e_{gs,s}$ goes back. So there are two edges between $g$ and $gs$. The same happens for each pair $(g, s)$ if $S$ contains $s$ and $s^{-1}$ as two elements. In a picture we draw such a pair as one line, since distances do not see the difference. In @sec:wmet-loops, where we glue discs to the edges, the difference matters, and there we keep both edges.

Walking along $e_{g,s}$ forward multiplies by $s$ from the right, and walking backward multiplies by $s^{-1}$. So a word $w = x_1 \cdots x_k$ and a vertex $g$ give an edge path from $g$ through $gx_1$, $gx_1x_2$ and so on to $gw$. We say that this path *reads* $w$. Since $S$ generates $G$, the graph is connected (@prop:cos-cayley-connected).

Give each edge the length $1$. The distance $d(p, q)$ of two points of $\mathrm{Cay}(G, S)$ is the least length of a path from $p$ to $q$ that is made of finitely many edges and pieces of edges. The least length exists. A path that does not stay in one edge leaves the edge of $p$ through an end, follows an edge path, and enters the edge of $q$ through an end. This leaves finitely many cases to compare. The distance is symmetric, it is positive for $p \ne q$, and it satisfies the triangle inequality, since paths can be joined.

::: definition def:wmet-geodesic-space (Geodesic space)
Let $(X, d)$ be a metric space. A *geodesic* from $p$ to $q$ in $X$ is a map $c \colon [0, L] \to X$ with $c(0) = p$, $c(L) = q$ and $d(c(s), c(t)) = |s - t|$ for all $s, t \in [0, L]$. The space $X$ is a **geodesic metric space** if each two of its points are joined by a geodesic.
:::

So $L = d(p, q)$, and a geodesic is a shortest path. This is stronger than in Riemannian geometry, where a geodesic must be shortest only between nearby points. A long arc of a great circle is not a geodesic in our sense.

::: proposition prop:wmet-cayley-geodesic (The Cayley graph is geodesic)
Let $S$ be a set of generators of $G$.

1. $\mathrm{Cay}(G, S)$ is a geodesic metric space, and on its vertices the distance is the word metric $d_S$.
2. Each $k \in G$ acts by the isometry that sends $g$ to $kg$ and $e_{g,s}$ to $e_{kg,s}$. Only $k = 1$ has a fixed point.
:::

::: proof
A path from $g$ to $h$ of least length has no turning point inside an edge, so it is an edge path. It reads a word $w$ with $gw = h$, that is, a word that names $g^{-1}h$. So its least length is $|g^{-1}h|_S$. Now run a path of least length $L$ from $p$ to $q$ with speed $1$. If some piece of it were longer than the distance of its ends, we could replace the piece and get a shorter path from $p$ to $q$. So the path is a geodesic.

The map of part 2 respects the gluing, since the end of $e_{kg,s}$ is $kgs$. It keeps lengths of paths, and the map of $k^{-1}$ is its inverse, so it is an isometry. For $k \ne 1$ it moves each vertex $g$ to $kg \ne g$ and each edge $e_{g,s}$ to another edge $e_{kg,s}$.
:::

In general there are many geodesics between two points. In $\mathbb{Z}^2$ with the generators $(1,0)$ and $(0,1)$ a geodesic from $(0,0)$ to $(p, q)$ with $p, q \ge 0$ is a word with $p$ letters of one kind and $q$ of the other, so there are $\binom{p+q}{p}$ of them.

## Which graphs are Cayley graphs?

Forget the labels and the directions, and join two vertices by at most one line. What remains is a graph in the sense of combinatorics, and we call it the *simple Cayley graph* of $G$ and $S$. For $1 \notin S$ its vertices are the elements of $G$, and $g, h$ are neighbours exactly if $g^{-1}h$ or $h^{-1}g$ lies in $S$. The next theorem recognizes these graphs by their symmetry. A group acts *simply transitively* on a set $V$ if its action is free and transitive: for each $u, v \in V$ there is exactly one $g$ in the group with $gu = v$.

::: theorem thm:wmet-sabidussi (Sabidussi's theorem)
Let $G$ be a group, and let $\Gamma$ be a connected graph with no loops and no multiple edges, in which each vertex has finitely many neighbours. The following are equivalent.

1. $\Gamma$ is isomorphic to the simple Cayley graph of $G$ and a finite set $S$ of generators with $1 \notin S$.
2. $G$ acts on $\Gamma$ by automorphisms, and the action on the set $V$ of vertices is free and transitive.
:::

::: proof
Suppose 1. The group $G$ acts on the simple Cayley graph by $k \cdot g = kg$. This keeps neighbours, since $(kg)^{-1}(kh) = g^{-1}h$. For two vertices $u, v$ the only $k$ with $ku = v$ is $vu^{-1}$.

Suppose 2. Choose a vertex $v_0$, and let $S$ be the set of the $s \in G$ for which $sv_0$ is a neighbour of $v_0$. Different $s$ give different neighbours, so $S$ is finite, and $1 \notin S$, since there are no loops. The map $\varphi \colon G \to V$, $\varphi(g) = gv_0$, is a bijection. The vertices $gv_0$ and $hv_0$ are neighbours exactly if $v_0$ and $g^{-1}hv_0$ are, that is, if $g^{-1}h \in S$. If $s \in S$, then $s^{-1}$ takes the neighbours $v_0, sv_0$ to $s^{-1}v_0, v_0$, so $s^{-1} \in S$. So $\varphi$ is an isomorphism from the simple Cayley graph of $G$ and $S$ to $\Gamma$, once we know that $S$ generates $G$. Let $g \in G$. Since $\Gamma$ is connected, there are vertices $v_0 = g_0v_0, g_1v_0, \dots, g_kv_0 = gv_0$, each a neighbour of the one before, with $g_0 = 1$ and $g_k = g$. Then $s_i = g_{i-1}^{-1}g_i \in S$, and $g = s_1 s_2 \cdots s_k$.
:::

The theorem is due to Sabidussi [@sabidussi1958]. The action in part 2 is free on the vertices, but it need not be free on the edges. If $s \in S$ has order $2$, then $gsg^{-1}$ exchanges the vertices $g$ and $gs$, so it turns the line between them around and fixes its midpoint. In $\mathrm{Cay}(G, S)$ this does not happen, since there the two edges $e_{g,s}$ and $e_{gs,s}$ change places.

::: example ex:wmet-hexagon (One graph and two groups)
A hexagon is the simple Cayley graph of $\mathbb{Z}/6$ with $S = \{1\}$: the group acts by rotations. It is also the simple Cayley graph of $S_3$ with $S = \{ (1\ 2), (2\ 3) \}$. The product $(1\ 2)(2\ 3)$ has order $3$, so the walk that uses the two generators in turn visits all six elements and then closes. Here $S_3$ acts on the hexagon as the group generated by the reflections in the midpoints of two neighbouring sides. So a graph does not determine the group, and its symmetries can be more than one group.
:::

::: check chk:wmet-graph
1. In which case does $\mathrm{Cay}(G, S)$ have two edges between $1$ and $s$?
2. What is the distance in $\mathrm{Cay}(\mathbb{Z}, \{1\})$ from the midpoint of the edge $e_{0,1}$ to the vertex $4$?
3. How many geodesics go from $(0, 0)$ to $(2, 2)$ in $\mathbb{Z}^2$ with the generators $(1, 0)$ and $(0, 1)$?
4. The group $\mathbb{Z}/6$ acts freely and transitively on the six vertices of a triangular prism. Which set $S$ gives the prism?
:::
