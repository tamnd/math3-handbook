---
title: Surface integrals of functions
---

A thin metal shell has the shape of a surface $S$, and its density at the point $\mathbf{x}$ is $f(\mathbf{x})$, in grams per square centimetre. A small piece of the shell around $\mathbf{r}(u, v)$ has the area close to $\lVert \mathbf{N}(u, v) \rVert \, \Delta u \, \Delta v$ and the mass close to $f(\mathbf{r}(u, v)) \, \lVert \mathbf{N}(u, v) \rVert \, \Delta u \, \Delta v$. The sum over all pieces is a Riemann sum, and its limit is the mass of the shell.

::: definition def:surface-integral-scalar (Surface integral of a function)
Let $\mathbf{r}$ be a regular surface patch with the parameter domain $D$, let $S = \mathbf{r}(D)$, and let $f$ be a continuous function on $S$. The **surface integral** of $f$ over $S$ is
$$ \iint_S f \, dS = \iint_D f\big( \mathbf{r}(u, v) \big) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$ {#eq:surf-integral}
For a surface made of finitely many patches whose images meet only along their edges, it is the sum of the integrals over the patches.
:::

::: lean def:surface-integral-scalar
:::

The integrand on the right is continuous on $D$, so the integral exists. For $f = 1$ we get the area of @def:surface-area. The surface integral has the rules of the integrals of Chapter 10. It is linear in $f$, it is not negative when $f \ge 0$, and it lies between $\min f \cdot \operatorname{area}(S)$ and $\max f \cdot \operatorname{area}(S)$. We prove in @sec:surf-reparametrization that it does not depend on the patch.

With the surface integral we define the same quantities as for a region of the plane. The [average value]{.idx} of $f$ on $S$ is $\iint_S f \, dS / \operatorname{area}(S)$. A shell with the density $\rho$ has the mass $M = \iint_S \rho \, dS$, and its centre of mass has the coordinates
$$ \bar{x} = \frac{1}{M} \iint_S x \, \rho \, dS , \qquad \bar{y} = \frac{1}{M} \iint_S y \, \rho \, dS , \qquad \bar{z} = \frac{1}{M} \iint_S z \, \rho \, dS . $$

## Examples

::: example ex:surf-sphere-z2 (An integral over the sphere)
Let $S$ be the sphere of radius $a$ around the origin. We compute $\iint_S z^2 \, dS$ in two ways. With the patch of @ex:surf-sphere, $z = a\cos\varphi$ and $dS = a^2 \sin\varphi \, d\varphi \, d\theta$, so
$$ \iint_S z^2 \, dS = \int_0^{2\pi} \int_0^\pi a^2 \cos^2\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^4 \Big[ -\frac{\cos^3\varphi}{3} \Big]_0^\pi = \frac{4\pi a^4}{3} . $$
The second way uses symmetry. A rotation of space that exchanges the axes maps the sphere to itself, so $\iint_S x^2 \, dS = \iint_S y^2 \, dS = \iint_S z^2 \, dS$. The sum of the three integrals is $\iint_S a^2 \, dS = a^2 \cdot 4\pi a^2$, so each of them is $4\pi a^4 / 3$.
:::

The second way needs the fact that the integral does not change when we move the surface by a rotation. This follows from @sec:surf-reparametrization, or directly: if $Q$ is an orthogonal matrix, the patch $Q\mathbf{r}$ has the normal of length $\lVert Q\mathbf{r}_u \times Q\mathbf{r}_v \rVert = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$, by @prop:cross-orthogonal, since $Q$ keeps lengths and dot products.

::: example ex:surf-hemisphere-centroid (The centre of mass of a hemisphere)
Let $H$ be the upper half of the sphere of radius $a$, with the constant density 1. It is the patch of @ex:surf-sphere on $[0, \pi/2] \times [0, 2\pi]$, and its area is $2\pi a^2$. By symmetry $\bar{x} = \bar{y} = 0$. For the height,
$$ \iint_H z \, dS = \int_0^{2\pi} \int_0^{\pi/2} a \cos\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^3 \cdot \frac{1}{2} = \pi a^3 , $$
so $\bar{z} = \pi a^3 / (2\pi a^2) = a/2$. The centre of mass of the shell lies halfway between the centre and the top. The solid half ball has its centre of mass lower, at the height $3a/8$.
:::

::: example ex:surf-plane-integral (An integral over a piece of a plane)
Let $S$ be the triangle cut from the plane $x + y + z = 1$ by the three coordinate planes. It is the graph of $f(x, y) = 1 - x - y$ over the triangle $T$ with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$. Here $\sqrt{1 + f_x^2 + f_y^2} = \sqrt{3}$, so
$$ \iint_S x \, dS = \sqrt{3} \iint_T x \, dA = \sqrt{3} \int_0^1 x (1 - x) \, dx = \frac{\sqrt{3}}{6} . $$
The area of $S$ is $\sqrt{3} \cdot \tfrac{1}{2}$, so the average value of $x$ on $S$ is $1/3$, the $x$-coordinate of the centre of the triangle.
:::

For a graph $z = g(x, y)$ over $D$ the rule of @prop:graph-surface-area gives in general
$$ \iint_S f \, dS = \iint_D f\big( x, y, g(x, y) \big) \sqrt{1 + g_x^2 + g_y^2} \, dA . $$ {#eq:surf-graph-integral}

::: check chk:surf-integral
1. Use the symmetry argument of @ex:surf-sphere-z2 to compute $\iint_S (x^2 + y^2) \, dS$ over the sphere of radius $a$.
2. A closed can is the cylinder $x^2 + y^2 = 1$, $0 \le z \le 2$, together with the two discs at the bottom and the top. Compute $\iint z \, dS$ over the whole can.
:::
