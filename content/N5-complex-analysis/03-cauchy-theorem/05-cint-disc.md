---
title: Cauchy's theorem in a disc
---

Goursat's theorem and the construction of primitives in @sec:cint-primitives fit together. On a set that is [[star-shaped]] about a point, the integrals along triangles with a vertex at that point vanish, and so a primitive exists. This gives Cauchy's theorem for discs, half planes, convex sets and other star-shaped sets.

## The theorem

::: theorem thm:cint-cauchy-disc (Cauchy's theorem for star-shaped sets) {lean="none: this library has the theorem only for a disc, not for a star-shaped set"}
Let $U$ be an open set that is star-shaped about a point $c$, for example a disc or a convex open set. Let $f$ be holomorphic on $U$, or continuous on $U$ and holomorphic on $U \setminus \{p\}$ for one point $p$. Then $f$ has a primitive on $U$, and
$$ \oint_\gamma f(z) \, dz = 0 $$ {#eq:cint-cauchy}
for each closed piecewise smooth curve $\gamma$ in $U$.
:::

::: proof
Let $T \subseteq U$ be a triangle with $c$ as one vertex. By @thm:cint-goursat, in either of its two forms, $\oint_{\partial T} f = 0$. So @cor:cint-primitive-star gives the primitive $F(z) = \int_{[c, z]} f(w) \, dw$. Then @eq:cint-cauchy follows from @thm:cint-primitive-integral.
:::

This is **Cauchy's theorem** in its first form. @fig:cint-star shows a star-shaped set and the segments from its centre that define the primitive. A disc is star-shaped about its centre, and a convex set about each of its points.

::: figure fig:cint-star {fig=n5-cint-star width=0.45}
A set that is star-shaped about the point $c$ but not convex. The boundary is the curve $r = 1 + 0.35 \cos 5\theta$ about $c$, with $r$ between $0.65$ and $1.35$. Each segment from $c$ to a point of the set lies in the set, and the primitive at $z$ is the integral along $[c, z]$.
:::

The slit plane $\mathbb{C} \setminus (-\infty, 0]$ is star-shaped about each positive real number. The punctured disc $0 < |z| < 1$ is star-shaped about no point, since the segment from $c$ to $-c$ passes through $0$. The function $1/z$ shows that the theorem fails there.

::: example ex:cint-cauchy-examples (First uses)
The function $1/z$ is holomorphic on the disc $D(2, \frac32)$, which contains the circle $C(2, 1)$. So $\oint_{C(2, 1)} dz/z = 0$. The function $f(z) = \frac{\sin z}{z}$ for $z \ne 0$, with $f(0) = 1$, is continuous on $\mathbb{C}$ and holomorphic on $\mathbb{C} \setminus \{0\}$. By the second form of the theorem its integral along every closed curve is $0$ too.
:::

## A proof by Green's theorem

Cauchy's own proof of 1846 used Green's theorem. It needs a continuous derivative, which Goursat's proof does not. In return it works for every region to which Green's theorem applies, star-shaped or not. With the [[wirtinger-derivatives]], here $\frac{\partial f}{\partial \bar z} = \frac12 \big( \frac{\partial f}{\partial x} + i \frac{\partial f}{\partial y} \big)$ of @def:hol-wirtinger, it reads as follows.

::: proposition prop:cint-green (Cauchy's theorem by Green's theorem) {lean="none: this library has the formula only for a rectangle, not for a region with a piecewise smooth boundary"}
Let $D$ be a bounded region whose boundary $\partial D$ consists of finitely many piecewise smooth closed curves, oriented as in @thm:green-general. Let $f$ have continuous partial derivatives on an open set that contains $D$ and $\partial D$. Then
$$ \oint_{\partial D} f(z) \, dz = 2i \iint_D \frac{\partial f}{\partial \bar z} \, dA . $$ {#eq:cint-green}
If $f$ is holomorphic, the integral is $0$.
:::

::: proof
Write $f = u + iv$. By @eq:cint-real-parts and Green's theorem,
$$ \oint_{\partial D} f \, dz = \iint_D \big( -v_x - u_y \big) \, dA + i \iint_D \big( u_x - v_y \big) \, dA . $$
The integrand on the right is $i(u_x - v_y) - (v_x + u_y) = i \big( (u_x + i v_x) + i (u_y + i v_y) \big) = i (f_x + i f_y)$. This is $2i \, \partial f / \partial \bar z$. For a holomorphic $f$ the Cauchy-Riemann equations $u_x = v_y$ and $u_y = -v_x$ hold (@thm:hol-cauchy-riemann), so $\partial f / \partial \bar z = 0$.
:::

For $f(z) = \bar z$ we have $\partial f / \partial \bar z = 1$, and @eq:cint-green gives $\oint_{\partial D} \bar z \, dz = 2i \operatorname{area}(D)$. For the unit disc this is the value $2\pi i$ of @ex:cint-path-dependence.

Chapter 4 proves that every holomorphic function has a continuous derivative, so in the end the hypothesis of @prop:cint-green costs nothing. But that proof rests on @thm:cint-cauchy-disc, and so on Goursat's theorem.

::: check chk:cint-disc
1. Is the set $\{ z : |z| < 2 \} \setminus [1, 2)$ star-shaped? About which points?
2. Compute $\oint_{C(0, 3)} (z^4 + e^z) \, dz$ and $\oint_{C(3, 1)} \frac{dz}{z^2 + 1}$.
3. Use @eq:cint-green to compute $\oint_{C(0, 1)} z \bar z^2 \, dz$.
:::
