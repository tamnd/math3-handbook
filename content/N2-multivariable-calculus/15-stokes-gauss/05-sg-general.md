---
title: The general theorems and their hypotheses
---

We proved Gauss's theorem for elementary solids. Most solids that we meet can be cut into finitely many elementary solids, as in Chapter 13 we cut plane regions into elementary regions (@prop:green-pieces). Then the theorem holds for the whole solid. Each inner face belongs to two pieces, and the two outward normals there are opposite, so the fluxes through the inner faces cancel. What remains is the flux through the boundary of the whole solid.

::: theorem thm:gauss-general (Gauss's theorem, or the divergence theorem) {lean="none: the statement uses closed surfaces made of several patches with the outward normal, which this library has not defined yet"}
Let $E \subseteq \mathbb{R}^3$ be a compact set whose boundary $\partial E$ is a union of finitely many closed surfaces, each made of finitely many regular surface patches, and let $\partial E$ have the outward normal $\mathbf{n}$. Let $\mathbf{F}$ be a vector field of class $C^1$ on an open set that contains $E$. Then
$$ \iint_{\partial E} \mathbf{F} \cdot \mathbf{n} \, dS = \iiint_E \operatorname{div} \mathbf{F} \, dV . $$ {#eq:sg-gauss-general}
:::

The formula @eq:sg-gauss-general is the **divergence theorem**, also called Gauss's theorem. We do not prove it in this generality. If $E$ is cut into elementary solids that meet along faces, the proof is the sum of @thm:gauss-elementary over the pieces. A proof for each $E$ of the theorem needs either such a cut, which can be hard to find, or the tools of the volume G4 Manifolds. The theorem also holds in $\mathbb{R}^n$, with a boundary of dimension $n - 1$.

## The hypotheses

Each hypothesis of the theorem matters. We look at what goes wrong without it.

First, the field must be of class $C^1$ on all of $E$. The inverse square field $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ has the divergence 0 away from the origin by @ex:sg-radial. Its flux out of the ball of radius $a$ is $4\pi$ by @ex:surf-inverse-square, not 0. The theorem does not apply, because $\mathbf{E}$ is not defined at the origin, which lies in the ball. The same happens in the plane with the angle field of @prop:green-angle-field.

Second, the normal must point out of $E$. On a solid with a hole, the outward normal points into the hole on the inner boundary. For the [spherical shell]{.idx} $E$ between the spheres of radii $a < b$ around the origin, the outward normal is $\mathbf{x}/b$ on the outer sphere and $-\mathbf{x}/a$ on the inner sphere. Here the inverse square field is of class $C^1$ on an open set that contains $E$, and
$$ \iint_{\partial E} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi - 4\pi = 0 = \iiint_E 0 \, dV . $$
The theorem holds, and the flux through the outer sphere equals the flux through the inner sphere.

Third, the boundary must be made of patches. It must have a normal almost everywhere, and it must be orientable, so that the flux is defined. The boundary of a solid is always orientable by the outward normal. Edges and corners, as on a box or a cylinder, are allowed: they lie on the edges of the patches, and they have content zero.

::: example ex:sg-shell (A shell)
Let $E$ be the shell $1 \le \lVert \mathbf{x} \rVert \le 2$, and let $\mathbf{F} = \lVert \mathbf{x} \rVert^2 \mathbf{x}$. Then $\operatorname{div} \mathbf{F} = 3\lVert \mathbf{x} \rVert^2 + \nabla(\lVert \mathbf{x} \rVert^2) \cdot \mathbf{x} = 5 \lVert \mathbf{x} \rVert^2$, by the product rule of @exr:sg-product-rules. In spherical coordinates (@thm:spherical-integral),
$$ \iiint_E 5 \rho^2 \, dV = \int_0^{2\pi} \int_0^\pi \int_1^2 5 \rho^4 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi (2^5 - 1) = 124\pi . $$
On the outer sphere $\mathbf{F} \cdot \mathbf{n} = 2^3 = 8$, and on the inner sphere $\mathbf{F} \cdot \mathbf{n} = -1$. The fluxes are $8 \cdot 16\pi = 128\pi$ and $-4\pi$, with the sum $124\pi$.
:::

## Stokes's theorem in the same light

@thm:stokes-surface has the same structure: a surface cut into patches, with the line integrals over the inner edges cancelling. Its hypotheses are of the same kind. The field must be of class $C^1$ on the surface. For the angle field $(-y, x, 0)/(x^2 + y^2)$ around the $z$-axis, the unit disc has the circulation $2\pi$ around its edge, but the curl is $\mathbf{0}$ away from the axis. The theorem does not apply, because the field is not defined at the centre of the disc. The surface must be orientable, and its edge must carry the induced orientation.

The two theorems and the theorem of Green have one more form in common. Each says that the integral of a derivative over a set equals an integral over its boundary, as the fundamental theorem of calculus does for an interval:
$$ \int_a^b f'(t) \, dt = f(b) - f(a) . $$
Chapter 16 writes all of them as one formula, $\int_M d\omega = \int_{\partial M} \omega$.

::: check chk:sg-general
1. Let $E$ be the solid between the spheres of radii 1 and 3 around the origin. Compute the flux of $\mathbf{F} = (x, y, z)$ out of $E$ in two ways.
2. Is the flux of $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ out of the box $[1, 2] \times [-1, 1] \times [-1, 1]$ equal to 0? Why?
:::
