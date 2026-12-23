---
title: "Going to infinity"
---

Let $X$ be a graph with the vertices $V$, and let $K \subseteq V$ be a finite set. We write $X \setminus K$ for the graph that remains when we remove the vertices of $K$ and all edges at them. It falls into components, and we think of a component as its set of vertices. Some of them are finite and some are infinite. We ask how many are infinite.

::: example ex:gend-first (Three groups)
**The integers.** Let $X$ be the Cayley graph of $\mathbb{Z}$ with the generator $1$, and let $K = \{ -n, \dots, n \}$. Then $X \setminus K$ has two components, the numbers above $n$ and the numbers below $-n$. Each finite set lies in such a $K$. So a finite set never leaves more than two infinite components.

**The plane lattice.** Let $X$ be the Cayley graph of $\mathbb{Z}^2$, and let $K$ be the square $[-n, n]^2$ of points. Outside $K$ you can walk around the square, so $X \setminus K$ is connected. For the ring $K = \{ (p, q) : \max(|p|, |q|) = n \}$ there are two components, but one of them is the inside of the ring, and it is finite.

**The free group.** Let $X$ be the Cayley graph of $F_2$ with the basis $a, b$, which is the tree $T_4$. Let $K = B(n)$. For each element $g$ of length $n + 1$ the elements whose reduced words begin with $g$ form one component, and each element outside $B(n)$ belongs to one of these. There are $4 \cdot 3^n$ reduced words of length $n + 1$, so there are $4 \cdot 3^n$ infinite components.
:::

::: figure fig:gend-three {fig=g17-gend-three width=0.95}
Three ends give a fourth. On the left a finite set $K$ leaves three infinite components. On the right an element $g$ of the group moves $K$ far into the first component. Around $gK$ there are three infinite components again. One of them contains $K$, and the other two lie in the first component of $X \setminus K$. So $K$ and $gK$ together leave at least four.
:::

The tree has infinitely many ends, since the number $4 \cdot 3^n$ has no bound. Could a group leave exactly three infinite components, for each large finite set? A graph can do this: join three rays at one point. But a Cayley graph looks the same from each of its vertices. @fig:gend-three shows why this makes the number $3$ impossible, and Section 5.3 has the proof.

::: example ex:gend-generators (Other generators)
Take $\mathbb{Z}$ with the generators $1$ and $2$. Now the removal of the vertex $0$ does not separate the graph, since the edge from $-1$ to $1$ remains. The removal of $\{ 0, 1 \}$ does, and larger intervals leave two infinite components as before. So a single set $K$ says little. What counts is the behaviour for all large finite sets, and this does not depend on the generators.
:::

There are two ways to cut a graph: we can remove vertices or edges. In Sections 5.2 to 5.4 we remove finite sets of vertices, since this fits the metric. From Section 5.5 on we remove finite sets of edges, since edges are easier to count. In a locally finite graph both ways see the same ends: a finite set of vertices has only finitely many edges, and a finite set of edges has only finitely many end points.

::: check chk:gend-opening
1. How many infinite components has the Cayley graph of $\mathbb{Z}$ with the generators $1$ and $3$ after you remove $0$, $1$ and $2$?
2. Remove one vertex from the Cayley graph of $\mathbb{Z}/2 * \mathbb{Z}/3$ (@exr:wmet-triangle-tree). How many components remain?
3. Find a finite set of vertices of the Cayley graph of $\mathbb{Z}^2$ whose removal leaves exactly five components.
:::
