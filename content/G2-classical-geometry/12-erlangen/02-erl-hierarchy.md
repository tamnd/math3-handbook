---
title: The hierarchy of plane geometries
---

The groups of the first four rows of the table in @sec:erl-program contain each other. Klein's second idea is that this order of groups is an order of geometries, in which theorems move in one direction.

::: theorem thm:erl-hierarchy (The chain of groups)
Identify $\mathbb{R}^2$ with the affine chart $z \ne 0$ of $\mathbb{RP}^2$ (@def:rpp-affine-chart), and an affine map $x \mapsto Mx + t$ with the class of the block matrix with the rows $(M, t)$ and $(0, 1)$. Then
$$\mathrm{E}(2) \subset \mathrm{Sim}(2) \subset \mathrm{AGL}_2(\mathbb{R}) \subset \mathrm{PGL}_3(\mathbb{R}),$$
each inclusion is strict, and $\mathrm{AGL}_2(\mathbb{R})$ is the subgroup of the projective transformations that map the line $z = 0$ onto itself. Each invariant of a larger group, on figures of the chart, is an invariant of each smaller group.
:::

::: proof
An isometry is a similarity with the ratio $1$. By @prop:ipl-similarity-form a similarity has the form $x \mapsto kAx + b$ with $A$ orthogonal, so it is affine with $M = kA$. By @prop:pmap-affine-maps the affine maps are exactly the projective transformations that map $z = 0$ onto itself, and they act on the chart as $x \mapsto Mx + t$. The map $x \mapsto 2x$ is a similarity and not an isometry. The shear $(x, y) \mapsto (x + y, y)$ is affine, but it maps the two unit vectors $(1, 0)$ and $(0, 1)$ to vectors of the lengths $1$ and $\sqrt{2}$, so it is not a similarity. The projective map $[x : y : z] \mapsto [z : y : x]$ moves the line $z = 0$ to the line $x = 0$, so it is not affine. Last, if $f(g \cdot F) = f(F)$ for all $g$ of a group, then this holds for all $g$ of each subgroup.
:::

@fig:erl-hierarchy draws the chain. Going up, the group grows and the list of invariants shrinks. So a theorem proved with the tools of a larger group is also a theorem of each smaller one. A theorem of projective geometry, such as Pascal's theorem, holds in the affine plane and in the Euclidean plane. A theorem of Euclidean geometry need not be a theorem of affine geometry: it can speak of a property, such as a right angle, that an affine map does not keep.

::: figure fig:erl-hierarchy {fig=g2-erl-hierarchy width=0.9}
The chain of plane groups of @thm:erl-hierarchy, from the smallest at the bottom to the largest at the top, with the invariants that each group adds to the one above it. Each arrow is an inclusion of groups.
:::

## Moving a proof

The chain also helps inside one geometry. To prove an invariant property, we may first move the figure to a position where the proof is short.

::: proposition prop:erl-transfer (Proof on one figure of each orbit)
Let a group $G$ act on a set $\mathcal{F}$ of figures, and let $P$ be an invariant property of these figures. If $P$ holds for one figure of each orbit, then $P$ holds for all figures of $\mathcal{F}$. In particular, if $G$ acts transitively on $\mathcal{F}$, it is enough to prove $P$ for one figure.
:::

::: proof
Let $F$ lie in $\mathcal{F}$. Its orbit contains a figure $F_0$ for which $P$ holds, so $F = g \cdot F_0$ for some $g$. Since $P$ is invariant, $P(F) = P(g \cdot F_0) = P(F_0)$, which is true.
:::

The larger the group, the fewer the orbits, and the fewer the special cases to prove. So we choose the largest group that keeps the property.

::: example ex:erl-medians (The medians meet)
Let $\mathcal{F}$ be the set of the triangles of the plane, and let $P$ say that the three medians meet at one point and that this point divides each median in the ratio $2 : 1$. Affine maps keep lines, midpoints and ratios on a line (@prop:afg-ratio-kept), so $P$ is an invariant property of affine geometry. By @thm:afg-maps-basis the group $\mathrm{AGL}_2(\mathbb{R})$ acts transitively on triangles. So it is enough to prove $P$ for the equilateral triangle with the vertices $A = (1, 0)$, $B = (-\tfrac12, \tfrac{\sqrt 3}{2})$ and $C = (-\tfrac12, -\tfrac{\sqrt 3}{2})$. The midpoint of $BC$ is $(-\tfrac12, 0)$, so the median from $A$ is the segment of the $x$ axis from $(1, 0)$ to $(-\tfrac12, 0)$, and it passes through $0$ with the ratio $1 : \tfrac12 = 2 : 1$. The rotation by $2\pi/3$ about $0$ permutes $A$, $B$ and $C$ and maps the medians to each other, so all three pass through $0$ with the same ratio. @fig:erl-transfer shows the transfer.
:::

::: figure fig:erl-transfer {fig=g2-erl-transfer width=0.9}
Left: the equilateral triangle, whose medians meet at its centre and are its axes of symmetry. Right: its image under an affine map $f$. The medians go to medians, since $f$ keeps midpoints, so they still meet, at $f(0)$, in the ratio $2 : 1$.
:::

Chapter 5 proved the same result with barycentric coordinates (@prop:afg-centroid). Here the proof needs no computation at all, only the symmetry of one triangle. The same method fails for the altitudes, which also meet: an affine map does not map altitudes to altitudes, so the property is not affine, and we cannot reduce it to the equilateral triangle.

::: example ex:erl-pascal-circle (Pascal from a circle)
Pascal's theorem (@thm:pmap-pascal) speaks of six points on a conic and of the lines through them, so it is an invariant property of projective geometry. By @thm:pmap-conic-normal-form each conic is the image of each other conic under a projective transformation, which carries six points on one conic to six points on the other. So it is enough to prove Pascal's theorem for six points on one conic, for example the unit circle. On the circle we may use the tools of Euclidean geometry, such as inscribed angles, although the theorem does not speak of angles at all. This was the route of Pascal and of his readers, long before the projective group was defined.
:::

::: check chk:erl-hierarchy
1. Is "the point $M$ is the midpoint of $AB$" an invariant property of $\mathrm{PGL}_3(\mathbb{R})$ on figures of the chart?
2. Which group of the chain is the largest that keeps the property "the lines $\ell$ and $m$ are parallel"?
3. Why can we not prove that the angle bisectors of a triangle meet by moving the triangle to an equilateral one?
:::
