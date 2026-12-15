---
title: Solutions
---

## Check yourself

::: answer chk:tree-forests
1. By @prop:tree-forest-edges a forest with $n$ vertices and $c$ components has $n - c$ edges. So $c = 50 - 42 = 8$ trees.
2. No. The graph has $m = 5 = n - 1$ edges, but $\{1, 2, 3\}$ is a triangle and $\{4, 5, 6\}$ is a second component. So all six statements fail, as they must, since they are equivalent. There is no path from 1 to 4 and there are two from 1 to 2. Statements 3 and 4 fail although $m = n - 1$, and the edges of the triangle are not bridges.
3. Choose a vertex $r$, and put $v$ on the side of the parity of $d(r, v)$. If two adjacent vertices $u$ and $v$ had distances of the same parity, then the paths from $r$ to $u$ and to $v$ with the edge $uv$ would contain a cycle of odd length. A tree has no cycle, so each edge joins the two sides.
:::

::: answer chk:tree-leaves
1. By the leaf formula the number of leaves is $2 + 3 \cdot (3 - 2) + 2 \cdot (4 - 2) = 9$. The tree has $3 + 2 + 9 = 14$ vertices. Check: the degrees add up to $9 + 8 + 9 = 26 = 2 \cdot 13$.
2. At most $n - 1$, since a tree with $n \ge 3$ vertices has a vertex that is not a leaf: if all $n$ vertices were leaves, the edges would form a matching, which is not connected. A tree with $n - 1$ leaves has one vertex adjacent to all the others, so it is the star $K_{1,n-1}$.
3. The centre has degree $n - 1 \ge 2$, and the other $n - 1$ vertices have degree 1.
:::

::: answer chk:tree-spanning
1. $K_{1,n}$ is a tree, so it has 1. For two triangles with a common vertex, a spanning tree removes exactly one edge from each triangle, so there are $3 \cdot 3 = 9$.
2. A spanning tree has 9 edges, so $14 - 9 = 5$ edges must go.
3. Write the vertices of $Q_3$ as words of three bits, with $s = 000$. With the neighbours in increasing order, the tree of breadth-first search has the edges $\{000, 001\}$, $\{000, 010\}$, $\{000, 100\}$, $\{001, 011\}$, $\{001, 101\}$, $\{010, 110\}$ and $\{011, 111\}$. The edge $e$ between $010$ and $011$ is not in it. It closes the cycle $(010, 000, 001, 011, 010)$, and $f$ can be any of the three tree edges of this cycle.
:::

::: answer chk:tree-mst
1. The lightest edges at the single vertices are $ad$ at $a$ and at $d$, $ab$ at $b$, $cf$ at $c$ and at $f$, and $eg$ at $e$ and at $g$. Each is the only lightest edge of its cut, so it lies in every minimum spanning tree. In fact all six edges of the tree of Kruskal's algorithm lie in every minimum spanning tree, by part 3.
2. From $g$: $eg$ (1), $de$ (4), $ad$ (3), $ab$ (5), $ac$ (7), $cf$ (2). The total is again 22.
3. If all weights differ, each cut has only one lightest edge. Let $T$ and $T'$ be minimum spanning trees with $T \ne T'$, and let $e = uv$ be an edge of $T$ not in $T'$. The deletion of $e$ splits $T$ into two parts; let $S$ be the part of $u$. The proof of @thm:cut-property shows that the only lightest edge of the cut of $S$ lies in every minimum spanning tree. If this edge were not $e$, it would be lighter than $e$, and $T - e$ plus this edge would be a lighter spanning tree. So it is $e$, and $e \in T'$, a contradiction.
:::

::: answer chk:tree-rooted
1. The vertices $011$, $101$ and $110$, the words with two letters 1. The height is 3, for the vertex $111$.
2. The root has two children; or the root has one child, on the left or on the right, and this child has one child, on the left or on the right. This gives $1 + 4 = 5$ trees.
3. By @prop:tree-binary-height the height $h$ satisfies $2^{h+1} - 1 \ge 100$, so $h \ge 6$. Height 6 is possible: fill the levels $0, \dots, 5$ with 63 vertices, and put 37 more vertices at depth 6.
:::

::: answer chk:tree-pruefer
1. The path gives $(2, 3, 4)$: the leaves 1, 2, 3 go in this order. The star with centre 5 gives $(5, 5, 5)$.
2. The code $(5, 5, 5, 5)$ belongs to the star with centre 5. The code $(2, 3, 4, 5)$ belongs to the path $(1, 2, 3, 4, 5, 6)$.
3. By @prop:tree-code-degree the vertex 1 is a leaf exactly when it does not occur in the code. There are $(n-1)^{n-2}$ such words.
:::

::: answer chk:tree-matrix-tree
1. $L = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}$, and $L_2$ is the identity matrix of size 2, with the determinant $1$.
2. For the centre, $L_v$ is the identity matrix of size 3. For a leaf, $L_v$ has the rows $(3, -1, -1)$, $(-1, 1, 0)$, $(-1, 0, 1)$, and $\det L_v = 3 - 1 - 1 = 1$. Both agree with $\tau = 1$.
3. The graph has 9 spanning trees, so $\det L_v = 9$ for each $v$.
:::

## Exercises

::: solution exr:tree-check-examples
1. A tree: 7 vertices, 6 edges, and it is connected through 1.
2. Neither: $\{1, 2, 3\}$ is a triangle.
3. A tree: it is the path $(4, 3, 2, 1, 8, 7, 6, 5)$.
4. A forest with $9 - 6 = 3$ components: $\{1, 2\}$, $\{3, 4, 5\}$ and $\{6, 7, 8, 9\}$.
:::

::: solution exr:tree-forest-count
1. $40 - 33 = 7$ components, by @prop:tree-forest-edges.
2. Each component is a tree with at least 2 vertices, so it has at least 2 leaves by @prop:tree-two-leaves. A leaf of a component is a leaf of the forest, so there are at least $2c$ leaves.
3. A connected graph with 12 vertices and 11 edges is a tree by @thm:tree-characterizations, and a tree has no cycle.
:::

::: solution exr:tree-mst-change
1. Kruskal takes $eg$ (1), $cf$ (2), $ad$ (3), $de$ (4) and $ab$ (5), rejects $bd$ (6), and takes $cd$ (8), which joins $\{c, f\}$ to the rest. The edges $be$, $df$, $fg$ and $ac$ close cycles. The tree has the weight $1 + 2 + 3 + 4 + 5 + 8 = 23$.
2. The cut of $S = \{c, f\}$ has the edges $ac$, $cd$ (8), $df$ (10) and $fg$ (11). If $w(ac) < 8$, then $ac$ is the only lightest edge of the cut, and it lies in every minimum spanning tree. If $w(ac) > 8$, then $ac$ is the heaviest edge of the cycle $(a, c, d)$, and it lies in no minimum spanning tree by @exr:tree-cycle-property. For $w(ac) = 8$ there are two minimum spanning trees, one with $ac$ and one with $cd$.
:::

::: solution exr:tree-pruefer-hand
1. The leaves 2 and 3 go first and write 1, 1. Then 1 is a leaf and writes 4, and then 5 writes 4. The code is $(1, 1, 4, 4)$, and the edge $46$ is left.
2. The edges are $31$, $41$, $12$, $52$ and $26$.
3. In both trees two vertices have degree 3 and occur twice in the code, and the leaves do not occur.
:::

::: solution exr:tree-degree-k
1. Let $v$ have degree $k$. The deletion of $v$ leaves $k$ components, one for each neighbour, since two neighbours in one component would close a cycle with $v$. A component with one vertex is a leaf of $T$. A component with at least 2 vertices is a tree with at least 2 leaves, and at most one of them, the neighbour of $v$, gains a degree in $T$. So each component contains a leaf of $T$.
2. The star $K_{1,k}$ has exactly $k$ leaves, and so has each tree made of $k$ paths that start at one vertex.
3. By the leaf formula, the number of leaves is $2 + \sum (\deg v - 2)$ over the vertices of degree at least 3. The vertex of degree $\Delta$ gives $\Delta - 2$, and each of the other $n_3 - 1$ such vertices gives at least 1. So there are at least $2 + (\Delta - 2) + (n_3 - 1) = \Delta + n_3 - 1$ leaves.
:::

::: solution exr:tree-cycles-count
1. A spanning forest $F$ has $n - c$ edges: one spanning tree in each component. Each of the other $m - n + c$ edges $e = uv$ has $u$ and $v$ in one component, and $e$ with the path from $u$ to $v$ in $F$ forms a cycle $C_e$. The cycle $C_e$ contains $e$ and no other edge outside $F$, so the cycles $C_e$ are different.
2. For $K_4$, $m - n + c = 6 - 4 + 1 = 3$. But $K_4$ has 4 triangles and 3 cycles of length 4.
3. Use induction on the number of cycles. With no cycle, $G$ is a forest and $m = n - c$. Otherwise take an edge $e$ of a cycle $C$. The deletion of $e$ keeps the number of components, and it destroys $C$ and no other cycle, since no other cycle contains $e$. So both sides drop by 1.
:::

::: solution exr:tree-centre
1. Let $v$ be a vertex of $T'$. A vertex $u$ at the largest distance from $v$ is a leaf: otherwise $u$ has a neighbour that is not on the path from $v$, and this neighbour is farther away. The path in $T$ between two vertices of $T'$ has no leaf in it, so the distances in $T'$ are those of $T$. The neighbour of the farthest leaf is in $T'$, since $T$ has at least 3 vertices. So the eccentricity of $v$ in $T'$ is its eccentricity in $T$ minus 1. A leaf $\ell$ of $T$ with the neighbour $x$ has an eccentricity one more than $x$, since each path from $\ell$ goes through $x$, so no leaf is in the centre of $T$. So the centres agree.
2. Remove the leaves again and again. Each step keeps the centre, and the tree gets smaller, until one vertex or one edge is left. Its centre is all of it.
3. The triangle $K_3 = C_3$. All three vertices have eccentricity 1, so the centre has three vertices. No other cycle works: all vertices of $C_n$ have the same eccentricity, so the centre of $C_n$ has $n$ vertices.
:::

::: solution exr:tree-dyck
1. The left path of three vertices gives $UUUDDD$, and the root with a left child that has a right child gives $UUDUDD$. The root with two children gives $UUDDUD$. The root with a right child that has a left child gives $UDUUDD$, and the right path gives $UDUDUD$. These are the five words of length 6.
2. The empty tree gives the empty word. If $L$ has $k$ vertices and $R$ has $n - 1 - k$, then by induction $U \, w(L) \, D \, w(R)$ has $1 + k + (n - 1 - k) = n$ letters of each kind. A prefix inside $U \, w(L)$ has one more $U$ than a prefix of $w(L)$. A prefix that reaches into $w(R)$ is $U \, w(L) \, D$, with as many $U$ as $D$, followed by a prefix of $w(R)$. In both cases there are at least as many $U$ as $D$.
3. Let $x$ be a nonempty word with the two properties, and let $2j$ be the first length at which a prefix of $x$ has as many $D$ as $U$. Then $x = U a D b$, where $a$ has length $2j - 2$. The word $a$ has the two properties, since a prefix of $a$ with more $D$ than $U$ would give an earlier balanced prefix of $x$, and so has $b$. Each tree $T$ with $w(T) = x$ must have $w(L) = a$ and $w(R) = b$, since $U \, w(L) \, D$ is the shortest balanced prefix of $w(T)$. By induction there is exactly one tree for $a$ and one for $b$, so there is exactly one tree for $x$.
:::

::: solution exr:tree-degree-sequence
1. By @prop:tree-code-degree the trees with $\deg i = d_i$ correspond to the words of length $n - 2$ in which each $i$ occurs $d_i - 1$ times. The number of such words is the multinomial coefficient of the formula.
2. $n = 6$ and $(d_i) = (3, 3, 1, 1, 1, 1)$, so $4! / (2! \, 2!) = 6$.
3. The vertex 1 occurs $k - 1$ times in the code. Choose its places, $\binom{n-2}{k-1}$ ways, and fill the other $n - 1 - k$ places with the other $n - 1$ vertices. This gives $\binom{n-2}{k-1} (n-1)^{n-1-k}$.
:::

::: solution exr:tree-k2n
1. A spanning tree has $n + 1$ edges, and each edge has one end on the side of the $n$ vertices. Each of the $n$ vertices has degree at least 1, since the tree is connected, and the degrees there add up to $n + 1$. So exactly one has degree 2.
2. Choose the vertex $x$ of degree 2, $n$ ways; it is adjacent to $a$ and $b$. Each of the other $n - 1$ vertices is adjacent to $a$ or to $b$, $2^{n-1}$ ways. Each choice gives a connected graph with $n + 2$ vertices and $n + 1$ edges, which is a tree. So $\tau(K_{2,n}) = n \, 2^{n-1}$.
:::

::: solution exr:tree-union-height
1. In round $j = 1, \dots, k$, join the trees in pairs: the tree of $0, \dots, 2^{j-1} - 1$ with the tree of $2^{j-1}, \dots, 2^j - 1$, and so on. Each round joins trees of equal size and height, so the height grows by 1. After $2^{k-1} + \dots + 2 + 1 = 2^k - 1$ unions there is one tree of height $k$.
2. A tree of height $h$ has at least $2^h$ elements, and there are only $2^k$, so $h \le k$.
3. A `Find` on $x$ makes each vertex on the path from $x$ a child of the root. After a `Find` on each element, each element that is not the root is a child of the root.
:::

::: solution exr:tree-kruskal-prim-compute
1. The totals agree up to rounding errors of about $10^{-15}$, since the sums are taken in different orders.
2. With one run, the averages were $1.223$, $1.219$, $1.211$ and $1.208$ for $n = 50, 100, 200, 400$. Frieze proved that the expected total tends to $\zeta(3) = 1 + 1/2^3 + 1/3^3 + \dots \approx 1.202$ [@frieze1985].
3. Random real weights are different with probability 1, and then the minimum spanning tree is unique, so both functions give the same edges. With equal weights the two functions may give different trees with the same total.
:::

::: solution exr:tree-cycle-property
1. Let $e = uv$ be the heaviest edge of a cycle $C$, and suppose that a minimum spanning tree $T$ contains $e$. The deletion of $e$ splits $T$ into two parts; let $S$ be the part of $u$. The path $C - e$ goes from $u$ to $v$, so it has an edge $f$ in the cut of $S$, and $w(f) < w(e)$. Then $T - e + f$ is a spanning tree that is lighter than $T$, a contradiction.
2. Let $T$ be the minimum spanning tree. We show that the algorithm never deletes an edge $e$ of $T$. Suppose it does, and let $H$ be the graph at that time; by induction $T \subseteq H$. The deletion of $e$ splits $T$ into two parts, and $H - e$ is connected, so it has an edge $f$ between them. If $w(f) < w(e)$, then $T - e + f$ is lighter than $T$. If $w(f) > w(e)$, then $f$ was kept earlier because it was a bridge, and it is still a bridge of $H$. But $f$ and the path of $T$ between its ends form a cycle in $H$. Both cases are impossible. At the end each remaining edge is a bridge, so the result is a tree, and it contains $T$, so it is $T$.
3. Let $T$ be a minimum spanning tree and $e$ an edge outside $T$. If some edge $f$ of the cycle of $T + e$ were heavier than $e$, then $T + e - f$ would be lighter than $T$. So $e$ is the heaviest edge of this cycle, and by part 1 it lies in no minimum spanning tree. So each minimum spanning tree is inside $T$, and it equals $T$, since all spanning trees have $n - 1$ edges.
:::

::: solution exr:tree-bottleneck
1. Let $P$ be the path in $T$ and $e$ its heaviest edge, and suppose a path $P'$ from $u$ to $v$ in $G$ has $\max P' < w(e)$. The deletion of $e$ splits $T$ into a part with $u$ and a part with $v$, so $P'$ has an edge $f$ between the two parts, with $w(f) < w(e)$. Then $T - e + f$ is lighter than $T$, a contradiction.
2. Let $T$ be a minimum spanning tree with the heaviest edge $e$, and let $B$ be any spanning tree. The deletion of $e$ splits $T$ into two parts, and $B$ has an edge $f$ between them. If $w(f) < w(e)$, then $T - e + f$ would be lighter than $T$. So the heaviest edge of $B$ weighs at least $w(e)$, and $T$ is a minimum bottleneck spanning tree. For an example, take the triangle with the weights $w(ab) = 1$ and $w(bc) = w(ca) = 2$. The tree $\{bc, ca\}$ has the bottleneck 2, the same as each minimum spanning tree, but the weight 4 instead of 3.
:::

::: solution exr:tree-rooted-labelled
1. Each of the $n^{n-2}$ trees has $n$ choices of a root, so there are $n \cdot n^{n-2} = n^{n-1}$ rooted trees.
2. The inverse map deletes the vertex 0 and makes its neighbours the roots. So the rooted forests on $\{1, \dots, n\}$ correspond to the trees on $\{0, \dots, n\}$, and there are $(n+1)^{n-1}$ of them by @thm:cayley-formula.
3. A forest with $k$ components gives a tree in which 0 has degree $k$. Part 3 of @exr:tree-degree-sequence with $n + 1$ vertices gives $\binom{n-1}{k-1} n^{n-k}$.
:::

::: solution exr:tree-pruefer-compute
1. The words always come back, as the proof of @thm:cayley-formula says.
2. With one run of 2000 trees, the averages were $4.31$, $37.47$ and $368.24$ for $n = 10, 100, 1000$.
3. A vertex $v$ is a leaf exactly when it is absent from the code. Each place of a random word differs from $v$ with probability $1 - 1/n$, independently, so $v$ is a leaf with probability $(1 - 1/n)^{n-2}$. By linearity the expected number of leaves is $n (1 - 1/n)^{n-2}$: $4.30$, $37.35$ and $368.43$. Since $(1 - 1/n)^{n} \to 1/e$, about $n/e$ of the vertices are leaves, which is $3.68$, $36.79$ and $367.88$.
:::

::: solution exr:tree-kirchhoff-cayley
1. In $K_n$ each vertex has degree $n - 1$ and each two vertices are adjacent. After the deletion of one row and the same column, the matrix of size $n - 1$ has $n - 1$ on the diagonal and $-1$ elsewhere, which is $n I - J$.
2. The matrix $J$ of size $n - 1$ has rank 1. It has the eigenvalue $n - 1$ on the vector of ones, and the eigenvalue 0 on the $n - 2$ independent vectors with the sum 0. So $n I - J$ has the eigenvalue 1 once and $n$ with multiplicity $n - 2$, and its determinant is the product $n^{n-2}$.
3. Delete the edge $12$ and use the row and the column of the vertex $n$. The matrix is $M = n I - J - x x^{\mathsf T}$ with $x = e_1 - e_2$. The vector $x$ has the sum 0, so $M x = (n - 2) x$. The vector of ones $\mathbf 1$ is orthogonal to $x$, so $M \mathbf 1 = \mathbf 1$. On the vectors orthogonal to both, $M$ acts as $n I$. So $\det M = (n - 2) \cdot 1 \cdot n^{n-3}$. For $n = 4$ this is $8$, as in @ex:tree-count-small.
:::
