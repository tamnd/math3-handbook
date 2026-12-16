---
title: Solutions
---

## Check yourself

::: answer chk:kur-plane-graphs
1. By @prop:kur-triangulation-edges it has $3 \cdot 12 - 6 = 30$ edges and $2 \cdot 12 - 4 = 20$ faces. The icosahedron is an example.
2. $C_5$ has two faces, the inside and the outside, and each edge separates them. So the dual has two vertices joined by five parallel edges.
3. No. A maximal planar graph with 8 vertices has $3 \cdot 8 - 6 = 18$ edges. A diagonal fits inside each square face of the cube.
:::

::: answer chk:kur-minors
1. Yes to both. Write the vertices of $Q_3$ as words of 3 bits. The branch sets $\{000, 001\}$, $\{010, 110\}$, $\{100, 101\}$ and $\{011, 111\}$ are edges, and every two of them are joined by an edge, so $K_4$ is a minor. For a subdivision take the branch vertices $000$, $001$, $010$, $100$. The vertex $000$ is adjacent to the other three, and the paths $001, 011, 010$ and $001, 101, 100$ and $010, 110, 100$ join the rest.
2. The cycle $C_4$.
3. A subdivision of $K_5$ has five branch vertices, and each has degree 4. The other vertices have degree 2.
:::

::: answer chk:kur-kuratowski
1. The step that puts the drawing of $H_2$ into a face of $H_1$ at the edge $xy$. The whole drawing of $H_2$ must lie on one side of $xy$, so that it fits into a face of $H_1$ next to $xy$.
2. Case 1, since both vertices lie on the path $P_i$.
3. The face of $G/e - z$ around $z$ must be bounded by a cycle $C$. This holds by @prop:kur-face-cycles, since $G/e - z$ is 2-connected when $G/e$ is 3-connected.
:::

::: answer chk:kur-tutte
1. The fourth vertex has the three corners as its neighbours, so it goes to their average, the centroid of the triangle.
2. The theorem gives a drawing without crossings whose outer face is bounded by $C$. If $C$ bounds a face in no drawing, no such drawing exists.
3. The five triangles formed by the center and an edge of the rim, and the rim itself. There are $2 - 6 + 10 = 6$ faces, as Euler's formula says.
:::

::: answer chk:kur-planarity-test
1. The two diagonals $02$ and $13$ are fragments. Each has the inside and the outside as admissible faces, and the two diagonals overlap.
2. A fragment with only one attachment $a$ would be separated from the rest of $G$ by $a$, so $a$ would be a cut vertex. A chord has two attachments.
3. One run on $G$, and then one run for each of the 10 edges.
:::

::: answer chk:kur-four-color
1. $G - v$ is planar and smaller, so it has a 4-coloring. The three neighbours of $v$ use at most three colors, and $v$ takes the fourth.
2. $8 - 6 - 4 \cdot \frac15 = \frac65$.
3. All its vertices have degree 5, so every edge joins two vertices of degree 5.
:::

::: answer chk:kur-heawood
1. $\sqrt{193} \approx 13.9$ and $\sqrt{241} \approx 15.5$, so $H(4) = 10$ and $H(5) = 11$.
2. $K_8$ has 28 edges, but @eq:kur-genus-edges with $n = 8$ and $g = 1$ allows at most $3 \cdot 8 = 24$.
3. $g = (2 - 10 + 20 - 8)/2 = 2$.
:::

::: answer chk:kur-formal-proof
1. There are $2m$ darts, two for each edge, and each cycle of $\alpha$ has length 2: a dart and its reverse.
2. The checker of Coq, the computer and the software that run it, and the formal statement, whose definitions must say what we mean.
:::

## Exercises

::: solution exr:kur-cube-dual
The six faces of the cube give six vertices, and two of them are adjacent when the faces share an edge, that is, unless they are opposite. This is the octahedron, with 6 vertices, 12 edges and 8 faces, as @prop:kur-dual-faces says. In the same way the dual of the octahedron is the cube, with 8 vertices, 12 edges and 6 faces.
:::

::: solution exr:kur-dual-dual
Let $F$ be a face of $G^{*}$. Its boundary contains an edge $e^{*}$, which crosses an edge $e$ of $G$ at one point. Near this point, part of $e$ lies in $F$. Follow $e$ from there away from $e^{*}$. It meets $G^{*}$ only at the crossing, so it stays in $F$, and its end, a vertex of $G$, lies in $F$. So each face of $G^{*}$ contains a vertex of $G$. There are $n$ faces by @prop:kur-dual-faces and $n$ vertices, so each face contains exactly one.

Now use the vertex of $G$ in each face of $G^{*}$ as the vertex of $(G^{*})^{*}$. The two ends $u$ and $v$ of $e$ lie on the two sides of $e^{*}$, since $e$ crosses $e^{*}$ once. So the edge of $(G^{*})^{*}$ across $e^{*}$ joins $u$ and $v$, and we may draw it along $e$. Hence $(G^{*})^{*} = G$.
:::

::: solution exr:kur-dual-loops
The edge $e^{*}$ is a loop if and only if the two sides of $e$ lie in the same face. By fact 1 of @thm:kur-plane-facts this happens if and only if $e$ lies on no cycle, that is, $e$ is a bridge. Apply this to $G^{*}$ and use @exr:kur-dual-dual: $(e^{*})^{*} = e$ is a loop of $G$ if and only if $e^{*}$ is a bridge of $G^{*}$. In particular, the dual of a plane triangulation has no bridge.
:::

::: solution exr:kur-petersen-two-ways
Suppose that the Petersen graph has a drawing. Each face has length at least 5, since the graph has no shorter cycle, so $5f \le 2m = 30$ and $f \le 6$. Euler's formula gives $f = 2 - 10 + 15 = 7$, a contradiction.

For the second proof, number the outer cycle $0, \dots, 4$ and the inner vertices $5, \dots, 9$, with $i + 5$ joined to $i$ and the inner edges $57, 79, 96, 68, 85$. Delete the inner vertex 5. The vertices $0$, $7$ and $8$ now have degree 2, and the rest is a subdivision of $K_{3,3}$ with the parts $\{1, 3, 9\}$ and $\{2, 4, 6\}$. The paths through $0$, $7$ and $8$ give the edges $14$, $29$ and $36$. @fig:kur-subdivision deletes an outer vertex instead.
:::

::: solution exr:kur-k44-matching
Let the parts be $\{a_1, \dots, a_4\}$ and $\{b_1, \dots, b_4\}$, and delete the edges $a_i b_i$. Write the cube $Q_3$ with words of 3 bits: each word of even weight is adjacent to the three words of odd weight other than its complement. So $K_{4,4}$ without a perfect matching is $Q_3$, which is planar. $K_6$ without a perfect matching is the octahedron, which is also planar.
:::

::: solution exr:kur-cubic-minor
A topological minor is a minor, by the remark after @def:kur-minor. Conversely, let $V_h$ be the branch sets of $H$ in $G$, and choose one edge of $G$ for each edge of $H$, as in the proof of @thm:kur-k5-k33-minor. Each $V_h$ meets at most three chosen edges. @lem:kur-tripod, or a path or a single vertex when there are fewer than three, gives a center in $V_h$ joined to the ends of these edges by paths that meet only at the center. The centers, the paths and the chosen edges form a subdivision of $H$.
:::

::: solution exr:kur-outerplanar
1. If $G$ is outerplanar, put $v$ in the outer face and join it to all vertices, which lie on the boundary of that face. Conversely, draw $G + v$ and delete $v$ and its edges. The point of $v$ now lies in one face of $G$, and all vertices of $G$ lie on the boundary of this face. By fact 3 of @thm:kur-plane-facts it can be the outer face.

2. $K_4 + v = K_5$, and $K_{2,3} + v$ contains $K_{3,3}$, so by part 1 neither $K_4$ nor $K_{2,3}$ is outerplanar, and neither are their subdivisions or graphs that contain them. Conversely, suppose that $G$ is not outerplanar. By part 1 and @thm:kur-kuratowski, $G + v$ has a Kuratowski subgraph $K$. If $v \notin K$, then $K \subseteq G$, and $K$ contains a subdivision of $K_4$ or of $K_{2,3}$. If $v$ is a branch vertex, $K - v$ is a subdivision of $K_4$ or of $K_{2,3}$. If $v$ is an inner vertex of a path, $K - v$ is a subdivision of $K_5$ or $K_{3,3}$ minus an edge. These contain subdivisions of $K_4$ and of $K_{2,3}$.
:::

::: solution exr:kur-program-planarity
$K_{3,3}$ with an edge inside one part is not planar, and the program returns $K_{3,3}$ itself. $K_6$ without a perfect matching is the octahedron, which is planar. $Q_4$ is not planar: it is bipartite with 16 vertices and 32 edges, more than $2 \cdot 16 - 4 = 28$. The program finds a subdivision of $K_{3,3}$. The Petersen graph without a vertex is itself a subdivision of $K_{3,3}$, as in @exr:kur-petersen-two-ways. The function `TestExercises` checks all four answers.
:::

::: solution exr:kur-tutte-prism
The equations are $3 p_i = u_i + p_j + p_k$, where $\{i, j, k\} = \{1, 2, 3\}$. Add them, with $P = p_1 + p_2 + p_3$ and $S = u_1 + u_2 + u_3$: $3P = S + 2P$, so $P = S$. Then $3 p_i = u_i + P - p_i$, so $p_i = (u_i + S)/4$. With $S = (3, 3)$ we get $p_1 = (3/4, 3/4)$, $p_2 = (3/2, 3/4)$ and $p_3 = (3/4, 3/2)$. With the corners of `Tutte`, $S = (3, 5)$, and the inner vertices go to $(3/4, 5/4)$, $(1, 3/2)$ and $(5/4, 9/4)$.
:::

::: solution exr:kur-tutte-two-connected
Take a square $abcd$ and a vertex $x$ joined to $a$ and $b$. The graph is 2-connected, and $x$ goes to the midpoint of the side $ab$. The step that fails is the last one: $D = \{x\}$ has only the two neighbours $a$ and $b$ on $C$. They separate $x$ from $c$ and $d$, and this is no contradiction, since $G$ is only 2-connected. For the second example join two adjacent vertices $x$ and $y$ both to $a$ and to $c$. The equations $3x = a + c + y$ and $3y = a + c + x$ give $x = y = (a + c)/2$.
:::

::: solution exr:kur-dmp-k33
Let the parts be $\{0, 1, 2\}$ and $\{3, 4, 5\}$, and start with the cycle $0, 3, 1, 4, 2, 5$. The fragments are the chords $04$, $15$ and $23$, each with two admissible faces. Say the algorithm draws $04$ inside. The inside splits into the faces $0, 3, 1, 4$ and $4, 2, 5, 0$. Now $15$ has only the outside as an admissible face, so it goes there, and the outside splits into faces with the vertices $\{1, 4, 2, 5\}$ and $\{5, 0, 3, 1\}$. The chord $23$ needs a face with both $2$ and $3$, and none of the four faces has both. The algorithm outputs "not planar".
:::

::: solution exr:kur-blocks
A subgraph of a planar graph is planar, so the blocks of a planar graph are planar. For the converse use induction on the number of blocks, and draw the components side by side. A connected graph with more than one block has a block $B$ that contains only one cut vertex $x$. Draw $G - (V(B) \setminus \{x\})$ by induction, and draw $B$ with $x$ on its outer face by fact 3 of @thm:kur-plane-facts. Shrink the drawing of $B$ and put it into a face at $x$, with the two copies of $x$ at the same point.
:::

::: solution exr:kur-degree-five-count
By @eq:kur-charge, $\sum_d (d - 6)\, n_d = -12$. Vertices of degree 6 add 0, so $-n_5 + \sum_{d \ge 7} (d - 6)\, n_d = -12$. Hence $n_5 \ge 12$, and $T$ has at least 12 vertices. The icosahedron has exactly 12, all of degree 5.
:::

::: solution exr:kur-heawood-table
The values are $4, 7, 8, 9, 10, 11, 12, 12, 13, 13, 14$. The number $x = (7 + \sqrt{1 + 48 g})/2$ is the larger root of $(x - 3)(x - 4) = 12 g$, and $(x - 3)(x - 4)$ grows for $x \ge 4$. So $h = \lfloor x \rfloor$ satisfies $(h - 3)(h - 4) \le 12 g$, and $h + 1 > x$ gives $(h - 2)(h - 3) > 12 g$. The function `TestHeawood` checks this for $g \le 10$.
:::

::: solution exr:kur-k4-rotation
Each vertex has degree 3 and so has two cyclic orders, which gives $2^4 = 16$ rotation systems. Two of them have 4 face walks and genus 0: the plane drawing and its mirror image. The other 14 have 2 face walks and genus 1. By @thm:kur-genus-integer, $2 - 4 + 6 - f$ is even, so $f$ is even.
:::

::: solution exr:kur-genus-k5-k33
Both graphs are not planar, so their genus is at least 1. Both are subgraphs of $K_7$. Restrict the rotation system of genus 1 from @cor:kur-k7-torus to them. By the proof of @thm:kur-genus-integer, deleting edges and vertices does not lower $\Phi$, so the genus stays at most 1.

In a bipartite graph every closed walk has even length, and a face walk of length 2 occurs only in $K_2$. So with $n \ge 3$ each face walk has length at least 4, $4f \le 2m$, and $n - m + m/2 \ge 2 - 2g$ gives $m \le 2(n - 2 + 2g)$. For $K_{3,3}$ this reads $9 \le 8 + 4g$, which is a second proof that $g \ge 1$.
:::

::: solution exr:kur-genus-kn-lower
With $m = n(n - 1)/2$, @eq:kur-genus-edges reads $n^2 - n \le 6n - 12 + 12 g$, that is, $(n - 3)(n - 4) = n^2 - 7n + 12 \le 12 g$. For $K_8$ this gives $g \ge 20/12$, so $\gamma(K_8) \ge 2$. By @thm:kur-ringel-youngs the genus is exactly 2.
:::

::: solution exr:kur-papers-kuratowski
Kuratowski's paper works with curves and sets in the plane, and its proof studies a smallest counterexample through many cases. In Thomassen's proof, @thm:kcon-contractible-edge lets the induction contract an edge and stay 3-connected. The three cases of @lem:kur-extend-embedding then do the work of the long analysis. Wagner's paper gives the form with minors, @thm:kur-wagner. It also describes all graphs without a $K_5$ minor, which are glued together from planar graphs and one graph with 8 vertices.
:::

::: solution exr:kur-papers-drawing
In a 3-connected graph each inner vertex has neighbours on both sides of each line through it, unless all of them lie on that line. With the count of the angles at the faces, this rules out crossings. The test of Hopcroft and Tarjan uses depth-first search. It adds the paths of the search tree one at a time and keeps the possible sides of each path in stacks, so that each edge is handled a bounded number of times.
:::

::: solution exr:kur-papers-four-color
For the proof of Robertson, Sanders, Seymour and Thomas, a reader trusts the programs that check reducibility and unavoidability, the compiler and the computer, and the parts of the argument written by hand. For Gonthier's proof the reader trusts the checker of Coq and the formal statement. Ringel and Youngs build rotation systems of $K_n$ of the right genus in a separate construction for each residue of $n$ modulo 12. The lower bound is @exr:kur-genus-kn-lower, and Heawood's argument (@thm:kur-heawood) bounds the chromatic number for $g \ge 1$ without any configurations. So no computer is needed.
:::
