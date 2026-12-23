---
title: Principal curvatures
---

The normal curvature $II_{\mathbf{p}}(\mathbf{T})$ is a quadratic form evaluated on the unit circle of $T_{\mathbf{p}}S$. The spectral theorem of A1 describes such a function completely: it has a largest and a smallest value, in orthogonal directions, and in between it follows a fixed rule.

## Principal curvatures and directions

Choose an orthonormal basis of $T_{\mathbf{p}}S$. By @thm:gmap-self-adjoint the matrix of $W_{\mathbf{p}}$ in this basis is a [[symmetric-matrix|symmetric]] $2 \times 2$ matrix. The [[spectral-decomposition|spectral theorem]] (@thm:spectral-real) gives an orthonormal basis $\mathbf{e}_1$, $\mathbf{e}_2$ of $T_{\mathbf{p}}S$ of [[eigenvector|eigenvectors]] of $W_{\mathbf{p}}$, with real [[eigenvalue|eigenvalues]] $k_1 \ge k_2$.

::: definition def:gmap-principal-curvatures (Principal curvatures and principal directions)
The eigenvalues $k_1 \ge k_2$ of the shape operator $W_{\mathbf{p}}$ are the **principal curvatures** of $S$ at $\mathbf{p}$. A unit eigenvector of $W_{\mathbf{p}}$ is a **principal direction** of $S$ at $\mathbf{p}$.
:::

::: lean def:gmap-principal-curvatures
:::

The principal curvatures change sign with the orientation, and then $k_1$ and $k_2$ exchange their names. When $k_1 > k_2$ there are two principal directions up to sign, $\pm\mathbf{e}_1$ and $\pm\mathbf{e}_2$, and they are orthogonal. When $k_1 = k_2$, every unit vector of $T_{\mathbf{p}}S$ is a principal direction.

On the unit sphere with the outward normal, $W = -\mathrm{id}$ by @ex:gmap-forms, so $k_1 = k_2 = -1$. On the cylinder of radius $r$ with the outward normal, the ruling direction $(0, 0, 1)$ has the eigenvalue $0$ and the horizontal direction has $-1/r$, so $k_1 = 0$ and $k_2 = -1/r$. On the saddle $z = xy$ at the origin, $W$ has the matrix with the entries $0, 1, 1, 0$ in the basis $(1, 0, 0)$, $(0, 1, 0)$. So $k_1 = 1$ in the direction $(1, 1, 0)/\sqrt{2}$ and $k_2 = -1$ in the direction $(1, -1, 0)/\sqrt{2}$.

## Euler's formula

::: theorem thm:gmap-euler (Euler's formula)
Let $\mathbf{e}_1$, $\mathbf{e}_2$ be orthonormal principal directions at $\mathbf{p}$ with the principal curvatures $k_1$, $k_2$. The unit vector $\mathbf{T} = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$ has the normal curvature
$$ k_n(\theta) = II_{\mathbf{p}}(\mathbf{T}) = k_1 \cos^2\theta + k_2 \sin^2\theta . $$ {#eq:gmap-euler}
In particular $k_1$ is the largest and $k_2$ the smallest normal curvature at $\mathbf{p}$.
:::

::: proof
$W\mathbf{T} = k_1\cos\theta\,\mathbf{e}_1 + k_2\sin\theta\,\mathbf{e}_2$, so $\langle W\mathbf{T}, \mathbf{T} \rangle = k_1\cos^2\theta + k_2\sin^2\theta$. This is $k_2 + (k_1 - k_2)\cos^2\theta$, which lies between $k_2$ and $k_1$ and takes both values.
:::

::: lean thm:gmap-euler
:::

The last statement is also the [[rayleigh-quotient|Rayleigh]] theorem (@thm:rayleigh) for the self-adjoint map $W_{\mathbf{p}}$. With $\cos^2\theta = (1 + \cos 2\theta)/2$ the formula becomes
$$ k_n(\theta) = \frac{k_1 + k_2}{2} + \frac{k_1 - k_2}{2} \cos 2\theta . $$
So the normal curvature is a wave of period $\pi$ about the mean value $(k_1 + k_2)/2$, with the amplitude $(k_1 - k_2)/2$. Two orthogonal directions $\theta$ and $\theta + \pi/2$ have the sum $k_1 + k_2$ of their normal curvatures, and the mean of $k_n$ over all directions is $(k_1 + k_2)/2$. @fig:gmap-euler draws the wave for two points.

::: figure fig:gmap-euler {fig=g3-gmap-euler width=1.0}
The normal curvature $k_n(\theta)$ for $0 \le \theta \le \pi$. (a) $k_1 = 2$, $k_2 = 0.5$: all directions bend the same way. (b) $k_1 = 1$, $k_2 = -2$: the normal curvature is zero in the two directions $\theta_0$ and $\pi - \theta_0$ with $\tan^2\theta_0 = -k_1/k_2$.
:::

Euler published this formula in 1767, in the Berlin memoirs for 1760, with the radii of curvature of the normal sections, not their curvatures. He stated that the sections of greatest and least curvature are always perpendicular, and that three sections determine all the others (@exr:gmap-euler1767).

## Umbilical points

::: definition def:gmap-umbilical (Umbilical point)
A point $\mathbf{p}$ of $S$ is an **umbilical point**, or an umbilic, when $k_1 = k_2$. Then $W_{\mathbf{p}} = k\,\mathrm{id}$ with $k = k_1 = k_2$, and all normal sections at $\mathbf{p}$ have the same curvature $\lvert k \rvert$.
:::

::: lean def:gmap-umbilical
:::

All points of a plane are umbilical with $k = 0$, and all points of a sphere of radius $r$ are umbilical with $k = \pm 1/r$. A cylinder has no umbilics. An ellipsoid with three different axes has exactly four (@exr:gmap-ellipsoid-umbilics), and @fig:gmap-lines-curvature in the next section shows them. Connected open pieces of planes and spheres are the only connected surfaces with no other points.

::: theorem thm:gmap-umbilical (Surfaces of umbilics)
If all points of a connected regular surface $S$ are umbilical, then $S$ is contained in a plane or in a sphere.
:::

The proof is @exr:gmap-umbilical-proof. In a chart, $\mathbf{N}_u = -k\,\mathbf{x}_u$ and $\mathbf{N}_v = -k\,\mathbf{x}_v$, and the equality of the mixed partial derivatives forces $k$ to be constant. If $k = 0$, the normal is constant and the chart lies in a plane. If $k \ne 0$, the point $\mathbf{x} + \mathbf{N}/k$ is constant, and the chart lies on a sphere about it. Connectedness carries the conclusion from one chart to all of $S$.

::: check chk:gmap-principal
1. At a point with $k_1 = 3$ and $k_2 = 1$, find the normal curvature in the direction at $60^\circ$ from $\mathbf{e}_1$, and the directions where $k_n = 2$.
2. Show that a point where the normal sections in three directions, no two of them equal or opposite, have the same signed curvature is an umbilic.
:::
