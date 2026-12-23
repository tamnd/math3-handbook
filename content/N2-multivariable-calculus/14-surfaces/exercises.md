---
title: Exercises
---

::: exercise exr:surf-normal-compute {level=1}
Compute the normal vector $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ and its length.

1. The plane $\mathbf{r}(u, v) = (u, \ v, \ 2u + 3v)$.
2. The paraboloid $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ u^2)$.
3. The helicoid $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ v)$.
:::

::: exercise exr:surf-cone-area {level=1}
1. Use the patch of @ex:surf-cylinder-cone to compute the area of the cone $z = \sqrt{x^2 + y^2}$, $0 \le z \le h$.
2. Cut the cone open along a line from the tip and lay it flat. It becomes a sector of a disc whose radius is the slant height $\ell$ of the cone. Show that its area is $\pi \rho \ell$, where $\rho$ is the radius of the base circle, and compare with part 1.
3. Compute the area of the sphere of radius $a$ with the formula @eq:surf-revolution-area for surfaces of revolution.
:::

::: exercise exr:surf-graph-area {level=1}
Compute the area of the graph.

1. $z = 1 + 2x + 2y$ over the square $[0, 1]^2$.
2. $z = xy$ over the unit disc.
3. $z = \tfrac{2}{3} \big( x^{3/2} + y^{3/2} \big)$ over the square $[0, 1]^2$.
:::

::: exercise exr:surf-regular {level=1}
Decide whether the map is a regular surface patch. If it is not, say which condition fails, and where.

1. $\mathbf{r}(u, v) = (u + v, \ u - v, \ uv)$ on $[0, 1]^2$.
2. $\mathbf{r}(u, v) = (\cos u, \ \sin u, \ v)$ on $[0, 4\pi] \times [0, 1]$.
3. $\mathbf{r}(u, v) = (u^2, \ v, \ 0)$ on $[-1, 1] \times [0, 1]$.
:::

::: exercise exr:surf-torus-area {level=2}
The torus @eq:surf-torus has an outer half, where $-\pi/2 \le v \le \pi/2$, and an inner half, where $\pi/2 \le v \le 3\pi/2$. Compute the area of each half. Which half is larger, and why? Check that the sum is $4\pi^2 a R$.
:::

::: exercise exr:surf-radial-flux {level=2}
1. Let $p$ be a real number and $\mathbf{F}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^p$. Compute the flux of $\mathbf{F}$ out of the sphere of radius $a$. For which $p$ does the flux not depend on $a$?
2. Compute the flux of $\mathbf{F}(x, y, z) = (x, y, z)$ out of the closed cylinder $x^2 + y^2 \le a^2$, $0 \le z \le h$: the side and the two discs. Compare it with the volume of the cylinder.
:::

::: exercise exr:surf-integral-practice {level=2}
Compute the surface integrals.

1. $\iint_S (x^2 + y^2) \, dS$, where $S$ is the sphere of radius $a$. Use the patch of @ex:surf-sphere, and compare with @chk:surf-integral.
2. $\iint_S z \, dS$, where $S$ is the cone $z = \sqrt{x^2 + y^2}$, $0 \le z \le 1$.
3. $\iint_S \sqrt{x^2 + y^2} \, dS$, where $S$ is the helicoid of @exr:surf-normal-compute with $0 \le u \le 1$ and $0 \le v \le 2\pi$.
:::

::: exercise exr:surf-flux-graph {level=2}
Let $S$ be the part of the paraboloid $z = 1 - x^2 - y^2$ with $z \ge 0$, oriented upward, and let $\mathbf{F}(x, y, z) = (x, y, z)$.

1. Compute $\iint_S \mathbf{F} \cdot d\mathbf{S}$ with @eq:surf-graph-flux.
2. Compute the flux of $\mathbf{F}$ through the unit disc in the plane $z = 0$, oriented downward.
3. The two surfaces together bound a solid. Compare the total outward flux with the volume $\pi/2$ of the solid.
:::

::: exercise exr:surf-helicoid-area {level=2}
Compute the area of the helicoid $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ v)$ with $0 \le u \le 1$ and $0 \le v \le 2\pi$. You can use
$$ \int \sqrt{1 + u^2} \, du = \tfrac{1}{2} \Big( u \sqrt{1 + u^2} + \ln \big( u + \sqrt{1 + u^2} \big) \Big) . $$
:::

::: exercise exr:surf-area-compute {level=2 compute=true}
Use the function `Area` of the examples, or write your own midpoint rule.

1. Compute the area of the ellipsoid $x^2/4 + y^2/4 + z^2 = 1$ with the patch $(2 \sin\varphi \cos\theta, \ 2 \sin\varphi \sin\theta, \ \cos\varphi)$ for $m = n = 10, 20, 40, 80$. Compare with the exact value $34.6875\ldots$, and estimate how the error depends on $m$.
2. Compute the area of the graph of $\sin x \sin y$ over the square $[0, \pi]^2$ to three decimal places. Compare it with the area $\pi^2$ of the square.
:::

::: exercise exr:surf-schwarz-lantern {level=3}
Let $A(m, n)$ be the area of the Schwarz lantern of @prop:schwarz-lantern.

1. Show that $A(m, n) \ge 2mn \sin(\pi/m) (1 - \cos(\pi/m))$, and deduce that $A(m, m^3) \to \infty$ as $m \to \infty$.
2. Let $c > 0$ and $n_m$ be the whole number nearest to $c m^2$. Show that $A(m, n_m) \to 2\pi \sqrt{1 + c^2 \pi^4/4}$. Deduce that each number $\ge 2\pi$ is the limit of the areas of a sequence of lanterns whose triangles become arbitrarily small.
3. Let $\alpha_m$ be the angle between the unit normal of a triangle of $L(m, m^3)$ and the normal of the cylinder at the midpoint of its base. Show that $\alpha_m \to \pi/2$.
:::

::: exercise exr:surf-pappus {level=3}
Let $(g(t), h(t))$ for $c \le t \le d$ be a regular curve of class $C^1$ in the half plane $x \ge 0$ of the $xz$-plane, with the length $\ell$. The centre of the curve has the distance $\bar{g} = \frac{1}{\ell} \int_c^d g(t) \sqrt{g'^2 + h'^2} \, dt$ from the axis.

1. Prove Pappus's theorem: the surface of revolution of the curve has the area $2\pi \bar{g} \, \ell$.
2. Use it to find the area of the torus without an integral.
3. Find the area of the side of a cut cone (a frustum) with the radii $\rho_1$ and $\rho_2$ and the slant height $\ell$.
:::

::: exercise exr:surf-level-set-normal {level=3}
Let $G$ be of class $C^1$ on an open set of $\mathbb{R}^3$, and suppose that near a point the level set $G(x, y, z) = 0$ is the graph of a function $z = f(x, y)$ of class $C^1$, with $G_z \ne 0$ there.

1. Differentiate $G(x, y, f(x, y)) = 0$ to show that $f_x = -G_x/G_z$ and $f_y = -G_y/G_z$.
2. Show that the normal $(-f_x, -f_y, 1)$ of the graph is a multiple of $\nabla G$, and that $dS = \lVert \nabla G \rVert / |G_z| \, dx \, dy$.
3. Apply this to $G = x^2 + y^2 + z^2 - a^2$, and compare with @ex:surf-hemisphere-graph.
:::

::: exercise exr:surf-full-twist {level=3}
Change the Möbius band @eq:surf-mobius so that the segment turns by a whole turn: let
$$ \mathbf{r}(u, v) = \big( (2 + v \cos u) \cos u, \ (2 + v \cos u) \sin u, \ v \sin u \big) , \quad (u, v) \in [0, 2\pi] \times \big[ -\tfrac{1}{2}, \tfrac{1}{2} \big] . $$

1. Show that $\mathbf{r}(2\pi, v) = \mathbf{r}(0, v)$, so the ends are glued without a twist.
2. Compute $\mathbf{N}(u, 0)$ on the centre circle, and show that $\mathbf{N}(2\pi, 0) = \mathbf{N}(0, 0)$.
3. Assume that $\mathbf{N}(u, v) \ne \mathbf{0}$ on the domain. Show that $\mathbf{N}/\lVert \mathbf{N} \rVert$ is an orientation of this band. Where does the proof of @prop:mobius-not-orientable fail for it?
:::

::: exercise exr:surf-cross-lean {level=3 lean=true}
Mathlib defines the cross product of vectors `u v : Fin 3 → R` as `crossProduct u v`, with the notation `u ⨯₃ v`, and the dot product as `u ⬝ᵥ v` [@mathlib2026]. Use the theorems `cross_anticomm`, `dot_self_cross`, `cross_dot_cross` and `crossProduct_ne_zero_iff_linearIndependent` to state and prove in Lean, for vectors with real entries:

1. $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$ and $\mathbf{u} \cdot (\mathbf{u} \times \mathbf{v}) = 0$;
2. $(\mathbf{u} \times \mathbf{v}) \cdot (\mathbf{u} \times \mathbf{v}) = (\mathbf{u} \cdot \mathbf{u})(\mathbf{v} \cdot \mathbf{v}) - (\mathbf{u} \cdot \mathbf{v})^2$, the identity behind @prop:cross-orthogonal;
3. $\mathbf{u} \times \mathbf{v} \ne \mathbf{0}$ exactly when $\mathbf{u}$ and $\mathbf{v}$ are linearly independent, the condition of @def:regular-surface-patch.
:::

::: lean exr:surf-cross-lean
:::

::: exercise exr:surf-hat-box {level=4 source=heath1897}
In *On the Sphere and Cylinder*, Archimedes proved that the sphere of radius $a$ has the same area as the side of the cylinder of radius $a$ and height $2a$ around it [@heath1897]. Prove the following form of the theorem, which carries the name hat-box theorem. Let $Z$ be the cylinder $x^2 + y^2 = a^2$, $-a \le z \le a$, and let $T$ map each point of the sphere other than the poles horizontally away from the $z$-axis onto $Z$:
$$ T(x, y, z) = \Big( \frac{a x}{\sqrt{x^2 + y^2}}, \ \frac{a y}{\sqrt{x^2 + y^2}}, \ z \Big) . $$
Show that $T$ keeps area: each region of the sphere has the same area as its image on $Z$. Deduce that a zone of the sphere between the planes $z = c$ and $z = d$ has the area $2\pi a (d - c)$.
:::
