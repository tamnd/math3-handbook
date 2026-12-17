---
title: Geometry as a group
---

Each chapter of this volume fixed a set of points and a group of maps of it. The theorems then spoke only of the properties that the maps keep: lengths in Chapter 2, ratios on a line in Chapter 5, the cross ratio in Chapter 9. Klein turned this habit into a definition.

::: definition def:erl-klein-geometry (Klein geometry)
A **Klein geometry** is a pair $(X, G)$ of a set $X$ and a group $G$ that acts on $X$ (@def:act-action) transitively (@def:act-fixed-points). The elements of $X$ are its points, and a figure is a subset of $X$. Two figures $F$ and $F'$ are congruent when $F' = g \cdot F$ for some $g$ in $G$.
:::

Since $G$ is a group, congruence is an equivalence relation: the identity gives $F = 1 \cdot F$, the inverse turns $F' = g \cdot F$ around, and products chain two congruences. The classes are the orbits of $G$ on the set of figures. We ask that $G$ moves each point to each point, so that no point is special. A geometry with a special point, such as the plane with the rotations about $0$, is a smaller geometry inside a homogeneous one.

::: definition def:erl-invariant (Invariant)
Let $(X, G)$ be a Klein geometry, and let $\mathcal{F}$ be a set of figures, or of lists of points, such that $g \cdot F$ lies in $\mathcal{F}$ for each $F$ in $\mathcal{F}$ and $g$ in $G$. An **invariant** on $\mathcal{F}$ is a map $f$ from $\mathcal{F}$ to some set with $f(g \cdot F) = f(F)$ for all $g$ and $F$. It is a **complete invariant** when $f(F) = f(F')$ implies that $F$ and $F'$ are congruent. A property of figures is invariant when the map to $\{\text{true}, \text{false}\}$ that it defines is an invariant.
:::

A complete invariant classifies the figures: it is constant on each orbit and takes different values on different orbits. A theorem of the geometry is a statement about invariant properties.

::: example ex:erl-triangles (Triangles in four geometries)
Let $\mathcal{F}$ be the set of the triples $(A, B, C)$ of points of the plane that do not lie on a line.

1. For $\mathrm{E}(2)$, the three side lengths form a complete invariant, by @cor:ipl-triangles.
2. For the similarities of @def:ipl-similarity, the three angles form a complete invariant: a similarity with the ratio $|A'B'| / |AB|$ maps $ABC$ to a triangle with the sides of $A'B'C'$ when the angles agree.
3. For the affine group $\mathrm{AGL}_2(\mathbb{R})$ each two triangles are congruent, by @thm:afg-maps-basis. Only the constant maps are invariants on $\mathcal{F}$.
4. For $\mathrm{PGL}_3(\mathbb{R})$ acting on $\mathbb{RP}^2$, even each two lists of four points with no three on a line are congruent, by @thm:pmap-frame.
:::

The larger the group, the fewer the invariants. The table collects the geometries of this volume. Each group acts transitively on its set: for the sphere this is @thm:sph-isometries, and for $\mathbf{H}^2$ it is @lem:hyb-transitive.

| Geometry | Points $X$ | Group $G$ | Some invariants |
| --- | --- | --- | --- |
| Euclidean | $\mathbb{R}^2$ | $\mathrm{E}(2)$ | distance, angle, area |
| similarity | $\mathbb{R}^2$ | $\mathrm{Sim}(2)$ | angle, ratio of two distances |
| affine | $\mathbb{R}^2$ | $\mathrm{AGL}_2(\mathbb{R})$ | parallelism, ratio on a line, ratio of two areas |
| projective | $\mathbb{RP}^2$ | $\mathrm{PGL}_3(\mathbb{R})$ | incidence, cross ratio |
| spherical | $S^2$ | $\mathrm{O}(3)$ | spherical distance, angle, area |
| elliptic | $\mathbb{RP}^2$ | $\mathrm{O}(3) / \{\pm I\}$ | elliptic distance, angle |
| hyperbolic | $\mathbf{H}^2$ | $\mathrm{O}^+(2,1)$ | hyperbolic distance, angle, area |

Here $\mathrm{Sim}(2)$ is the group of the similarities of the plane. An invariant can also tell geometries apart. In each of the three metric planes the angle sum of a triangle is an invariant, since isometries keep angles. In $\mathrm{E}^2$ it is $\pi$ for each triangle, on $S^2$ it is more than $\pi$ (@thm:sph-girard), and in $\mathbf{H}^2$ it is less than $\pi$ (@thm:hyb-angle-sum). @fig:erl-three-geometries shows the three cases.

::: figure fig:erl-three-geometries {fig=g2-erl-three-geometries width=1.0}
Three triangles with the side lengths $1$, $1$ and $1.2$. Left: on the unit sphere the angle sum is $3.70 > \pi$. Middle: in the plane it is $\pi$. Right: in $\mathbf{H}^2$, drawn in the Klein model of @sec:erl-cayley-klein, it is $2.72 < \pi$.
:::

Klein stated the program in 1872, for his entry to the faculty at Erlangen [@klein1872], and it is known as the **Erlangen program**. In the words of this chapter, his problem reads: given a set and a group acting on it, study the properties of the figures that the group keeps. He also proposed to compare two geometries by comparing their groups. The next two sections follow this plan: @sec:erl-hierarchy compares groups that contain each other, and @sec:erl-homogeneous rebuilds the set $X$ from the group.

::: check chk:erl-program
1. Is the length of a segment an invariant of the similarity geometry? Is the midpoint of a segment kept by affine maps?
2. Are a circle and an ellipse congruent in affine geometry? In Euclidean geometry?
3. Name an invariant that shows that no isometry of $S^2$ maps a triangle with the angles $\pi/2$, $\pi/2$, $\pi/2$ to a triangle with smaller angles.
:::
