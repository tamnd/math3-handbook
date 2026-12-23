---
title: "Cuts"
---

A group with more than one end has a Cayley graph with a thin place. From now on we look for the thinnest places, and we measure them by the number of edges. For a set $A \subseteq V$ let $A^* = V \setminus A$, and let $\partial A$ be the set of the edges with one end point in $A$ and the other in $A^*$. So $\partial A^* = \partial A$. For $V = G$ this is the notation of @thm:gend-two.

::: definition def:gend-cut (Cut)
A *cut* of a graph $X$ is a set $A \subseteq V$ such that $A$ and $A^*$ are infinite and $\partial A$ is finite.
:::

In the figures we draw a cut as a line that crosses the edges of $\partial A$. The line cuts the graph into the two *sides* $A$ and $A^*$.

::: proposition prop:gend-cuts-ends (Cuts and ends)
A locally finite graph $X$ has a cut exactly if it has at least two ends.
:::

::: proof
If $X \setminus K$ has two infinite components for a finite $K$, then each of them is a cut, since its boundary edges end in $K$. Conversely, let $A$ be a cut and let $K$ be the finite set of the end points of the edges of $\partial A$. Each component of $X \setminus K$ lies in $A$ or in $A^*$. There are only finitely many components, so there is an infinite one on each side.
:::

::: definition def:gend-narrow (Narrow cut)
Let $X$ be a graph that has a cut, and let $k$ be the least number of edges in $\partial A$ for all cuts $A$ of $X$. A **narrow cut** is a cut $A$ with $|\partial A| = k$.
:::

If $A$ is narrow, then so is $A^*$, and so is $gA$ for each automorphism $g$ of $X$. The number $k$ depends on the graph and not only on the group.

::: figure fig:gend-narrow {fig=g17-gend-narrow width=0.9}
The Cayley graph of $\mathbb{Z}$ with the generators $1$ and $2$. The narrow cut has three edges. The wide cut separates the same two ends, but it has five edges.
:::

::: example ex:gend-narrow (Four narrow cuts)
**The integers.** For the generator $1$ the narrow cuts are the sets $\{ x \geq n \}$ and their complements, with $k = 1$. For the generators $1$ and $2$ the set $A = \{ x \geq n \}$ has the boundary edges from $n - 1$ to $n$, from $n - 2$ to $n$ and from $n - 1$ to $n + 1$. We show that $k = 3$. There are three infinite paths in both directions with no common edge: all integers with steps of $1$, the even numbers and the odd numbers with steps of $2$. Let $A$ be a cut. The graph has two ends, one in $A$ and one in $A^*$, so each of the three paths has an edge in $\partial A$ (@fig:gend-narrow). If $|\partial A| = 3$, then the path with steps of $1$ has exactly one edge in $\partial A$. So $A$ is $\{ x \geq n \}$ or its complement for some $n$, and there are no other narrow cuts.

**The ladder.** For $\mathbb{Z} \times \mathbb{Z}/2$ with the generators $(1, 0)$ and $(0, 1)$ the Cayley graph is a ladder. The rungs are single edges, since $(0, 1)$ has order $2$. The two rails are paths with no common edge, so $k = 2$, and $\{ (x, i) : x \geq n \}$ is a narrow cut. By @exr:gend-ladder all others are complements of such sets.

**A free product.** For $\mathbb{Z}/2 * \mathbb{Z}/3$ with the generators $c$ and $u$ the graph consists of triangles that are joined by single $c$-edges (@exr:wmet-triangle-tree). The removal of a $c$-edge leaves two infinite components. An edge of a triangle does not separate anything. So $k = 1$, and the narrow cuts are the two sides of each $c$-edge.

**The free group.** The graph of $F_2$ is a tree, and each edge separates it into two infinite sides. So $k = 1$, and each edge gives two narrow cuts.
:::

Narrow cuts have two good properties. The first one is that nothing is left over.

::: proposition prop:gend-connected-sides (Connected sides)
Let $A$ be a narrow cut of a graph $X$. Then any two vertices of $A$ are joined by a path inside $A$, and the same holds for $A^*$.
:::

::: proof
Remove the edges of $\partial A$. Then $A$ falls into components $D_1, D_2, \dots$, and $\partial A$ is the disjoint union of the sets $\partial D_i$. Each $\partial D_i$ contains at least one edge, since $X$ is connected. So there are only finitely many components, and one of them, say $D_1$, is infinite. The complement of $D_1$ contains $A^*$, so it is infinite, and $D_1$ is a cut. If there were a second component, then $|\partial D_1| < |\partial A|$, and $A$ would not be narrow. Since $A^*$ is narrow too, it is connected.
:::

So a narrow cut is determined by its boundary up to the choice of the side: without the edges of $\partial A$ the graph has exactly the two components $A$ and $A^*$. The second property says that few narrow cuts go through one place. The proof does not use that the cuts are narrow, but it needs that both sides are connected.

::: lemma lem:gend-finitely-many (Finitely many cuts through an edge)
Let $X$ be a graph, $e$ an edge of $X$ and $k \geq 1$. There are only finitely many sets $A \subseteq V$ with $e \in \partial A$ and $|\partial A| = k$ for which $A$ and $A^*$ are connected. So each edge of $X$ lies in $\partial A$ for only finitely many narrow cuts $A$.
:::

::: proof
We use induction on $k$, for all graphs at once. For $k = 1$ we have $\partial A = \{ e \}$, and this determines $A$ up to the choice of the side. Let $k \geq 2$, and let $A$ be a set as in the lemma. Besides $e$ there is another edge between the connected sets $A$ and $A^*$. So the graph $X'$ that we get from $X$ by removing the edge $e$ is connected. If this fails for $X$ and $e$, then there is no such $A$.

Choose a path $\pi$ in $X'$ between the two end points of $e$. One of them lies in $A$ and the other in $A^*$, so $\pi$ contains an edge $e'$ of $\partial A$, and $e' \neq e$. In the graph $X'$ the set $A$ has the boundary $\partial A \setminus \{ e \}$ with $k - 1$ edges, it contains $e'$, and both sides are still connected, since $e$ is not inside a side. By induction there are only finitely many such $A$ for each edge $e'$ of $X'$. The path $\pi$ was chosen before $A$, and it has only finitely many edges. So there are only finitely many $A$.
:::

The proof is also a program: follow the path and try each of its edges. We use it in Section 5.8. Without the condition on the sides the lemma is false. In the ladder take $A_n = \{ (x, i) : x \geq 0 \} \cup \{ (n, 0) \}$ with $n \leq -2$. All these sets have $5$ boundary edges, and two of them are the edges between $x = -1$ and $x = 0$.

::: check chk:gend-cuts
1. Is $\{ x \geq 0 \} \cup \{ -2 \}$ a cut of $\mathbb{Z}$ with the generators $1$ and $2$? How many boundary edges does it have?
2. What is $k$ for $\mathbb{Z} \times \mathbb{Z}/5$ with the generators $(1, 0)$ and $(0, 1)$?
3. Which narrow cuts of $F_2$ contain the edge from $1$ to $a$ in the boundary?
:::
