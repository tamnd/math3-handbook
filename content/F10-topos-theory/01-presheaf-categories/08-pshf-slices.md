---
title: Worlds inside a world
---

A set $X$ with a map $p \colon X \to I$ is the same as a family of sets indexed by $I$: the fibers $X_i = p^{-1}(i)$. A map from $X$ to $X'$ over $I$ is a family of maps $X_i \to X'_i$. So the slice category $\mathsf{Set}/I$ is equivalent to the category of families $(X_i)_{i \in I}$, which is the category of presheaves on $I$ as a discrete category. This section shows that the same holds for presheaves. The presheaves over a fixed presheaf $P$ are again a world of varying sets.

## The category of elements

F6 defines the category of elements $\operatorname{el}(P)$ (@def:yon-elements). In our notation, its objects are the pairs $(c, x)$ with $x \in P(c)$, and an arrow $f \colon (d, y) \to (c, x)$ is an arrow $f \colon d \to c$ with $x \cdot f = y$. The set $I$ above is the case of the category with one object and no other arrow.

::: theorem thm:pshf-slice (Slices are presheaf categories) {lean="none: Mathlib has this equivalence for presheaves of types as CategoryTheory.overEquivPresheafCostructuredArrow, and this chapter has no Lean ties"}
Let $P$ be a presheaf on a small category $\mathcal{C}$. Then the slice category $\mathsf{PSh}(\mathcal{C})/P$ is equivalent to $\mathsf{PSh}(\operatorname{el}(P))$. The equivalence sends $p \colon X \to P$ to the presheaf of fibers
$$ F(c, x) = \{ z \in X(c) : p_c(z) = x \} . $$
:::

::: proof
For $f \colon (d, x \cdot f) \to (c, x)$ and $z \in F(c, x)$ we have $p_d(z \cdot f) = p_c(z) \cdot f = x \cdot f$. So $z \mapsto z \cdot f$ maps $F(c, x)$ to $F(d, x \cdot f)$, and $F$ is a presheaf on $\operatorname{el}(P)$. A map $u \colon X \to X'$ over $P$ has $p' u = p$, so $u_c$ maps each fiber of $p$ into the fiber of $p'$ over the same element. This makes $\Phi(X, p) = F$ a functor.

In the other direction, let $F$ be a presheaf on $\operatorname{el}(P)$. Put
$$ X(c) = \{ (x, z) : x \in P(c), \ z \in F(c, x) \} , \qquad (x, z) \cdot f = (x \cdot f, z \cdot f) , $$
where $z \cdot f$ is the restriction in $F$ along $f \colon (d, x \cdot f) \to (c, x)$. The rules of restriction hold in $X$ since they hold in $P$ and in $F$. The map $p(x, z) = x$ is a map over $P$. A map $v \colon F \to F'$ gives $(x, z) \mapsto (x, v(z))$. This is a functor $\Psi$.

The fibers of $\Psi F$ are the sets $\{x\} \times F(c, x)$, so $\Phi \Psi F \cong F$ by $(x, z) \mapsto z$. In the other direction, $z \mapsto (p_c(z), z)$ is a bijection from $X(c)$ to $(\Psi \Phi X)(c)$ that commutes with restriction and with the maps to $P$. Both isomorphisms are natural, since each of them only renames elements. So $\Phi$ and $\Psi$ form an equivalence (@def:eqv-equivalence).
:::

So each construction of the earlier sections also exists over $P$. For example, the slice $\mathsf{PSh}(\mathcal{C})/P$ has an object of truth values, namely the presheaf of sieves on $\operatorname{el}(P)$. Chapter 5 shows that this is a general fact about toposes, with a proof that does not use presheaves.

## Graphs with colored edges

::: example ex:pshf-colored (Graphs over a graph with two loops)
Let $B$ be the graph with one vertex $\ast$ and two loops $p$ and $q$. The category $\operatorname{el}(B)$ has three objects: $(V, \ast)$, $(E, p)$ and $(E, q)$. Since $p \cdot s = p \cdot t = \ast$, the arrows $s$ and $t$ give two arrows from $(V, \ast)$ to $(E, p)$, and in the same way two arrows to $(E, q)$. A presheaf on $\operatorname{el}(B)$ is a set of vertices and two sets of edges, each edge with a source and a target. So it is a graph whose edges have two colors. A map of graphs $X \to B$ gives the same thing. It colors each edge of $X$ with $p$ or $q$, with no condition on the vertices. @fig:pshf-elements shows $B$, the category $\operatorname{el}(B)$ and a graph over $B$.
:::

::: figure fig:pshf-elements {fig=f10-pshf-elements width=0.95}
(a) The graph $B$ with one vertex and the two loops $p$ (solid) and $q$ (dashed). (b) Its category of elements, with three objects and four arrows besides the identities. (c) A graph $X$ over $B$, drawn as a graph with two kinds of edges. The program builds $\operatorname{el}(B)$ from $B$ and checks that the map $X \to B$ is a map of graphs.
:::

In the same way, a graph over the graph with one vertex and $k$ loops is a graph with $k$ colors of edges. A graph over $\mathsf{y}(E)$ has two kinds of vertices, and each edge goes from the first kind to the second. This is a bipartite graph with all edges in one direction.

::: check chk:pshf-slices
1. Describe $\operatorname{el}(1)$ for the terminal presheaf $1$, and the equivalence of @thm:pshf-slice in this case.
2. Let $G$ be a group and let $P = \mathsf{y}(\ast)$. Show that $\operatorname{el}(P)$ has exactly one arrow between each two objects. What are the $G$-sets over $G$?
3. Describe the graphs over the graph with two vertices and one edge between them in each direction.
:::
