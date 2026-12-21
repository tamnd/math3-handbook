---
title: Exercises
---

::: exercise exr:ffm-ellipsoid {level=1}
Let $a, b, c > 0$ and let $\mathbf{x}(u, v) = (a\cos v\cos u, \ b\cos v\sin u, \ c\sin v)$ be the chart of the ellipsoid of @exr:rsf-ellipsoid. Find $E$, $F$ and $G$. For which $a$, $b$, $c$ is $F = 0$ on the whole chart?
:::

::: exercise exr:ffm-loxodrome-length {level=1}
Let $\beta \in (0, \pi/2)$. Show that the loxodrome @eq:ffm-loxodrome between the latitudes $\varphi_0 < \varphi_1$ has the length $(\varphi_1 - \varphi_0)/\cos\beta$. How long is a loxodrome with $\beta = 75^\circ$ from the south pole to the north pole on the unit sphere, and how many times does it turn around the poles?
:::

::: exercise exr:ffm-band {level=1}
Show that the band of the unit sphere between the latitudes $\varphi_0 < \varphi_1$ has the area $2\pi(\sin\varphi_1 - \sin\varphi_0)$. What fraction of the Earth lies between the two tropics, at the latitudes $\pm 23.44^\circ$?
:::

::: exercise exr:ffm-cone {level=2}
Let $0 < \alpha < \pi/2$, and let $C$ be the cone $\mathbf{x}(r, \theta) = (r\sin\alpha\cos\theta, \ r\sin\alpha\sin\theta, \ r\cos\alpha)$, $r > 0$, with the half angle $\alpha$ at its vertex.

1. Find $E$, $F$, $G$.
2. Let $\bar{\mathbf{x}}(r, \theta) = (r\cos(\theta\sin\alpha), \ r\sin(\theta\sin\alpha), \ 0)$. Show that $\bar{\mathbf{x}}$ has the same coefficients, and deduce that $C$ is locally isometric to the plane.
3. Describe the image of $C$ minus a ruling under the isometry. What do you get when you cut a paper cone along a ruling and lay it flat?
:::

::: exercise exr:ffm-meridians {level=2}
1. Two meridians $\theta = \theta_1$ and $\theta = \theta_2$ of the unit sphere, with $0 < \theta_2 - \theta_1 \le \pi$, meet at the north pole. Compute their velocities there as curves in $\mathbb{R}^3$, and show that they meet at the angle $\theta_2 - \theta_1$.
2. Why can you not find this angle with @eq:ffm-angle in the chart @eq:rsf-spherical?
3. At which angle does the loxodrome @eq:ffm-loxodrome cross the parallels?
:::

::: exercise exr:ffm-revolution-area {level=2}
Let $S$ be the surface of revolution of a profile curve $(f(s), g(s))$, $c \le s \le d$, with unit speed and $f > 0$.

1. Show that its area is $2\pi \int_c^d f(s)\,ds$, that is $2\pi \bar f L$, where $L$ is the length of the profile and $\bar f$ the mean distance of the profile from the axis.
2. Use part 1 to find the area of the torus and of the sphere.
:::

::: exercise exr:ffm-mercator-formulas {level=2}
Let $Y = \psi(\varphi)$ be the height on Mercator's chart.

1. Show that $\varphi = 2\arctan e^{Y} - \pi/2$, and find $Y$ for the latitudes $30^\circ$, $60^\circ$ and $80^\circ$.
2. Greenland lies near the latitude $72^\circ$. By which factor does the chart enlarge its area, compared with a country of the same size on the equator?
3. A ship sails on a fixed course from the point with $\theta = 0$, $\varphi = 0$ to the point with $\theta = 90^\circ$, $\varphi = 60^\circ$. Find the angle $\beta$ of the course with the meridians and the length of the path on a sphere of radius $6371$ km.
:::

::: exercise exr:ffm-isometry-revolution {level=3}
Let $(f(s), g(s))$, $s \in I$, be a profile curve with unit speed and $f > 0$, and let $c > 0$ with $c\,\lvert f'(s) \rvert < 1$ on $I$.

1. Let $\bar f = cf$ and $\bar g(s) = \int_{s_0}^{s} \sqrt{1 - c^2 f'(t)^2}\,dt$. Show that $(\bar f, \bar g)$ has unit speed.
2. Show that the map $\mathbf{x}(u, s) \mapsto \bar{\mathbf{x}}(u/c, s)$ of the two surfaces of revolution is a local isometry.
3. Apply this to the unit sphere with $c = \frac12$ and with $c = 2$. Which parts of the sphere does each case cover, and what do the new surfaces look like?
:::

::: exercise exr:ffm-angle-linear {level=3}
Let $L$ be a linear map between two planes with inner products, with $L\mathbf{w} \ne \mathbf{0}$ for $\mathbf{w} \ne \mathbf{0}$. Suppose that $L\mathbf{w}_1 \perp L\mathbf{w}_2$ whenever $\mathbf{w}_1 \perp \mathbf{w}_2$. Show that there is a $\lambda > 0$ with $\langle L\mathbf{w}_1, L\mathbf{w}_2 \rangle = \lambda^2 \langle \mathbf{w}_1, \mathbf{w}_2 \rangle$ for all $\mathbf{w}_1$, $\mathbf{w}_2$. Use an orthonormal basis $\mathbf{e}_1$, $\mathbf{e}_2$ and the vectors $\mathbf{e}_1 \pm \mathbf{e}_2$. Deduce that a local diffeomorphism that keeps the angles of all curves is conformal.
:::

::: exercise exr:ffm-stereo-circles {level=3}
A circle on $S^2$ is the intersection of $S^2$ with a plane $ax + by + cz = d$ with $a^2 + b^2 + c^2 > d^2$.

1. Use @eq:rsf-stereo-inverse to show that its image under $\pi_{\mathbf{n}}$ is the set $(c - d)(u^2 + v^2) + 2au + 2bv - (c + d) = 0$.
2. Show that this is a line when the circle passes through $\mathbf{n}$, and a circle of radius $\sqrt{a^2 + b^2 + c^2 - d^2}/\lvert c - d \rvert$ otherwise.
3. Which circles of $S^2$ have images through the origin?
:::

::: exercise exr:ffm-sphere-plane {level=3}
1. Show that a composition of conformal maps is conformal, and that the scale factors multiply.
2. Show that the map $\boldsymbol{\epsilon}(X, Y) = e^{Y}(\cos X, \sin X)$ of the plane onto the plane minus the origin is conformal with the scale factor $e^{Y}$.
3. Show that $\boldsymbol{\epsilon}$ composed with the Mercator projection is the stereographic projection $\pi_{\mathbf{n}}$ on the sphere minus the half meridian $C$. Conclude that $\pi_{\mathbf{n}}$ is a conformal map of the sphere minus a point onto the plane, and that it maps the sphere minus both poles onto the plane minus a point.
:::

::: exercise exr:ffm-mercator-1569 {level=4}
Gerardus Mercator published his world chart for navigators in 1569. He spaced the parallels so that loxodromes are straight lines, without calculus and without the formula for $\psi$. In 1599 Edward Wright computed the spacing by adding up the secants of the latitudes at small steps.

1. Explain why the sum $\Delta \sum_{k=1}^{n} \sec(k\Delta)$ approximates $\psi(n\Delta)$, and why the condition that loxodromes are straight forces $\psi' = \sec\varphi$.
2. Compute the sum with $\Delta = 1^\circ$ up to $60^\circ$, and with the midpoints $(k - \frac12)\Delta$ in place of $k\Delta$. Compare both with $\psi(60^\circ)$.
:::

::: exercise exr:ffm-lambert {level=4 source=lambert1772}
In 1772 Lambert published his notes on the drawing of maps of the Earth and the sky [@lambert1772]. In section 101 he projects the sphere onto a cylinder so that all countries keep their true ratio of size. In section 103 he asks for a map on which the meridians are straight lines through the pole at their true angles and the areas are kept. He writes $x\,dx = \sin\varepsilon\,d\varepsilon$ for the radius $x$ of the image of the parallel at the distance $\varepsilon$ from the pole.

1. Show that the map $(\theta, \varphi) \mapsto (\theta, \sin\varphi)$ of the sphere into the plane is equiareal, and relate it to @thm:ffm-archimedes.
2. Let the image of the point with longitude $\theta$ and distance $\varepsilon$ from the north pole have the polar coordinates $(\rho(\varepsilon), \theta)$. Show that the map is equiareal exactly when $\rho\rho' = \sin\varepsilon$, which is Lambert's equation, and that $\rho = 2\sin(\varepsilon/2)$.
3. Show that the sphere minus the south pole goes onto the open disc of radius $2$, and check the area.
:::

::: exercise exr:ffm-gauss1825 {level=4 source=gauss1825}
In his prize essay of 1822 [@gauss1825], Gauss asks for maps of one surface on another that are similar in the smallest parts. In Article 3 he finds that the three quantities $E$, $F$, $G$ of the image must be proportional to those of the surface. In Article 5 he factors the square of the line element with the imaginary unit $i$.

1. Show that on the sphere $\cos^2\varphi\,d\theta^2 + d\varphi^2 = \cos^2\varphi\,(d\theta + i\,d\psi)(d\theta - i\,d\psi)$, where $\psi = \psi(\varphi)$. Deduce that $(\theta, \psi)$ are isothermal coordinates.
2. Let $f = X + iY$ be a polynomial in $w = \theta + i\psi$ with complex coefficients, so that $X_\theta = Y_\psi$ and $X_\psi = -Y_\theta$. Show that the map $(\theta, \psi) \mapsto (X, Y)$ is conformal where $X_\theta^2 + Y_\theta^2 \ne 0$. This is a case of Gauss's general solution $X + iY = f(\theta + i\psi)$.
3. Which $f$ gives Mercator's projection? Show that $e^{\psi}(\cos\theta + i\sin\theta) = e^{i(\theta - i\psi)}$, so that the stereographic projection has the form $f(\theta - i\psi)$, which Gauss also allows.
:::

::: exercise exr:ffm-mesh-area {level=2 compute=true}
Use `Area` and `Grid(...).Area()` of the package `examples/G3/surface` on the unit sphere with $2n \times n$ cells, for $n = 25, 50, 100, 200$.

1. Show that the error of the midpoint rule is close to $\pi^3/(6n^2)$ and that the error of the mesh is close to $-5$ times it.
2. Compute $(5A_{\text{mid}} + A_{\text{mesh}})/6$ and its error. How fast does this error fall?
3. Why is the midpoint rule exact up to rounding for the torus on a coarse grid?
:::

::: exercise exr:ffm-lean {level=2 lean=true}
The identity @eq:ffm-gram says that the determinant of the matrix of $E$, $F$, $G$ is the squared length of $\mathbf{x}_u \times \mathbf{x}_v$. The coefficient $E$ of the catenoid equals that of the helicoid (@ex:ffm-catenoid). Complete the proof of both facts. The lemmas `Matrix.det_fin_two_of`, `Fin.sum_univ_three` and `Real.cosh_sq` help.

```lean
open Matrix in
example (a b : Fin 3 → ℝ) (u v : ℝ) :
    !![a ⬝ᵥ a, a ⬝ᵥ b; a ⬝ᵥ b, b ⬝ᵥ b].det
        = (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 + (a 0 * b 1 - a 1 * b 0) ^ 2 ∧
      (-(Real.cosh v * Real.sin u)) ^ 2 + (Real.cosh v * Real.cos u) ^ 2
        = (-(Real.sinh v * Real.sin u)) ^ 2 + (Real.sinh v * Real.cos u) ^ 2 + 1 := by
  sorry
```
:::

::: lean exr:ffm-lean
:::
