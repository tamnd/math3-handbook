---
title: Isometries
---

In this chapter the plane is $\mathbb{R}^2$. Its points are pairs $P = (p_1, p_2)$, and we add them and multiply them by numbers as vectors. The distance of two points is $|PQ| = \lVert Q - P \rVert$, where $\lVert x \rVert = \sqrt{x \cdot x}$ is the length that comes from the [[dot-product]]. We write $O$ for the origin $(0, 0)$.

::: definition def:ipl-isometry (Isometry)
An **isometry of the plane** is a map $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ such that $|f(P) f(Q)| = |PQ|$ for all points $P$ and $Q$.
:::

::: lean def:ipl-isometry
:::

The [translation]{.idx} by a vector $\mathbf{v}$ is the map $\tau_{\mathbf{v}}(x) = x + \mathbf{v}$. It is an isometry, since $\tau_{\mathbf{v}}(Q) - \tau_{\mathbf{v}}(P) = Q - P$. The [rotation]{.idx} about the origin by the angle $\theta$ is $x \mapsto R_\theta x$, with
$$R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
The rotation about a point $P$ by $\theta$ is $\rho_{P, \theta}(x) = P + R_\theta (x - P)$. It is an isometry, because $R_\theta$ is an orthogonal matrix and so keeps lengths. The reflections in lines come in @sec:ipl-reflections. The composite $g f$ of two isometries, the map $x \mapsto g(f(x))$, is an isometry. The definition does not ask for a bijection; we prove in @thm:ipl-three-reflections that each isometry is one.

The first tool is the equality case of the triangle inequality. For three points $A$, $B$, $C$ we have $|AC| \le |AB| + |BC|$. Equality holds exactly when $B$ lies on the segment $AC$, that is, $B = A + t(C - A)$ with $0 \le t \le 1$. This follows from the case of equality in the Cauchy-Schwarz inequality, applied to $B - A$ and $C - B$.

::: lemma lem:ipl-lines-to-lines (Isometries keep lines)
Let $f$ be an isometry of the plane.

1. If $B$ lies on the segment $AC$, then $f(B)$ lies on the segment $f(A) f(C)$, and $f$ maps the midpoint of $AC$ to the midpoint of $f(A) f(C)$.
2. Three points are on one line exactly when their images are on one line.
3. $f$ maps each line into a line.
:::

::: proof
(1) The equation $|AB| + |BC| = |AC|$ says that $B$ is on the segment $AC$, and $f$ keeps all three distances. The midpoint $M$ is the point of the segment with $|AM| = |MC|$, and $f$ keeps this too.

(2) Three points are on one line exactly when one of them lies on the segment of the other two. By (1) and the same argument for the converse, this holds for $A$, $B$, $C$ exactly when it holds for their images.

(3) Let $\ell$ be the line through $A$ and $B$, with $A \ne B$. Then $f(A) \ne f(B)$, since $|f(A) f(B)| = |AB| > 0$. By (2) each point of $\ell$ goes to the line through $f(A)$ and $f(B)$.
:::

::: lean lem:ipl-lines-to-lines
:::

The second tool is the perpendicular bisector.

::: lemma lem:ipl-bisector (The perpendicular bisector)
Let $P \ne Q$. The points $X$ with $|XP| = |XQ|$ form a line: the line through the midpoint of $PQ$ that is perpendicular to $PQ$.
:::

::: proof
The equation $\lVert X - P \rVert^2 = \lVert X - Q \rVert^2$ expands to $2 X \cdot (Q - P) = \lVert Q \rVert^2 - \lVert P \rVert^2$. Since $Q - P \ne 0$, this is the equation of a line with normal vector $Q - P$. The midpoint $(P + Q)/2$ satisfies it.
:::

::: lean lem:ipl-bisector
:::

This line is the [perpendicular bisector]{.idx} of $PQ$. Now we show that the images of three points fix an isometry.

::: theorem thm:ipl-three-point (Three points fix an isometry)
Let $A$, $B$, $C$ be three points that are not on one line.

1. An isometry that fixes $A$, $B$ and $C$ is the identity.
2. Two isometries $f$ and $g$ with $f(A) = g(A)$, $f(B) = g(B)$ and $f(C) = g(C)$ are equal.
:::

::: proof
We prove (2); part (1) is the case $g = \mathrm{id}$. Let $X$ be a point, and suppose that $f(X) \ne g(X)$. The distances from $f(X)$ to $f(A)$, $f(B)$, $f(C)$ are $|XA|$, $|XB|$, $|XC|$, and so are the distances from $g(X)$ to $g(A) = f(A)$, $g(B) = f(B)$, $g(C) = f(C)$. So each of the points $f(A)$, $f(B)$, $f(C)$ has the same distance from $f(X)$ and from $g(X)$. By @lem:ipl-bisector they all lie on the perpendicular bisector of $f(X)$ and $g(X)$. This contradicts @lem:ipl-lines-to-lines (2), since $A$, $B$, $C$ are not on one line.
:::

::: lean thm:ipl-three-point
:::

@fig:ipl-three-point shows the argument. The image of a fourth point $X$ lies on three circles, with centres $f(A)$, $f(B)$, $f(C)$. Two circles meet in at most two points, mirror images in the line of the centres, and the third circle picks one of them.

::: figure fig:ipl-three-point {fig=g2-ipl-three-point width=0.55}
The images $A'$, $B'$, $C'$ of three points fix the image $X'$ of a fourth point $X$. The circles with centres $A'$ and $B'$ and radii $|AX|$ and $|BX|$ meet at $X'$ and at its mirror image $X''$ in the line $A'B'$. The circle with centre $C'$ and radius $|CX|$ passes through $X'$ only.
:::

So an isometry is known when we know the images of three points that are not on one line. Two points are not enough. The identity and the reflection in the $x$-axis both fix $(0, 0)$ and $(1, 0)$, and they differ.

::: check chk:ipl-isometries
1. Is the map $(x, y) \mapsto (x, 2y)$ an isometry? Which part of @lem:ipl-lines-to-lines does it satisfy?
2. An isometry $f$ fixes the points $(0, 0)$, $(1, 0)$ and $(0, 1)$. What is $f(3, 5)$?
3. Find the perpendicular bisector of $P = (1, 1)$ and $Q = (3, 5)$ as an equation $ax + by = c$.
:::
