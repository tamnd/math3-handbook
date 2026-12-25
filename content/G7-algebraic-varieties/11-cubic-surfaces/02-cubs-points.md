---
title: Lines through a point
---

## Plane sections

::: definition def:cubs-surface (Cubic surface)
A **cubic surface** is a variety $S = V(F) \subset \mathbb{P}^3$ with a form $F \ne 0$ of degree $3$ in four variables. It is a *smooth cubic surface* if $F$ is a smooth form, that is, if $F$ and its four partial derivatives have no common zero in $\mathbb{P}^3$.
:::

::: lean def:cubs-surface
:::

By @prop:tspc-smooth-form the variety $S$ is then smooth of dimension $2$, and $I(S) = (F)$. So the tangent plane $\mathbb{T}_pS$ at a point $p = [a]$ of $S$ has the equation $\sum_j \frac{\partial F}{\partial x_j}(a) \, x_j = 0$. The plane $x^3 = 0$ shows that it is better to ask for a smooth form and not only for a smooth variety.

To find lines on $S$ we cut $S$ with planes. Let $H$ be a plane. We choose coordinates $x, y, z, w$ such that $H$ is $w = 0$. Then $F_H(x, y, z) = F(x, y, z, 0)$ is $0$ or a form of degree $3$ on $H = \mathbb{P}^2$, and $S \cap H$ is its zero set. We call $F_H$ the *section* of $S$ by $H$.

::: proposition prop:cubs-plane-sections (Plane sections) {lean="none: Mathlib has no smooth cubic surfaces with their tangent planes and no factorization of plane cubics, so the plane sections have no statement there"}
Let $S = V(F)$ be a smooth cubic surface and $H$ a plane.

1. $F_H \ne 0$, and $F_H$ has no multiple factor.
2. $S \cap H$ is an irreducible cubic curve, or an irreducible conic and a line, or the union of three different lines.
3. A point $p \in S \cap H$ is a singular point of $F_H$ exactly when $H = \mathbb{T}_pS$.
4. $S$ is irreducible.
:::

::: proof
*Part 1.* We have $F = wQ + F_H(x, y, z)$ with a form $Q$ of degree $2$ in $x, y, z, w$. Suppose that $F_H = g^2h$ with linear forms $g \ne 0$ and $h$ in $x, y, z$. This covers all cases against the claim, also $F_H = 0$ with $h = 0$. The set $w = g = 0$ is a line. So it has a point $p$ with $Q(p) = 0$ (@prop:pvar-line-hypersurface). All derivatives of the products $wQ$ and $g^2h$ are sums of terms with a factor $w$, $g$ or $Q$. So $F$ and its derivatives are $0$ at $p$. This is a contradiction.

*Part 2* follows. The factors of $F_H$ have degree $3$, or $2$ and $1$, or $1$, $1$ and $1$, and they are not proportional to each other.

*Part 3.* The point $p$ is singular on $F_H$ exactly when the derivatives of $F$ by $x$, $y$, $z$ are $0$ at $p$. This means that the equation of $\mathbb{T}_pS$ is a multiple of $w$.

*Part 4.* If $S$ is reducible, then $F$ has a proper factor, and one factor is linear. The section by the plane of this factor is $0$, against part 1.
:::

## At most three lines

::: proposition prop:cubs-three-lines (Lines through a point) {lean="none: Mathlib has no tangent planes of a cubic surface with the lines through a point, so this statement is not there"}
Let $p$ be a point of a smooth cubic surface $S = V(F)$.

1. All lines through $p$ that lie in $S$ lie in the tangent plane $H = \mathbb{T}_pS$.
2. There are at most three of them.
3. There are exactly three if and only if $p$ is a point of multiplicity $3$ on $F_H$. Then $S \cap H$ is the union of the three lines.
:::

::: proof
Let $p = [a]$. If the line through $p$ and $[v]$ lies in $S$, then $F(a + tv) = 0$ for all $t$. The coefficient of $t$ in this polynomial is $\sum_j \frac{\partial F}{\partial x_j}(a) \, v_j$. So $[v] \in \mathbb{T}_pS$, and this is part 1. The lines are then contained in $S \cap H$, and each of them gives a linear factor of $F_H \ne 0$. So there are at most three. @exr:cubs-three-lines asks for part 3.
:::

All cases occur (@fig:cubs-point). Most points of $S$ lie on no line of $S$, since we shall see that $S$ has only finitely many lines.

::: figure fig:cubs-point {fig=g7-cubs-point width=0.95}
The section of a smooth cubic surface by the tangent plane at a point $p$ that lies on one, two or three lines of the surface. With one line there is also a conic through $p$. With two lines, the third line of the plane does not contain $p$.
:::

Three lines through one point are an exception, and the points where this happens have a name.

::: definition def:cubs-eckardt (Eckardt point)
A point $p$ of a smooth cubic surface $S$ is an **Eckardt point** of $S$ if three lines of $S$ pass through $p$.
:::

::: lean def:cubs-eckardt
:::

::: example ex:cubs-eckardt-fermat (Eckardt points of the Fermat surface)
Let $\operatorname{char} k \ne 3$ and let $S$ be the Fermat surface @eq:cubs-fermat. At $p = [1 : -\omega : 0 : 0]$ with $\omega^3 = 1$ the derivatives are $3$, $3\omega^2$, $0$, $0$. So the tangent plane is $x + \omega^2y = 0$. In this plane $x^3 = -y^3$, and the section is $z^3 + w^3$. It is a product of three linear forms that are $0$ at $p$. So $p$ is an Eckardt point, and the lines are $x + \omega^2y = z + \omega'w = 0$. There are $6$ pairs of variables and $3$ cube roots. So the surface has at least $18$ Eckardt points. @sec:cubs-real shows that there are no others if the characteristic is not $2$, and that characteristic $2$ is different.
:::

::: check chk:cubs-points
1. The surface $xyz = w^3$ contains the point $p = [0 : 0 : 1 : 0]$. Is $p$ a smooth point? Which lines of the surface pass through $p$?
2. The section of a smooth cubic surface by a plane $H$ consists of three lines that do not pass through one point. At which points of $S$ is $H$ the tangent plane?
3. Why can infinitely many points of a smooth cubic surface not have the same tangent plane?
:::
