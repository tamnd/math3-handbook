---
title: Desargues and Pappus
---

Two theorems about points and lines hold in each plane $\mathbf{P}^2(F)$ but not in each projective plane. They say which planes come from fields.

Two triangles $ABC$ and $A'B'C'$ are in perspective from a point $O$ when the three lines $AA'$, $BB'$, $CC'$ pass through $O$. They are in perspective from a line when the three points
$$P = AB \cap A'B', \quad Q = AC \cap A'C', \quad R = BC \cap B'C'$$
lie on one line. Here $AB \cap A'B'$ is the common point of the two lines. A triangle is three points that are not collinear.

## Desargues's theorem

::: theorem thm:rpp-desargues (Desargues's theorem) {lean="none: the proof is long and is left to a later pass"}
Let $ABC$ and $A'B'C'$ be triangles in $\mathbf{P}^2(F)$ that are in perspective from a point $O$. Assume that the lines $AA'$, $BB'$, $CC'$ are distinct, and that $O$ differs from the six vertices. Then the triangles are in perspective from a line.
:::

::: proof
First, $AB \ne A'B'$, since otherwise $A$, $A'$, $B$, $B'$ lie on one line, and then $AA' = BB'$. So $P$ is well defined, and so are $Q$ and $R$.

Let $o$ be a vector for $O$, and $a$, $a'$ vectors for $A$, $A'$. The point $A'$ lies on the line $OA$ and differs from $O$ and $A$, so $a' = \lambda a + \mu o$ with $\lambda, \mu \ne 0$. We replace $a$ by $(\lambda / \mu) a$ and $a'$ by $a' / \mu$. These vectors give the same points, and now $a' = a + o$. In the same way we choose $b$, $b'$, $c$, $c'$ with $b' = b + o$ and $c' = c + o$.

Then $a - b = a' - b'$. This vector lies in the span of $a$ and $b$, which is the line $AB$, and in the span of $a'$ and $b'$, which is the line $A'B'$. It is not $0$, since $A \ne B$. So $P = [a - b]$, and in the same way $Q = [a - c]$ and $R = [b - c]$. Now
$$(a - c) - (a - b) = b - c,$$
so the three vectors are linearly dependent, and $P$, $Q$, $R$ lie on one line by @thm:rpp-collinear-det.
:::

@fig:rpp-desargues shows the ten points and ten lines of the configuration. Each of the ten points lies on three of the lines, and each line holds three of the points.

::: figure fig:rpp-desargues {fig=g2-rpp-desargues width=0.6}
Desargues's theorem. The triangles $ABC$ and $A'B'C'$ are in perspective from $O$. The pairs of corresponding sides meet at $P$, $Q$ and $R$, and these points lie on one line, drawn in colour.
:::

The theorem has a second proof that uses only incidence, one dimension up. The projective space $\mathbf{P}^3(F)$ has as points the subspaces of dimension $1$ of $F^4$, as lines those of dimension $2$, and as planes those of dimension $3$.

::: proposition prop:rpp-desargues-space (Desargues in space) {lean="none: the proof is long and is left to a later pass"}
Let $ABC$ and $A'B'C'$ be triangles in $\mathbf{P}^3(F)$ that are in perspective from a point $O$, under the conditions of @thm:rpp-desargues. If the planes $\pi$ of $ABC$ and $\pi'$ of $A'B'C'$ are distinct, the triangles are in perspective from a line, the line $\pi \cap \pi'$.
:::

::: proof
The lines $AA'$ and $BB'$ meet at $O$, so they span a plane, and $A$, $B$, $A'$, $B'$ lie in it. Two distinct lines in a plane meet, so $AB$ and $A'B'$ meet at a point $P$. This point lies on $AB$, so in $\pi$, and on $A'B'$, so in $\pi'$. In the same way $Q$ and $R$ lie in $\pi \cap \pi'$. Two distinct subspaces of dimension $3$ of $F^4$ meet in a subspace of dimension $3 + 3 - 4 = 2$, which is a line.
:::

To prove the planar theorem this way, lift one triangle out of the plane, apply the proposition, and project back. This is @exr:rpp-desargues-lift. The dual of Desargues's theorem is its converse.

::: corollary cor:rpp-dual-desargues (Converse of Desargues's theorem) {lean="none: the proof needs the theorem of Desargues, which this library has not stated yet"}
In $\mathbf{P}^2(F)$, if two triangles are in perspective from a line, they are in perspective from a point, under the dual conditions.
:::

::: proof
A triangle is three lines that do not pass through one point, together with their three common points. So the dual of a triangle is a triangle. The dual of "in perspective from a point" is "in perspective from a line", and the other way round. So the converse is the dual of @thm:rpp-desargues. The dual of $\mathbf{P}^2(F)$ is isomorphic to $\mathbf{P}^2(F)$, as @sec:rpp-duality shows, so the dual theorem holds in $\mathbf{P}^2(F)$.
:::

::: definition def:rpp-desarguesian (Desarguesian plane)
A projective plane is a **Desarguesian plane** if the statement of @thm:rpp-desargues holds in it for each pair of triangles.
:::

::: lean def:rpp-desarguesian
:::

We call the statement of @thm:rpp-desargues **Desargues's theorem** also when we ask whether it holds in another plane. The Moulton plane of @ex:rpp-moulton-plane shows that it does not follow from the axioms.

::: theorem thm:rpp-moulton (The Moulton plane is not Desarguesian) {lean="none: the statement uses the Moulton plane, which this library has not defined yet"}
The extended Moulton plane is a projective plane in which Desargues's theorem fails. So it is not isomorphic to $\mathbf{P}^2(F)$ for any field $F$.
:::

We do not give the proof that the Moulton plane is an affine plane [@moulton1902]. @fig:rpp-moulton shows a failed configuration, and @exr:rpp-moulton-fails checks one with exact numbers. Above the $x$-axis the lines of the Moulton plane are the usual lines, so a configuration there cannot fail. The same holds below the axis, where all lines are parts of usual lines too. So a failure needs points of the configuration on both sides of the axis, with $P$, $Q$ and $R$ counted.

::: figure fig:rpp-moulton {fig=g2-rpp-moulton width=0.85}
A failed Desargues configuration in the Moulton plane. The triangles are in perspective from $O$. The sides of negative slope bend at the $x$-axis. The Moulton line through $P$ and $Q$, drawn dashed, misses $R$.
:::

## Pappus's theorem

The second theorem has two lines with three points on each, and joins them crosswise, as in @fig:rpp-pappus.

::: theorem thm:rpp-pappus (Pappus's theorem) {lean="none: the proof is long and is left to a later pass"}
Let $\ell \ne m$ be lines of $\mathbf{P}^2(F)$ that meet at $O$. Let $A_1$, $A_2$, $A_3$ be distinct points of $\ell$, and $B_1$, $B_2$, $B_3$ distinct points of $m$, all different from $O$. For $i \ne j$ let $C_{ij}$ be the common point of $A_i B_j$ and $A_j B_i$. Then $C_{12}$, $C_{13}$, $C_{23}$ lie on one line.
:::

::: proof
The vectors $a_1$, $b_1$, $o$ for $A_1$, $B_1$, $O$ are linearly independent, since $B_1$ is not on the line $OA_1 = \ell$. We use coordinates for this basis. Then $\ell$ is the line $y = 0$ and $m$ is the line $x = 0$. Each point of $\ell$ other than $O$ is $A_i = [1 : 0 : s_i]$, and each point of $m$ other than $O$ is $B_j = [0 : 1 : t_j]$. The $s_i$ are distinct, and so are the $t_j$.

The line $A_i B_j$ is $z = s_i x + t_j y$, since both points satisfy this equation. For $i \ne j$ let
$$c_{ij} = (t_i - t_j,\ s_i - s_j,\ s_i t_i - s_j t_j).$$
It is not $0$, since $s_i \ne s_j$. It lies on $A_i B_j$, since
$$s_i (t_i - t_j) + t_j (s_i - s_j) = s_i t_i - s_j t_j,$$
and on $A_j B_i$ by the same computation with $i$ and $j$ exchanged. The two lines are distinct, so $C_{ij} = [c_{ij}]$. Now $c_{23} = c_{13} - c_{12}$, so the three vectors are linearly dependent, and the points lie on one line.
:::

::: figure fig:rpp-pappus {fig=g2-rpp-pappus width=0.8}
Pappus's theorem. The points $A_1$, $A_2$, $A_3$ lie on one line and $B_1$, $B_2$, $B_3$ on another. The segments $A_i B_j$ and $A_j B_i$ cross at three points, and these lie on one line, drawn in colour.
:::

The computation used $s_i t_j = t_j s_i$, in the middle of the displayed identity. We call the statement of @thm:rpp-pappus **Pappus's theorem** also in other planes.

::: definition def:rpp-pappian (Pappian plane)
A projective plane is Pappian if the statement of @thm:rpp-pappus holds in it for all lines $\ell \ne m$ and all such points.
:::

::: lean def:rpp-pappian
:::

::: theorem thm:rpp-hessenberg (Hessenberg's theorem) {lean="none: the proof is long and is left to a later pass"}
Each Pappian projective plane is Desarguesian.
:::

Gerhard Hessenberg proved this in 1905 with incidence only [@hessenberg1905]. We do not give the proof. The converse fails, and the reason is in the coordinates.

## Coordinates that do not commute

The construction of $\mathbf{P}^2(F)$ needs less than a field. A division ring is a ring in which $1 \ne 0$ and each nonzero element has an inverse, while the product need not commute. The quaternions are the expressions $a + bi + cj + dk$ with real $a$, $b$, $c$, $d$, multiplied by the rules
$$i^2 = j^2 = k^2 = -1, \quad ij = k = -ji, \quad jk = i = -kj, \quad ki = j = -ik.$$
They form a division ring in which $ij \ne ji$.

For a division ring $D$, the plane $\mathbf{P}^2(D)$ has as points the sets $\{ v\lambda : \lambda \in D \}$ for the nonzero columns $v$ of $D^3$, with the scalar on the right. Its lines are the sets of points $[x : y : z]$ with $ax + by + cz = 0$, for a nonzero row $(a, b, c)$, with the coefficients on the left. Linear algebra works over $D$ as over a field if the scalars always stay on one side, and P1 to P3 hold. We accept this. The proof of @thm:rpp-desargues never exchanges two factors, so $\mathbf{P}^2(D)$ is Desarguesian. In the chart $z = 1$ the lines are $x = k$ and $y = mx + k$, with $m$ on the left of $x$.

::: theorem thm:rpp-pappus-commutative (Pappus and commutativity) {lean="none: the proof is long and is left to a later pass"}
Let $D$ be a division ring. Pappus's theorem holds in $\mathbf{P}^2(D)$ if and only if $D$ is commutative.
:::

::: proof
If $D$ is commutative, it is a field, and @thm:rpp-pappus applies. Now let $a, c \in D$ with $ac \ne ca$. Then $a$ and $c$ are not $0$ or $1$, and $a \ne c$. In the chart $z = 1$ take the line $\ell$ as the $x$-axis and $m$ as the $y$-axis, with
$$A_1 = (1, 0),\ A_2 = (a, 0),\ A_3 = (c, 0), \qquad B_1 = (0, 1),\ B_2 = (0, a^{-1}),\ B_3 = (0, c^{-1}).$$
For $p, q \ne 0$ the line through $(p, 0)$ and $(0, q)$ is $y = -qp^{-1}x + q$. Its slope is $-qp^{-1}$, and it passes through the point $[1 : -qp^{-1} : 0]$ of the line $z = 0$.

The lines $A_1 B_2$ and $A_2 B_1$ both have the slope $-a^{-1}$, so $C_{12} = [1 : -a^{-1} : 0]$. In the same way $C_{13} = [1 : -c^{-1} : 0]$. These are two distinct points of the line $z = 0$, so the line through them is $z = 0$. The lines $A_2 B_3$ and $A_3 B_2$ have the slopes $-c^{-1}a^{-1} = -(ac)^{-1}$ and $-a^{-1}c^{-1} = -(ca)^{-1}$. They differ, so the two lines meet in the chart, and $C_{23}$ is not on $z = 0$. Pappus's theorem fails.
:::

Over the quaternions take $a = i$ and $c = j$. So $\mathbf{P}^2$ of the quaternions is a Desarguesian plane that is not Pappian.

::: remark rem:rpp-coordinatization (Planes from division rings)
More is true. Each Desarguesian plane is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$ [@hilbert1902]. So by @thm:rpp-hessenberg and @thm:rpp-pappus-commutative, the Pappian planes are the planes $\mathbf{P}^2(F)$ over fields. Joseph Wedderburn proved in 1905 that each finite division ring is commutative [@wedderburn1905]. So in a finite plane Desargues's theorem implies Pappus's theorem, and the finite Desarguesian planes are the planes $\mathbf{P}^2(\mathbb{F}_q)$.
:::

::: check chk:rpp-desargues-pappus
1. How many points and lines does the configuration of Desargues's theorem have, counting $O$ and the line $PQR$?
2. In the proof of @thm:rpp-desargues, let $o = (0, 0, 1)$, $a = (1, 0, 1)$ and $b = (0, 1, 1)$. Find the point $P$.
3. In $\mathbf{P}^2$ of the quaternions, find the slopes of the lines $A_2 B_3$ and $A_3 B_2$ of the proof of @thm:rpp-pappus-commutative for $a = i$ and $c = j$.
:::
