---
title: Recognizing a pattern
---

Given a pattern on a wall, which of the seventeen groups is its group? The proof of @thm:wpg-seventeen gives a set of questions that we can answer by looking: the largest order of a rotation, whether there are mirrors, and where the glide axes and the rotation centres lie. We arrange them as a chart in @fig:wpg-flowchart, and then we meet a second name for each group, which also tells how the pattern can be cut into pieces.

::: figure fig:wpg-flowchart {fig=g2-wpg-flowchart width=1}
A chart that names the group of a wallpaper pattern. Start with the largest order $n$ of a rotation, and answer at most three questions. Each leaf gives the international name and the orbifold signature.
:::

Each question of @fig:wpg-flowchart has the same answer for affinely equivalent groups, as in the proof of @thm:wpg-seventeen, and the leaves are the seventeen rows. So the chart is correct. To use it, look for the rotation centres first. A centre of a rotation of order $n$ is a point where $n$ copies of a motif meet turned about it. A mirror is a line along which the pattern looks the same on both sides, turned over. A glide axis is a line where it looks the same only after a slide.

::: example ex:wpg-chessboard-chart (The chessboard)
Take the tiles of @ex:wpg-chessboard. The chessboard has quarter turns about the centres of the squares, and only half turns about the corners, since a quarter turn about a corner swaps the colours. So $n = 4$. The lines through the centres of the squares, parallel to the edges or to the diagonals, are mirrors. The lines of the edges are not, since a reflection in them swaps the colours. Each centre of a quarter turn lies on a mirror, and the chart gives p4m. Compare @fig:wpg-opening: there the centres of the quarter turns lie on no mirror, and the chart gives p4g.
:::

Next we cut a pattern into its smallest pieces.

::: definition def:wpg-fundamental-domain (Fundamental domain) {lean="none: Mathlib has fundamental domains for a measure, but not domains bounded by finitely many arcs"}
A **fundamental domain** of a wallpaper group $G$ is a closed set $D$, bounded by finitely many arcs, such that the sets $g(D)$ with $g \in G$ cover the plane. Also the interiors of $g(D)$ and $g'(D)$ are disjoint for $g \ne g'$.
:::

A cell is a fundamental domain of a group whose only elements are translations, the group p1. For the chessboard a fundamental domain is the triangle with the corners $(1/2, 1/2)$, $(3/2, 1/2)$ and $(1, 1)$, the centres of two neighbouring squares and a corner that they share. Its sides lie on three mirrors. @fig:wpg-domains shows four more examples.

::: figure fig:wpg-domains {fig=g2-wpg-domains width=1}
Fundamental domains of p1, p2, p4m and p6m, shaded. Their areas are the area of a cell divided by $1$, $2$, $8$ and $12$.
:::

::: proposition prop:wpg-domain-area (The area of a fundamental domain) {lean="none: the statement uses fundamental domains bounded by finitely many arcs, which this library has not defined yet"}
Let $D$ be a fundamental domain of a wallpaper group $G$. Then the area of $D$ is the area of $\Lambda$ divided by $\lvert G_0 \rvert$.
:::

::: proof
Let $k = \lvert G_0 \rvert$, and let $g_1, \ldots, g_k$ be elements of $G$, one for each matrix of $G_0$. Each element of $G$ is $\tau g_i$ for exactly one $i$ and one $\tau \in T$. So the union $D'$ of the sets $g_i(D)$ has area $k$ times the area of $D$, and the images of $D'$ under $T$ cover the plane with disjoint interiors. Cut $D'$ along the lines of the grid of cells of $\Lambda$, and move each piece into the cell $Q$ at $O$ by a vector of $\Lambda$. The moved pieces cover $Q$, since the images of $D'$ cover the plane, and they do not overlap, since the images have disjoint interiors. So the area of $D'$ is the area of $Q$.
:::

A fundamental domain need not be a polygon. @fig:wpg-tiling starts from the rhombus that is a fundamental domain of p3, bends one side, and bends the side that the rotation about $O$ maps onto it in the same way. It does the same for the other two sides. The result is again a fundamental domain, and its copies tile the plane. This is the method of Escher's tilings.

::: figure fig:wpg-tiling {fig=g2-wpg-tiling width=0.95}
A tile for p3. (a) The rhombus $OC_1C_2C_1'$ is a fundamental domain. The side $OC_1$ is bent into the curve $f$, and the rotation by $120^\circ$ about $O$ copies $f$ onto the side $OC_1'$. The side $C_2C_1'$ is bent into $g$, and the rotation about $C_2$ copies $g$ onto $C_2C_1$. (b) The copies of the tile fill the plane. Each colour belongs to one matrix of the point group.
:::

A fundamental domain with its edges glued by the group is a surface with some special points. Conway describes this surface by a short word [@conway2008].

::: definition def:wpg-orbifold-signature (Orbifold signature) {lean="none: the definition uses classes of rotation centres and of mirror lines, which this library has not defined yet"}
The **orbifold signature** of a wallpaper group is a word with these parts, in this order. For each class of rotation centres that are not on a mirror, the order of the rotation. Then, for each class of mirror lines that bound one piece, a star $*$ followed by the orders of the rotations at the points where mirrors meet on it. Then a cross $\times$ for each class of glide reflections that turn the domain over without crossing a mirror, or $\mathrm{o}$ if there are no rotations, no mirrors and no glide reflections. Two points or two lines are in one class if an element of the group maps one onto the other.
:::

For the groups of @fig:wpg-seventeen-a the signatures are o (p1), 2222 (p2), ${*}{*}$ (pm), $\times\times$ (pg), ${*}\times$ (cm), ${*}2222$ (pmm), $22{*}$ (pmg), $22\times$ (pgg), $2{*}22$ (cmm). With rotations of order at least $3$ they are 442 (p4), ${*}442$ (p4m), $4{*}2$ (p4g), 333 (p3), ${*}333$ (p3m1), $3{*}3$ (p31m), 632 (p6) and ${*}632$ (p6m). For p4g, the quarter turns are not on a mirror, which gives the 4. The half turns lie at the corners of the mirrors, which gives ${*}2$.

::: theorem thm:wpg-cost (The cost of a signature) {lean="none: the statement uses orbifold signatures, which this library has not defined yet"}
Give each part of a signature a cost: $2$ for $\mathrm{o}$, $1$ for $*$ and for $\times$, $(n - 1)/n$ for a digit $n$ before the first star, and $(n - 1)/(2n)$ for a digit $n$ after it. Then the signature of each wallpaper group has the total cost $2$. Conversely, each word of this kind with the cost $2$ is the signature of a wallpaper group.
:::

We do not prove this theorem here. It comes from the Euler characteristic of the surface, and the proof is in [@conway2008]. We check it on the list: for p4g, $\frac{3}{4} + 1 + \frac{1}{4} = 2$, and for p6, $\frac{5}{6} + \frac{2}{3} + \frac{1}{2} = 2$.

::: pitfall pit:wpg-domain-cell
A cell of the lattice is a fundamental domain only for p1. For any other group, the cell holds $\lvert G_0 \rvert$ fundamental domains. Do not count the copies of a motif in a cell to find the lattice: count the copies that are translates of one copy.
:::

::: check chk:wpg-recognize
1. A pattern has rotations of order $3$ and no mirrors, but it has glide axes. Is this possible?
2. What is the area of a fundamental domain of p6m with the lattice $\Lambda_6$?
3. Check @thm:wpg-cost for $2{*}22$.
:::
