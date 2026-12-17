---
title: Homogeneous spaces
---

In a Klein geometry the group is the main object, and the set of points can be rebuilt from it. A point is known by the subgroup that fixes it.

::: definition def:erl-homogeneous-space (Homogeneous space)
A **homogeneous space** of a group $G$ is a set $X$ with a transitive action of $G$. For a subgroup $H$ of $G$, the group acts on the set $G / H$ of the left cosets of $H$ by $g \cdot (g' H) = (g g') H$.
:::

So a Klein geometry is a homogeneous space with a name for its figures. The next theorem says that each homogeneous space is a set of cosets.

::: theorem thm:erl-homogeneous (A homogeneous space is a set of cosets)
Let $G$ act transitively on $X$, let $x$ lie in $X$, and let $H = G_x$ be its stabilizer (@def:act-stabilizer).

1. The map $\varphi : G / H \to X$, $\varphi(g H) = g \cdot x$, is a bijection, and $\varphi(g' \cdot g H) = g' \cdot \varphi(g H)$ for all $g$ and $g'$.
2. For each $g$ in $G$, the stabilizer of $g \cdot x$ is $g H g^{-1}$.
3. For each subgroup $K$ of $G$, the action of $G$ on $G / K$ is transitive, and the stabilizer of the coset $K$ is $K$.
:::

::: proof
1. By @thm:act-orbit-stabilizer, $\varphi$ is well defined and is a bijection onto the orbit of $x$, which is $X$ since the action is transitive. Further $\varphi(g' g H) = (g' g) \cdot x = g' \cdot (g \cdot x)$.
2. An element $k$ fixes $g \cdot x$ exactly when $g^{-1} k g$ fixes $x$, that is, when $k$ lies in $g H g^{-1}$.
3. The coset $g K$ is $g \cdot K$, so the orbit of $K$ is all of $G / K$. Further $g K = K$ exactly when $g$ lies in $K$.
:::

By part 2 the stabilizers of all points are conjugate, so one subgroup $H$ describes them all. Part 3 says that each pair of a group and a subgroup gives a homogeneous space. For the three metric planes of this volume we take the base point $o$: the origin of $\mathbb{R}^2$, and the point $e_3 = (0, 0, 1)$ of $S^2$ and of $\mathbf{H}^2$.

::: example ex:erl-three-quotients (Three planes as quotients)
1. By @prop:ipl-semidirect, the stabilizer of $0$ in $\mathrm{E}(2)$ is $\mathrm{O}(2)$, so $\mathrm{E}^2 = \mathrm{E}(2) / \mathrm{O}(2)$.
2. A matrix $A$ of $\mathrm{O}(3)$ with $A e_3 = e_3$ keeps the plane $e_3^{\perp}$, so it is $\operatorname{diag}(Q, 1)$ with $Q$ in $\mathrm{O}(2)$. With @thm:sph-isometries, $S^2 = \mathrm{O}(3) / \mathrm{O}(2)$.
3. By @lem:hyb-transitive, $\mathbf{H}^2 = \mathrm{O}^+(2,1) / \mathrm{O}(2)$, with the same block matrices $\operatorname{diag}(Q, 1)$.
:::

The three stabilizers are the same group $\mathrm{O}(2)$, acting in the same way on the directions at the base point. Near its base point an observer cannot tell the three planes apart by the motions that fix the point. The difference lies in the motions that move it: translations of the plane commute, but rotations of the sphere about two axes do not. @fig:erl-homogeneous shows the stabilizer at work.

::: figure fig:erl-homogeneous {fig=g2-erl-homogeneous width=1.0}
The stabilizer $\mathrm{O}(2)$ of the base point $o$ in $\mathrm{E}^2$, on $S^2$ and in $\mathbf{H}^2$ (drawn in the Klein model). It moves a point $y$ along the circle of the points at the distance $d(o, y) = 0.8$ from $o$, and it fixes no other point than $o$.
:::

## Invariants of pairs and of four points

A metric geometry has its distance as an invariant of pairs. The next result says that the distance is all that two points know of each other. In the projective plane pairs have no invariant at all, and the first invariant appears for four points on a line.

::: proposition prop:erl-invariants-pairs (Invariants of pairs and of four points)
1. In each of the geometries $\mathrm{E}^2$, $S^2$ and $\mathbf{H}^2$, two pairs of points $(x, y)$ and $(x', y')$ are congruent exactly when $d(x, y) = d(x', y')$.
2. In $\mathbb{RP}^2$ with $\mathrm{PGL}_3(\mathbb{R})$, each two pairs of distinct points are congruent. Two lists $(A, B, C, D)$ and $(A', B', C', D')$ of four distinct points, each on one line, are congruent exactly when $(A, B; C, D) = (A', B'; C', D')$.
:::

::: proof
1. Isometries keep distances, so congruent pairs have the same distance. Conversely let $d(x, y) = d(x', y') = r$. By transitivity, move $x$ and $x'$ to the base point $o$, and call the images of $y$ and $y'$ again $y$ and $y'$. The points at the distance $r$ from $o$ form the circle $|u| = r$ in $\mathrm{E}^2$, the circle $x_3 = \cos r$ on $S^2$, and the circle $x_3 = \cosh r$ on $\mathbf{H}^2$. In each case the stabilizer $\operatorname{diag}(Q, 1)$ rotates the first two coordinates, so it acts transitively on this circle and maps $y$ to $y'$.
2. A pair of distinct points $P$, $Q$ extends to a frame $P, Q, R, S$ (@def:pmap-frame), and so does $P', Q'$. By @thm:pmap-frame a projective map sends the first frame to the second. For four points on a line, a projective map keeps the cross ratio (@thm:pmap-cross-ratio-invariant). Conversely let the cross ratios agree. Choose vectors with $A = [a]$, $B = [b]$, $C = [a + b]$, which is possible since $C$ lies on $AB$ and differs from $A$ and $B$, and in the same way $a'$, $b'$ for the second list. Choose $e$ outside the span of $a$ and $b$, and $e'$ outside the span of $a'$ and $b'$. The linear map with $a \mapsto a'$, $b \mapsto b'$, $e \mapsto e'$ gives a projective map $f$ with $f(A) = A'$, $f(B) = B'$ and $f(C) = C'$. Then $(A', B'; C', f(D)) = (A, B; C, D) = (A', B'; C', D')$. By @lem:pmap-cross-ratio-coordinates, the cross ratio $(c - a)(d - b) / ((c - b)(d - a))$ is a fraction of the form $(\alpha d + \beta) / (\gamma d + \delta)$ in $d$, which takes each value at most once. So $f(D) = D'$.
:::

So the cross ratio plays in projective geometry the part that the distance plays in metric geometry. The next section turns this remark into a construction: a distance made from a cross ratio.

::: check chk:erl-homogeneous
1. What is the stabilizer of the point $(1, 2)$ in $\mathrm{E}(2)$? Write it as $g\,\mathrm{O}(2)\,g^{-1}$.
2. In $\mathrm{E}^2$, are two triangles with equal side lengths congruent? Is a pair of points with the distance $5$ congruent to a pair with the distance $3$?
3. Why does part 2 of @prop:erl-invariants-pairs need $C \ne A$ and $C \ne B$?
:::
