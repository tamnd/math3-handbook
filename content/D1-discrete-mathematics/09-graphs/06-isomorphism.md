---
title: Isomorphism
---

A graph is a set of vertices and a set of pairs, and the names of the vertices are only names. The road network does not change when we number the towns in a different order. This section says when two graphs are the same up to names, and how to show that two graphs are not.

## Same graph, other names

@fig:isomorphic-pair draws one graph twice. On the left it is $K_{3,3}$ with the odd labels in one row and the even labels in the other. On the right the same six vertices sit around a hexagon. The edges are the six sides and the three long diagonals, and these are again the nine pairs of an odd and an even label. So the two drawings show the same vertex set and the same edge set: they are one graph.

::: figure fig:isomorphic-pair {fig=d1-isomorphic-pair width=0.85}
Two drawings of $K_{3,3}$. Left: the sides $\{1, 3, 5\}$ and $\{2, 4, 6\}$ in two rows. Right: the vertices around a hexagon, with the six sides and the three long diagonals $14$, $25$, $36$. Each edge joins an odd label to an even label.
:::

Now rename the vertices of the hexagon as $a, b, c, d, e, f$ in order. The new graph $H$ has other vertices, so it is not equal to $K_{3,3}$, but the map $1 \mapsto a$, $2 \mapsto b$, ..., $6 \mapsto f$ carries the edges of one onto the edges of the other. This is the idea of the next definition.

::: definition def:graph-isomorphism (Isomorphism)
Let $G$ and $H$ be graphs. An **isomorphism** from $G$ to $H$ is a bijection $f\colon V(G) \to V(H)$ such that for all vertices $u, v$ of $G$,
$$ uv \in E(G) \iff f(u) f(v) \in E(H) . $$
When there is an isomorphism from $G$ to $H$, the graphs are **isomorphic**, and we write $G \cong H$.
:::

::: lean def:graph-isomorphism
:::

The condition has two directions. An edge goes to an edge, and a non-edge goes to a non-edge. Since $f$ is a bijection, $f$ gives a bijection from $E(G)$ to $E(H)$, so isomorphic graphs have the same number of edges.

::: proposition prop:graph-isomorphism-equivalence (Isomorphism is an equivalence relation)
For all graphs $G$, $H$, $K$: $G \cong G$; if $G \cong H$ then $H \cong G$; and if $G \cong H$ and $H \cong K$ then $G \cong K$.
:::

::: proof
The identity map of $V(G)$ is an isomorphism from $G$ to $G$. If $f$ is an isomorphism from $G$ to $H$, then its inverse $f^{-1}$ is a bijection, and for $x = f(u)$ and $y = f(v)$ the condition reads $f^{-1}(x) f^{-1}(y) \in E(G) \iff xy \in E(H)$. So $f^{-1}$ is an isomorphism from $H$ to $G$. If $f\colon G \to H$ and $g\colon H \to K$ are isomorphisms, then $g \circ f$ is a bijection and $uv \in E(G) \iff f(u)f(v) \in E(H) \iff g(f(u)) g(f(v)) \in E(K)$.
:::

::: lean prop:graph-isomorphism-equivalence
:::

So the graphs fall into [isomorphism classes]{.idx}. When we say "the" Petersen graph or "the" cycle $C_5$, we mean a class: any graph in it will do. The classes are the [unlabelled graphs]{.idx}, and the graphs on a fixed set $V$ are the [labelled graphs]{.idx}.

::: example ex:graph-c5-self-complementary ($C_5$ is isomorphic to its complement)
Let $G = C_5$ with the edges $12$, $23$, $34$, $45$, $51$. Its complement has the other five pairs, $13$, $35$, $52$, $24$, $41$, which form the cycle $1, 3, 5, 2, 4$. The map $f$ with $f(1) = 1$, $f(2) = 3$, $f(3) = 5$, $f(4) = 2$, $f(5) = 4$ sends $12 \mapsto 13$, $23 \mapsto 35$, $34 \mapsto 52$, $45 \mapsto 24$ and $51 \mapsto 41$. These are the five edges of $\overline{G}$. The bijection maps 5 edges onto 5 edges, and so it also maps the 5 non-edges onto the 5 non-edges. So $f$ is an isomorphism and $C_5 \cong \overline{C_5}$.
:::

## Invariants

To show that two graphs are isomorphic, we give an isomorphism and check the edges. To show that they are not, we cannot try all $n!$ bijections by hand. We find a property that one graph has and the other does not.

::: definition def:graph-invariant (Invariant)
A graph **invariant** is a property or a number that is the same for any two isomorphic graphs.
:::

::: lean def:graph-invariant
:::

::: proposition prop:isomorphism-invariants (Some invariants)
If $G \cong H$, then $G$ and $H$ have the same number of vertices, the same number of edges, the same degree sequence and the same number of triangles, and $\overline{G} \cong \overline{H}$.
:::

::: proof
Let $f$ be an isomorphism from $G$ to $H$. It is a bijection on the vertices, and we saw that it gives a bijection on the edges. For a vertex $v$, the map $f$ sends the neighbours of $v$ to neighbours of $f(v)$, and each neighbour of $f(v)$ has the form $f(u)$ with $u$ a neighbour of $v$. So $f$ maps $N(v)$ onto $N(f(v))$ and $\deg_H f(v) = \deg_G v$. Thus the list of degrees of $H$ is the list of degrees of $G$ in another order, and the sorted lists agree. A triangle $\{u, v, w\}$ of $G$ has its three pairs in $E(G)$, so $\{f(u), f(v), f(w)\}$ is a triangle of $H$. The same argument with $f^{-1}$ maps the triangles of $H$ back, so the counts agree. Last, $f$ sends non-edges to non-edges in both directions, which is the condition for an isomorphism from $\overline{G}$ to $\overline{H}$.
:::

::: lean prop:isomorphism-invariants
:::

Each invariant can only separate graphs. Two graphs can agree on all the invariants of @prop:isomorphism-invariants and still not be isomorphic, but when they differ on one, they are not isomorphic. @fig:non-isomorphic shows two graphs with 6 vertices, 9 edges and the degree sequence $(3, 3, 3, 3, 3, 3)$. The prism has two triangles. The graph $K_{3,3}$ has none, since it is bipartite and a triangle would need two of its vertices on the same side. So they are not isomorphic.

::: figure fig:non-isomorphic {fig=d1-non-isomorphic width=0.85}
Two cubic graphs on six vertices. Left: $K_{3,3}$, which has no triangle. Right: the prism, with two tinted triangles joined by three edges. The degree sequences agree, but the number of triangles does not.
:::

The chapters that follow add more invariants, such as the number of components (Chapter 10) and the chromatic number (Chapter 13). Each one gives one more test.

::: pitfall pit:graph-same-degrees (Equal degree sequences are not enough)
"Both graphs have the degree sequence $(3, 3, 3, 3, 3, 3)$, so they are isomorphic" is wrong, as @fig:non-isomorphic shows. Equal invariants are a necessary condition. To prove an isomorphism, give the bijection and check all the edges.
:::

## How many graphs?

::: proposition prop:graph-count-labelled (Labelled graphs)
The number of graphs on a fixed set of $n$ vertices is $2^{\binom{n}{2}}$.
:::

::: proof
A graph on $V$ is a choice of the edge set, which is any subset of the $\binom{n}{2}$ pairs of $V$. A set with $\binom{n}{2}$ elements has $2^{\binom{n}{2}}$ subsets.
:::

::: lean prop:graph-count-labelled
:::

For $n = 3$ this gives 8 labelled graphs, but only 4 up to isomorphism, one for each number of edges. An isomorphism class contains at most $n!$ labelled graphs on $V$, one for each bijection of $V$ onto itself, and often fewer. So the number of unlabelled graphs on $n$ vertices is at least
$$ \frac{2^{\binom{n}{2}}}{n!} . $$ {#eq:graph-unlabelled-bound}
For $n = 1, 2, 3, 4$ the numbers are $1, 2, 4, 11$, and @exr:graph-unlabelled-four draws the 11. The bound is weak for small $n$, but for large $n$ almost all classes have the full $n!$ members, so the bound gives the correct size of the count.

No one knows an algorithm that decides in a time polynomial in $n$ whether two graphs on $n$ vertices are isomorphic. Babai showed in 2016 that the time $\exp\big((\log n)^c\big)$ for a constant $c$ is enough [@babai2016].

::: check chk:graph-isomorphism
1. Are the path $P_4$ and the star $K_{1,3}$ isomorphic? Give an invariant or an isomorphism.
2. How many labelled graphs on $\{1, 2, 3, 4\}$ have exactly 2 edges? Into how many isomorphism classes do they fall?
3. Show that $\overline{P_4} \cong P_4$.
:::
