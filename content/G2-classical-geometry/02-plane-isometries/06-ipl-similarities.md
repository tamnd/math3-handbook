---
title: Similarities
---

A photograph and its enlargement have the same shape and different sizes. The maps between them multiply all distances by one number.

::: definition def:ipl-similarity (Similarity)
Let $k > 0$. A **similarity transformation** with ratio $k$ is a map $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ such that $|f(P) f(Q)| = k |PQ|$ for all points $P$ and $Q$.
:::

::: lean def:ipl-similarity
:::

The isometries are the similarities with ratio $1$. The simplest similarities that are not isometries scale the plane from a point.

::: definition def:ipl-dilation (Dilation)
Let $C$ be a point and $k \ne 0$ a number. The **dilation** with centre $C$ and factor $k$ is the map $\delta_{C, k}(x) = C + k(x - C)$.
:::

::: lean def:ipl-dilation
:::

The dilation $\delta_{C, k}$ is a similarity with ratio $|k|$. It fixes $C$, and it maps each line to a parallel line. The factor $k = -1$ gives the rotation $\rho_{C, \pi}$, the half turn about $C$.

::: proposition prop:ipl-similarity-form (Similarities are affine)
A map $f$ is a similarity with ratio $k$ exactly when $f(x) = kAx + b$ for an orthogonal matrix $A$ and a vector $b$.
:::

::: proof
If $f$ is a similarity with ratio $k$, then $g = \delta_{O, 1/k} f$ is an isometry, so $g(x) = Ax + b'$ by @thm:ipl-affine. Then $f = \delta_{O, k} g$, and $f(x) = kAx + kb'$. The converse is a direct computation.
:::

::: lean prop:ipl-similarity-form
:::

So a similarity is direct or opposite, by the sign of $\det A$, and it keeps angles. A similarity with ratio $k \ne 1$ has a centre.

::: theorem thm:ipl-similarity-fixed-point (The centre of a similarity)
A similarity $f$ with ratio $k \ne 1$ has exactly one fixed point.
:::

::: proof
Write $f(x) = kAx + b$. A fixed point is a solution of $(I - kA)x = b$. If $(I - kA)x = 0$, then $\lVert x \rVert = k \lVert Ax \rVert = k \lVert x \rVert$, so $x = 0$. So $I - kA$ is invertible, and the solution exists and is unique.
:::

::: lean thm:ipl-similarity-fixed-point
:::

Let $f$ be a direct similarity with ratio $k \ne 1$ and fixed point $c$. Then $A = R_\theta$, and $f(x) = c + kR_\theta(x - c)$. So $f = \delta_{c, k} \rho_{c, \theta}$, a rotation and a dilation with the same centre, which commute. Such a map is a **spiral similarity** with centre $c$, angle $\theta$ and ratio $k$. @fig:ipl-spiral shows how it moves a triangle and a sequence of points.

::: figure fig:ipl-spiral {fig=g2-ipl-spiral width=0.6}
A spiral similarity $f$ with centre $c$, angle $30^\circ$ and ratio $0.8$. The triangles $T$, $f(T)$, $f^2(T)$ and so on turn about $c$ and shrink toward it. The points $x$, $f(x)$, $f^2(x)$ lie on a spiral through $c$.
:::

The similarities have a short form in complex numbers. Identify the point $(x, y)$ with $z = x + iy$. The rotation $R_\theta$ is the product with $e^{i\theta}$, and the reflection in the $x$-axis is the conjugation $z \mapsto \overline{z}$.

::: proposition prop:ipl-complex-form (Similarities in complex form) {lean="none: this library has not stated it yet"}
The direct similarities are the maps $z \mapsto az + b$ with $a \ne 0$, and the opposite similarities are the maps $z \mapsto a\overline{z} + b$ with $a \ne 0$. The ratio is $|a|$, so the isometries are the maps with $|a| = 1$. If $a \ne 1$, the map $z \mapsto az + b$ has the fixed point $b/(1 - a)$.
:::

::: proof
Write $a = ke^{i\theta}$ with $k = |a|$. By @prop:ipl-similarity-form a direct similarity is $x \mapsto kR_\theta x + b$, and this is $z \mapsto ke^{i\theta}z + b$. An opposite one has $A = S_\varphi = R_{2\varphi} S_0$, where $S_0$ is the reflection in the $x$-axis, and so it is $z \mapsto ke^{2i\varphi}\overline{z} + b$. The fixed point solves $z = az + b$.
:::

::: example ex:ipl-segment-similarity (A similarity from two points)
For two segments $AB$ and $A'B'$ with $A \ne B$ and $A' \ne B'$, there is exactly one direct similarity with $A \mapsto A'$ and $B \mapsto B'$. Solve $aA + b = A'$ and $aB + b = B'$ in complex numbers: $a = (B' - A')/(B - A)$ and $b = A' - aA$. For $A = 0$, $B = 1$, $A' = 1$, $B' = 1 + i$ this gives $a = i$ and $b = 1$. The map $z \mapsto iz + 1$ is the rotation by $\pi/2$ about $1/(1 - i) = (1 + i)/2$.
:::

::: check chk:ipl-similarities
1. Find the ratio and the fixed point of $z \mapsto 2z + 3$.
2. Write the dilation $\delta_{C, 3}$ with $C = 1 + i$ in complex form.
3. Is $z \mapsto 2\overline{z}$ a spiral similarity?
:::
