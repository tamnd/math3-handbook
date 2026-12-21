---
title: Exercises
---

::: exercise exr:gmap-cylinder {level=1}
Let $C$ be the cylinder $x^2 + y^2 = r^2$ with the outward normal.

1. Show that its Gauss map is $\mathbf{N}(x, y, z) = (x/r, y/r, 0)$ and that its image is the equator of $S^2$.
2. Find $d\mathbf{N}_{\mathbf{p}}$ on the vectors $(-y, x, 0)/r$ and $(0, 0, 1)$ of $T_{\mathbf{p}}C$, and show that it has rank $1$.
3. Find the principal curvatures and directions, and the normal curvature in the direction at the angle $\theta$ from the parallel.
:::

::: exercise exr:gmap-graph {level=1}
Let $h$ be a smooth function on an open set of $\mathbb{R}^2$, and let $\mathbf{x}(u, v) = (u, v, h(u, v))$ with $w = \sqrt{1 + h_u^2 + h_v^2}$.

1. Show that the chart normal is $\mathbf{N} = (-h_u, -h_v, 1)/w$ and that $e = h_{uu}/w$, $f = h_{uv}/w$, $g = h_{vv}/w$.
2. Use @eq:gmap-det-trace to show that $k_1 k_2 = (h_{uu}h_{vv} - h_{uv}^2)/w^4$.
3. Show that at a point where $\nabla h = \mathbf{0}$ the matrix $B$ is the [[hessian-matrix|Hessian matrix]] of $h$, as in @prop:gmap-height.
:::

::: exercise exr:gmap-sphere-radius {level=1}
Let $S$ be the sphere of radius $r$ about $\mathbf{c}$, with the outward normal.

1. Show that $\mathbf{N}(\mathbf{p}) = (\mathbf{p} - \mathbf{c})/r$, that $W_{\mathbf{p}} = -\frac{1}{r}\,\mathrm{id}$, and that every point is an umbilic with $k_1 = k_2 = -1/r$.
2. Show that every curve on $S$ has the curvature $\kappa \ge 1/r$ at each point. Which circles on $S$ have $\kappa = 1/r$?
:::

::: exercise exr:gmap-torus-meridian {level=2}
Let $T$ be the torus of @eq:gmap-torus with the outward normal.

1. The meridian $u = u_0$ is a circle of radius $R$. Find its principal normal $\mathbf{n}$ and the angle $\theta$ between $\mathbf{n}$ and $\mathbf{N}$, and show that its normal curvature is $-1/R$.
2. The parallel $v = v_0$ is a circle of radius $A + R\cos v_0$. Use @eq:gmap-kn to show that its normal curvature is $-\cos v_0/(A + R\cos v_0)$, and compare with @eq:gmap-torus.
3. Which parallels are asymptotic curves?
:::

::: exercise exr:gmap-hyperbolic-paraboloid {level=2}
Let $S$ be the hyperbolic paraboloid $z = x^2 - y^2$.

1. Find the principal curvatures and the asymptotic directions at the origin.
2. Use @eq:gmap-asymptotic-equation to show that the asymptotic curves of $S$ are the curves on which $x - y$ or $x + y$ is constant.
3. Show that these curves are straight lines. Through each point of $S$ pass two lines that lie on $S$.
:::

::: exercise exr:gmap-all-parabolic {level=2}
1. Let $h$ be a smooth function of one variable with $h'' \ne 0$. Show that all points of the surface $\mathbf{x}(u, v) = (u, v, h(u))$ are parabolic.
2. Let $C$ be the cone $\mathbf{x}(u, v) = v\,(\cos u, \sin u, 1)$, $v > 0$. Show that $\mathbf{N} = (\cos u, \sin u, -1)/\sqrt{2}$, $e = -v/\sqrt2$ and $f = g = 0$, and that all points of $C$ are parabolic.
3. On both surfaces, find the asymptotic curves.
:::

::: exercise exr:gmap-meusnier-circle {level=2}
Let $S$ be the unit sphere with the outward normal, let $\mathbf{p} \in S$ and let $\mathbf{T}$ be a unit tangent vector at $\mathbf{p}$.

1. A plane through the line $\mathbf{p} + t\mathbf{T}$ makes the angle $\theta < \pi/2$ with $\mathbf{N}(\mathbf{p})$. Use Meusnier's theorem to show that it cuts $S$ in a circle of radius $\cos\theta$.
2. Check the result with the distance from the centre of $S$ to the plane.
3. Find $\kappa$, $\mathbf{n}$ and $\theta$ for the circle of latitude $\varphi$, and check that $\kappa\cos\theta = -1$.
:::

::: exercise exr:gmap-revolution-lines {level=2}
Let $S$ be the surface of revolution of @ex:gmap-revolution.

1. Show that the meridians and the parallels are lines of curvature.
2. Show that a parallel is an asymptotic curve exactly where the tangent of the profile is horizontal, $\psi' = 0$.
3. Show that a meridian is an asymptotic curve on an interval exactly when the profile is a segment of a straight line there.
:::

::: exercise exr:gmap-umbilical-proof {level=3}
Prove @thm:gmap-umbilical in these steps.

1. Let $\mathbf{x}$ be a chart on a connected domain $U$. Show that $\mathbf{N}_u = -\lambda\,\mathbf{x}_u$ and $\mathbf{N}_v = -\lambda\,\mathbf{x}_v$ for a smooth function $\lambda$ on $U$.
2. Differentiate the first equation in $v$ and the second in $u$, and deduce $\lambda_v\,\mathbf{x}_u = \lambda_u\,\mathbf{x}_v$. Conclude that $\lambda$ is constant on $U$.
3. Show that $\mathbf{x}(U)$ lies in a plane if $\lambda = 0$, and on a sphere of radius $1/\lvert\lambda\rvert$ about the fixed point $\mathbf{x} + \mathbf{N}/\lambda$ if $\lambda \ne 0$.
4. Show that $\lvert k_1 \rvert$ is constant on all of $S$. If it is not $0$, show that the centre $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_1(\mathbf{p})$ is the same at all points, and finish the proof.
:::

::: exercise exr:gmap-rodrigues-proof {level=3}
1. Prove @thm:gmap-rodrigues.
2. Let $\boldsymbol{\alpha}$ be a line of curvature on which the principal curvature $k$ is a constant $k \ne 0$. Show that $\boldsymbol{\alpha}$ lies on a sphere of radius $1/\lvert k \rvert$.
3. Let $\boldsymbol{\alpha}$ be a regular curve on $S$ with $(\mathbf{N} \circ \boldsymbol{\alpha})' \ne \mathbf{0}$. Show that there is a number $s$ with $\boldsymbol{\alpha}'(t) + s\,(\mathbf{N} \circ \boldsymbol{\alpha})'(t) = \mathbf{0}$ if and only if $\boldsymbol{\alpha}'(t)$ is a principal direction. Deduce that then the points $\boldsymbol{\alpha}(t + h) + s\,\mathbf{N}(\boldsymbol{\alpha}(t + h))$ and $\boldsymbol{\alpha}(t) + s\,\mathbf{N}(\boldsymbol{\alpha}(t))$ differ by $O(h^2)$, so the normal lines at nearby points meet to first order.
:::

::: exercise exr:gmap-joachimsthal {level=3}
Let $S_1$ and $S_2$ be oriented surfaces that meet along a regular curve $\boldsymbol{\alpha}$, and let their normals $\mathbf{N}_1$ and $\mathbf{N}_2$ be linearly independent at each point of $\boldsymbol{\alpha}$.

1. Suppose that $\boldsymbol{\alpha}$ is a line of curvature of $S_1$. Show that it is a line of curvature of $S_2$ if and only if $\langle \mathbf{N}_1, \mathbf{N}_2 \rangle$ is constant along $\boldsymbol{\alpha}$. This is Joachimsthal's theorem.
2. Deduce that a curve along which a surface meets a plane or a sphere at a constant angle is a line of curvature of the surface.
3. Use part 2 to give a second proof that the parallels of a surface of revolution are lines of curvature.
:::

::: exercise exr:gmap-ellipsoid-umbilics {level=3}
Let $S$ be the ellipsoid $F(x, y, z) = x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ with $a > b > c > 0$ and the outward normal $\mathbf{N} = \nabla F/\lVert \nabla F \rVert$.

1. Let $\boldsymbol{\alpha}$ be a curve on $S$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$ and $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Differentiate $F(\boldsymbol{\alpha}(t)) = 1$ twice, and show that $II_{\mathbf{p}}(\mathbf{w}) = -2Q(\mathbf{w})/\lVert \nabla F(\mathbf{p}) \rVert$ with $Q(\mathbf{w}) = w_1^2/a^2 + w_2^2/b^2 + w_3^2/c^2$.
2. Show that $\mathbf{p}$ is an umbilic exactly when $Q = \mu\,\lVert \mathbf{w} \rVert^2$ on $T_{\mathbf{p}}S$ for a number $\mu$. Use the Rayleigh quotient to show that then $\mu = 1/b^2$.
3. Show that $Q(\mathbf{w}) - \lVert \mathbf{w} \rVert^2/b^2$ vanishes exactly on two planes through the $y$-axis. Deduce that the umbilics of $S$ are the four points
$$ \Big( \pm a\sqrt{\frac{a^2 - b^2}{a^2 - c^2}}, \ 0, \ \pm c\sqrt{\frac{b^2 - c^2}{a^2 - c^2}} \Big) . $$
:::

::: exercise exr:gmap-euler1767 {level=4 source=euler1767b}
In his memoir "Recherches sur la courbure des surfaces", in the Berlin memoirs for 1760, printed in 1767 [@euler1767b], Euler cuts a surface by the planes through its normal at a point. In §23 he finds that the radius $r$ of the section at the angle $\phi$ has the form $1/r = L + M\cos 2\phi + N\sin 2\phi$. In §25 he observes that three sections determine all the others. In the third Réflexion he states that the sections of greatest and least curvature are perpendicular. In the sixth he writes $r = 2fg/(f + g + (f - g)\cos 2\phi)$, with $f$ the greatest and $g$ the least radius.

1. Let $\mathbf{u}_1$, $\mathbf{u}_2$ be an orthonormal basis of $T_{\mathbf{p}}S$ in which $II$ has the matrix $\begin{pmatrix} \ell & m \\ m & n \end{pmatrix}$. Show that $k_n(\cos\phi\,\mathbf{u}_1 + \sin\phi\,\mathbf{u}_2) = L + M\cos 2\phi + N\sin 2\phi$, and find $L$, $M$, $N$.
2. Show that when $(M, N) \ne (0, 0)$, the largest and smallest values are at two perpendicular directions. Show that Euler's formula of the sixth Réflexion is @eq:gmap-euler with $f = 1/k_2$ and $g = 1/k_1$, for $k_1 > k_2 > 0$.
3. Three normal sections at the angles $0^\circ$, $60^\circ$, $120^\circ$ have the curvatures $c_0$, $c_1$, $c_2$. Find $L$, $M$ and $N$ in terms of them.
:::

::: exercise exr:gmap-meusnier1785 {level=4 source=meusnier1785}
Meusnier read his "Mémoire sur la courbure des surfaces" to the Paris Academy in February 1776, and it was printed in 1785 [@meusnier1785]. In Article 18 he compares a section of a surface by an oblique plane with the normal section through the same tangent. He finds $R = R'\sin\omega$, where $R$ and $R'$ are the radii of curvature of the two sections and $\omega$ is the angle between the oblique plane and the tangent plane.

1. Show that $\sin\omega = \lvert\cos\theta\rvert$, with $\theta$ the angle between $\mathbf{n}$ and $\mathbf{N}$, and deduce Meusnier's formula from @thm:gmap-meusnier.
2. A plane through the tangent of a parallel of the cylinder $x^2 + y^2 = r^2$ makes the angle $\omega$ with the tangent plane. Show that it cuts the cylinder in an ellipse with the semi-axes $r$ and $r/\sin\omega$. Use the curvature of an ellipse at the end of its major axis to check Meusnier's formula.
3. Meusnier also shows that the only surface whose two principal radii are equal at all points is the sphere. Which result of this chapter is this, and which case does the statement leave out?
:::

::: exercise exr:gmap-dupin1813 {level=4 source=dupin1813}
In his Développements de géométrie of 1813 [@dupin1813], Dupin introduces the indicatrix. He observes that the radius of curvature of a normal section is proportional to the square of the diameter of the indicatrix in its direction. He calls two tangents conjugate when they are along conjugate diameters of the indicatrix. Along two conjugate tangents, he finds, the sum of the radii of curvature is always the same. In this exercise, $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$ are conjugate when $\langle W\mathbf{w}_1, \mathbf{w}_2 \rangle = 0$.

1. Use @prop:gmap-dupin to show that the radius of curvature $1/\lvert k_n(\mathbf{T}) \rvert$ is the square of the distance from $\mathbf{0}$ to the indicatrix in the direction $\mathbf{T}$.
2. Show that the principal directions are conjugate, and that at a hyperbolic point each asymptotic direction is conjugate to itself.
3. Let $\mathbf{p}$ be elliptic with $k_1, k_2 > 0$, and let $\mathbf{w}_1$, $\mathbf{w}_2$ be conjugate unit vectors. Show that $1/k_n(\mathbf{w}_1) + 1/k_n(\mathbf{w}_2) = 1/k_1 + 1/k_2$.
:::

::: exercise exr:gmap-ellipsoid-compute {level=2 compute=true}
Use `Ellipsoid` and `Principal` of the package `examples/G3/surface` for the ellipsoid with the semi-axes $a = 3$, $b = 2$, $c = 1$. Take the $400 \times 200$ midpoints of a grid on $(0, 2\pi) \times (-\pi/2, \pi/2)$ and the step $h = 10^{-4}$.

1. Compare $k_1 k_2$ with $K = 1/\big(a^2b^2c^2\,(x^2/a^4 + y^2/b^4 + z^2/c^4)^2\big)$ at all grid points. Chapter 6 proves this formula.
2. Find the grid point where $k_1 - k_2$ is smallest, and compare it with the umbilics of @exr:gmap-ellipsoid-umbilics.
3. Find the smallest value of $k_2$ and the largest value of $k_1$ on the grid. Explain the limits with the normal sections at the ends of the axes.
:::

::: exercise exr:gmap-lean {level=2 lean=true}
The principal curvatures are real because the discriminant of a symmetric $2 \times 2$ matrix is not negative. By Euler's formula, the normal curvatures in two orthogonal directions add up to $k_1 + k_2$. Complete the proof of both facts. The lemmas `Matrix.trace_fin_two_of`, `Matrix.det_fin_two_of`, `Real.cos_add_pi_div_two` and `Real.sin_add_pi_div_two` help.

```lean
example (a b c k₁ k₂ θ : ℝ) :
    0 ≤ (Matrix.trace !![a, b; b, c]) ^ 2 - 4 * Matrix.det !![a, b; b, c] ∧
      (k₁ * Real.cos θ ^ 2 + k₂ * Real.sin θ ^ 2)
        + (k₁ * Real.cos (θ + Real.pi / 2) ^ 2 + k₂ * Real.sin (θ + Real.pi / 2) ^ 2) = k₁ + k₂ := by
  sorry
```
:::

::: lean exr:gmap-lean
:::
