---
title: Exercises
---

::: exercise exr:msf-helicoid {level=1}
Let $\mathbf{x}(u, v) = (v\cos u, \ v\sin u, \ cu)$ with $c \ne 0$, the ruled chart of the helicoid.

1. Show that $E = v^2 + c^2$, $F = 0$ and $G = 1$.
2. Find the unit normal, and show that $e = g = 0$ and $f = c/\sqrt{v^2 + c^2}$, up to a common sign.
3. Show that $H = 0$ and $K = -c^2/(v^2 + c^2)^2$. Where is $\lvert K \rvert$ largest?
:::

::: exercise exr:msf-catenoid-isothermal {level=1}
Let $\mathbf{x}(u, z) = \big( a\cosh(z/a)\cos u, \ a\cosh(z/a)\sin u, \ z \big)$ with $a > 0$.

1. Find $E$, $F$ and $G$, and show that the chart is isothermal only for $a = 1$.
2. Put $z = av$. Show that the new chart has $E = G = a^2\cosh^2 v$ and $F = 0$.
3. For which change $z = \zeta(v)$ is the chart @eq:msf-revolution of a general surface of revolution isothermal? Write the condition as a differential equation for $\zeta$.
:::

::: exercise exr:msf-scherk-graph {level=1}
Let $h$ be Scherk's function @eq:msf-scherk on the square $Q = (-\pi/2, \pi/2)^2$.

1. Show that $h(y, x) = -h(x, y)$ and $h(-x, y) = h(x, -y) = h(x, y)$.
2. Show that $h = 0$ on both diagonals of $Q$, so the graph contains two straight lines. Find the tangent plane at the origin.
3. Find the limits of $h(x, y)$ as $(x, y)$ tends to the middle of each side, and as it tends to a corner along a diagonal.
:::

::: exercise exr:msf-catenoid-harmonic {level=2}
1. Show that the three coordinates of $\mathbf{c}(u, v) = (\cosh v\cos u, \ \cosh v\sin u, \ v)$ are harmonic.
2. The cylinder chart $(\cos u, \sin u, v)$ is isothermal. Find $\Delta\mathbf{x}$ and $H$, and check @eq:msf-laplace.
3. Let $\mathbf{x}$ be an isothermal chart of a surface of revolution about the $z$-axis whose third coordinate is $z = \zeta(v)$. Show that $\mathbf{x}$ is minimal only if $\zeta$ is affine, and use this with @exr:msf-catenoid-isothermal to find all minimal surfaces of revolution again.
:::

::: exercise exr:msf-catenoid-data {level=2}
Let $w = u + iv$, and let $\mathbf{c}$ be the catenoid chart of @exr:msf-catenoid-harmonic.

1. Show that the numbers @eq:msf-phi of $\mathbf{c}$ are $\phi = (-\sin w, \ \cos w, \ -i)$, with $\sin w$ and $\cos w$ given by their power series.
2. Let $\phi$ satisfy @eq:msf-isotropic with $\phi_1 - i\phi_2 \ne 0$. Show that $f = \phi_1 - i\phi_2$ and $g = \phi_3/f$ give back $\phi$ by @eq:msf-weierstrass.
3. Show that the catenoid has $f = -ie^{-iw}$ and $g = e^{iw}$, and that @eq:msf-normal gives a unit normal of $\mathbf{c}$.
4. The proof of @prop:msf-curvature-data uses only $\partial_u g = g'$ and $\partial_v g = ig'$, which hold for $g = e^{iw}$ too. Find $K$ of the catenoid from @eq:msf-curvature, and find its total curvature.
:::

::: exercise exr:msf-critical-distance {level=2}
1. Show that $\tau(t) = t/\cosh t$ increases on $[0, t^*]$ and decreases on $[t^*, \infty)$, where $t^*$ is the positive root of $t\tanh t = 1$. Find $\tau(0)$ and the limit of $\tau$ at infinity.
2. Deduce the claims of @sec:msf-plateau on the number of catenoids through two rings of radius $1$ at the heights $\pm c$.
3. Two rings of radius $R$ lie at the distance $\ell$. Show that a catenoid joins them only if $\ell \le 2c^* R \approx 1.3255 \, R$.
4. At $c = c^*$ the two catenoids meet. Show that $a^* = c^*/t^*$ satisfies $a^* = 1/\cosh t^*$, and find the radius $a^*$ of the waist.
:::

::: exercise exr:msf-graph-equation {level=2}
Let $h$ be smooth on an open set $V$, with $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, and let $M$ be the left side of @eq:msf-minimal-equation.

1. Show that $W^3 \big( \partial_x(p/W) + \partial_y(q/W) \big) = M$.
2. Let $D$ be a disc with $\overline D \subseteq V$, let $\psi$ be smooth and $0$ near the boundary of $D$, and let $J(s) = \iint_D \sqrt{1 + (h_x + s\psi_x)^2 + (h_y + s\psi_y)^2} \, dx \, dy$. Show that $J'(0) = -\iint_D \psi \operatorname{div}(\nabla h / W) \, dx \, dy$.
3. Deduce that $J'(0) = 0$ for all such $\psi$ if and only if the graph of $h$ over $D$ is minimal. Compare with @cor:msf-critical: which variations does this exercise use?
:::

::: exercise exr:msf-catenoid-proof {level=3}
This exercise proves the main step of @thm:msf-catenoid without the uniqueness of solutions.

1. Let $\rho > 0$ solve $\rho\rho'' = 1 + \rho'^2$ on an interval. Show that $\rho/\sqrt{1 + \rho'^2}$ is constant.
2. Call the constant $a$. Show that $a > 0$, and that $\rho' = \pm\sqrt{\rho^2 - a^2}/a$ on the interval.
3. Show that $\rho = a$ at most at one point. Separate the variables on each side of this point, and show that $\rho = a\cosh((z - b)/a)$ on the whole interval.
4. Show that the plane $z = 0$ and a catenoid cannot be joined to one connected minimal surface of revolution, with an argument that does not use Step 2 of the proof.
:::

::: exercise exr:msf-no-compact-proof {level=3}
This exercise gives the proof of @thm:msf-no-compact by curvature.

1. Let $S$ be compact, and let $\mathbf{p}_0 \in S$ have the largest distance $R$ from the origin. Show that the tangent plane at $\mathbf{p}_0$ is perpendicular to $\mathbf{p}_0$.
2. Let $\alpha$ be a curve in $S$ of unit speed with $\alpha(0) = \mathbf{p}_0$. Use $\lVert \alpha(s) \rVert^2 \le R^2$ to show that $\langle \alpha''(0), \mathbf{p}_0 \rangle \le -1$.
3. Deduce that, for the normal $N = -\mathbf{p}_0/R$ at $\mathbf{p}_0$, all normal curvatures are at least $1/R$, and that $K(\mathbf{p}_0) \ge 1/R^2$.
4. Conclude with @prop:msf-nonpositive.
:::

::: exercise exr:msf-gauss-map-proof {level=3}
Let $\mathbf{x}$ be the surface of Weierstrass data $(f, g)$, and let $N = \boldsymbol{\sigma} \circ g$ as in @sec:msf-gauss-map. This exercise proves @thm:msf-gauss-map-conformal for these surfaces without principal curvatures.

1. Show that the map $(u, v) \mapsto (\operatorname{Re} g, \operatorname{Im} g)$ multiplies all lengths by $\lvert g' \rvert$ and keeps angles where $g' \ne 0$.
2. Show that $N \circ \mathbf{x}$, as a map of $(u, v)$, is conformal with the factor $2\lvert g' \rvert/(1 + \lvert g \rvert^2)$, and that $\mathbf{x}$ is conformal with the factor $\lambda$.
3. Deduce @eq:msf-gauss-conformal with $-K$ the square of the quotient of the two factors.
4. Show that $N$ turns the orientation: the basis $dN(\mathbf{x}_u)$, $dN(\mathbf{x}_v)$ of the tangent plane has the opposite orientation to $\mathbf{x}_u$, $\mathbf{x}_v$ with respect to $N$.
:::

::: exercise exr:msf-associate-isometry {level=3}
Let $\mathbf{x}$ be a minimal chart with isothermal coordinates on an open disc, with the numbers $\phi$ of @eq:msf-phi, and let $\mathbf{x}_t$ be its associate family as in @prop:msf-associate-family. Write $e$, $f$, $g$ for the coefficients of the second fundamental form of $\mathbf{x}$, and $e_t$, $f_t$, $g_t$ for those of $\mathbf{x}_t$.

1. Show that $\langle \partial_u \phi, N \rangle = e - if$, and that $g = -e$.
2. Deduce that $e_t - if_t = e^{it}(e - if)$. For the conjugate surface, $t = \pi/2$, show that $e_{\pi/2} = f$ and $f_{\pi/2} = -e$.
3. Show that the lines of curvature of $\mathbf{x}$ are the asymptotic curves of the conjugate surface, and conversely.
4. Check part 3 for the catenoid and the helicoid of @eq:ffm-family: which curves of the helicoid correspond to the meridians and to the parallels of the catenoid?
:::

::: exercise exr:msf-lagrange-source {level=4 source=lagrange1760}
Read the part of Lagrange's essay of 1760 on the surface of least area with a given boundary [@lagrange1760]. He writes the area as $\iint \sqrt{1 + p^2 + q^2} \, dx \, dy$ with $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, and he finds the condition for a critical area as a condition on a differential form.

1. Show that the divergence form $\partial_x (p/W) + \partial_y (q/W) = 0$ of @exr:msf-graph-equation says that the form $(q \, dx - p \, dy)/W$ is closed. Compare with the condition in Lagrange's text.
2. Lagrange only finds planes. Show that $h(x, y) = \arctan(y/x)$ on the half-plane $x > 0$ solves @eq:msf-minimal-equation, and identify its graph.
3. Explain why $h$ has no extension to a solution on $\mathbb{R}^2$ minus the origin, and compare with @thm:msf-bernstein.
:::

::: exercise exr:msf-meusnier-source {level=4 source=meusnier1785}
Meusnier showed in 1785 that the catenoid and the helicoid are minimal [@meusnier1785]. His argument for the catenoid uses the radius of curvature of the profile.

1. For the catenary $r = a\cosh(z/a)$, show that the radius of curvature at a point equals the length of the segment of the normal line from the point to the axis.
2. Explain with Meusnier's theorem that the normal curvature of the surface in the direction of the parallel is the inverse of this length, and deduce $k_1 = -k_2$.
3. Let $h(x, y) = F(r)$ with $r = \sqrt{x^2 + y^2}$. Show that the graph is minimal if and only if $(rF'/\sqrt{1 + F'^2})' = 0$, and find $F(r) = a\operatorname{arcosh}(r/a)$ for $r > a$.
:::

::: exercise exr:msf-douglas-source {level=4 source=douglas1931}
Douglas solved Plateau's problem in 1931 by minimizing a functional that is simpler than the area [@douglas1931]. For a map $\mathbf{x}$ of the closed disc into $\mathbb{R}^3$, let $D(\mathbf{x}) = \frac12 \iint (\lVert \mathbf{x}_u \rVert^2 + \lVert \mathbf{x}_v \rVert^2) \, du \, dv$.

1. Show that $A(\mathbf{x}) \le D(\mathbf{x})$, with equality exactly when $E = G$ and $F = 0$ almost everywhere.
2. Show that $D(\mathbf{x} \circ m) = D(\mathbf{x})$ for each conformal diffeomorphism $m$ of the disc, while the area is the same for all diffeomorphisms.
3. Douglas fixes the images of three points of the circle. Explain why the invariance of part 2 makes such a condition needed, and why the minimizers of $D$ are isothermal if each surface has isothermal coordinates.
:::

::: exercise exr:msf-costa-source {level=4 source=costa1984}
Read Costa's paper of 1984 [@costa1984], and the formula of Jorge and Meeks [@jorge1983]. A complete minimal surface of finite total curvature is a compact surface $\overline M$ of genus $\gamma$ with $r$ points removed, its ends. Each end has a multiplicity $I_j \ge 1$, and $I_j = 1$ for an end without self-intersections. Jorge and Meeks prove
$$ \iint K \, dA = 2\pi \Big( 2 - 2\gamma - \sum_{j=1}^r (I_j + 1) \Big) . $$

1. Check the formula for the plane, the catenoid and Enneper's surface, whose end has the multiplicity $3$.
2. Show that a surface without self-intersections has the total curvature $-4\pi(\gamma + r - 1)$, and find the degree of its Gauss map with @sec:msf-gauss-map.
3. Costa's surface has genus $1$ and three ends without self-intersections. Find its total curvature and the degree of its Gauss map.
:::

::: exercise exr:msf-relax-compute {level=3 compute=true}
Let the frame be the graph of $x^2 - y^2$ over the boundary of the square $[-1, 1]^2$.

1. Show that the harmonic function $x^2 - y^2$ has these boundary values, and that it does not solve @eq:msf-minimal-equation.
2. Run `Relax` with $n = 16$, $32$ and $64$, starting from $0$ inside, until the largest change is below $10^{-10}$. Find the largest difference between the result and $x^2 - y^2$, and where it occurs.
3. Use the symmetries of the frame to show that the minimal graph has $h(0, 0) = 0$ and $h(y, x) = -h(x, y)$.
4. Does the difference of part 2 converge as $n$ grows? What does the result say about the error of the differences?
:::

::: exercise exr:msf-lean {level=2 lean=true}
The proof of @thm:msf-catenoid checks that the catenary solves $\rho\rho'' = 1 + \rho'^2$ with the identity $\cosh^2 - \sinh^2 = 1$, which is `Real.cosh_sq_sub_sinh_sq` in Mathlib. Complete the proof of the identity and of the formula for $\rho'$.

```lean
example (a z : ℝ) (ha : a ≠ 0) :
    a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = 1 + Real.sinh (z / a) ^ 2 ∧
    deriv (fun t => a * Real.cosh (t / a)) z = Real.sinh (z / a) := by
  sorry
```

The first part is $\rho\rho''$ written out, since $\rho'' = \cosh(z/a)/a$. Mathlib also has harmonic functions as `InnerProductSpace.HarmonicOnNhd`. What would a statement of @thm:msf-harmonic in Mathlib need besides this?
:::

::: lean exr:msf-lean
:::
