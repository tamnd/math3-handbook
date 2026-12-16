---
title: Exercises
---

::: exercise exr:sph-new-york-madrid {level=1}
New York has the latitude $40.7128^\circ$ N and the longitude $74.0060^\circ$ W, and Madrid has $40.4168^\circ$ N and $3.7038^\circ$ W. Find their distance on a sphere of radius $6371$ km.
:::

::: exercise exr:sph-three-right {level=1}
A spherical triangle has three right angles. Find its sides and its area. What fraction of the sphere does it cover?
:::

::: exercise exr:sph-polar-octant {level=1}
Find the polar triangle of the octant triangle with the corners $e_1$, $e_2$, $e_3$. Check @prop:sph-polar-duality for it.
:::

::: exercise exr:sph-cosines-dot {level=2}
Prove that $\langle p \times q, r \times s \rangle = \langle p, r \rangle \langle q, s \rangle - \langle p, s \rangle \langle q, r \rangle$ for vectors of $\mathbb{R}^3$. Apply it to the normals $C \times A$ and $C \times B$, and prove @thm:sph-law-cosines again.
:::

::: exercise exr:sph-law-sines {level=2}
Let $ABC$ be a spherical triangle, and $\Delta$ the number in the proof of @thm:sph-law-sines. Show that $\Delta$ is the determinant of the matrix of the inner products of $A$, $B$, $C$. Deduce that $|\det(A, B, C)| = \sin a \sin b \sin C$.
:::

::: exercise exr:sph-small-cosines {level=2}
An equilateral spherical triangle has the side $a$ and the angle $A$. Show that $\cos A = \cos a / (1 + \cos a)$. Find the limit of $A$ as $a \to 0$, the side for which $A = \pi/2$, and the limit of $A$ as $a \to 2\pi/3$.
:::

::: exercise exr:sph-stereo-angles {level=2}
1. Let $C$ be a great circle that does not pass through $N$. Show that the image $s(C)$ meets the unit circle at two opposite points.
2. Find the image of the great circle $x_1 = x_3$.
3. Show that the images of a meridian and of a parallel of latitude meet at a right angle, as @thm:sph-stereographic-conformal predicts.
:::

::: exercise exr:sph-pentagon {level=2}
A regular spherical pentagon has five equal sides and five equal angles $\alpha$, and it lies in a hemisphere. Find its area when $\alpha = 2\pi/3$. Show that $\alpha > 3\pi/5$ for each regular spherical pentagon. Compare with the plane.
:::

::: exercise exr:sph-stereo-antipode {level=2}
Prove the two formulas of the last part of @sec:sph-stereographic: $s(-x) = -1/\overline{s(x)}$, and the reflection in the equator becomes $z \mapsto 1/\bar{z}$. Show that the map $z \mapsto -1/\bar{z}$ has no fixed point, and explain this with the sphere.
:::

::: exercise exr:sph-fix-three {level=3}
1. Prove that an isometry of the sphere that fixes three points not on one great circle is the identity.
2. Let $x$ and $y$ be points of $S^2$ with $y \ne \pm x$. Prove that an isometry that fixes $x$ and $y$ is the identity or the reflection in the great circle through $x$ and $y$. Use that $A(p \times q) = \det(A) \, (Ap \times Aq)$ for $A \in \mathrm{O}(3)$.
:::

::: exercise exr:sph-twelve-pentagons {level=3}
The sphere is covered by $F$ congruent regular spherical pentagons that meet along their sides, with three pentagons at each vertex. Prove that $F = 12$ in two ways: with @thm:sph-girard, and with @thm:sph-legendre-euler. Which polyhedron gives such a cover?
:::

::: exercise exr:sph-angle-sum-range {level=3}
Prove that the angle sum of each spherical triangle lies in the open interval $(\pi, 3\pi)$. Use equilateral triangles to show that each value in this interval occurs.
:::

::: exercise exr:sph-two-reflections {level=3}
Two great circles meet at $u$ and $-u$ at the angle $\theta$. Prove that the product of the reflections in them is a rotation about the axis through $u$ by the angle $2\theta$. Deduce that each rotation of the sphere is a product of two reflections.
:::

::: exercise exr:sph-solve-sas {level=3 compute=true}
Write a program that solves a spherical triangle from two sides $b$, $c$ and the angle $A$ between them. It returns $a$, $B$, $C$ and the area. Solve the triangle with $b = 60^\circ$, $c = 80^\circ$ and $A = 50^\circ$. Why is the law of sines a poor way to find $B$ and $C$ here?
:::

::: exercise exr:sph-girard-invention {level=4 source=girard1629}
Albert Girard stated his theorem in 1629 as a proportion. The area of a spherical triangle is to the area of the hemisphere as the excess of its angle sum over two right angles is to four right angles.

1. Show that this proportion is @thm:sph-girard.
2. State and prove the same proportion for a convex spherical polygon with $n$ sides that lies in a hemisphere.
3. Use it to find the area of the spherical square with the corners $(\pm 1, \pm 1, 1)/\sqrt{3}$.
:::

::: exercise exr:sph-legendre-euler {level=4 source=legendre1794}
Legendre's proof of @thm:sph-legendre-euler projects the polyhedron from a point $O$ inside it.

1. Show that the proof works for each polyhedron with a point $O$ such that each ray from $O$ meets the boundary exactly once, and no face lies in a plane through $O$.
2. A picture frame is the polyhedron formed by a square with a square hole, made thick. Show that it has $V = 16$, $E = 32$ and $F = 16$ when each face is a quadrilateral. Which step of the proof fails?
:::

::: exercise exr:sph-euler-trig {level=4 source=euler1782}
Leonhard Euler derived the formulas of spherical trigonometry from a few first principles in 1782. Let $ABC$ be a spherical triangle with $C = \pi/2$, and with sides less than $\pi/2$. Prove the formulas for right triangles:
$$\cos c = \cos a \cos b, \quad \sin a = \sin c \sin A, \quad \tan b = \tan c \cos A, \quad \tan a = \sin b \tan A.$$
Then find the other formulas of each type by exchanging $a$ with $b$ and $A$ with $B$.
:::

## Talk about it

- On the sphere the angle sum of a triangle measures its area. What would an angle sum less than $\pi$ suggest? Compare with Chapter 10.
- Which maps of the Earth show great circles as straight lines? Which show rhumb lines as straight lines? Can one map do both?
