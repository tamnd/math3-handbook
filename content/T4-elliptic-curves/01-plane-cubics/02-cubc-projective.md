---
title: The projective plane over a field
---

To find the third point of the vertical line $x = 3$ on $y^2 = x^3 - 2$ we add points at infinity to the plane, one for each direction of lines. The construction works over every field.

## Lines through the origin

A1 described a point $(x, y)$ by the homogeneous coordinates $(x, y, 1)$, up to a factor (@def:homogeneous-coordinates). The new idea is to take all lines through the origin of $K^3$ as points, including those in the plane $z = 0$.

::: definition def:cubc-projective-plane (Projective plane)
Let $K$ be a field. The **projective plane over a field** $K$ is the set $\mathbb{P}^2(K)$ of the subspaces of dimension 1 of $K^3$. The subspace spanned by a nonzero vector $(x, y, z)$ is written $[x : y : z]$, and $x$, $y$, $z$ are its homogeneous coordinates. A line of $\mathbb{P}^2(K)$ is the set of the points contained in a subspace of dimension 2 of $K^3$, that is the set of $[x : y : z]$ with $aX + bY + cZ = 0$ for some $(a, b, c) \neq (0, 0, 0)$.
:::

So $[x : y : z] = [\lambda x : \lambda y : \lambda z]$ for $\lambda \neq 0$, and $[0 : 0 : 0]$ is not a point. The projective line $\mathbb{P}^1(K)$ is the set of the subspaces of dimension 1 of $K^2$, with points $[s : t]$.

Two distinct points $[p]$ and $[q]$ span a subspace of dimension 2, so they lie on exactly one line, with the points $[sp + tq]$ for $[s : t] \in \mathbb{P}^1(K)$. Two distinct subspaces of dimension 2 of $K^3$ meet in dimension $2 + 2 - 3 = 1$, so two distinct lines meet in exactly one point.

## The affine plane and the line at infinity

A point $[x : y : z]$ with $z \neq 0$ equals $[x/z : y/z : 1]$. So $K^2 \to \mathbb{P}^2(K) , \qquad (x, y) \mapsto [x : y : 1]$ is a bijection onto the points with $z \neq 0$, the affine chart, which we identify with $K^2$. The other points form the line $Z = 0$, the line at infinity, and its points $[x : y : 0]$ are the points at infinity (@fig:cubc-chart).

::: figure fig:cubc-chart {fig=t4-cubc-chart width=0.8}
A slice of $\mathbb{R}^3$ by the plane $y = 0$. Each line through the origin is a point of the projective plane. A line that is not horizontal meets the chart $z = 1$ in one point, such as $[1 : 0 : 2] = (1/2, 0)$ and $[-3 : 0 : 2] = (-3/2, 0)$. The horizontal line $z = 0$ meets the chart nowhere: it is the point $[1 : 0 : 0]$ at infinity. The unit circle meets each line in two opposite points.
:::

The affine line $ax + by + c = 0$ becomes $aX + bY + cZ = 0$, with the one point at infinity $[b : -a : 0]$. It depends only on the direction of the line, so parallel lines meet at infinity. The vertical lines all pass through $[0 : 1 : 0]$.

## Finite planes

Each point has exactly one representative $[x : y : 1]$, $[x : 1 : 0]$ or $[1 : 0 : 0]$: divide by the last nonzero coordinate.

::: proposition prop:cubc-fp-plane (The plane over the field with two elements)
The projective plane $\mathbb{P}^2(\mathbb{F}_2)$ has seven points and seven lines. Each line has three points, and each point lies on three lines.
:::

::: proof
The only nonzero scalar is 1, so the points are the $2^3 - 1 = 7$ nonzero vectors, and the lines the seven nonzero $(a, b, c)$. A line is a plane, with $2^2 - 1 = 3$ nonzero vectors. The lines through $[p]$ are the nonzero $(a, b, c)$ in the plane $ap_1 + bp_2 + cp_3 = 0$, three of them.
:::

The line through $[p]$ and $[q]$ has the points $[p]$, $[q]$ and $[p + q]$ (@fig:cubc-fano). Over $\mathbb{F}_q$ the plane has $q^2 + q + 1$ points (@exr:cubc-pq-count).

::: figure fig:cubc-fano {fig=t4-cubc-fano width=0.6}
The seven points and seven lines of $\mathbb{P}^2(\mathbb{F}_2)$. Six lines are drawn straight. The seventh, $X + Y + Z = 0$, is the circle through $[1 : 1 : 0]$, $[0 : 1 : 1]$ and $[1 : 0 : 1]$. The line at infinity $Z = 0$ carries $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[1 : 1 : 0]$.
:::

## Homogeneous polynomials and curves

::: definition def:cubc-projective-curve (Projective plane curve)
A **homogeneous polynomial** of degree $d$ in $K[X, Y, Z]$ is a nonzero sum of monomials $cX^iY^jZ^k$ with $i + j + k = d$. A **projective plane curve** $C$ of degree $d \geq 1$ over $K$ is given by a homogeneous polynomial $F$ of degree $d$, taken up to a nonzero factor in $K$. For a field $L$ that contains $K$, the points of $C$ over $L$ are
$$ C(L) = \{ [x : y : z] \in \mathbb{P}^2(L) : F(x, y, z) = 0 \} . $$
A curve of degree 1 is a line, a curve of degree 2 is a conic, and a curve of degree 3 is a **plane cubic**.
:::

The condition $F(x, y, z) = 0$ does not depend on the coordinates, since $F(\lambda x, \lambda y, \lambda z) = \lambda^d F(x, y, z)$. We write $C : F = 0$.

An affine equation $f(x, y) = 0$ of degree $d$ gives the homogeneous polynomial $F(X, Y, Z) = Z^d f(X/Z, Y/Z)$, and conversely $f(x, y) = F(x, y, 1)$. The points at infinity of $C$ are the $[x : y : 0]$ with $F(x, y, 0) = 0$.

::: example ex:cubc-weierstrass-infinity (The point at infinity of a Weierstrass cubic)
The curve $y^2 = x^3 + ax + b$ has the homogeneous form $Y^2Z = X^3 + aXZ^2 + bZ^3$. At $Z = 0$ it says $X^3 = 0$, so the only point at infinity is $[0 : 1 : 0]$, which we call $O$. It lies on every vertical line, so $x = 3$ meets $y^2 = x^3 - 2$ at $(3, \pm 5)$ and $O$.
:::

The same holds for every equation $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$.

## Points over a finite field

::: algorithm alg:cubc-proj (The points of a curve over a prime field)
1. given a homogeneous polynomial $F$ and a prime $p$
2. list the points of $\mathbb{P}^2(\mathbb{F}_p)$: $[x : y : 1]$ for $x, y \in \mathbb{F}_p$, then $[x : 1 : 0]$ for $x \in \mathbb{F}_p$, then $[1 : 0 : 0]$
3. for each point $[x : y : z]$ in the list
4. | if $F(x, y, z) = 0$ in $\mathbb{F}_p$, output $[x : y : z]$
:::

The function `CurvePoints` of the package `examples/T4/cubic` does this.

::: example ex:cubc-f5-points (Six points over the field with five elements)
Over $\mathbb{F}_5$ the squares are $0$, $1$ and $4$, and $x^3 + 1$ takes the values $1, 2, 4, 3, 0$ at $x = 0, \ldots, 4$. So $y^2 = x^3 + 1$ has the points $(0, 1)$, $(0, 4)$, $(2, 2)$, $(2, 3)$, $(4, 0)$ and $O$, as the test of the package finds.
:::

::: check chk:cubc-projective
1. Which of $[2 : 4 : 6]$, $[1 : 2 : 3]$, $[-1 : -2 : 3]$ and $[1/3 : 2/3 : 1]$ are the same point of $\mathbb{P}^2(\mathbb{Q})$?
2. Find the point at infinity of the line $2x - 3y + 1 = 0$, and the point where the lines $x - y = 0$ and $x - y + 1 = 0$ meet.
3. Write the homogeneous form of $y^2 = x^3 - x$, and find its points at infinity.
:::
