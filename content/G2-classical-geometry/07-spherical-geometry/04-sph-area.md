---
title: Area
---

The area of a spherical triangle depends only on its angles. We take three facts about area from calculus:

- the whole sphere has the area $4\pi$, as Archimedes proved [@heath1897];
- area is additive: if two regions meet only along arcs, the area of their union is the sum of their areas, and an arc has the area $0$;
- an isometry keeps area.

From additivity, a region inside another one has a smaller or equal area.

## Lunes

Two great circles through a point $x$ also meet at $-x$, and they cut the sphere into four lunes, as in @fig:sph-lune.

::: definition def:sph-lune (Lune)
A **lune** is the region between two half great circles from a point $x$ to its antipode $-x$. Its angle is the angle $\theta$ between the two half circles at $x$, with $0 < \theta < 2\pi$.
:::

::: lean def:sph-lune
:::

::: figure fig:sph-lune {fig=g2-sph-lune width=0.38}
A lune with the angle $\theta$ between the north pole $N$ and the south pole $-N$. Its area is $2\theta$.
:::

::: proposition prop:sph-lune-area (The area of a lune) {lean="none: the proof needs the area measure on the sphere, and it is long"}
A lune with the angle $\theta$ has the area $2\theta$.
:::

::: proof
Rotations move each lune to each other lune with the same angle, so its area is a function $f(\theta)$ of its angle.

Two lunes with the angles $\theta$ and $\varphi$ placed side by side form a lune with the angle $\theta + \varphi$, so $f(\theta + \varphi) = f(\theta) + f(\varphi)$ when $\theta + \varphi < 2\pi$. The lunes with the angle $2\pi/n$ between $n$ meridians, at the angles $2\pi k/n$, cover the sphere and meet along arcs, so $n f(2\pi/n) = 4\pi$. Additivity then gives $f(2\pi k/n) = 4\pi k/n$ for $0 < k < n$.

The function $f$ increases, because a lune contains each lune with a smaller angle that has the same vertex and one common side. For each $\theta$ and each $n$, choose $k$ with $2\pi k/n \le \theta < 2\pi (k + 1)/n$. Then $4\pi k/n \le f(\theta) \le 4\pi(k + 1)/n$. Both bounds are within $4\pi/n$ of $2\theta$, and $n$ is arbitrary, so $f(\theta) = 2\theta$.
:::

## Girard's theorem

A spherical triangle $ABC$ bounds the region $T$ of the points that lie on the same side of each side line as the opposite corner. With the polar triangle of @def:sph-polar-triangle,
$$T = \{ x \in S^2 : \langle x, A' \rangle \ge 0, \ \langle x, B' \rangle \ge 0, \ \langle x, C' \rangle \ge 0 \}.$$
The area of the triangle is the area of $T$.

::: definition def:sph-excess (Spherical excess)
The **spherical excess** of a triangle with the angles $A$, $B$, $C$ is $A + B + C - \pi$.
:::

::: lean def:sph-excess
:::

::: theorem thm:sph-girard (Girard's theorem) {lean="none: the proof needs the area of a lune, which this library has not stated yet"}
The area of a spherical triangle is its spherical excess:
$$\operatorname{area}(T) = A + B + C - \pi.$$
:::

This statement is **Girard's theorem**. @fig:sph-girard shows the proof.

::: proof
The three great circles of the sides cut the sphere into eight triangles. Each point $x$ that lies on none of the circles gives the three signs of $\langle x, A' \rangle$, $\langle x, B' \rangle$, $\langle x, C' \rangle$, and each region has one pattern of signs. The triangle $T$ has the pattern $(+, +, +)$. Let $T_A$, $T_B$, $T_C$ be the regions with the patterns $(-, +, +)$, $(+, -, +)$, $(+, +, -)$. The antipodal map changes all three signs, so the other four regions are $-T$, $-T_A$, $-T_B$, $-T_C$.

The region where $\langle x, B' \rangle \ge 0$ and $\langle x, C' \rangle \ge 0$ is the lune at $A$ between the half circles through $B$ and through $C$, with the angle $A$. It is the union of $T$ and $T_A$. By @prop:sph-lune-area and its analogues at $B$ and $C$,
$$\operatorname{area}(T) + \operatorname{area}(T_A) = 2A, \quad \operatorname{area}(T) + \operatorname{area}(T_B) = 2B, \quad \operatorname{area}(T) + \operatorname{area}(T_C) = 2C.$$
The eight regions cover the sphere, and the antipodal map is an isometry, so
$$2 \bigl( \operatorname{area}(T) + \operatorname{area}(T_A) + \operatorname{area}(T_B) + \operatorname{area}(T_C) \bigr) = 4\pi.$$
Add the three equations of the lunes, and use the last equation: $2 \operatorname{area}(T) + 2\pi = 2(A + B + C)$.
:::

::: figure fig:sph-girard {fig=g2-sph-girard width=0.5}
The three great circles of the sides of a triangle $T$ cut the sphere into $T$, the three neighbours $T_A$, $T_B$, $T_C$, and the antipodes of these four. The lune at $A$, shaded light, is the union of $T$ and $T_A$.
:::

Each spherical triangle has the angle sum greater than $\pi$, since its area is positive, and a small triangle has an angle sum close to $\pi$. On a sphere of radius $R$ the area is $R^2(A + B + C - \pi)$.

## No similar triangles

::: corollary cor:sph-no-similar (Equal angles give congruent triangles) {lean="none: the proof needs the dual law of cosines, which this library has not stated yet"}
If two spherical triangles $ABC$ and $A_1 B_1 C_1$ have equal angles at the corresponding corners, then an isometry of the sphere maps $A$, $B$, $C$ to $A_1$, $B_1$, $C_1$.
:::

::: proof
By @thm:sph-dual-law-cosines, $\cos a = (\cos A + \cos B \cos C)/(\sin B \sin C)$, and the same holds for $b$ and $c$. So the two triangles have equal sides. Let $N$ and $N_1$ be the matrices with the columns $A, B, C$ and $A_1, B_1, C_1$. The matrix $N^{\mathsf{T}} N$ has the entries $1$ on the diagonal and the cosines of the sides elsewhere, so $N^{\mathsf{T}} N = N_1^{\mathsf{T}} N_1$. Let $Q = N_1 N^{-1}$. Then
$$Q^{\mathsf{T}} Q = N^{-\mathsf{T}} N_1^{\mathsf{T}} N_1 N^{-1} = N^{-\mathsf{T}} N^{\mathsf{T}} N N^{-1} = I,$$
so $Q$ is orthogonal, and $Q$ maps $A$, $B$, $C$ to $A_1$, $B_1$, $C_1$.
:::

Compare @thm:hax-parallel-equivalents: the sphere has no parallels and no similar triangles of different sizes.

## Euler's formula

Adrien-Marie Legendre used Girard's theorem in 1794 to prove Euler's formula for polyhedra [@legendre1794]. A convex polygon on the sphere with $n$ sides that lies in a hemisphere is cut by the arcs from one corner into $n - 2$ triangles. Their angles add up to the angles of the polygon. So by @thm:sph-girard, its area is its angle sum minus $(n - 2)\pi$.

::: theorem thm:sph-legendre-euler (Euler's formula) {lean="none: the statement uses the vertices, edges and faces of a convex polyhedron, which this library has not defined yet"}
A convex polyhedron with $V$ vertices, $E$ edges and $F$ faces satisfies $V - E + F = 2$.
:::

::: proof
Move the polyhedron so that $0$ lies inside it. The map $x \mapsto x / |x|$ maps its boundary one to one onto the sphere. An edge and the point $0$ span a plane through $0$, so each edge maps to an arc of a great circle. Each face with $n$ sides maps to a convex spherical polygon with $n$ sides. The images of the faces cover the sphere and meet only along arcs. Add the areas of all the faces:
$$4\pi = \sum_{\text{faces}} \bigl( \text{angle sum} - (n - 2)\pi \bigr).$$
At each vertex the angles of the faces add up to $2\pi$, since the images of the faces fill a neighbourhood of the image of the vertex. So the angle sums add up to $2\pi V$. Each edge lies on two faces, so the numbers $n$ add up to $2E$, and the terms $2\pi$ add up to $2\pi F$. Hence $4\pi = 2\pi V - 2\pi E + 2\pi F$. Divide by $2\pi$.
:::

Leonhard Euler stated the formula in 1758 [@euler1758]. The proof shows that it is a fact about the sphere and not about flat faces.

::: check chk:sph-area
1. A lune has the angle $\pi/3$. What fraction of the sphere does it cover?
2. A spherical triangle has the angles $\pi/2$, $\pi/3$ and $\pi/4$. Find its area.
3. Can a spherical triangle have the angles $\pi/2$, $\pi/4$ and $\pi/4$?
:::
