---
title: The split Cayley hexagon
---

Now we build a generalized hexagon over each field. Its points are points of the projective space $\mathbf{P}(V)$ of dimension $6$, and its lines are lines of this space. So the hexagon lives inside a projective space, as the quadrangles of @sec:gpol-classical do. The difference is the rule that decides which lines we take: a line is a plane of vectors in which all products are $0$.

## Points and lines

We keep the notation of @sec:gpol-octonions: $F$ is a field, $C$ is the algebra of the split octonions over $F$, $N$ is its norm, and $V$ is the space of the elements of trace $0$.

::: definition def:gpol-hexagon (Split Cayley hexagon) {lean="none: Mathlib has no octonions; the tie waits for Math3/G25/Ch08GeneralizedPolygons.lean"}
The **split Cayley hexagon** $H(F)$ is the point-line geometry defined as follows. Its points are the subspaces $\langle x \rangle$ of $V$ of dimension $1$ with $x^2 = 0$. Its lines are the subspaces $U$ of $V$ of dimension $2$ with $u u' = 0$ for all $u, u' \in U$. A point lies on a line if it is a subspace of it. For $F = \mathbb{F}_q$ we write $H(q)$.
:::

Each subspace $\langle u \rangle$ of dimension $1$ of a line $U$ is a point, since $u \in V$ and $u^2 = 0$. So a line has $|F| + 1$ points, as a line of a projective space. A point is $\langle x \rangle$ with $x \in V$ and $N(x) = 0$, by part 2 of @lem:gpol-octonion-rules. So the points of $H(F)$ are all the points of the quadric $N(x) = 0$ in $\mathbf{P}(V)$. The lines are only some of the lines of this quadric.

Cameron builds a generalized hexagon over each field from the triality of the quadric in a space of dimension $8$, and he calls it $G_2(F)$. His hexagon also consists of all the points and some of the lines of a quadric in a space of dimension $7$. He writes that the construction is due to Tits, and that the name comes from the group $G_2$ [@cameronpps, §8.9, Theorem 8.14]. We do not use triality. We use the lemmas of @sec:gpol-octonions. The two constructions give isomorphic hexagons. This is stated here and not proved: Cameron does not use the octonions, and the sources that we opened do not prove the isomorphism. The name "split Cayley hexagon" and the notation $H(q)$ are those of Petit and Van de Voorde [@petitvandevoorde2025, §1.2].

::: lemma lem:gpol-hexagon-lines (Lines and common neighbours) {lean="none: this library has not stated it yet"}
Let $\langle x \rangle$ and $\langle y \rangle$ be two different points of $H(F)$.

1. The lines through $\langle x \rangle$ are the subspaces $U$ of dimension $2$ with $x \in U \subseteq K_x$. There are $|F| + 1$ of them.
2. The points $\langle x \rangle$ and $\langle y \rangle$ are collinear if and only if $x y = 0$. Then $\langle x, y \rangle$ is the only line through both.
3. If a point $\langle z \rangle$ is collinear with $\langle x \rangle$ and with $\langle y \rangle$, then $N(x, y) = 0$.
4. If $x y \ne 0$ and $N(x, y) = 0$, then $\langle x y \rangle$ is a point, it is different from $\langle x \rangle$ and $\langle y \rangle$, and it is collinear with both.
5. Let $W$ be a subspace of $V$ with $N(w) = 0$ for all $w \in W$. Then $W$ has dimension at most $3$.
:::

::: proof
Part 1. Let $U$ be a line through $\langle x \rangle$. Then $x u = 0$ for all $u \in U$, so $U \subseteq K_x$. Conversely, let $U = \langle x, y \rangle$ with $y \in K_x$ and $y \notin \langle x \rangle$. Then $x^2 = 0$ and $x y = 0$. By @lem:gpol-kernel, $y x = 0$ and $y^2 = 0$. By bilinearity, $u u' = 0$ for all $u, u' \in U$, so $U$ is a line. So the lines through $\langle x \rangle$ are the lines through the point $\langle x \rangle$ of the projective plane $\mathbf{P}(K_x)$. A projective plane over $F$ has $|F| + 1$ lines through each point.

Part 2. If $\langle x \rangle$ and $\langle y \rangle$ lie on a line $U$, then $U = \langle x, y \rangle$, since $U$ has dimension $2$. So there is at most one such line, and $x y = 0$. Conversely, if $x y = 0$, then $y \in K_x$, and $\langle x, y \rangle$ is a line by part 1.

Part 3. By part 2, $z x = 0$ and $z y = 0$, so $x$ and $y$ lie in $K_z$. By part 3 of @lem:gpol-kernel, $N(x, y) = 0$.

Part 4. By part 1 of @lem:gpol-octonion-rules and part 2, $t(x y) = N(x, \bar y) = -N(x, y) = 0$, so $x y \in V$. Also $N(x y) = N(x) N(y) = 0$, so $(x y)^2 = 0$ and $\langle x y \rangle$ is a point. By part 5 of @lem:gpol-octonion-rules, $x (x y) = x^2 y = 0$ and $(x y) y = x y^2 = 0$. So $x y \in K_x$, and by part 4 of @lem:gpol-kernel also $y (x y) = 0$, so $x y \in K_y$. If $x y = \lambda x$, then $\lambda \ne 0$ and $(x y) y = \lambda \, x y = \lambda^2 x \ne 0$. This is false, so $\langle x y \rangle \ne \langle x \rangle$. In the same way $x y = \mu y$ would give $x (x y) = \mu^2 y \ne 0$, so $\langle x y \rangle \ne \langle y \rangle$. By part 2, $\langle x y \rangle$ is collinear with $\langle x \rangle$ and with $\langle y \rangle$.

Part 5. For $w, w' \in W$ we have $N(w, w') = N(w + w') - N(w) - N(w') = 0$. Let $W^\perp$ be the set of the $v \in C$ with $N(v, w) = 0$ for all $w \in W$. By part 1 of @lem:gpol-octonion-rules the map $v \mapsto N(v, \cdot)$ from $C$ to the dual space of $C$ is injective, so it is a bijection. Each linear form on $W$ extends to $C$, so the map $v \mapsto N(v, \cdot)|_W$ from $C$ onto the dual space of $W$ is onto. Its kernel is $W^\perp$, so $\dim W^\perp = 8 - \dim W$. Now $W \subseteq W^\perp$. Also $1 \in W^\perp$, since $N(1, w) = t(w) = 0$ for $w \in V$ by part 2 of @lem:gpol-octonion-rules. But $1 \notin W$, since $N(1) = \det I = 1$. So $W + \langle 1 \rangle \subseteq W^\perp$, and $\dim W + 1 \le 8 - \dim W$. So $\dim W \le 3$.
:::

So the distance of two points can be read from two numbers: the product $x y$ and the value $N(x, y)$. If $x y = 0$, the points are equal or collinear. If $x y \ne 0$ and $N(x, y) = 0$, they have the common neighbour $\langle x y \rangle$. If $N(x, y) \ne 0$, they have no common neighbour. The proof of the theorem shows that they are then opposite.

## The hexagon

The plan:

1. Part 1 of @lem:gpol-hexagon-lines gives $|F| + 1$ lines through each point, and each line has $|F| + 1$ points.
2. A short cycle in the incidence graph gives a set of at most five points in which any two have $N(x, y) = 0$. Their span has dimension at most $3$ by part 5 of the lemma. This forces three of the points into one $K_x$ with all products $0$, against @lem:gpol-no-plane.
3. The products $x y$ give paths of length at most $6$ between any two elements.
4. Two points with $N(x, y) \ne 0$ are opposite, and two shortest paths between them form a cycle of length $12$.

::: theorem thm:gpol-hexagon (The split Cayley hexagon) {lean="none: this library has not stated it yet"}
For each field $F$ the geometry $H(F)$ is a generalized hexagon. Each line has $|F| + 1$ points, and each point lies on $|F| + 1$ lines. For $F = \mathbb{F}_q$ the hexagon $H(q)$ has the order $(q, q)$, and it has $(q^6 - 1)/(q - 1)$ points and equally many lines.
:::

::: proof
We write $d$ for the distance in the incidence graph $\Gamma$ of $H(F)$. Points are written $p_i = \langle x_i \rangle$.

Step 1: the numbers. Each line has $|F| + 1$ points, as we saw after @def:gpol-hexagon. Each point lies on $|F| + 1$ lines, by part 1 of @lem:gpol-hexagon-lines. Both numbers are at least $3$.

Step 2: no cycle of length $4$ or $6$. A cycle of length $2k$ in $\Gamma$ has $k$ different points $p_0, \dots, p_{k - 1}$ and $k$ different lines $L_0, \dots, L_{k - 1}$, with $p_i$ and $p_{i + 1}$ on $L_i$, where the indices are taken modulo $k$. For $k = 2$ the two lines $L_0$ and $L_1$ both contain $p_0$ and $p_1$, against part 2 of @lem:gpol-hexagon-lines. Now let $k \ge 3$. Then $x_i x_{i + 1} = 0$ for each $i$, by part 2. The three points $p_i, p_{i + 1}, p_{i + 2}$ are not on one line. Indeed, such a line contains $p_i$ and $p_{i + 1}$, so it is $L_i$ by part 2, and in the same way it is $L_{i + 1}$. But $L_i \ne L_{i + 1}$. So the vectors $x_i, x_{i + 1}, x_{i + 2}$ are linearly independent. For $k = 3$ the space $\langle x_0, x_1, x_2 \rangle$ has dimension $3$. All products of two of the vectors $x_0, x_1, x_2$ are $0$: the squares by the definition of a point, and the products in both orders by part 2 and part 4 of @lem:gpol-kernel. So all products in this space are $0$, against @lem:gpol-no-plane.

Step 3: no cycle of length $8$ or $10$. Let $k = 4$ or $k = 5$. For each $i$ the point $p_{i + 1}$ is collinear with $p_i$ and $p_{i + 2}$, so $N(x_i, x_{i + 2}) = 0$ by part 3 of @lem:gpol-hexagon-lines. Also $N(x_i, x_{i + 1}) = 0$ by part 4 of @lem:gpol-kernel, and $N(x_i) = 0$. Two indices modulo $k \le 5$ differ by $0$, $\pm 1$ or $\pm 2$. So $N(x_i, x_j) = 0$ for all $i, j$, and $N$ is $0$ on the span $W$ of $x_0, \dots, x_{k - 1}$:
$$ N \Big( \sum_i a_i x_i \Big) = \sum_i a_i^2 N(x_i) + \sum_{i < j} a_i a_j N(x_i, x_j) = 0 . $$
By part 5 of @lem:gpol-hexagon-lines, $\dim W \le 3$. By Step 2, $x_0, x_1, x_2$ are independent, so $W = \langle x_0, x_1, x_2 \rangle$. These three vectors lie in $K_{x_1}$, which has dimension $3$, so $W = K_{x_1}$. Thus $x_3 \in K_{x_1}$, and $x_1 x_3 = 0$. Now the points $p_1, p_2, p_3$ are different, and any two of them are collinear. By Step 2 the vectors $x_1, x_2, x_3$ are independent. As in Step 2, all products in $\langle x_1, x_2, x_3 \rangle$ are $0$, against @lem:gpol-no-plane. So $\Gamma$ has no cycle of length less than $12$. A cycle in a bipartite graph has even length, so this covers all short cycles.

Step 4: distances at most $6$. First let $p = \langle x \rangle$ and $r = \langle y \rangle$ be two points. If $x y = 0$, then $d(p, r) \le 2$ by part 2 of @lem:gpol-hexagon-lines. If $x y \ne 0$ and $N(x, y) = 0$, then $d(p, r) \le 4$ by part 4. Let $N(x, y) \ne 0$. The linear form $z \mapsto N(z, y)$ on $K_x$ has a kernel of dimension at least $2$, since $\dim K_x = 3$. This kernel does not contain $x$, so it contains some $z \notin \langle x \rangle$. Then $z^2 = 0$ by @lem:gpol-kernel, so $\langle z \rangle$ is a point, and it is collinear with $p$. Since $N(z, y) = 0$, the first two cases give $d(\langle z \rangle, r) \le 4$. So $d(p, r) \le 2 + 4 = 6$.

Next let $p = \langle x \rangle$ be a point and $U$ a line. The linear form $u \mapsto N(x, u)$ on $U$ has a kernel of dimension at least $1$, since $\dim U = 2$. Let $u \ne 0$ be in it. Then $\langle u \rangle$ is a point on $U$ with $N(x, u) = 0$. By the first two cases $d(p, \langle u \rangle) \le 4$, so $d(p, U) \le 5$. Last let $U$ and $U'$ be two lines, and let $p$ be a point on $U$. Then $d(p, U') \le 5$, so $d(U, U') \le 6$. Thus $\Gamma$ is connected, and its diameter is at most $6$.

Step 5: a cycle of length $12$. Let $x = (E_{12}, 0)$ and $y = (E_{21}, 0)$. Both have the trace $0$ and the norm $0$, so $p = \langle x \rangle$ and $r = \langle y \rangle$ are points. By @eq:gpol-det-polar, $N(x, y) = -1$. So $p$ and $r$ are not collinear, by part 4 of @lem:gpol-kernel, and they have no common neighbour, by part 3 of @lem:gpol-hexagon-lines. The distance of two points is even, so $d(p, r) = 6$ by Step 4. Thus the diameter is $6$.

Let $L \ne L'$ be two lines through $p$. Then $d(L, r) \le 5$ by Step 4, and $d(L, r) \ge 5$, since otherwise $d(p, r) \le 5$. So there are paths $p = a_0, a_1, \dots, a_6 = r$ and $p = b_0, b_1, \dots, b_6 = r$ of length $6$ with $a_1 = L$ and $b_1 = L'$. They are shortest paths, so $d(p, a_i) = d(p, b_i) = i$. Let $j$ be the least index with $a_j = b_j$. It exists since $a_6 = b_6$, and $j \ge 2$ since $a_1 \ne b_1$. For $0 < i < j$ and any $m$, we have $a_i \ne b_m$. Indeed, $a_i = b_m$ would give $i = m$ by the distances, and then $a_i = b_i$ with $i < j$. So $a_0, a_1, \dots, a_j, b_{j - 1}, \dots, b_1$ is a closed path with different vertices, a cycle of length $2j \le 12$. By Step 3, $2j = 12$. So the girth of $\Gamma$ is $12$.

Steps 3 to 5 show that $H(F)$ is a weak generalized hexagon, and by Step 1 it is thick, with $|F| + 1$ points on each line and $|F| + 1$ lines through each point. For $F = \mathbb{F}_q$ the order is $(q, q)$, and by @prop:gpol-counts with $n = 6$ the number of points is
$$ (1 + q)(1 + q^2 + q^4) = \frac{q^6 - 1}{q - 1} , $$
and the number of lines is the same.
:::

For $q = 2$ the hexagon $H(2)$ has $63$ points and $63$ lines, and for $q = 3$ it has $364$ points and $364$ lines. The points are all the points of the quadric $N = 0$ in $\mathbf{P}(V)$. For $q = 2$ this agrees with a count by hand: @exr:gpol-63 finds $63$ elements $x \ne 0$ of $V$ with $x^2 = 0$, and over $\mathbb{F}_2$ each point has one nonzero vector.

::: example ex:gpol-hexagon-layers (The layers of the hexagon)
Fix a point $p$ of $H(q)$, and let $D_i$ be the set of the elements at distance $i$ from $p$. By @eq:gpol-layers with $s = t = q$, the sizes of $D_0, \dots, D_5$ are
$$ 1, \quad q + 1, \quad (q + 1) q, \quad (q + 1) q^2, \quad (q + 1) q^3, \quad (q + 1) q^4 , $$
and the last layer $D_6$ has $s^3 t^2 = q^5$ points, by the proof of @prop:gpol-counts. For $q = 2$ this is
$$ 1, \ 3, \ 6, \ 12, \ 24, \ 48, \ 32 . $$
The points are in $D_0$, $D_2$, $D_4$, $D_6$, and $1 + 6 + 24 + 32 = 63$. The lines are in $D_1$, $D_3$, $D_5$, and $3 + 12 + 48 = 63$. For $q = 3$ the sizes are
$$ 1, \ 4, \ 12, \ 36, \ 108, \ 324, \ 243 , $$
with $1 + 12 + 108 + 243 = 364$ points and $4 + 36 + 324 = 364$ lines. In the algebra, a point $\langle y \rangle$ is in $D_2$ if $x y = 0$, in $D_4$ if $x y \ne 0$ and $N(x, y) = 0$, and in $D_6$ if $N(x, y) \ne 0$. For $p = \langle (E_{12}, 0) \rangle$ the $32$ points of $D_6$ over $\mathbb{F}_2$ are those with $N(x, y) = 1$.
:::

@fig:gpol-hexagon shows the layers of $H(2)$ from one point.

::: figure fig:gpol-hexagon {fig=g25-gpol-hexagon width=0.72}
The $63$ points and $63$ lines of $H(2)$ around one point $p$ in the centre. The black vertices are the points and the white vertices are the lines. The layers $D_0$ to $D_5$ form a tree with $1$, $3$, $6$, $12$, $24$ and $48$ elements. The $32$ points of $D_6$ on the outer ring are opposite to $p$. Each of them lies on three lines of $D_5$.
:::

The tree in the figure is the reason for the numbers. An element of $D_i$ with $i < 6$ has exactly one neighbour in $D_{i - 1}$, by part 3 of @lem:gpol-paths. So the layers up to $D_5$ form a tree. Only the outer ring closes cycles, and each cycle through $p$ has length at least $12$.

The listing builds $H(q)$ from the product of the split octonions. It takes the points of $\mathbf{P}(V)$ with $x^2 = 0$, and it takes the line through two points $\langle x \rangle$ and $\langle y \rangle$ when $x y = 0$ and $y x = 0$.

```go file=examples/G25/polygon/polygon.go region=hexagon
```

The test `TestHexagon` builds $H(q)$ for $q = 2$, $3$ and $4$. It checks that the geometry is a generalized hexagon of order $(q, q)$ with $63$, $364$ and $1365$ points, and it checks the layers of @ex:gpol-hexagon-layers for $q = 2$ and $3$. The test `TestKernels` checks for $q = 2$ and $3$ that the distance of two points is $2$, $4$ or $6$ as the rule after @lem:gpol-hexagon-lines says.

## The dual hexagon

The dual of $H(F)$ is again a generalized hexagon of order $(|F|, |F|)$. Is it isomorphic to $H(F)$? For quadrangles, @sec:gpol-classical reported from Cameron that $W(3, F)$ is self-dual when $F$ is a perfect field of characteristic $2$. For hexagons Cameron states, without proof, an answer of the same kind: $G_2(F)$ is self-dual if $F$ is a perfect field of characteristic $3$ [@cameronpps, §8.9]. We do not prove this, and we do not use it. @exr:gpol-compute-dual shows by a computation that $H(2)$ is not isomorphic to its dual. The test compares an invariant, in the way that @sec:gpol-classical compared $W(3, 3)$ and $Q(4, 3)$ by the common points of two sets $\{x, y\}^\perp$.

Cameron also states without proof that for a field with an automorphism of order $3$ the construction can be twisted. Over finite fields this gives the hexagons of order $(q^3, q)$ [@cameronpps, §8.9]. @sec:gpol-known lists them.

::: check chk:gpol-hexagon
1. How many points and lines has $H(4)$, and how many points are opposite to a given point?
2. In @ex:gpol-kernel, which two lines of $H(F)$ pass through $\langle x \rangle$ and one of the points $\langle y \rangle$ and $\langle z \rangle$? Is $\langle y, z \rangle$ a line?
3. Let $x = (E_{12}, 0)$ and $y = (0, E_{11})$. Compute $x y$ and $N(x, y)$. At which distance are the points $\langle x \rangle$ and $\langle y \rangle$?
:::
