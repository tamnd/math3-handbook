---
title: Spherical trigonometry
---

A triangle on the sphere has three sides and three angles. Astronomers needed the laws that join them to compute the positions of stars. We prove them with the dot product and the cross product.

## Triangles and their angles

::: definition def:sph-triangle (Spherical triangle)
A **spherical triangle** $ABC$ is given by three points $A$, $B$, $C$ of $S^2$ that do not lie on one great circle. Its sides are the arcs $BC$, $CA$, $AB$, with the lengths
$$a = d(B, C), \quad b = d(C, A), \quad c = d(A, B).$$
Its angle at $C$ is the angle between the tangent vectors at $C$ of the arcs $CA$ and $CB$. We write $A$, $B$, $C$ also for the angles.
:::

::: lean def:sph-triangle
:::

The corners are linearly independent, so no two of them are equal or antipodal, and all sides and angles lie in $(0, \pi)$.

The tangent vector at $C$ of the arc $CA$ is the unit vector $t_A$ in the direction of $A - \langle A, C \rangle C$. As in @sec:sph-great-circles,
$$A = \cos b \, C + \sin b \, t_A, \qquad B = \cos a \, C + \sin a \, t_B,$$
where $t_B$ is the tangent vector of the arc $CB$, and $\cos C = \langle t_A, t_B \rangle$. The map $v \mapsto C \times v$ turns the plane orthogonal to $C$ by a right angle, and it maps $t_A$ to a multiple of $C \times A$. So the angle at $C$ is also the angle between the normals $C \times A$ and $C \times B$ of the planes of the two sides.

::: theorem thm:sph-law-cosines (Law of cosines)
In a spherical triangle,
$$\cos c = \cos a \cos b + \sin a \sin b \cos C.$$
:::

::: proof
Take the inner product of the two formulas for $A$ and $B$ above. Since $t_A$ and $t_B$ are orthogonal to $C$,
$$\cos c = \langle A, B \rangle = \cos a \cos b + \sin a \sin b \, \langle t_A, t_B \rangle = \cos a \cos b + \sin a \sin b \cos C.$$
:::

::: lean thm:sph-law-cosines
:::

The law of cosines gives the third side from two sides and the angle between them, and it gives each angle from the three sides.

## The polar triangle

The poles of the sides of a triangle form a second triangle, shown in @fig:sph-polar.

::: definition def:sph-polar-triangle (Polar triangle)
Let $ABC$ be a spherical triangle. Let $A'$ be the unit vector orthogonal to $B$ and $C$ with $\langle A', A \rangle > 0$, and define $B'$ and $C'$ in the same way. The triangle $A'B'C'$ is the **polar triangle** of $ABC$.
:::

::: lean def:sph-polar-triangle
:::

So $A'$ is the pole of the great circle $BC$ on the same side as $A$. If $\det(A, B, C) > 0$, then $A' = (B \times C)/|B \times C|$, and $B'$ and $C'$ follow by a cyclic shift of the letters.

::: figure fig:sph-polar {fig=g2-sph-polar width=0.5}
A triangle $ABC$ and its polar triangle $A'B'C'$. The corner $A'$ is the pole of the side $BC$ on the side of $A$. The figure program checks that the sides of $A'B'C'$ are $\pi - A$, $\pi - B$ and $\pi - C$.
:::

::: proposition prop:sph-polar-duality (Polar duality) {lean="none: this library has not stated it yet"}
Let $A'B'C'$ be the polar triangle of $ABC$, with the sides $a'$, $b'$, $c'$ and the angles $A'$, $B'$, $C'$.

1. $A'B'C'$ is a spherical triangle, and its polar triangle is $ABC$.
2. The sides of each triangle are $\pi$ minus the angles of the other:
$$a' = \pi - A, \quad b' = \pi - B, \quad c' = \pi - C, \qquad a = \pi - A', \quad b = \pi - B', \quad c = \pi - C'.$$
:::

::: proof
(1) Let $M$ be the matrix with the rows $A'$, $B'$, $C'$, and $N$ the matrix with the columns $A$, $B$, $C$. The product $MN$ has the entries $\langle A', A \rangle$, $\langle B', B \rangle$, $\langle C', C \rangle$ on the diagonal, all positive, and $0$ elsewhere. So $M$ is invertible, and $A'$, $B'$, $C'$ are linearly independent. Also $A \perp B', C'$ and $\langle A, A' \rangle > 0$, so $A$ is the first corner of the polar of $A'B'C'$.

(2) Let $t_B$ and $t_C$ be the tangent vectors at $A$ of the arcs $AB$ and $AC$, in the plane $P$ orthogonal to $A$. The point $B'$ is orthogonal to $A$ and $C$, so it lies in $P$ and is orthogonal to $t_C$. From $B = \cos c \, A + \sin c \, t_B$ we get $\langle B', t_B \rangle > 0$. In the same way $C' \in P$, $C' \perp t_B$ and $\langle C', t_C \rangle > 0$.

Take coordinates in $P$ with $t_B = (1, 0)$ and $t_C = (\cos A, \sin A)$. The unit vectors orthogonal to $t_C$ are $\pm(\sin A, -\cos A)$, and the condition $\langle B', t_B \rangle > 0$ gives $B' = (\sin A, -\cos A)$. In the same way $C' = (0, 1)$. So $\cos a' = \langle B', C' \rangle = -\cos A$, and $a' = \pi - A$. The other two sides follow in the same way. By (1), the polar of $A'B'C'$ is $ABC$, so the same argument applied to $A'B'C'$ gives $a = \pi - A'$, $b = \pi - B'$ and $c = \pi - C'$.
:::

The polar triangle turns statements about sides into statements about angles.

::: theorem thm:sph-dual-law-cosines (Dual law of cosines) {lean="none: the proof needs polar duality, which this library has not stated yet"}
In a spherical triangle,
$$\cos C = -\cos A \cos B + \sin A \sin B \cos c.$$
:::

::: proof
Apply @thm:sph-law-cosines to the polar triangle: $\cos c' = \cos a' \cos b' + \sin a' \sin b' \cos C'$. By @prop:sph-polar-duality, $c' = \pi - C$, $a' = \pi - A$, $b' = \pi - B$ and $C' = \pi - c$. Since $\cos(\pi - x) = -\cos x$ and $\sin(\pi - x) = \sin x$, this is $-\cos C = \cos A \cos B - \sin A \sin B \cos c$.
:::

The dual law gives each side from the three angles, so on the sphere the angles fix the size of a triangle (@cor:sph-no-similar).

## The law of sines

::: theorem thm:sph-law-sines (Law of sines) {lean="none: this library has not stated it yet"}
In a spherical triangle,
$$\frac{\sin A}{\sin a} = \frac{\sin B}{\sin b} = \frac{\sin C}{\sin c}.$$
:::

::: proof
By @thm:sph-law-cosines, $\sin a \sin b \cos C = \cos c - \cos a \cos b$. So
$$\sin^2 a \sin^2 b \sin^2 C = (1 - \cos^2 a)(1 - \cos^2 b) - (\cos c - \cos a \cos b)^2 = \Delta,$$
where
$$\Delta = 1 - \cos^2 a - \cos^2 b - \cos^2 c + 2 \cos a \cos b \cos c.$$
Then $\sin^2 C / \sin^2 c = \Delta / (\sin^2 a \sin^2 b \sin^2 c)$. The right side does not change when we permute $a$, $b$, $c$, so the three quotients $\sin^2 A / \sin^2 a$, $\sin^2 B / \sin^2 b$, $\sin^2 C / \sin^2 c$ are equal. All the sines are positive, so we can take square roots.
:::

The number $\Delta$ is the determinant of the matrix of the inner products of $A$, $B$, $C$, so $\Delta = \det(A, B, C)^2$ (@exr:sph-law-sines).

## Small triangles

A small part of the sphere looks flat, and the plane law is the limit of the spherical law.

::: proposition prop:sph-small-triangles (Small triangles) {lean="none: this library has not stated it yet"}
On the sphere of radius $R$, let a triangle have the side lengths $a$, $b$, $c$ and the angle $C$ opposite $c$. For fixed $a$, $b$ and $C$,
$$c^2 = a^2 + b^2 - 2ab \cos C + O(1/R^2) \quad \text{as } R \to \infty.$$
:::

::: proof
On the unit sphere the sides are $a/R$, $b/R$, $c/R$, so @thm:sph-law-cosines gives
$$\cos \frac{c}{R} = \cos \frac{a}{R} \cos \frac{b}{R} + \sin \frac{a}{R} \sin \frac{b}{R} \cos C.$$
By the triangle inequality, $c \le a + b$, so $c$ stays bounded. Use $\cos x = 1 - x^2/2 + O(x^4)$ and $\sin x = x + O(x^3)$ for small $x$. The left side is $1 - c^2/(2R^2) + O(R^{-4})$, and the right side is $1 - (a^2 + b^2)/(2R^2) + ab \cos C / R^2 + O(R^{-4})$. Subtract $1$ and multiply by $-2R^2$.
:::

::: check chk:sph-trigonometry
1. An equilateral spherical triangle has the side $a = \pi/3$. Find $\cos A$ with the law of cosines.
2. The polar triangle of a triangle has the angles $\pi/2$, $\pi/2$, $\pi/3$. What are the sides of the triangle?
3. A spherical triangle has the angles $A = B = \pi/2$. Use the dual law of cosines to find the sides $a$ and $b$.
:::
