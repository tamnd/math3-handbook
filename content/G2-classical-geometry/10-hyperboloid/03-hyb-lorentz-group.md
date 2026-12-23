---
title: The Lorentz group
---

The motions of the sphere are the orthogonal matrices. The motions of $\mathbf{H}^2$ are the matrices that keep the Lorentz form and the upper sheet. In this section we prove this, and we write each motion as a product of reflections, as in @sec:sph-isometries.

::: definition def:hyb-lorentz-group (Lorentz group)
The **Lorentz group** $\mathrm{O}(2,1)$ is the set of the real $3 \times 3$ matrices $A$ with $A^{\mathsf{T}} J A = J$. Its subset $\mathrm{O}^+(2,1)$ consists of the matrices $A$ in $\mathrm{O}(2,1)$ with $A(\mathbf{H}^2) = \mathbf{H}^2$.
:::

::: lean def:hyb-lorentz-group
:::

The condition says that $\langle A x, A y \rangle = \langle x, y \rangle$ for all $x$ and $y$. It gives $\det A = \pm 1$ and $A^{-1} = J A^{\mathsf{T}} J$, so $\mathrm{O}(2,1)$ is a subgroup of $\mathrm{GL}(3, \mathbb{R})$ (@def:grp-general-linear). A matrix lies in it exactly when its columns $c_i$ satisfy $\langle c_i, c_j \rangle = \langle e_i, e_j \rangle$.

::: lemma lem:hyb-keep-sheet (Keeping the sheet) {lean="none: this library has not stated it yet"}
Let $A$ lie in $\mathrm{O}(2,1)$. If $A$ maps one point of $\mathbf{H}^2$ into $\mathbf{H}^2$, then $A(\mathbf{H}^2) = \mathbf{H}^2$. So $A$ lies in $\mathrm{O}^+(2,1)$ exactly when $a_{33} > 0$.
:::

::: proof
Let $p$ and $A p$ lie in $\mathbf{H}^2$, and let $x$ lie in $\mathbf{H}^2$. Then $\langle A x, A x \rangle = -1$ and $\langle A x, A p \rangle = \langle x, p \rangle < 0$. By part 2 of @thm:hyb-reverse-cauchy-schwarz, $A x$ lies in $\mathbf{H}^2$. The same holds for $A^{-1}$. For the last claim take $p = e_3$, whose image has the last coordinate $a_{33}$.
:::

Two families serve as examples:
$$R_\theta = \begin{pmatrix} \cos \theta & -\sin \theta & 0 \\ \sin \theta & \cos \theta & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad B_t = \begin{pmatrix} \cosh t & 0 & \sinh t \\ 0 & 1 & 0 \\ \sinh t & 0 & \cosh t \end{pmatrix}.$$
The columns of $B_t$ satisfy $\langle c_1, c_1 \rangle = \cosh^2 t - \sinh^2 t = 1$, $\langle c_3, c_3 \rangle = -1$ and $\langle c_1, c_3 \rangle = 0$, so $B_t$ lies in $\mathrm{O}^+(2,1)$. It maps $e_3$ to $p(t)$, and the addition formulas give $B_s B_t = B_{s + t}$. Physics calls $B_t$ a boost.

::: lemma lem:hyb-transitive (The group moves each point to each point) {lean="none: the proof is long and is left to a later pass"}
The group $\mathrm{O}^+(2,1)$ acts on $\mathbf{H}^2$ (@def:act-action), and the orbit of $e_3$ is all of $\mathbf{H}^2$. The stabilizer of $e_3$ is the group of the block matrices $\operatorname{diag}(Q, 1)$ with $Q$ in $\mathrm{O}(2)$.
:::

::: proof
Let $x$ lie in $\mathbf{H}^2$ and $r = d(e_3, x)$, so that $x_3 = \cosh r$ and $(x_1, x_2) = \sinh r \, (\cos \phi, \sin \phi)$ for an angle $\phi$. Then $x = R_\phi B_r e_3$. If $A e_3 = e_3$, then for $y$ in $e_3^{\perp}$, $\langle A y, e_3 \rangle = \langle A y, A e_3 \rangle = 0$. So $A$ maps the plane $x_3 = 0$ to itself, where the form is the dot product, and acts on it by an orthogonal matrix $Q$ (@def:orthogonal-matrix).
:::

## Isometries

::: definition def:hyb-isometry (Hyperbolic isometry)
A **hyperbolic isometry** is a map $f : \mathbf{H}^2 \to \mathbf{H}^2$ with $d(f(x), f(y)) = d(x, y)$ for all $x$ and $y$.
:::

::: lean def:hyb-isometry
:::

Since $\cosh$ is injective on $[0, \infty)$, a map $f$ is an isometry exactly when it keeps the form of each pair of points. Each matrix of $\mathrm{O}^+(2,1)$ gives one.

::: definition def:hyb-reflection (Hyperbolic reflection)
Let $n$ be a unit normal. The **hyperbolic reflection** in $L_n$ is the map
$$r_n(x) = x - 2 \langle x, n \rangle n.$$
:::

::: lean def:hyb-reflection
:::

This is @def:sph-reflection with the Lorentz form in place of the dot product. Its matrix is $I - 2 n n^{\mathsf{T}} J$, as for a Householder reflection (@def:householder-reflection). Expand to check that it keeps the form:
$$\langle r_n x, r_n y \rangle = \langle x, y \rangle - 4 \langle x, n \rangle \langle y, n \rangle + 4 \langle x, n \rangle \langle y, n \rangle \langle n, n \rangle = \langle x, y \rangle.$$
It fixes $n^{\perp}$ and so the points of $L_n$, and it lies in $\mathrm{O}^+(2,1)$ by @lem:hyb-keep-sheet. It maps $n$ to $-n$, so $r_n^2 = I$ and $\det r_n = -1$.

::: lemma lem:hyb-swap (The reflection that swaps two points) {lean="none: this library has not stated it yet"}
Let $x \ne y$ be points of $\mathbf{H}^2$. Then $x - y$ is spacelike, and for $n = (x - y) / \sqrt{\langle x - y, x - y \rangle}$ the reflection $r_n$ swaps $x$ and $y$. A point $z$ satisfies $d(z, x) = d(z, y)$ exactly when it lies on $L_n$.
:::

::: proof
We have $\langle x - y, x - y \rangle = -2 - 2 \langle x, y \rangle = 2(\cosh d(x, y) - 1) > 0$, and $\langle x, x - y \rangle$ is half of it. So $2 \langle x, n \rangle n = x - y$ and $r_n(x) = y$. Since $r_n^2 = I$, also $r_n(y) = x$. Finally $d(z, x) = d(z, y)$ means $\langle z, x - y \rangle = 0$.
:::

So $L_n$ is the perpendicular bisector of the segment from $x$ to $y$ (@fig:hyb-reflection).

::: figure fig:hyb-reflection {fig=g2-hyb-reflection width=0.62}
The points $x = p(1.2)$ and $y = p(-0.4)$ in the plane $x_2 = 0$. The mirror of the reflection that swaps them is the plane $\langle v, x - y \rangle = 0$. It meets the drawing in the line through $0$ and the midpoint $m = p(0.4)$, the mirror image of the line of $x - y$ in the light line $x_3 = x_1$.
:::

::: theorem thm:hyb-isometries (The isometries of the hyperbolic plane) {lean="none: the proof is long and is left to a later pass"}
For each hyperbolic isometry $f$ there is exactly one matrix $A$ in $\mathrm{O}^+(2,1)$ with $f(x) = A x$ for all $x$ in $\mathbf{H}^2$. So the isometries form a group, isomorphic to $\mathrm{O}^+(2,1)$.
:::

::: proof
Choose three linearly independent points $p_i$ of $\mathbf{H}^2$, such as $e_3$, $B_1 e_3$ and $R_{\pi/2} B_1 e_3$. Let $P$ have the columns $p_i$ and $P'$ the columns $f(p_i)$. Since $f$ keeps the form, $P'^{\mathsf{T}} J P' = P^{\mathsf{T}} J P$, whose determinant is $-\det(P)^2 \ne 0$. So $P'$ is invertible. Put $A = P' P^{-1}$. Then
$$A^{\mathsf{T}} J A = P^{-\mathsf{T}} (P'^{\mathsf{T}} J P') P^{-1} = J,$$
and $A p_1$ lies in $\mathbf{H}^2$, so $A$ lies in $\mathrm{O}^+(2,1)$. The isometry $g = A^{-1} \circ f$ fixes each $p_i$. For $x$ in $\mathbf{H}^2$, $\langle g(x), p_i \rangle = \langle g(x), g(p_i) \rangle = \langle x, p_i \rangle$ for each $i$. The form is nondegenerate, so $g(x) = x$. A matrix is fixed by its values on a basis, so $A$ is unique.
:::

As on the sphere (@thm:sph-isometries), the theorem does not assume that $f$ is linear.

::: theorem thm:hyb-three-reflections (Three reflections) {lean="none: the proof needs the isometries as matrices of the Lorentz group, which this library has not stated yet"}
Each hyperbolic isometry is a product of at most three hyperbolic reflections.
:::

::: proof
Let $A$ lie in $\mathrm{O}^+(2,1)$. If $A e_3 \ne e_3$, let $r_1$ be the reflection that swaps $A e_3$ and $e_3$ (@lem:hyb-swap), else $r_1 = I$. Then $r_1 A$ fixes $e_3$, so it acts on the plane $x_3 = 0$ by an orthogonal matrix $Q$. A rotation of this plane is a product of two reflections in lines through $0$, and the reflection in the line with the unit normal $(c, s)$ is $r_n$ with $n = (c, s, 0)$. So $r_1 A$ is a product of at most two reflections, and $A = r_1 (r_1 A)$.
:::

This is the proof of @thm:sph-three-reflections with $e_3$ in place of the north pole. @sec:hyb-compute turns it into a program.

::: check chk:hyb-lorentz-group
1. Is $J$ in $\mathrm{O}(2,1)$? Is it in $\mathrm{O}^+(2,1)$?
2. Write the matrix of the reflection with $n = (0, 1, 0)$, and its product with the reflection with $n = (1, 0, 0)$.
3. Find the unit normal of the reflection that swaps $e_3$ and $(\sinh 2, 0, \cosh 2)$.
:::
