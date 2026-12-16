---
title: Solutions
---

## Check yourself

::: answer chk:ipl-isometries
1. No. The points $(0, 0)$ and $(0, 1)$ have distance $1$, and their images $(0, 0)$ and $(0, 2)$ have distance $2$. The map is a linear bijection, so it satisfies all three parts of @lem:ipl-lines-to-lines. The lemma does not characterize the isometries.
2. $f(3, 5) = (3, 5)$. The three points are not on one line, so $f$ is the identity by @thm:ipl-three-point.
3. $Q - P = (2, 4)$ and $\lVert Q \rVert^2 - \lVert P \rVert^2 = 34 - 2 = 32$. The equation $2X \cdot (2, 4) = 32$ is $x + 2y = 8$. The midpoint $(2, 3)$ satisfies it.
:::

::: answer chk:ipl-reflections
1. $(x, y) \mapsto (x, 2 - y)$. Take $P = (0, 1)$ and $\mathbf{n} = (0, 1)$ in @def:ipl-reflection.
2. The perpendicular bisector of $(0, 0)$ and $(2, 2)$, which is the line $x + y = 2$.
3. The map $g_1$ fixes $A$ and keeps distances, so $|A\, g_1(B)| = |g_1(A)\, g_1(B)| = |AB|$. So $A$ has the same distance from $g_1(B)$ and from $B$, and it lies on their perpendicular bisector by @lem:ipl-bisector.
:::

::: answer chk:ipl-affine
1. $\rho_{P, \pi/2}(x) = R_{\pi/2} x + (P - R_{\pi/2} P)$. Here $R_{\pi/2} P = (-2, 1)$, so $A = R_{\pi/2}$ and $b = (3, 1)$.
2. No. Its determinant is $-9/25 - 16/25 = -1$. It is $S_\varphi$ with $\cos 2\varphi = 3/5$ and $\sin 2\varphi = 4/5$. The fixed vectors solve $-\frac{2}{5} u_1 + \frac{4}{5} u_2 = 0$, so the mirror is the line through $O$ with the direction $(2, 1)$, that is, $y = x/2$.
3. By the product rule it is $(R_{\pi/2}, R_{\pi/2}(0, 1) + (1, 0)) = (R_{\pi/2}, (0, 0))$, the rotation about $O$ by $\pi/2$.
:::

::: answer chk:ipl-classification
1. The vector from $\ell$ to $m$ is $(3, 0)$. So $\sigma_m \sigma_\ell = \tau_{(6, 0)}$ and $\sigma_\ell \sigma_m = \tau_{(-6, 0)}$.
2. The matrix is $\mathrm{diag}(-1, 1)$ with determinant $-1$, and $b = (2, 3)$. Since $Ab + b = (0, 6) \ne 0$, it is a glide reflection. Its vector is $(0, 3)$, and $f - (0, 3)$ is $(x, y) \mapsto (-x + 2, y)$, the reflection in the line $x = 1$. So the axis is $x = 1$.
3. No, a product of four reflections is direct by @cor:ipl-orientation, and a glide reflection is opposite. Yes: $\sigma_\ell \sigma_\ell \sigma_n \sigma_m$ is the rotation $\sigma_n \sigma_m$ when $m$ and $n$ meet.
:::

::: answer chk:ipl-composition
1. The translation $\tau_{2(P - Q)}$. Indeed $\rho_{P, \pi}(x) = 2P - x$, so the product maps $x$ to $2P - (2Q - x) = x + 2(P - Q)$.
2. The map $g$ is opposite and $g(0, 1) = (0, -1)$, so by @prop:ipl-conjugation the conjugate is $\rho_{(0, -1), -\pi/2}$.
3. No. The powers $\tau_{\mathbf{v}}^n = \tau_{n\mathbf{v}}$ are all distinct, so a group that contains $\tau_{\mathbf{v}}$ is infinite.
:::

::: answer chk:ipl-similarities
1. The ratio is $|2| = 2$, and the fixed point is $3/(1 - 2) = -3$.
2. $\delta_{C, 3}(z) = C + 3(z - C) = 3z - 2C = 3z - 2 - 2i$.
3. No. It is opposite, by @prop:ipl-complex-form, and a spiral similarity is direct.
:::

::: answer chk:ipl-compute
1. The matrix swaps the coordinates and has determinant $-1$, and $b = (1, 1)$. Then $Ab + b = (2, 2) \ne 0$, so $f$ is a glide reflection. Its vector is $(1, 1)$ and its axis is the line $y = x$.
2. First $g(O) = (2, 0)$, and $r_1$ is the reflection in $x = 1$. Then $r_1 \tau_{(2, 0)}$ is $(x, y) \mapsto (-x, y)$, which moves $\mathbf{e}_1$ to $(-1, 0)$, and $r_2$ is the reflection in $x = 0$. Now $g$ is the identity, and the list is $\sigma_{x = 1}, \sigma_{x = 0}$.
3. If $\det A = -1$, then $A \ne I$. The two opposite types, the reflection and the glide reflection, differ only in the square of $f$.
:::

## Exercises

::: solution exr:ipl-reflection-matrix
Take $P = (0, 1)$ on the line and the unit normal $\mathbf{n} = (2, -1)/\sqrt{5}$. Then $(x - P) \cdot \mathbf{n} = (2x - y + 1)/\sqrt{5}$, and
$$\sigma(x, y) = (x, y) - \tfrac{2}{5}(2x - y + 1)(2, -1) = \Big( \frac{-3x + 4y - 4}{5}, \frac{4x + 3y + 2}{5} \Big).$$
At $(0, 1)$ this gives $(0, 5/5) = (0, 1)$, and at $(1, 3)$ it gives $(5/5, 15/5) = (1, 3)$.
:::

::: solution exr:ipl-two-meeting
The map $\sigma_\ell$ is $(x, y) \mapsto (x, -y)$, and $\sigma_m$ swaps the coordinates. So $\sigma_m \sigma_\ell(x, y) = (-y, x)$, the rotation about $O$ by $\pi/2$, and $\sigma_\ell \sigma_m(x, y) = (y, -x)$, the rotation by $-\pi/2$. This agrees with @prop:ipl-two-reflections, since the angle from $\ell$ to $m$ is $\pi/4$.
:::

::: solution exr:ipl-type
1. The reflection in the line $y = x$, by @prop:ipl-o2 with $\varphi = \pi/4$.
2. The matrix is $-I = R_\pi$, so this is a half turn. Its fixed point solves $x = -x + 4$ and $y = -y + 2$, so it is $\rho_{(2, 1), \pi}$.
3. The matrix swaps the coordinates, and $b = (2, 0)$. Then $Ab + b = (2, 2) \ne 0$, so it is a glide reflection with vector $(1, 1)$. The map $f - (1, 1)$ is $(x, y) \mapsto (y + 1, x - 1)$, with the fixed line $y = x - 1$. This is the axis.
4. The translation $\tau_{(1, -3)}$.
:::

::: solution exr:ipl-glide-three
The map is $\tau_{(2, 0)} \sigma_\ell$ for the $x$-axis $\ell$, and $\tau_{(2, 0)} = \sigma_{x = 1} \sigma_{x = 0}$ by @prop:ipl-two-reflections. So $f = \sigma_{x = 1} \sigma_{x = 0} \sigma_{y = 0}$. The map is opposite, so by @cor:ipl-orientation it is not a product of two reflections or of none. It has no fixed point, so it is not one reflection.

Yes, the mirrors can avoid the $x$-axis. The product $\sigma_{x = 0} \sigma_{y = 0}$ is the half turn about $O$, and so is $\sigma_{y = x} \sigma_{y = -x}$. So $f = \sigma_{x = 1} \sigma_{y = x} \sigma_{y = -x}$. Check: $(x, y) \mapsto (-y, -x) \mapsto (-x, -y) \mapsto (x + 2, -y)$.
:::

::: solution exr:ipl-conj-translation
The translation $\tau_{\mathbf{v}}$ is direct and maps $O$ to $\mathbf{v}$, so $\tau_{\mathbf{v}} \rho_{O, \theta} \tau_{\mathbf{v}}^{-1} = \rho_{\mathbf{v}, \theta}$ by @prop:ipl-conjugation. If $\mathbf{v} \ne 0$ and $\theta$ is not a multiple of $2\pi$, this rotation moves $O$ to $\mathbf{v} - R_\theta \mathbf{v} \ne O$, so it is not a rotation about $O$. So the subgroup of the rotations about $O$ is not normal.
:::

::: solution exr:ipl-rotation-centre
The rotation $\rho_{O, \pi/2}$ is $(x, y) \mapsto (-y, x)$, and $\rho_{(1, 0), \pi/2}(x, y) = (1, 0) + R_{\pi/2}(x - 1, y) = (1 - y, x - 1)$. The product maps $(x, y)$ to $(-y, x)$ and then to $(1 - x, -y - 1)$. Its matrix is $-I$, and its fixed point is $(1/2, -1/2)$. So it is the half turn about $(1/2, -1/2)$.

In @prop:ipl-rotation-product, $\alpha = \beta = \pi/2$ and $\alpha + \beta = \pi$. The line $m$ through $O$ makes the angle $\pi/4$ with the $x$-axis, measured from $m$, so $m$ is $y = -x$. The line $n$ through $(1, 0)$ is $y = x - 1$. They meet at $(1/2, -1/2)$, and the triangle with the vertices $O$, $(1, 0)$, $(1/2, -1/2)$ has the angles $\pi/4$ at $O$ and at $(1, 0)$.
:::

::: solution exr:ipl-similarity-fixed
Write $1 + i = \sqrt{2}\, e^{i\pi/4}$. The ratio is $\sqrt{2}$ and the angle is $\pi/4$. The centre is $2/(1 - (1 + i)) = 2/(-i) = 2i$. So the map is $\delta_{2i, \sqrt{2}}\, \rho_{2i, \pi/4}$. Check: $2i + (1 + i)(z - 2i) = (1 + i)z + 2i - 2i + 2 = (1 + i)z + 2$.
:::

::: solution exr:ipl-segment-isometries
The endpoints are the only pair of points of $s$ at distance $2$, so $f$ maps them to the endpoints. By @lem:ipl-lines-to-lines, $f$ fixes the midpoint $O$. If $f$ fixes both endpoints, then $f$ fixes $O$ and $(1, 0)$, and by @exr:ipl-two-fixed it is the identity or the reflection in the $x$-axis. If $f$ swaps them, then $\sigma f$ fixes them, where $\sigma$ is the reflection in the $y$-axis, so $f$ is $\sigma$ or the half turn about $O$. These four maps all map $s$ onto $s$.

The isometries that map $s$ onto $s$ form a group, since products and inverses keep this property. Each of the four elements is its own inverse, so this is the dihedral group $D_2$ with $4$ elements.
:::

::: solution exr:ipl-two-fixed
Take a point $C$ off the line $PQ$. If $f(C) = C$, then $f$ is the identity by @thm:ipl-three-point. Otherwise $P$ and $Q$ have the same distances from $C$ and from $f(C)$, since $f$ fixes them. By @lem:ipl-bisector both lie on the perpendicular bisector of $C$ and $f(C)$, so this bisector is the line $PQ$. Then $\sigma_{PQ}$ maps $C$ to $f(C)$ by @prop:ipl-reflection-facts, and it agrees with $f$ on $P$, $Q$ and $C$. So $f = \sigma_{PQ}$ by @thm:ipl-three-point.
:::

::: solution exr:ipl-three-concurrent
By @prop:ipl-two-reflections, $\sigma_n \sigma_m$ is the rotation about $P$ by twice the angle $\theta$ from $m$ to $n$. Let $k$ be the line through $P$ at the angle $\theta$ from $\ell$. Then $\sigma_k \sigma_\ell$ is the same rotation, so
$$\sigma_n \sigma_m \sigma_\ell = \sigma_k \sigma_\ell \sigma_\ell = \sigma_k.$$
For three parallel lines, $\sigma_n \sigma_m = \tau_{2\mathbf{w}}$, where $\mathbf{w}$ is the vector from $m$ to $n$. Let $k = \ell + \mathbf{w}$. Then $\sigma_k \sigma_\ell = \tau_{2\mathbf{w}}$, and again the product is $\sigma_k$.
:::

::: solution exr:ipl-chasles-synthetic
Let $f = \sigma_n \sigma_m \sigma_\ell$. First let $m$ and $n$ meet at a point $Q$. Rotate the pair about $Q$: $\sigma_n \sigma_m = \sigma_{n'} \sigma_{m'}$, where $m'$ is the line through $Q$ perpendicular to $\ell$. Let $R$ be the point where $m'$ meets $\ell$. The product $\sigma_{m'} \sigma_\ell$ is the half turn about $R$, so it equals $\sigma_p \sigma_q$ for each pair of perpendicular lines $p$ and $q$ through $R$. Choose $p$ perpendicular to $n'$ and $q$ parallel to $n'$. Then
$$f = \sigma_{n'} \sigma_p \sigma_q = \sigma_p \sigma_{n'} \sigma_q,$$
since reflections in perpendicular lines commute. The product $\sigma_{n'} \sigma_q$ is a translation perpendicular to $n'$, so parallel to $p$, and $f$ is a glide reflection with axis $p$.

The translation is not the identity. If $q = n'$, then $n'$ passes through $R$ and $Q$. For $R \ne Q$ this gives $n' = m'$, so $\sigma_n \sigma_m = \mathrm{id}$ and $m = n$, and then $\ell$, $m$, $n$ pass through one point or are all parallel. For $R = Q$, the line $\ell$ passes through $Q$, and all three lines pass through $Q$. Both cases are excluded.

If $m$ and $n$ are parallel, then $\ell$ and $m$ meet, since the three lines are not all parallel. Apply the first case to $f^{-1} = \sigma_\ell \sigma_m \sigma_n$. The inverse of a glide reflection $\tau_{\mathbf{v}} \sigma_k$ is the glide reflection $\tau_{-\mathbf{v}} \sigma_k$.
:::

::: solution exr:ipl-dihedral-mirrors
Choose the orientation so that the angle from $\ell$ to $m$ is $\pi/k$. Then $\rho = \sigma_m \sigma_\ell$ is the rotation about $O$ by $2\pi/k$, and its powers form a cyclic group $H$ with $k$ elements. Since $\sigma_m = \rho \sigma_\ell$, the group $G$ generated by $\sigma_\ell$ and $\sigma_m$ is generated by $\rho$ and $\sigma_\ell$. By @prop:ipl-conjugation, $\sigma_\ell \rho \sigma_\ell = \rho^{-1}$, so $\sigma_\ell H = H \sigma_\ell$, and $H \cup \sigma_\ell H$ is closed under products. So $G = H \cup \sigma_\ell H$. The elements of $\sigma_\ell H$ are opposite and fix $O$, so they are $k$ reflections in lines through $O$. So $G$ has $2k$ elements, as in case 2 of @thm:ipl-leonardo.
:::

::: solution exr:ipl-finite-order
Go through the types of @thm:ipl-chasles. A translation $\tau_{\mathbf{v}}$ with $\mathbf{v} \ne 0$ has $\tau_{\mathbf{v}}^n = \tau_{n\mathbf{v}} \ne \mathrm{id}$. A glide reflection $g$ with vector $\mathbf{v}$ has $g^{2n} = \tau_{2n\mathbf{v}} \ne \mathrm{id}$ and $g^{2n + 1}$ opposite, so no power is the identity. A reflection has order $2$. A rotation has $\rho_{P, \theta}^n = \rho_{P, n\theta}$, and this is the identity exactly when $n\theta$ is a multiple of $2\pi$, that is, when $\theta = 2\pi j/n$ for an integer $j$.
:::

::: hint exr:ipl-decompose-random
Build the random products with `Product` and small integer points and normals, as in `TestRandomProducts`. Compare `len(Decompose(f))` with a table indexed by `Classify(f)`. With random data one reflection always gives a reflection, two give a rotation unless the mirrors are parallel, and three give a glide reflection unless the mirrors meet in one point or are parallel. With small integer data these special cases come up often enough to count.
:::

::: hint exr:ipl-chasles-motion
Show first that $\det(A - I) = 0$: from $A^{\mathsf{T}} A = I$, $\det(A - I) = \det(I - A^{\mathsf{T}}) = \det(I - A) = -\det(A - I)$ in dimension $3$. So $A$ fixes a unit vector $\mathbf{u}$, and it acts on the plane perpendicular to $\mathbf{u}$ as an element of $SO(2)$. Write $b = s\mathbf{u} + b'$ with $b'$ perpendicular to $\mathbf{u}$. If $A \ne I$, the direct case of the proof of @thm:ipl-chasles gives a point $c$ with $c = Ac + b'$.
:::

::: hint exr:ipl-bounded-orbit
The orbit $X$ is bounded, and each $g$ in $G$ maps $X$ onto $X$. If two closed discs of the least radius $r$ contain $X$ and have distinct centres, then $X$ lies in their intersection. This intersection lies in a disc of radius less than $r$ about the midpoint of the centres. So the least disc is unique. Each $g$ maps it to a disc of radius $r$ that contains $X$, so $g$ fixes its centre.
:::

::: hint exr:ipl-napoleon
Let $P$, $Q$, $R$ be the centres of the triangles on $AB$, $BC$, $CA$, and orient $ABC$ so that the rotations $\rho_P$, $\rho_Q$, $\rho_R$ by $2\pi/3$ map $A \mapsto B$, $B \mapsto C$ and $C \mapsto A$. The product $\rho_R \rho_Q \rho_P$ has the angle $2\pi$ and fixes $A$, so it is the identity. Then $\rho_Q \rho_P = \rho_R^{-1} = \rho_{R, 4\pi/3}$. Now @prop:ipl-rotation-product says that the triangle $PQR$ has the angles $\pi/3$ at $P$ and at $Q$.
:::
