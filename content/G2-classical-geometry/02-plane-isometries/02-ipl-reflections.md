---
title: Reflections generate
---

Let $\ell$ be a line, $P$ a point of $\ell$ and $\mathbf{n}$ a unit vector perpendicular to $\ell$. The number $(x - P) \cdot \mathbf{n}$ is the signed distance of the point $x$ from $\ell$. It does not depend on the choice of $P$ on $\ell$.

::: definition def:ipl-reflection (Reflection)
The **reflection of the plane** in the line $\ell$ is the map
$$\sigma_\ell(x) = x - 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n}.$$
We call $\ell$ its [mirror]{.idx}.
:::

::: lean def:ipl-reflection
:::

The point $\sigma_\ell(x)$ is on the other side of $\ell$, at the same distance, on the perpendicular from $x$ to $\ell$. For the $x$-axis, with $P = O$ and $\mathbf{n} = (0, 1)$, the reflection is $(x, y) \mapsto (x, -y)$.

::: proposition prop:ipl-reflection-facts (Facts on reflections)
Let $\ell$ be a line.

1. $\sigma_\ell$ is an isometry, and its fixed points are the points of $\ell$.
2. $\sigma_\ell \sigma_\ell$ is the identity, so $\sigma_\ell$ is a bijection and its own inverse.
3. If $P \ne Q$ and $m$ is the perpendicular bisector of $PQ$, then $\sigma_m$ swaps $P$ and $Q$.
:::

::: proof
(1) For two points $x$ and $y$, $\sigma_\ell(x) - \sigma_\ell(y) = u - 2 (u \cdot \mathbf{n}) \mathbf{n}$ with $u = x - y$. This is the Householder reflection of A1 applied to $u$, and
$$\lVert u - 2 (u \cdot \mathbf{n}) \mathbf{n} \rVert^2 = \lVert u \rVert^2 - 4 (u \cdot \mathbf{n})^2 + 4 (u \cdot \mathbf{n})^2 = \lVert u \rVert^2.$$
The point $x$ is fixed exactly when $(x - P) \cdot \mathbf{n} = 0$, that is, when $x$ is on $\ell$.

(2) The point $y = \sigma_\ell(x)$ has $(y - P) \cdot \mathbf{n} = -(x - P) \cdot \mathbf{n}$, so $\sigma_\ell(y) = y + 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n} = x$.

(3) Take the midpoint $M$ of $PQ$ for the point of $m$, and $\mathbf{n} = (Q - P) / \lVert Q - P \rVert$. Then $(P - M) \cdot \mathbf{n} = -\lVert Q - P \rVert / 2$, so $\sigma_m(P) = P + (Q - P) = Q$. By (2), $\sigma_m(Q) = P$.
:::

::: lean prop:ipl-reflection-facts
:::

The reflections are the building blocks of all isometries. We write a product of maps from right to left: $\sigma_m \sigma_\ell$ applies $\sigma_\ell$ first.

::: theorem thm:ipl-three-reflections (Three reflections theorem) {lean="none: the proof is long and is left to a later pass"}
Each isometry of the plane is a product of at most three reflections. In particular, each isometry is a bijection, and its inverse is an isometry.
:::

::: proof
Let $f$ be an isometry, and fix three points $A$, $B$, $C$ that are not on one line. We build reflections $r_1$, $r_2$, $r_3$, each of them possibly the identity, such that $g = r_3 r_2 r_1 f$ fixes $A$, $B$ and $C$.

Step 1. If $f(A) = A$, let $r_1 = \mathrm{id}$. Otherwise let $r_1$ be the reflection in the perpendicular bisector of $f(A)$ and $A$. In both cases $g_1 = r_1 f$ fixes $A$, by @prop:ipl-reflection-facts (3).

Step 2. If $g_1(B) = B$, let $r_2 = \mathrm{id}$. Otherwise let $r_2$ be the reflection in the perpendicular bisector $m$ of $g_1(B)$ and $B$. Since $g_1$ fixes $A$, $|A g_1(B)| = |AB|$, so $A$ lies on $m$ by @lem:ipl-bisector. Then $g_2 = r_2 g_1$ fixes $A$ and $B$.

Step 3. If $g_2(C) = C$, let $r_3 = \mathrm{id}$. Otherwise let $r_3$ be the reflection in the perpendicular bisector $n$ of $g_2(C)$ and $C$. Since $g_2$ fixes $A$ and $B$, both lie on $n$, so $r_3$ fixes them. Then $g = r_3 g_2$ fixes $A$, $B$ and $C$.

By @thm:ipl-three-point, $g$ is the identity. Multiply $r_3 r_2 r_1 f = \mathrm{id}$ on the left by $r_3$, then $r_2$, then $r_1$, and use $r_i r_i = \mathrm{id}$. This gives $f = r_1 r_2 r_3$. A product of bijections is a bijection, and $f^{-1} = r_3 r_2 r_1$ is an isometry.
:::

@fig:ipl-three-reflections follows the proof for a triangle $ABC$ and a congruent triangle $A'B'C'$ with the opposite orientation. There is an isometry with $A \mapsto A'$, $B \mapsto B'$ and $C \mapsto C'$, by the same three steps run from $ABC$ to $A'B'C'$.

::: figure fig:ipl-three-reflections {fig=g2-ipl-three-reflections width=1}
Three reflections move the triangle $ABC$ onto the congruent triangle $A'B'C'$. The first mirror $m_1$ is the perpendicular bisector of $AA'$. The second mirror $m_2$ passes through $A'$ and moves the image of $B$ to $B'$. The third mirror $m_3$ is the line $A'B'$, and it moves the image of $C$ to $C'$.
:::

::: corollary cor:ipl-triangles (Congruent triangles) {lean="none: the proof needs the three reflections theorem, which this library has not stated yet"}
Let $ABC$ and $A'B'C'$ be triangles with $|AB| = |A'B'|$, $|BC| = |B'C'|$ and $|CA| = |C'A'|$. Then there is exactly one isometry $f$ with $f(A) = A'$, $f(B) = B'$ and $f(C) = C'$.
:::

::: proof
Run the steps of the proof of @thm:ipl-three-reflections with $A'$, $B'$, $C'$ in place of $f(A)$, $f(B)$, $f(C)$. Step 2 needs $|A'B'| = |AB|$, and step 3 needs that $C$ and the moved point $C'$ have the same distances from $A$ and from $B$. The data give both. The product of the reflections maps $A'$, $B'$, $C'$ to $A$, $B$, $C$, and its inverse is $f$. It is the only one by @thm:ipl-three-point.
:::

So the SSS test of school geometry, and of Chapter 1, has a second meaning. Two triangles with equal sides are congruent in the sense that an isometry maps one onto the other.

::: check chk:ipl-reflections
1. Write the reflection in the line $y = 1$ as a formula $(x, y) \mapsto (\ldots, \ldots)$.
2. Find the mirror of the reflection that maps $(0, 0)$ to $(2, 2)$.
3. In the proof of @thm:ipl-three-reflections, why does the second mirror pass through $A$?
:::
