---
title: Exercises
---

::: exercise exr:tree-check-examples {level=1}
Which of these graphs are trees, which are forests, and which are neither? For each forest, give the number of components.

1. The vertices $1, \dots, 7$ and the edges $12$, $13$, $24$, $25$, $36$, $37$.
2. The vertices $1, \dots, 6$ and the edges $12$, $23$, $13$, $45$, $46$.
3. The vertices $1, \dots, 8$ and the edges $12$, $23$, $34$, $56$, $67$, $78$, $18$.
4. The vertices $1, \dots, 9$ and the edges $12$, $34$, $35$, $67$, $68$, $69$.
:::

::: exercise exr:tree-forest-count {level=1}
1. A forest has 40 vertices and 33 edges. How many components does it have?
2. A forest has $n$ vertices and $c$ components, and no vertex of degree 0. Show that it has at least $2c$ leaves.
3. A graph has 12 vertices, 11 edges and a cycle. Show that it is not connected.
:::

::: exercise exr:tree-mst-change {level=1}
In the weighted graph of @fig:cut-property the weight of the edge $ac$ changes from 7 to 12.

1. Run Kruskal's algorithm, and give the new minimum spanning tree and its weight.
2. For which weights of $ac$ is $ac$ in the minimum spanning tree, if the other weights stay as in the figure?
:::

::: exercise exr:tree-pruefer-hand {level=1}
1. Find the Prüfer code of the tree on $\{1, \dots, 6\}$ with the edges $12$, $13$, $14$, $45$, $46$.
2. Find the tree on $\{1, \dots, 6\}$ with the Prüfer code $(1, 1, 2, 2)$.
3. Check @prop:tree-code-degree on both trees.
:::

::: exercise exr:tree-degree-k {level=2}
Let $T$ be a tree with a vertex of degree $k \ge 1$.

1. Show that $T$ has at least $k$ leaves. (Hint: start a path along each edge at the vertex.)
2. Show that this is the best possible for each $k$.
3. Let $\Delta$ be the largest degree of $T$ and $n_3$ the number of vertices of degree at least 3. Show that $T$ has at least $\Delta + n_3 - 1$ leaves when $\Delta \ge 3$.
:::

::: exercise exr:tree-cycles-count {level=2}
Let $G$ be a graph with $n$ vertices, $m$ edges and $c$ components.

1. Show that $G$ has at least $m - n + c$ different cycles. (Hint: take a spanning forest, and add each edge outside it.)
2. Show that $K_4$ has more than $m - n + c$ cycles.
3. Show that equality holds when no two cycles of $G$ share an edge.
:::

::: exercise exr:tree-centre {level=2}
The eccentricity of a vertex $v$ of a connected graph is the largest distance $d(v, u)$ over all vertices $u$. The centre is the set of vertices with the smallest eccentricity.

1. Let $T$ be a tree with at least 3 vertices, and let $T'$ be $T$ with all its leaves removed. Show that $T$ and $T'$ have the same centre.
2. Deduce that the centre of a tree is one vertex or two adjacent vertices.
3. Give a connected graph whose centre has three vertices.
:::

::: exercise exr:tree-dyck {level=2}
For a binary tree $T$ let $w(T)$ be the word of @sec:rooted-trees: the empty tree gives the empty word, and a tree with the left subtree $L$ and the right subtree $R$ gives $U \, w(L) \, D \, w(R)$.

1. Draw the five binary trees with 3 vertices and write their words.
2. Show by strong induction that $w(T)$ has $n$ letters $U$ and $n$ letters $D$ when $T$ has $n$ vertices, and that no prefix of $w(T)$ has more letters $D$ than $U$.
3. Show that $w$ is a bijection from the binary trees with $n$ vertices to the words with these properties. (Hint: a nonempty word of this kind starts with $U$; look at the first place where its prefix has as many $D$ as $U$.)
:::

::: exercise exr:tree-degree-sequence {level=2}
Let $n \ge 2$ and let $d_1, \dots, d_n \ge 1$ be numbers with the sum $2n - 2$.

1. Use @prop:tree-code-degree to show that exactly
$$ \frac{(n-2)!}{(d_1 - 1)! \, (d_2 - 1)! \cdots (d_n - 1)!} $$
trees on $\{1, \dots, n\}$ have $\deg i = d_i$ for each $i$.
2. How many trees on $\{1, \dots, 6\}$ have the vertices 1 and 2 of degree 3, and all other vertices of degree 1?
3. How many trees on $\{1, \dots, n\}$ have $\deg 1 = k$?
:::

::: exercise exr:tree-k2n {level=2}
The graph $K_{2,n}$ has the two vertices $a$, $b$ on one side and $n$ vertices on the other side.

1. Show that in each spanning tree of $K_{2,n}$ exactly one of the $n$ vertices has degree 2.
2. Deduce that $\tau(K_{2,n}) = n \, 2^{n-1}$.
:::

::: exercise exr:tree-union-height {level=2}
Use union-find with union by size and no path compression on the elements $0, \dots, 2^k - 1$.

1. Give a list of $2^k - 1$ unions after which some element has $k$ steps to its root.
2. Show by @prop:tree-union-size that no list of unions does worse.
3. Now use path compression too. After your unions, run `Find` once on each element, in any order. Show that afterwards each element is at most one step from its root.
:::

::: exercise exr:tree-kruskal-prim-compute {level=2 compute=true}
Use `Kruskal` and `Prim` from `examples/D1/mst`.

1. Give the edges of $K_n$ random weights, uniform between 0 and 1. Compute the minimum spanning tree with both functions, for $n = 50, 100, 200, 400$ and 20 graphs each, and compare the totals.
2. Compute the average total for each $n$. What does it seem to approach?
3. Do the two functions always give the same set of edges? When can they differ?
:::

::: exercise exr:tree-cycle-property {level=3}
Let $G$ be a connected weighted graph in which all weights are different.

1. Prove the cycle property: the heaviest edge of a cycle of $G$ is in no minimum spanning tree.
2. The reverse delete algorithm goes through the edges from the heaviest to the lightest, and deletes an edge when the graph stays connected without it. Prove that it ends with the minimum spanning tree.
3. Show that the minimum spanning tree is unique, by the cut property or the cycle property.
:::

::: exercise exr:tree-bottleneck {level=3}
Let $T$ be a minimum spanning tree of a connected weighted graph $G$. For a path $P$ let $\max P$ be the largest weight of an edge of $P$.

1. Show that for each two vertices $u$ and $v$ the path $P$ from $u$ to $v$ in $T$ has the smallest value of $\max P$ among all paths from $u$ to $v$ in $G$.
2. A minimum bottleneck spanning tree is a spanning tree whose heaviest edge is as light as possible. Show that each minimum spanning tree is one, and give an example of a minimum bottleneck spanning tree that is not a minimum spanning tree.
:::

::: exercise exr:tree-rooted-labelled {level=3}
A rooted labelled tree is a tree on $\{1, \dots, n\}$ with one vertex chosen as the root.

1. Show that there are $n^{n-1}$ rooted labelled trees.
2. A rooted forest is a forest in which each component has a chosen root. Make a tree on $\{0, 1, \dots, n\}$ from a rooted forest on $\{1, \dots, n\}$ by joining 0 to each root. Show that this is a bijection, and that there are $(n+1)^{n-1}$ rooted forests on $\{1, \dots, n\}$.
3. How many rooted forests on $\{1, \dots, n\}$ have exactly $k$ components? (Hint: use part 3 of @exr:tree-degree-sequence.)
:::

::: exercise exr:tree-pruefer-compute {level=3 compute=true}
Use `Encode` and `Decode` from `examples/D1/pruefer`. A random word of length $n - 2$ gives a random tree, with each of the $n^{n-2}$ trees equally likely.

1. Check for 2000 random words with $n = 1000$ that `Encode` of `Decode` gives the word back.
2. Find the average number of leaves of a random tree with $n = 10, 100, 1000$ vertices.
3. Use @prop:tree-code-degree to show that the expected number of leaves is $n (1 - 1/n)^{n-2}$, and compare it with $n / e$.
:::

::: exercise exr:tree-kirchhoff-cayley {level=4}
This exercise uses determinants and eigenvalues from A1, and it may be skipped. The Laplacian matrix of a graph with the vertices $1, \dots, n$ has $\deg v$ in the place $(v, v)$, $-1$ in the place $(u, v)$ when $u$ and $v$ are adjacent, and 0 elsewhere. Kirchhoff [@kirchhoff1847] proved that $\tau(G)$ is the determinant of the matrix that remains when one row and the same column are deleted from the Laplacian matrix.

1. Show that for $K_n$ this matrix is $n I - J$, of size $n - 1$, where $J$ has all entries 1.
2. Find the eigenvalues of $J$ and of $n I - J$, and deduce Cayley's formula $\tau(K_n) = n^{n-2}$ [@cayley1889].
3. Use the same method for the graph $K_n$ with one edge deleted, and show that it has $(n - 2) \, n^{n-3}$ spanning trees. Check this for $n = 4$.
:::
