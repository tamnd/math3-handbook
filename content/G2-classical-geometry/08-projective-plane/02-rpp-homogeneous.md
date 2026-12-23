---
title: Homogeneous coordinates
---

The model of lines through the origin works for every vector space over every field. Let $F$ be a [[field]] and $V$ a [[vector-space]] over $F$ of finite [[dimension]].

::: definition def:rpp-projective-space (Projective space)
The **projective space** $\mathbf{P}(V)$ is the set of the subspaces of dimension $1$ of $V$. Its points are these subspaces. Its lines are the subspaces of dimension $2$, and a point lies on a line when it is contained in it. If $V$ has dimension $n + 1$, then $\mathbf{P}(V)$ has dimension $n$, and $\mathbf{P}^n(F)$ is $\mathbf{P}(F^{n+1})$.
:::

::: lean def:rpp-projective-space
:::

A point of $\mathbf{P}^2(F)$ is the set of the multiples $\lambda v$ of a nonzero vector $v = (x, y, z)$. We write it $[x : y : z]$. These are the homogeneous coordinates of A1 (@def:homogeneous-coordinates), now over any field. They are defined up to a common factor: $[x : y : z] = [\lambda x : \lambda y : \lambda z]$ for each $\lambda \ne 0$, and $[0 : 0 : 0]$ is not a point. The real projective plane $\mathbb{RP}^2$ is $\mathbf{P}^2(\mathbb{R})$, the model of @sec:rpp-perspective.

## Lines as points of the dual

A subspace of dimension $2$ of $F^3$ is the set of the solutions of one equation $ax + by + cz = 0$, with $(a, b, c) \ne 0$. Two equations give the same subspace exactly when one is a multiple of the other. So a line of $\mathbf{P}^2(F)$ also has homogeneous coordinates $[a : b : c]$, and the point $[x : y : z]$ lies on the line $[a : b : c]$ when
$$ax + by + cz = 0.$$
This condition is symmetric: the lines of $\mathbf{P}^2(F)$ form a second projective plane, the points of the dual of $F^3$. @sec:rpp-duality returns to this symmetry.

The cross product of A1 (@def:cross-product) is defined over each field by the same formula. Its rules in @prop:cross-rules are identities of polynomials, so they hold over each field. In particular $u \cdot (u \times v) = v \cdot (u \times v) = 0$, and $u \times v = 0$ exactly when $u$ and $v$ are linearly dependent. The second fact holds over each field. If $u \ne 0$, say $u_1 \ne 0$, and $u \times v = 0$, then $v = (v_1 / u_1) u$ by the three equations $u_i v_j = u_j v_i$.

::: theorem thm:rpp-join-meet (Join and meet) {lean="none: this library has not stated it yet"}
Let $P = [u]$ and $Q = [v]$ be distinct points of $\mathbf{P}^2(F)$. The line through $P$ and $Q$ is $[u \times v]$. In the same way, the common point of two distinct lines $[l]$ and $[m]$ is $[l \times m]$.
:::

::: proof
Since $P \ne Q$, the vectors $u$ and $v$ are linearly independent, so $u \times v \ne 0$. It is orthogonal to $u$ and to $v$, so the line $[u \times v]$ holds $P$ and $Q$. The subspace spanned by $u$ and $v$ has dimension $2$, so it is the only line through $P$ and $Q$. The second statement is the same computation with the roles exchanged: $[l \times m]$ lies on both lines, and two distinct subspaces of dimension $2$ of $F^3$ meet in a subspace of dimension $1$ exactly.
:::

::: example ex:rpp-join-meet (A join and a meet)
The line through $[1 : 0 : 1]$ and $[0 : 1 : 1]$ is $[1 : 0 : 1] \times [0 : 1 : 1] = [-1 : -1 : 1]$, the line $x + y = z$. In the chart $z = 1$ it is $x + y = 1$. The lines $y = 0$ and $y = z$, that is $[0 : 1 : 0]$ and $[0 : 1 : -1]$, meet at $[0 : 1 : 0] \times [0 : 1 : -1] = [-1 : 0 : 0] = [1 : 0 : 0]$. The two lines are parallel in the chart, and they meet at the point at infinity of the horizontal lines.
:::

::: theorem thm:rpp-collinear-det (Collinear points) {lean="none: this library has not stated it yet"}
Three points $[u]$, $[v]$, $[w]$ of $\mathbf{P}^2(F)$ lie on one line if and only if the [[determinant]] with the rows $u$, $v$, $w$ is $0$. Dually, three lines $[l]$, $[m]$, $[n]$ pass through one point if and only if the determinant with the rows $l$, $m$, $n$ is $0$.
:::

::: proof
The determinant is $0$ exactly when $u$, $v$, $w$ are linearly dependent, that is when they lie in a subspace of dimension $2$. Such a subspace is a line that holds the three points. The second statement is the first one for the dual plane.
:::

When $u$ and $v$ are independent, the determinant is the triple product $(u \times v) \cdot w$, as in @prop:triple-product. So the test says that $w$ lies on the line $u \times v$.

## Affine charts

The points $[x : y : z]$ with $z \ne 0$ have a unique representative with $z = 1$. They form a copy of $F^2$, and the others form the line $z = 0$.

::: definition def:rpp-affine-chart (Affine chart)
The **affine chart** $z \ne 0$ of $\mathbf{P}^2(F)$ is the map $F^2 \to \mathbf{P}^2(F)$, $(x, y) \mapsto [x : y : 1]$. Its image is the complement of the line $z = 0$, which is the line at infinity of the chart. The charts $x \ne 0$ and $y \ne 0$ are defined in the same way.
:::

::: lean def:rpp-affine-chart
:::

The chart maps the line $ax + by + c = 0$ of $F^2$ into the line $[a : b : c]$, which has one more point $[b : -a : 0]$ on the line at infinity. Parallel lines of $F^2$ have proportional $(a, b)$, so they share this point. So the plane $\mathbf{P}^2(F)$ is the extended plane of $F^2$ from @def:rpp-point-at-infinity. The three charts cover $\mathbf{P}^2(F)$, since a point has at least one nonzero coordinate, so no point of $\mathbf{P}^2(F)$ is special.

::: example ex:rpp-chart-change (A conic in two charts)
In the chart $z \ne 0$ the hyperbola $xy = 1$ has the homogeneous equation $xy = z^2$. It meets the line $z = 0$ where $xy = 0$, at $[1 : 0 : 0]$ and $[0 : 1 : 0]$. These are the points at infinity of its two asymptotes. In the chart $x \ne 0$, with $x = 1$, the same curve is $y = z^2$, a parabola through the point $(y, z) = (0, 0)$.
:::

::: check chk:rpp-homogeneous
1. Find the line through $[1 : 2 : 3]$ and $[1 : 1 : 1]$ of $\mathbf{P}^2(\mathbb{Q})$.
2. Do the points $[1 : 0 : 1]$, $[2 : 1 : 3]$ and $[0 : 1 : 1]$ lie on one line?
3. Find the point at infinity of the line $2x - 3y + 5 = 0$ in the chart $z \ne 0$.
:::
