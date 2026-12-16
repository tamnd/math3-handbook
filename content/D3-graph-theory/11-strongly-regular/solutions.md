---
title: Solutions
---

## Check yourself

::: answer chk:srg-definition
1. Yes. $K_{3,3}$ is 3-regular, two adjacent vertices lie on different sides and have no common neighbour, and two nonadjacent vertices lie on one side and have all 3 vertices of the other side in common. The parameters are $(6, 3, 0, 3)$.
2. @prop:srg-complement gives $(5, 2, 0, 1)$. The complement is the pentagram $x \sim x \pm 2$, which is again a 5-cycle.
3. $4 \cdot 2 = (n - 5) \cdot 2$, so $n = 9$. The rook's graph of the $3 \times 3$ board has these parameters.
:::

::: answer chk:srg-eigenvalues
1. @eq:srg-quadratic is $x^2 - 4 = 0$, so $r = 2$ and $s = -2$, with $\sqrt\Delta = 4$. Then $f = \frac12(15 - 12/4) = 6$ and $g = 9$. The spectrum is $6^1\, 2^6\, (-2)^9$.
2. Two nonadjacent vertices of $C_5$ have one common neighbour, so the entry of $A^2$ is 1. On the right side the entry is $k \cdot 0 + a \cdot 0 + c \cdot 1 = 1$.
3. $\operatorname{tr} A^2 = 3^2 + 5 \cdot 1^2 + 4 \cdot (-2)^2 = 30$. By @eq:gmx-traces this is $2m$, and the Petersen graph has 15 edges.
:::

::: answer chk:srg-integrality
1. $10 \cdot 5 = 10 \cdot 5$. Here $2k + (n - 1)(a - c) = 20 - 20 = 0$, so $f = g$, and the set is the conference set with $c = 5$.
2. $4 \cdot 2 = 8$, but $(15 - 5) \cdot 1 = 10$. The set fails at step 2, the relation.
:::

::: answer chk:srg-paley
1. The squares modulo 17 are $1, 2, 4, 8, 9, 13, 15, 16$. $P(17)$ has the parameters $(17, 8, 3, 4)$.
2. The squares modulo 13 are $1, 3, 4, 9, 10, 12$, so $t = 2$ is a non-square. The edge $\{0, 1\}$ goes to $\{0, 2\}$, and $2 - 0 = 2$ is not a square, so $\{0, 2\}$ is not an edge.
3. $m = 6! = 720 \equiv 5 \pmod{13}$, and $5^2 = 25 \equiv -1$.
:::

::: answer chk:srg-moore
1. $n = 57^2 + 1 = 3250$. Here $\Delta = 225$ and $d = 15$, so $f - g = (57^2 - 114)/15 = 209$ and $f + g = 3249$. Thus $f = 1729$ and $g = 1520$.
2. For $k = 4$, $\Delta = 13$ is not a square, and $k \ne 2$.
3. The vertex 0 of $P_0$ is adjacent to the vertex 0 of each $Q_i$, and the vertex 0 of $P_1$ to the vertex $i$ of $Q_i$. They have no other neighbours in common, so the common neighbour is the vertex 0 of $Q_0$.
:::

::: answer chk:srg-friendship
1. Let $w$ be the centre and let the blades be $w x_1 y_1$ and $w x_2 y_2$. The pairs $\{x_1, y_1\}$ and $\{x_2, y_2\}$ have $w$. The four pairs $\{x_1, x_2\}$, $\{x_1, y_2\}$, $\{y_1, x_2\}$ and $\{y_1, y_2\}$ have $w$. The four pairs that contain $w$ have the third vertex of the blade. This makes 10 pairs.
2. By @thm:srg-friendship the graph is a windmill with $2m + 1 = 9$ vertices, so $m = 4$, and it has $3m = 12$ edges.
3. $C_4$ is a 4-cycle, so part 1 of @prop:srg-friendship-regular fails. Its opposite vertices have two common neighbours, and its adjacent vertices have none.
:::

## Exercises

::: solution exr:srg-check-parameters
$C_6$ is not strongly regular: vertices at distance 2 have one common neighbour, and opposite vertices have none. $Q_3$ is not either: vertices at distance 2 have two common neighbours, and opposite vertices have none. $K_{4,4}$ has the parameters $(8, 4, 0, 4)$. The line graph of $K_{3,3}$ is the rook's graph of the $3 \times 3$ board (@exr:srg-rook-line-graph), with $(9, 4, 1, 2)$.
:::

::: solution exr:srg-degree-two
A connected 2-regular graph is a cycle $C_n$. $C_3$ is complete. $C_4$ has the parameters $(4, 2, 0, 2)$, and $C_5$ has $(5, 2, 0, 1)$. For $n \ge 6$, vertices at distance 2 have one common neighbour, and vertices at distance 3 have none. So the answer is $C_4$ and $C_5$.
:::

::: solution exr:srg-squares-29
The squares are $1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28$. By @thm:srg-paley, $P(29)$ has the parameters $(29, 14, 6, 7)$. @eq:srg-quadratic is $x^2 + x - 7 = 0$, so the eigenvalues are $14$ once and $\frac12(-1 \pm \sqrt{29})$, each 14 times. `Parameters(Paley(29))` returns these parameters.
:::

::: solution exr:srg-rook-line-graph
Let the rows be one side of $K_{m,m}$ and the columns the other side. The square $(i, j)$ goes to the edge from row $i$ to column $j$. Two squares lie in one row or one column exactly when their edges share an end. So the map is an isomorphism to the line graph. By definition $T(m)$ is the line graph of $K_m$.
:::

::: solution exr:srg-clebsch
1. Write $u \oplus v$ for the word with a 1 where $u$ and $v$ differ, and let $S$ be the set of the five words of weight 1 or 4. Then $u \sim v$ exactly when $u \oplus v \in S$. A common neighbour of $u$ and $v$ is $u \oplus s = v \oplus s'$ with $s, s' \in S$, so $s \oplus s' = u \oplus v$. The sums of two distinct words of $S$ are the 6 words of weight 2, each from one pair, and the 4 words of weight 3, each from one pair. None of them lies in $S$, so $a = 0$. A nonadjacent pair has $u \oplus v$ of weight 2 or 3. It comes from one pair $\{s, s'\}$, which gives the two common neighbours $u \oplus s$ and $u \oplus s'$. So $c = 2$, and the graph is 5-regular.
2. The neighbours of $0000$ are the words of $S$, with no edges between them since $a = 0$. The other 10 words have weight 2 or 3. Name the word of weight 2 with ones at $i$ and $j$ by the subset $\{i, j\}$, and the word of weight 3 with its zero at $l$ by $\{l, 5\}$. Two words of weight 2 are adjacent exactly when they differ in all places, so when the subsets are disjoint. A word $\{i, j\}$ of weight 2 and a word of weight 3 with the zero at $l$ differ in one place exactly when $l \notin \{i, j\}$, so when $\{i, j\}$ and $\{l, 5\}$ are disjoint. Two words of weight 3 differ in two places, and $\{l, 5\}$ and $\{l', 5\}$ meet. This is the Petersen graph of @def:graph-petersen.
3. A program confirms both facts.
:::

::: solution exr:srg-families-spectra
1. Here $a - c = m - 4$ and $k - c = 2m - 4$, and $x^2 - (m - 4)x - (2m - 4) = (x - (m - 2))(x + 2)$. With $f + g = m^2 - 1$ and $2(m - 1) + f(m - 2) - 2g = 0$ we get $fm = 2m(m - 1)$. So $f = 2(m - 1)$ and $g = (m - 1)^2$.
2. Here $a - c = m - 6$ and $k - c = 2m - 8$, and the quadratic is $(x - (m - 4))(x + 2)$. With $f + g = (m - 2)(m + 1)/2$ and $2(m - 2) + f(m - 4) - 2g = 0$ we get $f(m - 2) = (m - 2)(m - 1)$. So $f = m - 1$ and $g = m(m - 3)/2$.
:::

::: solution exr:srg-disconnected
1. If $c > 0$, two nonadjacent vertices have a common neighbour, so every distance is at most 2. Since $G$ is not complete, the diameter is 2. The case $c = 0$ is in part 2.
2. Since $G$ has edges, $k > 0$, and @eq:srg-relation gives $a = k - 1$. Let $v$ be a vertex and $w$ a neighbour. Then $w$ has $v$ and $k - 1$ other neighbours in $N(v)$, so all its neighbours lie in $\{v\} \cup N(v)$. Thus $\{v\} \cup N(v)$ is a component, and it is a $K_{k + 1}$. Since $G$ is not complete, it has at least two components, so it is disconnected.
3. The complement is strongly regular with $c' = n - 2k + a$, so by part 1 it is connected if and only if $n - 2k + a > 0$. If $c = k$, then @eq:srg-relation gives $k - a - 1 = n - k - 1$, so $c' = 0$. If $c' = 0$, then by part 2 the complement is a union of complete graphs, so $G$ is a complete multipartite graph with parts of equal size. Two vertices of one part have all $k$ neighbours in common, so $c = k$.
:::

::: solution exr:srg-minus-one
Suppose $x^2 \equiv -1$. Then $x \not\equiv 0$, and Fermat's little theorem gives $x^{p - 1} \equiv 1$. But $(p - 1)/2$ is odd, so $x^{p - 1} = (x^2)^{(p - 1)/2} \equiv (-1)^{(p - 1)/2} = -1$. Thus $1 \equiv -1$, and $p$ divides 2, which is false.
:::

::: solution exr:srg-converse
Let $k$, $\theta$ and $\eta$ be the eigenvalues, and let $\nu = (k - \theta)(k - \eta)/n$. The second part of @exr:gmx-three-eigenvalues gives $A^2 = (\theta + \eta)A - \theta\eta I + \nu J$. Compare the entries. Two adjacent vertices have $\theta + \eta + \nu$ common neighbours, and two nonadjacent vertices have $\nu$. A complete graph has two distinct eigenvalues, and a graph without edges has one. So $G$ is strongly regular.
:::

::: solution exr:srg-paley-tournament
1. By @exr:srg-minus-one and @prop:srg-squares-mod-p, $-1$ is a non-square, and for $x \ne y$ exactly one of $y - x$ and $x - y = -(y - x)$ is a square. So between each two vertices there is exactly one arc. The out-degree of $x$ is the number of nonzero squares, $(p - 1)/2$.
2. The translations and the multiplications by squares keep the arcs. They take every arc $x \to y$ to the arc $0 \to 1$, so the number $\nu$ of vertices with arcs from both ends is the same for every pair. Count the triples $(\{x, y\}, z)$ with arcs $x \to z$ and $y \to z$. Each $z$ has the in-degree $(p - 1)/2$, so $p \binom{(p - 1)/2}{2} = \nu \binom p2$. This gives $\nu = (p - 3)/4$.
:::

::: solution exr:srg-infinite-friendship
We show by induction that two vertices of $G_i$ have at most one common neighbour in $G_i$. This holds for $C_5$. A new vertex $z$ added for the pair $\{x, y\}$ is a common neighbour only of $x$ and $y$, which had none. A vertex $u$ of $G_i$ and $z$ have at most one common neighbour, since $u$ is not adjacent to both $x$ and $y$. Two new vertices have different pairs, so they share at most one neighbour. Every pair of $G_i$ has a common neighbour in $G_{i + 1}$. A pair of $G$ lies in some $G_i$, so it has exactly one common neighbour in $G$. The graph is infinite: the five edges of $C_5$ give five new vertices, and two of them whose edges are disjoint have no common neighbour, so each step adds vertices. A windmill has no 5-cycle, since a cycle through the centre stays in one blade. So $G$ is not a windmill.
:::

::: solution exr:srg-hs-girth
The tests in `examples/D3/srg` build the graph and check the parameters and the girth. The smallest eigenvalue is $-3$, so the ratio bound gives $\alpha \le 50 \cdot 3/(7 + 3) = 15$.
:::

::: solution exr:srg-hs-paper
For diameter 3 and girth 7, $A$ satisfies an equation $F(A) = J$ with a polynomial $F$ of degree 3, in the same way as @eq:srg-matrix. The eigenvalues other than $k$ are the roots of a cubic, and the multiplicities must be integers. Hoffman and Singleton show that this fails for every $k \ge 3$, so $k = 2$ and the graph is $C_7$. The method is the one of @thm:srg-hoffman-singleton with one more eigenvalue.
:::

::: solution exr:srg-bose-paper
In the notation of association schemes with two classes, which Bose uses, the parameters are $(n, n_1, p^1_{11}, p^2_{11})$, which are our $(n, k, a, c)$. The relation reads $n_1(n_1 - p^1_{11} - 1) = n_2 p^2_{11}$ with $n_2 = n - n_1 - 1$, the same as @eq:srg-relation. A partial geometry $(r, k, t)$ has lines of $k$ points, $r$ lines through each point, and $t$ points on each line collinear with a given point off it. Its points, adjacent when they lie on a common line, form a strongly regular graph of degree $r(k - 1)$, with $a = (k - 2) + (r - 1)(t - 1)$ and $c = rt$.
:::

::: solution exr:srg-huneke-paper
1. Modulo $p$, $A^2 \equiv J$. Also $J^2 = nJ$ and $n = k(k - 1) + 1 \equiv 1$, so $J^j \equiv J$ for $j \ge 1$, and $AJ = kJ \equiv J$. For $p = 2$, $A^2 \equiv J$ at once. For odd $p$, $A^p = A(A^2)^{(p - 1)/2} \equiv AJ \equiv J$. Then $\operatorname{tr} A^p \equiv \operatorname{tr} J = n \equiv 1$.
2. By @thm:walks, $\operatorname{tr} A^p$ is the number of closed walks $v_0 v_1 \cdots v_{p - 1} v_0$. Rotating the starting point gives $p$ walks. If two rotations were equal, then since $p$ is prime all $p$ rotations would be equal, and all $v_i$ would be equal. There are no loops, so this is false. The walks fall into classes of size $p$, and $\operatorname{tr} A^p \equiv 0$.
3. Parts 1 and 2 give $0 \equiv 1 \pmod p$. So no prime divides $k - 1$, and $k = 2$, against $k \ge 3$. The rest of the proof is as in @thm:srg-friendship.
:::

::: solution exr:srg-ers-paper
A path of length 2 from $u$ to $v$ passes through a common neighbour. Two vertices with two common neighbours lie on a 4-cycle, and two opposite vertices of a 4-cycle have two common neighbours. So the two conditions say exactly that every two vertices have one common neighbour. The triangles with one common vertex form a windmill.
:::
