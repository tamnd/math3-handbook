---
title: Boundary against volume
---

Let $G$ be a group with a finite generating set $S$. We use the simple Cayley graph of @sec:wmet-graph: two different vertices $x$ and $y$ are joined by one edge if $y = xs$ or $x = ys$ for some $s \in S$. For a finite set $F$ of vertices let $\partial F$ be the set of the edges with one end in $F$ and the other end outside. We say that these edges leave $F$, and we compare their number with the number $|F|$ of vertices.

::: example ex:amen-square (A square in the plane lattice)
Let $F$ be the square of the points $(p, q) \in \mathbb{Z}^2$ with $0 \leq p, q < n$. It has $n^2$ points. An edge that leaves $F$ crosses one of the four sides, and each side is crossed by $n$ edges. So $|\partial F| = 4n$, and $|\partial F| / |F| = \frac4n$ is as small as you want.
:::

In the tree of $F_2$ we can count for all finite sets at once.

::: proposition prop:amen-tree-boundary (Boundaries in the tree)
Let $F$ be a finite nonempty set of vertices in the Cayley graph of $F_2$ for the basis $a, b$. Suppose that $F$ falls into $c$ connected parts. Then
$$ |\partial F| = 2|F| + 2c . $$
In particular, a connected set of $n$ vertices has exactly $2n + 2$ edges that leave it, whatever its shape is.
:::

::: proof
Let $e$ be the number of the edges with both ends in $F$. The set $F$ with these edges is a graph without closed paths, so it is a union of $c$ trees. A finite tree has one edge fewer than vertices. So $e = |F| - c$. Each vertex has four edges. If we count the edges at all vertices of $F$, then an edge inside $F$ is counted twice and an edge of $\partial F$ once. Hence $4|F| = 2e + |\partial F|$, and $|\partial F| = 4|F| - 2(|F| - c) = 2|F| + 2c$.
:::

So in $\mathbb{Z}^2$ a set can have many points and few edges to the outside. In the tree more than two edges leave for each vertex, and no choice of the set changes this.

What does this difference mean? Suppose that each element of a group owns one coin. Each of them gives its coin to another one that is at most $k$ steps away. In $F_2$ each reduced word $y \neq 1$ can give its coin to the word without the last letter. After that each vertex has at least three coins. In $\mathbb{Z}^2$ this cannot happen, for any rule and any $k$: a large square receives coins only from a slightly larger square, and this one has too few. The boundary decides whether a group can grow rich by moving coins.

Banach and Tarski built two balls from one with a free group of rotations (@thm:riem-banach-tarski). Which groups make such a thing possible, and which groups forbid it? We will see that the coins, the paradoxes, the invariant measures and the boundaries all give the same line between two classes of groups. At the end the line can be read from one number, the norm of an operator.

::: check chk:amen-opening
1. A set $F$ of five vertices in the tree of $F_2$ has $16$ edges that leave it. How many connected parts has $F$?
2. How many edges leave the set $\{ 0, 1, \dots, n - 1 \}$ in $\mathbb{Z}$ with the generators $1$ and $-1$? How many leave it with the generators $\pm 1$ and $\pm 2$, for $n \geq 2$?
3. In $\mathbb{Z}^2$ each point gives its coin to a point at a distance of at most $k$. Show that some point receives at most one coin.
:::
