---
title: The existence problem
---

On some surfaces a formula gives a meromorphic function. On others there is no formula, and one must prove that a function exists. This section describes both cases and the idea that Riemann had for the second.

## Surfaces with and without formulas

On $\mathbb{P}^1$ the function $z$ is meromorphic, with one simple pole at $\infty$. On a torus $\mathbb{C}/\Lambda$ the function $\wp$ is meromorphic, with one double pole (@def:ell-wp, @thm:ell-wp-elliptic). On the surface of $y^2 = x^5 - 1$ the coordinates $x$ and $y$ are meromorphic. In each case the surface is known through its functions.

::: example ex:hodg-l-shape (A surface glued from an L)
Let $a, b > 0$, and let $P$ be the L-shaped polygon that consists of the unit square $[0, 1]^2$, the rectangle $[1, 1 + a] \times [0, 1]$ on its right and the rectangle $[0, 1] \times [1, 1 + b]$ on top. Glue the opposite sides by translations: the left side $\{ 0 \} \times [0, 1]$ to $\{ 1 + a \} \times [0, 1]$, the side $\{ 0 \} \times [1, 1 + b]$ to $\{ 1 \} \times [1, 1 + b]$, the bottom side $[0, 1] \times \{ 0 \}$ to $[0, 1] \times \{ 1 + b \}$, and $[1, 1 + a] \times \{ 0 \}$ to $[1, 1 + a] \times \{ 1 \}$. Call the quotient $X_{a, b}$.

At a point inside $P$, the coordinate $z = x + iy$ is a chart. At a point inside a side, half a disc from each of the two glued sides fit together to a disc, again with $z$ as a chart up to a translation. All corners become one point $q$. There the interior angles are $\pi/2$ at five corners, $3\pi/2$ at the corner $(1, 1)$, and $\pi$ at each of $(1, 0)$ and $(0, 1)$, where two glued sides meet in a straight line. The sum is $6 \pi$. So a small neighbourhood of $q$ is a cone of total angle $6 \pi$, three times round, and a chart at $q$ is a function $w$ with $w^3 = z$, where $z$ is measured from the corner. All transition maps are holomorphic, and $X_{a, b}$ is a compact Riemann surface.

The gluing has one vertex, four edges and one face, so $\chi = 1 - 4 + 1 = -2$ and the genus is $2$. The form $dz$ is invariant under translations, so it is a holomorphic differential on $X_{a, b}$. At $q$ it is $d(w^3) = 3 w^2 \, dw$, with a zero of order $2$.
:::

For general $a$ and $b$, nothing in the construction gives a second holomorphic differential, and nothing gives a nonconstant meromorphic function. There is no lattice, so there is no periodic sum like the one for $\wp$. The same holds for a surface that is made by cutting discs out of a given surface and gluing them back in another way. The chapter proves for each compact Riemann surface $X$ of genus $g$ that $\dim \Omega(X) = g$ and that $X$ has nonconstant meromorphic functions.

## Riemann's idea

The real part of a holomorphic function is harmonic, and a harmonic function has a holomorphic partner near each point. So one can look for harmonic functions with prescribed behaviour first. For a real function $u$ on a region $D$, the Dirichlet integral

$$ E(u) = \int_D (u_x^2 + u_y^2) \, dx \, dy $$ {#eq:hodg-dirichlet-integral}

measures the energy of $u$. Suppose that $u$ has the least energy among all functions with the same boundary values. For each smooth $v$ with compact support in $D$, the function $t \mapsto E(u + t v)$ is then least at $t = 0$. Its derivative there is $0$, and integration by parts gives

$$ 0 = 2 \int_D (u_x v_x + u_y v_y) \, dx \, dy = - 2 \int_D (u_{xx} + u_{yy}) \, v \, dx \, dy . $$

Since $v$ is arbitrary, $u$ is harmonic. Riemann used this argument to find harmonic functions on his surfaces, and he called it the principle of Dirichlet [@riemann1851; @riemann1857]. He took it for granted that the least energy is attained: the energies are numbers $\ge 0$, so they have an infimum.

An infimum need not be a minimum. Weierstrass gave an example in 1870 [@weierstrass1870].

::: example ex:hodg-weierstrass (Energy without a minimum)
For $C^1$ functions $\varphi$ on $[-1, 1]$ with $\varphi(-1) = 0$ and $\varphi(1) = 1$, let $J(\varphi) = \int_{-1}^{1} x^2 \varphi'(x)^2 \, dx$. For $\varepsilon > 0$ put

$$ \varphi_\varepsilon(x) = \frac{1}{2} + \frac{\arctan(x/\varepsilon)}{2 \arctan(1/\varepsilon)} , \qquad \varphi_\varepsilon'(x) = \frac{1}{2 \arctan(1/\varepsilon)} \cdot \frac{\varepsilon}{x^2 + \varepsilon^2} . $$

Since $x^2 \le x^2 + \varepsilon^2$,

$$ J(\varphi_\varepsilon) \le \frac{1}{4 \arctan(1/\varepsilon)^2} \int_{-1}^{1} \frac{\varepsilon^2 \, dx}{x^2 + \varepsilon^2} = \frac{2 \varepsilon \arctan(1/\varepsilon)}{4 \arctan(1/\varepsilon)^2} = \frac{\varepsilon}{2 \arctan(1/\varepsilon)} \to 0 . $$

So the infimum of $J$ is $0$. It is not attained: $J(\varphi) = 0$ would give $\varphi' = 0$ for $x \ne 0$, and $\varphi$ would be constant.
:::

Riemann's results were right, but the proof had a gap. Schwarz proved the existence of the harmonic functions by another method [@schwarz1870]. Hilbert returned to the least energy in 1900 and proved that the minimum exists in cases such as Riemann's [@hilbert1900]. Weyl made the method short in 1940 with orthogonal projections [@weyl1940]. We follow this last path, in the form of Donaldson's book [@donaldson2011].

The plan has three steps.

1. Complete the inner product space of smooth $1$-forms. In a complete space a minimizing sequence converges, so a point of a closed subspace at least distance exists.
2. Show that the limit, an element of an abstract space, is a smooth form.
3. Use the harmonic forms found in this way to build meromorphic differentials, and count parameters to find one that is $df$.

::: check chk:hodg-examples
1. In @ex:hodg-l-shape, let $a = b = 1$. Cut $P$ into three unit squares, and count the vertices, edges and squares of the glued surface. Find the genus again.
2. By @thm:sdf-degree a nonzero holomorphic differential on a compact surface of genus $g$ has $2g - 2$ zeros, counted with order, when the surface has a nonconstant meromorphic function. Check this for $dz$ on $X_{a, b}$.
3. Compute $J(\varphi)$ of @ex:hodg-weierstrass for $\varphi(x) = (1 + x)/2$, and find an $\varepsilon$ for which $\varphi_\varepsilon$ does better.
:::
