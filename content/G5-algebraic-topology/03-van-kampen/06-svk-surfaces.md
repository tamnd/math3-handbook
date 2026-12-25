---
title: Surfaces and knots
---

The six spaces of this volume are now within reach. This section computes the groups of the closed surfaces given by words, tells them apart by their abelianizations, and then turns to two curves in space: a round circle and the trefoil knot.

## The surface words

A polygon with a word on its boundary is glued as in G1 (@fig:spq-gluing-words). We read the edges once round, counterclockwise from a marked vertex, and glue the edges with the same letter so that their arrows match. When all vertices fall into one class, @lem:svk-polygon makes the glued polygon a bouquet with one disc, and @thm:svk-attach-cell gives its group: one generator for each letter and one relation, the word itself. The words of @fig:svk-surface-words are the list that Chapter 8 uses.

::: figure fig:svk-surface-words {fig=g5-svk-surface-words width=1}
Four polygons with their words, read counterclockwise from the marked vertex. (a) The torus, $a b a^{-1} b^{-1}$. (b) The projective plane, the disc with $a a$: each boundary point is glued to the opposite point. (c) The Klein bottle, $a b a b^{-1}$. (d) The surface of genus $2$, the octagon with $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$. In each polygon all vertices are glued to one point.
:::

::: proposition prop:svk-surfaces (The groups of the surfaces) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
The following polygons glue all their vertices into one point, and the glued spaces have the groups shown.

1. The torus $T^2$, the square with $a b a^{-1} b^{-1}$: $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$.
2. The projective plane $\mathbb{R}P^2$, the disc with $a a$: $\langle a \mid a^2 \rangle \cong \mathbb{Z}/2$.
3. The Klein bottle $K$, the square with $a b a b^{-1}$: $\langle a, b \mid a b a b^{-1} \rangle$.
4. The surface $M_g$ of genus $g \ge 1$, the polygon with $4g$ edges and the word $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$: the group with $2g$ generators $a_1, b_1, \dots, a_g, b_g$ and the one relation $[a_1, b_1] \cdots [a_g, b_g]$, where $[a, b] = a b a^{-1} b^{-1}$.
5. The surface $N_h$ for $h \ge 1$, the polygon with $2h$ edges and the word $a_1 a_1 a_2 a_2 \cdots a_h a_h$: $\langle a_1, \dots, a_h \mid a_1^2 a_2^2 \cdots a_h^2 \rangle$.
:::

::: proof
By @lem:svk-polygon and @thm:svk-attach-cell, with the group $F(S)$ of the bouquet (@prop:svk-wedge), it is enough to check that the vertices form one class. Number the vertices $v_0, v_1, \dots$ in the order of reading. An edge with the letter $x$ runs from $v_{i-1}$ to $v_i$, and an edge with $x^{-1}$ has its arrow from $v_i$ to $v_{i-1}$. Gluing two edges with the same letter glues their two starts and their two ends.

For a block $a b a^{-1} b^{-1}$ on the vertices $v_0, \dots, v_4$, the edges $a$ glue $v_0$ to $v_3$ and $v_1$ to $v_2$, and the edges $b$ glue $v_1$ to $v_4$ and $v_2$ to $v_3$. So all five vertices are in one class. The blocks of $M_g$ share their end vertices, so all vertices of $M_g$ are in one class, and $M_1 = T^2$ is case 1. For a block $a a$ on $v_0, v_1, v_2$, the two edges glue $v_0$ to $v_1$ and $v_1$ to $v_2$, which settles case 5. Case 2 is $N_1$, the disc with two edges $a a$. Here the second edge is the image of the first under $z \mapsto -z$, so each point $z$ of the boundary is glued to $-z$, and this is the projective plane of G1 and Chapter 1. For $a b a b^{-1}$ on $v_0, \dots, v_4 = v_0$, the edges $a$ glue $v_0$ to $v_2$ and $v_1$ to $v_3$, and the edges $b$ glue $v_1$ to $v_4 = v_0$ and $v_2$ to $v_3$. So all four corners are in one class. The group of $\mathbb{Z}^2$ in case 1 is @ex:svk-torus-cell.
:::

The word $a b a b^{-1}$ is the word $a b a^{-1} b$ of G1 read from another corner, with the names $a$ and $b$ exchanged, so both give the Klein bottle. Case 2 settles the question of G2: the projective plane has the group $\mathbb{Z}/2$. A loop that goes once along a line of $\mathbb{R}P^2$ cannot be shrunk to a point, but the loop that goes twice along it can. The surfaces $N_h$ also include the Klein bottle: @exr:svk-klein-mobius shows that $N_2$, with the word $a a b b$, has the same group as $K$, and Chapter 5 shows that $N_2$ is homeomorphic to $K$. That chapter also proves that each closed surface is one of $S^2$, $M_g$ or $N_h$.

The sphere is the disc with the word $a a^{-1}$. Its two vertices are not glued together, so @lem:svk-polygon does not apply. The glued boundary is an arc, which is contractible, and the group is trivial (@prop:fgrp-sphere).

## A warning about the square of the projective plane

G1 and Chapter 1 also give $\mathbb{R}P^2$ as the square with the word $a b a b$. It is tempting to read off $\langle a, b \mid a b a b \rangle$, but that group is wrong. Put $c = a b$. Then the group is $\langle a, c \mid c^2 \rangle \cong \mathbb{Z} \ast \mathbb{Z}/2$, which is infinite. The mistake is that @lem:svk-polygon needs all vertices in one class, and the square with $a b a b$ has two classes, as Chapter 1 found. The edges $a$ glue the lower left corner $v_0$ to the upper right corner $v_2$, and the edges $b$ glue $v_1$ to $v_3$.

The proof of @lem:svk-polygon still works with the glued boundary in place of the bouquet. Here the glued boundary is a graph with the two vertices $[v_0] = \{ v_0, v_2 \}$ and $[v_1] = \{ v_1, v_3 \}$, an edge $a$ from $[v_0]$ to $[v_1]$ and an edge $b$ from $[v_1]$ to $[v_0]$. It is a circle. Take the edge $a$ as a maximal tree. By @thm:svk-graph-free its group is $\mathbb{Z}$, generated by $c = [a \cdot b]$. The disc is attached along the loop of $a b a b$, which is $c^2$. So @thm:svk-attach-cell gives $\langle c \mid c^2 \rangle \cong \mathbb{Z}/2$, as it must. In general, collapse a maximal tree of the glued boundary before reading the word.

## Telling the surfaces apart

The groups of @prop:svk-surfaces are given by presentations, and deciding whether two presentations give the same group is hard in general. Their abelianizations are easy to compare. For a word $r$ and a letter $s$, the exponent sum $e_s(r)$ is the sum of the exponents of $s$ in $r$. So $e_a(a b a b^{-1}) = 2$ and $e_b(a b a b^{-1}) = 0$.

::: lemma lem:svk-abelianize (The abelianization of a presentation) {lean="none: Mathlib has presented groups and the abelianization, but not the abelianization of a presentation"}
Let $G = \langle S \mid R \rangle$. Then the abelianization $G / G'$ is isomorphic to $\mathbb{Z}^S / L$, where $L$ is the subgroup generated by the vectors $(e_s(r))_{s \in S}$ for $r \in R$.
:::

::: proof
Both groups are abelian, and we show that they have the same homomorphisms to each abelian group $A$, in a way that respects composition. A homomorphism $G/G' \to A$ is a homomorphism $G \to A$ (@prop:hom-abelianization). By von Dyck's theorem (@thm:pres-dyck) it is a map $f \colon S \to A$ such that the extension to $F(S)$ kills each $r \in R$. Since $A$ is abelian, the extension sends $r$ to $\sum_s e_s(r) f(s)$, written additively. A homomorphism $\mathbb{Z}^S / L \to A$ is also a map $f \colon S \to A$ with $\sum_s e_s(r) f(s) = 0$ for each $r \in R$. Take $A$ to be each of the two groups in turn. The maps that come from the identities are inverse isomorphisms, since they fix the classes of the letters.
:::

For finite $S$ and $R$, write the exponent sums as a matrix with a row for each relation and a column for each letter. By @thm:fab-smith there are invertible integer matrices that bring it to the Smith form, with the diagonal $d_1 \mid d_2 \mid \dots \mid d_\ell$, $d_i > 0$. Then the abelianization is $\mathbb{Z}^{|S| - \ell} \oplus \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_\ell$, where the terms $\mathbb{Z}/1$ drop out, as in @ex:fab-structure.

::: algorithm alg:svk-abelianize (The abelianization of a finite presentation)
1. input: a finite presentation $\langle s_1, \dots, s_n \mid r_1, \dots, r_m \rangle$
2. build the $m \times n$ matrix with the entry $e_{s_j}(r_i)$ in row $i$ and column $j$
3. bring the matrix to the Smith form by row and column operations over $\mathbb{Z}$
4. let $d_1, \dots, d_\ell$ be the nonzero diagonal entries
5. return the rank $n - \ell$ and the torsion coefficients $d_i$ with $d_i > 1$
:::

The function `Abelianize` in `examples/G5/freegroup/freegroup.go` follows the algorithm. It takes the relators as strings, with a lower case letter for a generator and the upper case letter for its inverse, so that `abaB` is $a b a b^{-1}$. Its tests check the four groups of the next corollary. The Klein bottle gives the rank $1$ and the torsion $2$, the torus the rank $2$, the surface of genus $2$ the rank $4$, and the group $\langle x, y \mid x^2 y^{-3} \rangle$ the rank $1$.

::: corollary cor:svk-abelianization-distinguishes (The surfaces differ) {lean="none: the proof needs the groups of the surfaces, which this library has not stated yet"}
The groups of $S^2$, $M_g$ and $N_h$ have the abelianizations
$$ 0, \qquad \mathbb{Z}^{2g}, \qquad \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2 . $$
So no two of the spaces $S^2$, $M_g$ for $g \ge 1$ and $N_h$ for $h \ge 1$ have the same homotopy type, and no two are homeomorphic. In particular $T^2$, $\mathbb{R}P^2$, $K$ and $S^2$ differ.
:::

::: proof
For $M_g$ each letter occurs once with each sign, so the exponent matrix is the zero row, $\ell = 0$, and the rank is $2g$. For $N_h$ the matrix is the row $(2, 2, \dots, 2)$. Subtract the first column from the others to get $(2, 0, \dots, 0)$, so $\ell = 1$, $d_1 = 2$, and the rank is $h - 1$. By @thm:fab-structure the rank and the $d_i$ determine the group up to isomorphism and are determined by it, so the listed groups are pairwise not isomorphic. The surface $K$ has the matrix $(2, 0)$ and the same abelianization as $N_2$. Isomorphic groups have isomorphic abelianizations. A homotopy equivalence induces an isomorphism of groups (@thm:fgrp-homotopy-invariance), and a homeomorphism is a homotopy equivalence.
:::

The abelianization does not see everything. The group of $M_g$ for $g \ge 2$ is not abelian, since it maps onto $F_2$ (@exr:svk-genus-onto-free), but its abelianization is. The next example gives a group with the abelianization $\mathbb{Z}$ that is not $\mathbb{Z}$: the group of the trefoil knot of @fig:svk-trefoil.

## Two curves in space

::: figure fig:svk-trefoil {fig=g5-svk-trefoil width=0.95}
The trefoil on a torus. (a) The torus seen from above, with the trefoil drawn on it. The knot goes twice round the axis and three times round the core circle $C_2$, drawn dashed. The shaded ring is the solid torus $T_2$ round $C_2$, and the rest of $S^3$, with the axis $C_1$ closed through $\infty$, is the other solid torus $T_1$. (b) The torus as a square: the knot $k$ is the line of slope $3/2$, and the dashed line $k'$ runs beside it and stays off it.
:::

Think of $S^3$ as the unit sphere in $\mathbb{C}^2$, the points $(z, w)$ with $|z|^2 + |w|^2 = 1$. Let $p_\infty = (0, i)$. The stereographic projection from $p_\infty$,
$$ \sigma(x_1, x_2, x_3, x_4) = \frac{(x_1, x_2, x_3)}{1 - x_4}, \qquad z = x_1 + i x_2, \quad w = x_3 + i x_4 , $$
is a homeomorphism from $S^3 \setminus \{ p_\infty \}$ onto $\mathbb{R}^3$. The proof is that of @prop:tmap-stereographic, with the inverse $y \mapsto (2y, |y|^2 - 1) / (|y|^2 + 1)$. The circles $C_1 = \{ z = 0 \}$ and $C_2 = \{ w = 0 \}$ split $S^3$ into two solid tori, $T_1 = \{ |z| \le |w| \}$ round $C_1$ and $T_2 = \{ |z| \ge |w| \}$ round $C_2$. They meet in the torus $T = \{ |z| = |w| = 1/\sqrt{2} \}$. The map $\sigma$ sends $C_2$ to the unit circle in the plane $x_3 = 0$, and $C_1$, which passes through $p_\infty$, to the $x_3$ axis.

Removing a point does not change the group of these complements. Let $O$ be a path-connected open subset of $S^3$ and $p \in O$. A small open ball $B$ round $p$ in $O$ is homeomorphic to an open ball in $\mathbb{R}^3$. So $B \setminus \{ p \}$ is path-connected, has the homotopy type of $S^2$ and is simply connected (@prop:htpy-punctured-space, @prop:fgrp-sphere). The set $O \setminus \{ p \}$ is path-connected too. Take a path in $O$ between two points of $O \setminus \{ p \}$. The times at which it meets $p$ form a compact set, covered by finitely many components of the preimage of $B$. In each such component, take a closed interval that contains these times and whose ends map to $B \setminus \{ p \}$. On it, replace the path by a path in $B \setminus \{ p \}$ with the same ends. Now apply @thm:svk-van-kampen to $O \setminus \{ p \}$ and $B$, with the basepoint in $B \setminus \{ p \}$. Both $\pi_1(B)$ and $\pi_1(B \setminus \{ p \})$ are trivial, so $\pi_1(O \setminus \{ p \}) \cong \pi_1(O)$.

::: proposition prop:svk-circle-complement (The complement of a circle) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
The complement of a round circle in $\mathbb{R}^3$ has the group $\mathbb{Z}$.
:::

::: proof
A similarity of $\mathbb{R}^3$ moves the circle to $\sigma(C_2)$, so the complement is homeomorphic to $S^3 \setminus (C_2 \cup \{ p_\infty \})$. By the remark above it has the group of $S^3 \setminus C_2$, the points with $w \neq 0$. The homotopy $H_t(z, w) = ((1 - t) z, w) / |((1 - t) z, w)|$ keeps $w \neq 0$, fixes $C_1$, and ends on $C_1$. So it is a deformation retraction of $S^3 \setminus C_2$ onto the circle $C_1$, and the group is $\mathbb{Z}$ (@thm:fgrp-circle).
:::

A generator is a small loop that goes once round the circle, like a ring on a finger. @exr:svk-two-lines removes two lines instead of a circle. Now let $k$ be the curve $\theta \mapsto (e^{2 i \theta}, e^{3 i \theta}) / \sqrt{2}$ on $T$. Its image $\sigma(k)$ in $\mathbb{R}^3$ is the trefoil knot of @fig:svk-trefoil.

::: proposition prop:svk-trefoil (The group of the trefoil) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
The complement of the trefoil $k$ in $S^3$, and that of $\sigma(k)$ in $\mathbb{R}^3$, have the group $\langle x, y \mid x^2 = y^3 \rangle$.
:::

::: proof
The point $p_\infty$ is not on $k$, so by the remark above the two complements have the same group. Write $\rho = |z|^2$, so that $T$ is the set $\rho = \frac12$. For a point with $z \neq 0$ and $w \neq 0$ let $\operatorname{pr}(z, w) = (z / |z|, w / |w|) / \sqrt{2}$ be its projection to $T$, which keeps the angles of $z$ and $w$. Let
$$ W = \{ |\rho - \tfrac12| < \tfrac14, \ \operatorname{pr}(z, w) \notin k \}, \quad U = \{ \rho < \tfrac12 \} \cup W, \quad V = \{ \rho > \tfrac12 \} \cup W . $$
These sets are open, $U \cup V = S^3 \setminus k$ and $U \cap V = W$.

The homotopy $H_t$ of the previous proof shrinks $z$ and keeps the angles of $z$ and $w$. A point of $W$ with $\rho > \frac12$ crosses $T$ at its projection, which is not on $k$, so $H_t$ maps $U$ into $U$. So it is a deformation retraction of $U$ onto $C_1$. In the same way, shrinking $w$ retracts $V$ onto $C_2$. Moving $\rho$ to $\frac12$ along the projection retracts $W$ onto $T \setminus k$. In the angles $(\theta_1, \theta_2)$ of $z$ and $w$, the torus $T$ is $\mathbb{R}^2 / (2 \pi \mathbb{Z})^2$. The linear map $(u, v) \mapsto (2u + v, 3u + 2v)$, with the matrix $\left(\begin{smallmatrix} 2 & 1 \\ 3 & 2 \end{smallmatrix}\right)$ of determinant $1$, gives a homeomorphism of $T$ that sends the line $v = 0$ to $k$. So $T \setminus k$ is an open annulus, with the core $k'$, the image of the line $v = \pi$: the curve $\theta \mapsto (-e^{2 i \theta}, e^{3 i \theta}) / \sqrt{2}$. Hence $U$, $V$ and $W$ are path-connected, with the groups $\mathbb{Z}$, generated by the circles $x = C_1$, $y = C_2$ and the loop $k'$.

Take the basepoint on $k'$. The retraction of $U$ sends $k'$ to the loop $\theta \mapsto (0, e^{3 i \theta})$, which runs three times round $C_1$. So $k'$ is $x^3$ in $\pi_1(U)$, after the change of basepoint along the track of the basepoint. In the same way $k'$ is $y^2$ in $\pi_1(V)$. By @thm:svk-van-kampen and @prop:svk-amalgam-presentation, the group is $\langle x, y \mid x^3 = y^2 \rangle$. Exchange the names $x$ and $y$.
:::

By @ex:svk-amalgam-23 this group maps onto $S_3$, so it is not abelian, and in particular it is not $\mathbb{Z}$. So no homeomorphism of $\mathbb{R}^3$ carries the trefoil to a round circle: the trefoil is knotted. Its abelianization is $\mathbb{Z}$, since the exponent matrix $(2, -3)$ has the Smith form $(1, 0)$. So the abelianization by itself cannot see the knot.

::: check chk:svk-surfaces
1. Do all vertices of the hexagon with the word $a b c a^{-1} b^{-1} c^{-1}$ fall into one class? Find the group of the glued hexagon and its abelianization.
2. Which surface in the list of @prop:svk-surfaces has the abelianization $\mathbb{Z}^3 \oplus \mathbb{Z}/2$?
3. Why does the projection $\operatorname{pr}$ not move a point of $W$ onto $k$?
:::
