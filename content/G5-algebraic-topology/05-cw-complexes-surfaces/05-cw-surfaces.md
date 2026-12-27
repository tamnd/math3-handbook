---
title: Surfaces from polygons
---

The torus, the projective plane and the Klein bottle are polygons with glued edges. Chapter 3 found their groups from their words. This section shows that each word gives a closed surface with a finite cell structure. It introduces the connected sum, which becomes the concatenation of words, and it proves two relations between the surfaces.

## Closed surfaces

A topological manifold (@def:ury-manifold) is Hausdorff and second countable, and each point has a neighbourhood homeomorphic to an open set of $\mathbb{R}^n$. A **closed manifold** is a compact topological manifold. A *closed surface* is a connected closed manifold of dimension $2$. The spheres $S^n$ and the torus are closed manifolds. The plane $\mathbb{R}^2$ is a surface, but it is not compact. The closed disc $D^2$ is compact, but it is not a manifold. A point $x$ of $S^1$ has no neighbourhood in $D^2$ homeomorphic to an open set of $\mathbb{R}^2$. The reason is that a small neighbourhood of $x$ in $D^2$ stays contractible when we remove $x$, while a disc in $\mathbb{R}^2$ minus its centre has the group $\mathbb{Z}$.

The real projective space $\mathbb{R}P^n$ is a closed manifold. It is compact and Hausdorff by @sec:cw-complexes. A chart near $[x]$ is the image of a small open cap around $x$ in $S^n$, which the quotient map sends homeomorphically onto an open set. Each cap is homeomorphic to an open ball, and finitely many caps cover $S^n$, so $\mathbb{R}P^n$ is second countable.

## Words of polygons

A *polygon* with $k \ge 2$ edges is the closed disc $D^2$ with $k$ marked points on its boundary circle. They are its vertices, and they cut the circle into $k$ arcs, its edges. For $k \ge 3$, radial projection makes it a convex polygon of the plane, and for $k = 2$ it is a disc with two edges. A word labels the edges in the order of reading, counterclockwise from a marked vertex, as in @sec:svk-surfaces.

::: definition def:cw-polygon-word (Word of a polygon)
A **word of a polygon** is a word $w = x_1^{\varepsilon_1} \cdots x_k^{\varepsilon_k}$ with $k \ge 2$ and $\varepsilon_i = \pm 1$, in which each letter occurs exactly twice. More generally, a *family of words* is a finite list of such words, each of length at least $2$, in which each letter occurs exactly twice in all. The *surface* $X_w$ of $w$ is the polygon with $k$ edges labelled by $w$, with the edges of each letter glued so that their arrows match. For a family, take one polygon for each word and glue in the same way.
:::

::: lean def:cw-polygon-word
:::

We glue two edges by the map that is linear in the angle. A pair of edges with the same letter has two possible types. The pair is *twisted* if the letter occurs twice with the same exponent, as $x \ldots x$, and *untwisted* if it occurs as $x \ldots x^{-1}$. A word is *orientable* if all its pairs are untwisted. In the square $a b a^{-1} b^{-1}$ of the torus both pairs are untwisted. In the square $a b a b^{-1}$ the pair $a$ is twisted, and in $a b a b$ both pairs are twisted.

Two words give the same surface in three trivial cases. A cyclic shift of $w$ changes only the marked vertex. The inverse word $w^{-1}$ is the same polygon read clockwise, so it is the polygon flipped over. A change of the names of the letters, or the exchange of $x$ and $x^{-1}$ for one letter, changes only the labels.

The gluing sorts the vertices of the polygons into classes. Each letter glues the two starts of its edges and the two ends. Let $V$ be the number of classes, $E$ the number of letters and $F$ the number of words. The number $\chi(w) = V - E + F$ is the *Euler characteristic* of the family. The torus square $a b a^{-1} b^{-1}$ has one class of vertices, so $\chi = 1 - 2 + 1 = 0$. The disc $a a$ of $\mathbb{R}P^2$ has $\chi = 1 - 1 + 1 = 1$. The square $a b a b$ of $\mathbb{R}P^2$ has two classes (@sec:svk-surfaces), so again $\chi = 2 - 2 + 1 = 1$.

::: proposition prop:cw-word-surface (The surface of a word) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $W$ be a family of words. Then $X_W$ is a compact Hausdorff space, and it is a finite CW complex with $V$ $0$-cells, $E$ $1$-cells and $F$ $2$-cells. Each point of $X_W$ has an open neighbourhood homeomorphic to an open disc. So $X_W$ is a closed manifold of dimension $2$, and a closed surface if $W$ has one word.
:::

::: proof
Build a CW complex $Y$. Its $0$-cells are the vertex classes, and its $1$-cells are the letters. The $1$-cell $x$ runs from the class of the starts of the edges $x$ to the class of their ends. Attach one $2$-cell for each word, along the loop that runs through the edges of the word in order. The characteristic maps of the $2$-cells, one for each polygon, form a map from the disjoint union of the polygons onto $Y$. It is continuous, and it glues exactly the points that the gluing of edges glues. The disjoint union is compact, and $Y$ is Hausdorff by @prop:cw-finite-hausdorff. So $X_W \cong Y$, as in the proof of @lem:cw-recognize.

Now we find the charts. A point inside a polygon lies in an open $2$-cell, which is an open disc and open in $X_W$ by @lem:cw-attach. A point inside an edge lies in exactly two edges of the polygons. Two small closed half-discs around it, one in each polygon, glue along their diameters to a closed disc. The union of the two open half-discs and the open diameter is an open disc, and its preimage in the polygons is open.

At a vertex class, look at the corners of the polygons in the class. Each corner lies on two edge ends, and each edge end is glued to exactly one other edge end, at a corner of the same class. So the corners form a graph in which each corner has two neighbours, and the class is connected in this graph. Hence the corners $c_1, \ldots, c_m$ form one cycle, and the edge that leaves $c_j$ on one side is glued to the edge that arrives at $c_{j+1}$, with $c_{m+1} = c_1$. Take a small sector $S_j$ of the polygon at $c_j$, bounded by two edge segments of length $\varepsilon$ and an arc. Send $S_j$ onto the sector of angle $2 \pi / m$ between the angles $2 \pi (j-1)/m$ and $2 \pi j/m$ of the plane disc of radius $\varepsilon$, linearly in the angle and the radius. These maps agree on the glued segments, so they give a continuous bijection from the glued sectors onto the closed disc. This is a homeomorphism (@thm:tcpt-homeomorphism), and the inner part of the glued sectors is an open neighbourhood of the vertex.

$X_W$ is compact, so finitely many of these neighbourhoods cover it. Each is second countable, so their finite union is second countable, and $X_W$ is a manifold. If $W$ is one word, $X_W$ is the image of one disc, so it is connected.
:::

The proof shows how the corners meet at a vertex. In the torus square, all four corners meet at the one vertex, and they fill the angle $2 \pi$ around it, with four right angles. In the disc $a a^{-1}$ there are two classes with one corner each. At each of them the two edges at the corner are glued, and the corner closes into a cone, which is a disc. So $X_{a a^{-1}}$ is a closed surface with $\chi = 2 - 1 + 1 = 2$. It is the sphere: fold the disc along the diameter that joins its two vertices, and close it like a purse. @exr:cw-sphere-word asks for a formula.

The standard surfaces of Chapter 3 now have words, which @fig:cw-surface-list in the next section draws.

1. The sphere $S^2$ is $X_{a a^{-1}}$, with $\chi = 2$.
2. The torus $T^2$ is $X_{a b a^{-1} b^{-1}}$, with $\chi = 0$.
3. The surface $M_g$ of genus $g \ge 1$ is $X_w$ for $w = a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$, with $V = 1$, $E = 2g$ and $\chi = 2 - 2g$. It is orientable.
4. The surface $N_h$ for $h \ge 1$ is $X_w$ for $w = a_1 a_1 \cdots a_h a_h$, with $V = 1$, $E = h$ and $\chi = 2 - h$. It is not orientable. The surface $N_1$ is $\mathbb{R}P^2$.
5. The **Klein bottle** $K$ is the surface of the square $a b a b^{-1}$, with $V = 1$, $E = 2$ and $\chi = 0$. It is not orientable.

## Cutting and pasting

The surface of a word does not change when we cut its polygon along a diagonal and glue the pieces along another pair of edges. These two operations are the tools of the classification.

::: lemma lem:cw-cut-paste (Cutting and pasting) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $W$ be a family of words, and let $A$, $B$, $X$, $Y$ stand for subwords.

1. Pasting: if $W$ contains the two words $u X$ and $u^{-1} Y$ for a letter $u$, then replacing them by the one word $X Y$ gives a family $W'$ with $X_{W'} \cong X_W$.
2. Cutting: if $W$ contains a word $A B$ with $A$ and $B$ not empty, then replacing it by the two words $A c^{-1}$ and $c B$, for a new letter $c$, gives a family $W'$ with $X_{W'} \cong X_W$.
3. Each word of $W$ may be replaced by a cyclic shift or by its inverse, and letters may be renamed or inverted.
:::

::: proof
Part 3 was shown above. For part 1, read the polygon $u X$ with $u$ from a vertex $p$ to a vertex $q$, so that $X$ runs from $q$ back to $p$. In the polygon $u^{-1} Y$, the arrow of $u$ also runs from $p$ to $q$. So that edge is read from $q$ to $p$, and $Y$ runs from $p$ back to $q$. Glue the two polygons along their edges $u$. The two discs meet in one arc, so their union is a disc, a polygon whose boundary reads $X$ from $q$ to $p$ and then $Y$ from $p$ to $q$. Both $X_W$ and $X_{W'}$ are now quotients of the same disjoint union of polygons, by the same gluing. Two quotient maps in a row give a quotient map, so the two spaces are homeomorphic.

Part 2 is part 1 read backward. Let $A$ run from the vertex $u$ to the vertex $v$ of the polygon. Cut it along an arc $c$ inside the disc from $u$ to $v$. The piece on the side of $A$ has the boundary $A$ followed by $c$ backward, which is $A c^{-1}$. The other piece has the boundary $c B$. Pasting them along $c$ gives back $A B$ by part 1, up to a cyclic shift.
:::

In part 1 the letter $u$ must occur once with each exponent. If both words contain $u$ with the same exponent, first replace one of them by its inverse, by part 3. Each step keeps $\chi$: pasting removes one letter and one word and keeps the vertex classes, and cutting adds one of each.

The first use of the lemma moves a twisted pair together.

::: lemma lem:cw-twisted (Moving a twisted pair together) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
For a letter $x$ and subwords $A$ and $B$, with a new letter $y$,
$$ X_{x A x B} \cong X_{y y A B^{-1}} . $$
:::

::: proof
Read the polygon $x A x B$ with the vertices $p_0, p_1, p_2, p_3$ at the ends of its four parts, so that the first $x$ runs from $p_0$ to $p_1$ and the second from $p_2$ to $p_3$. Cut along an arc $y$ from $p_1$ to $p_3$. By part 2 of @lem:cw-cut-paste, after a cyclic shift, the pieces are $A x y^{-1}$ and $y B x$. Both contain $x$ with the exponent $+1$. Replace the second by its inverse, $x^{-1} B^{-1} y^{-1}$. Now paste along $x$: the words $x \, y^{-1} A$ and $x^{-1} \, B^{-1} y^{-1}$ give $y^{-1} A B^{-1} y^{-1}$. A cyclic shift gives $y^{-1} y^{-1} A B^{-1}$, and renaming $y^{-1}$ as $y$ gives the claim.
:::

@fig:cw-normal-form shows the move on a hexagon. For example, the Klein bottle $a b a b^{-1}$ has the twisted pair $a$ with $A = b$ and $B = b^{-1}$. The lemma gives $K \cong X_{y y b b}$, so $K \cong N_2$, as Chapter 3 announced.

::: figure fig:cw-normal-form {fig=g5-cw-normal-form width=0.95}
The move of @lem:cw-twisted on the hexagon $x a b x b a$, with $A = a b$ and $B = b a$. (a) The cut along the arc $y$. (b) The two pieces $a b x y^{-1}$ and $y b a x$, with the second piece flipped over, so that one polygon reads $x$ forward and the other reads it backward. (c) The pieces pasted along $x$: the hexagon $y y a b a^{-1} b^{-1}$.
:::

## The connected sum

::: definition def:cw-connected-sum (Connected sum) {lean="none: Mathlib has no connected sum of surfaces"}
Let $S_1$ and $S_2$ be closed surfaces. Choose a closed disc $D_i \subseteq S_i$ that lies in the domain of a chart and is a closed disc in it. The **connected sum** $S_1 \# S_2$ is the union of $S_1 \setminus \operatorname{int} D_1$ and $S_2 \setminus \operatorname{int} D_2$, with the boundary circles of $D_1$ and $D_2$ glued by a homeomorphism.
:::

We state without proof that, up to homeomorphism, $S_1 \# S_2$ does not depend on the choice of the discs or of the homeomorphism [@massey1991, Chapter 1]. The proof needs the fact that two discs in a connected surface can be moved onto each other by a homeomorphism. The operation is commutative and associative, and $S \# S^2 \cong S$. Indeed, $S^2$ minus an open disc is a closed disc $D$, and the gluing homeomorphism $h \colon \partial D \to \partial D_1$ extends to the homeomorphism $t x \mapsto t h(x)$ of $D$ onto $D_1$, in polar coordinates.

::: proposition prop:cw-sum-words (The connected sum of two words) {lean="none: the statement uses the surface of a word, which this library has not defined yet"}
Let $w_1$ and $w_2$ be words of polygons with no common letter. Then $X_{w_1} \# X_{w_2} \cong X_{w_1 w_2}$.
:::

::: proof
Let $u$ be the first vertex of the polygon $P_1$ of $w_1$. Inside the small sector at the corner $u$, draw a loop $x$ that starts and ends at $u$, a teardrop. It bounds a closed disc $D_1$ that meets the boundary of $P_1$ only in $u$. In $X_{w_1}$ the disc $D_1$ lies in the chart of the vertex class of $u$ from @prop:cw-word-surface, so we may use it in @def:cw-connected-sum. Cutting $D_1$ out of $P_1$ leaves a polygon with one more edge, the loop $x$, read at the end. So $X_{w_1} \setminus \operatorname{int} D_1$ is the polygon $w_1 x$ with all edges glued except $x$. In the same way $X_{w_2} \setminus \operatorname{int} D_2$ is the polygon $x^{-1} w_2$ with the edge $x^{-1}$ free, where the teardrop is read in the other direction. The connected sum glues the two free edges, which is the pasting of part 1 of @lem:cw-cut-paste, applied to $w_1 x$ and $x^{-1} w_2$. It gives $w_1 w_2$.
:::

@fig:cw-connected-sum applies the proposition to two tori. The octagon is the word of $M_2$, so $T^2 \# T^2 \cong M_2$. By induction, $M_g$ is the connected sum of $g$ tori, and $N_h$ is the connected sum of $h$ copies of $\mathbb{R}P^2$. The projective plane minus a disc is called a *cross-cap*, so $N_h$ is the sphere with $h$ cross-caps.

::: figure fig:cw-connected-sum {fig=g5-cw-connected-sum width=0.95}
The connected sum of two tori. (a) Two squares $a b a^{-1} b^{-1}$ and $c d c^{-1} d^{-1}$, each with a teardrop loop $x$ at a corner. (b) After the discs inside the loops are cut out and the loops are glued, the octagon $a b a^{-1} b^{-1} c d c^{-1} d^{-1}$. (c) The surface $M_2$ with two handles.
:::

## Two relations

::: proposition prop:cw-klein-rp2 (The Klein bottle from two projective planes) {lean="none: the statement uses the connected sum, which Mathlib does not have"}
The Klein bottle is the connected sum of two projective planes: $K \cong \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: proof
First we show that $\mathbb{R}P^2$ minus an open disc is a Möbius band, in the model $[0, 1] \times [-1, 1]$ with $(0, s)$ glued to $(1, -s)$ of @ex:htpy-mobius. Use $\mathbb{R}P^2 = S^2 / \{ \pm 1 \}$. The two caps of $S^2$ where $|z| > \frac12$ for the third coordinate $z$ are swapped by $x \mapsto -x$, so they give one open disc in $\mathbb{R}P^2$. Its closure, the image of one closed cap, is a closed disc in a chart. The rest is the image of the band $|z| \le \frac12$. In the coordinates $(\theta, z)$, with $\theta$ the angle around the $z$ axis, the map $-1$ sends $(\theta, z)$ to $(\theta + \pi, -z)$. So each orbit in the band has a point with $0 \le \theta \le \pi$, and only the points with $\theta = 0$ and $\theta = \pi$ are glued, by $(0, z) \sim (\pi, -z)$. The map $(\theta, z) \mapsto (\theta / \pi, 2 z)$ from the half band $0 \le \theta \le \pi$ onto the model glues the same pairs. So the image of the band in $\mathbb{R}P^2$ and the Möbius band are homeomorphic to one quotient of the compact half band, by @thm:tcpt-homeomorphism, as in the proof of @lem:cw-recognize.

Now cut the square $a b a b^{-1}$ of $K$ along the vertical lines $x = \frac14$ and $x = \frac34$, as in @fig:cw-klein-cut. The edges $b$ glue $(0, y)$ to $(1, y)$, and the edges $a$ glue $(x, 0)$ to $(1 - x, 1)$. The middle strip $\frac14 \le x \le \frac34$ has only the gluing $(x, 0) \sim (1 - x, 1)$, which reverses the interval $[\frac14, \frac34]$. So it is a Möbius band. The two outer strips are glued along $b$ into one strip, with the coordinate $t = x$ for $x \le \frac14$ and $t = x - 1$ for $x \ge \frac34$. Then $t$ runs over $[-\frac14, \frac14]$, and the gluing along $a$ becomes $(t, 0) \sim (-t, 1)$. So it is a Möbius band too. Hence $K$ is two Möbius bands glued along their boundary circles by a homeomorphism. By the first part, this is a connected sum of two copies of $\mathbb{R}P^2$.
:::

::: figure fig:cw-klein-cut {fig=g5-cw-klein-cut width=0.9}
The Klein bottle as two Möbius bands. (a) The square $a b a b^{-1}$ with the lines $x = \frac14$ and $x = \frac34$. (b) The middle strip, with its ends glued with a half turn. (c) The two outer strips, joined along $b$ into one strip whose ends are glued with a half turn.
:::

@fig:cw-klein-cut shows the cut. The proposition also follows from words: $\mathbb{R}P^2 \# \mathbb{R}P^2 \cong X_{a a b b}$ by @prop:cw-sum-words, and $X_{a a b b} \cong K$ by @lem:cw-twisted. @exr:cw-klein-diagonal gives a third proof, with one diagonal cut.

::: proposition prop:cw-three-crosscaps (A handle and a cross-cap) {lean="none: the statement uses the connected sum, which Mathlib does not have"}
$T^2 \# \mathbb{R}P^2 \cong \mathbb{R}P^2 \# \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: proof
By @prop:cw-sum-words the two sides are the surfaces of $a b a^{-1} b^{-1} c c$ and of $x x y y z z$. Read @lem:cw-twisted backward, with $y = c$, $A = a b$ and $B = b a$: the hexagon $c c a b a^{-1} b^{-1}$ becomes $c a b c b a$. In this word all three pairs are twisted. Apply @lem:cw-twisted three times, each time after a cyclic shift:
$$ a b c b a c \ \to \ z z \, b c b \, c^{-1} , \qquad b c^{-1} z z \, b c \ \to \ y y \, c^{-1} z z \, c^{-1} , \qquad c^{-1} z z \, c^{-1} y y \ \to \ x x \, z z \, y^{-1} y^{-1} . $$
The first step uses the pair $a$ with $A = b c b$ and $B = c$. The second uses the pair $b$ with $A = c^{-1} z z$ and $B = c$. The third uses the pair $c^{-1}$ with $A = z z$ and $B = y y$. Renaming $y^{-1}$ as $y$ gives $x x z z y y$, which is $N_3$ after one more renaming.
:::

@fig:cw-crosscaps shows the five hexagons. So a handle together with a cross-cap is three cross-caps. This is the reason why the list of surfaces has no mixed type. Each step keeps $\chi$: all the hexagons have one vertex class and three letters, so $\chi = 1 - 3 + 1 = -1$.

::: figure fig:cw-crosscaps {fig=g5-cw-crosscaps width=1}
From a handle and a cross-cap to three cross-caps. Each hexagon is the surface of the word below it, and each arrow is one move of @lem:cw-twisted. (a) The word $c c a b a^{-1} b^{-1}$ of $T^2 \# \mathbb{R}P^2$. (b) The word $c a b c b a$. (c) $z z b c b c^{-1}$. (d) $y y c^{-1} z z c^{-1}$. (e) $x x z z y^{-1} y^{-1}$, three cross-caps.
:::

::: check chk:cw-surfaces
1. Find $V$ and $\chi$ for the words $a b c a^{-1} b^{-1} c^{-1}$ and $a b c a b c$. Which of them are orientable?
2. Apply @lem:cw-twisted to $a b a b$, with $x = a$. Which word do you get, and why is it the surface $\mathbb{R}P^2$?
3. What is the word of $T^2 \# T^2 \# \mathbb{R}P^2$, and what is its Euler characteristic?
:::
