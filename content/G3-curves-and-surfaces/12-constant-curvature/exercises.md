---
title: Exercises
---

::: exercise exr:ccs-pseudosphere-curvature {level=1}
Let $\mathbf{x}(v, \lambda) = \big( \sin v\cos\lambda, \ \sin v\sin\lambda, \ \cos v + \log\tan\frac{v}{2} \big)$ for $\pi/2 < v < \pi$, the pseudosphere of @def:ccs-pseudosphere in the parameter of the tractrix.

1. Show that $E = \cot^2 v$, $F = 0$ and $G = \sin^2 v$.
2. Show that $\mathbf{N} = (\cos v\cos\lambda, \ \cos v\sin\lambda, \ -\sin v)$ is a unit normal, and that $e = \cot v$, $f = 0$ and $g = -\sin v\cos v$.
3. Find $K$ without the arc length of @prop:ccs-pseudosphere.
:::

::: exercise exr:ccs-tractrix-length {level=1}
1. Show that the arc of the tractrix @eq:ccs-tractrix from the cusp to $\boldsymbol{\beta}(v)$ has the length $\lvert \log\sin v \rvert$.
2. Find the length and the height $z$ of the arc from the cusp to the point of the upper half with $x = \frac12$.
3. On the upper half, let $s$ be the length from the cusp and $z$ the height. Show that $s - z \to 1 - \log 2$ as $v \to \pi$.
:::

::: exercise exr:ccs-pseudosphere-area {level=1}
1. Show that the pseudosphere has the area $2\pi$.
2. The pseudosphere and the axis bound a solid of revolution. Show that its volume is $\pi/3$.
3. Compare both numbers with those of a hemisphere of radius $1$.
:::

::: exercise exr:ccs-half-circles {level=2}
This exercise finds the geodesics of $\mathbb{H}$ from its isometries, without the proof of @thm:ccs-hyperbolic-geodesics.

1. Show that $u = 0$, $v = e^t$ solves @eq:ccs-hyperbolic-geodesics.
2. Show that the inversion $z \mapsto z/\lvert z \rvert^2$ maps the half-line $u = 1$ onto the half-circle $\lvert z - \frac12 \rvert = \frac12$, $v > 0$.
3. An isometry maps geodesics to geodesics. Use this and the isometries of @thm:ccs-hyperbolic-curvature to show that each half-circle $(u - a)^2 + v^2 = r^2$, $v > 0$, carries a geodesic.
:::

::: exercise exr:ccs-distance {level=2}
1. Let $\boldsymbol{\alpha}$ be a piecewise smooth curve in $\mathbb{H}$ from $(0, 1)$ to $(0, 2)$. Show that its length is at least $\log 2$, with equality for the vertical segment. So the distance of the two points is $\log 2$.
2. Find the length of the arc of the geodesic from $(0, 1)$ to $(2, 1)$, and compare it with the length of the horizontal segment between the points.
:::

::: exercise exr:ccs-spindle-axis {level=2}
Let $S$ be a regular surface that contains a point $\mathbf{p}$ of the $z$-axis, and suppose that $S$ without $\mathbf{p}$ is a surface of revolution about the $z$-axis with $K = 1$, near $\mathbf{p}$.

1. Show that the tangent plane of $S$ at $\mathbf{p}$ is horizontal. Use the rotations about the axis, which map $S$ to itself.
2. Show that the profile $\varphi = C\cos s$ of @thm:ccs-revolution has $\lvert \varphi' \rvert \to 1$ at $\mathbf{p}$, and conclude that $C = 1$.
3. So the only surfaces of revolution with $K = 1$ that meet the axis in regular points are pieces of spheres of radius $1$. Why is the vertex of a spindle not a regular point? Compare with @prop:rsf-cone.
:::

::: exercise exr:ccs-angle-sum {level=2}
Let $T$ be the geodesic triangle in $\mathbb{H}$ with the vertices $A = (0, 1)$, $B = (0, 2)$ and $C = (1, 1)$.

1. Find the geodesics through each two of the vertices.
2. Show that the angles at $A$ and $B$ are $\arctan 2$ and the angle at $C$ is $\arccos\frac45$.
3. Find the area of $T$ by @prop:ccs-hyperbolic-area, and show that it is $\arctan\frac{7}{24}$.
:::

::: exercise exr:ccs-minding-explicit {level=3}
This exercise writes the surfaces of @thm:ccs-revolution with $K = -1$ as pieces of $\mathbb{H}$, as @thm:ccs-minding says they must be.

1. The hyperboloid type has the metric $ds^2 + C^2\cosh^2 s\,d\theta^2$. Let $t = C\theta$ and $z = e^t(\tanh s + i\operatorname{sech} s)$. Show that $\lvert dz \rvert^2/v^2 = ds^2 + \cosh^2 s\,dt^2$. So the map $(s, \theta) \mapsto z$ is a local isometry into $\mathbb{H}$.
2. Describe the images of the meridians and of the parallels. Show that the map is one to one on $0 \le \theta < 2\pi$, and that the dilation $z \mapsto e^{2\pi C}z$ identifies the images of $\theta = 0$ and $\theta = 2\pi$.
3. The conic type has the metric $ds^2 + C^2\sinh^2 s\,d\theta^2$. Find a local isometry into $\mathbb{H}$ with geodesic polar coordinates about $(0, 1)$. For which $C$ is it one to one on $0 \le \theta < 2\pi$?
:::

::: exercise exr:ccs-codazzi-lines {level=3}
1. Derive @eq:ccs-codazzi-lines from the Codazzi-Mainardi equations of @thm:egr-codazzi with $F = f = 0$, and then derive @eq:ccs-ev-gu.
2. Check @eq:ccs-ev-gu on the torus of @fig:ccs-hilbert-lemma, with the chart by lines of curvature $(\bar u, \bar v) = (v, u)$, in which $\mathbf{x}_{\bar u}$ has the direction of $k_1 = 1$.
3. On the unit sphere, $k_1$ has a maximum and $k_2$ a minimum at each point, and $K = 1$. Which hypothesis of @thm:ccs-hilbert-lemma fails?
:::

::: exercise exr:ccs-net-angles {level=3}
Let $\mathbf{x}$ be a chart as in @thm:ccs-chebyshev, and let $R = [u_1, u_2] \times [v_1, v_2]$ lie in its domain. Write $\theta_{ij} = \theta(u_i, v_j)$ and let $A$ be the area of $\mathbf{x}(R)$.

1. Show that the interior angles of the quadrilateral $\mathbf{x}(R)$ at its corners $\mathbf{x}(u_1, v_1)$, $\mathbf{x}(u_2, v_1)$, $\mathbf{x}(u_2, v_2)$ and $\mathbf{x}(u_1, v_2)$ are $\theta_{11}$, $\pi - \theta_{21}$, $\theta_{22}$ and $\pi - \theta_{12}$.
2. Use @prop:ccs-net-area to show that the sum of the four angles is $2\pi + A$. Compare with the sum of the angles of a quadrilateral in the plane.
3. Use @thm:lgb-gauss-bonnet, the local Gauss-Bonnet theorem, to find the integral of the geodesic curvature along the boundary of $\mathbf{x}(R)$.
:::

::: exercise exr:ccs-sine-gordon-gauss {level=3}
This exercise proves @thm:ccs-sine-gordon from the equations of the frame, without Brioschi's formula. Let $\mathbf{x}$ be a chart with @eq:ccs-chebyshev-metric, $e = g = 0$ and $f = \sin\theta$.

1. Show that $\mathbf{x}_{uu} \cdot \mathbf{x}_u = 0$ and $\mathbf{x}_{uu} \cdot \mathbf{x}_v = -\theta_u\sin\theta$, and derive the formula for $\mathbf{x}_{uu}$ in @eq:ccs-frame. Derive the formula for $\mathbf{N}_u$ in the same way.
2. Compute $(\mathbf{x}_{uu})_v$ and $(\mathbf{x}_{uv})_u$ in the frame $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$. Compare their components along $\mathbf{x}_v$, and show that $\theta_{uv} = \sin\theta$.
:::

::: exercise exr:ccs-pseudosphere-net {level=3}
Let $\mathbf{x}(s, \lambda)$ be the chart @eq:ccs-chart of the pseudosphere, with $\varphi = e^{-s}$, and let $V = e^s$.

1. The parallels have the normal curvature $k_p = \psi'/\varphi$ and the meridians $k_m = -1/k_p$. Show that the asymptotic curves satisfy $d\lambda/ds = \pm 1/\sqrt{1 - e^{-2s}}$, and that they are the curves $\lambda = c \pm \operatorname{arcosh} V$.
2. Show that the arc of an asymptotic curve from the edge to the parallel $V$ has the length $\operatorname{arcosh} V$, and that it meets the meridian at the angle $\alpha$ with $\sin\alpha = 1/V$.
3. Let $u = -\frac12(\operatorname{arcosh} V + \lambda)$ and $v = -\frac12(\operatorname{arcosh} V - \lambda)$. Show that $u$ and $v$ are arc lengths on the two families, that $u + v = -\operatorname{arcosh} V < 0$, and that the angle $\theta = 2\alpha$ of the net is the kink $4\arctan e^{u + v}$ of @ex:ccs-kink.
4. Use @thm:egr-bonnet-unique to show that the surface of the kink is the pseudosphere, up to a rigid motion.
:::

::: exercise exr:ccs-compute-net {level=3 compute=true}
Let $\theta = \pi/2$ on the two lines $u = 0$ and $v = 0$.

1. Show that a solution of the form $\theta = g(uv)$ solves @eq:ccs-sine-gordon when $z g''(z) + g'(z) = \sin g(z)$, and that $g(0) = \pi/2$ forces $g'(0) = 1$.
2. Run `Goursat` with $a_i = b_j = \pi/2$, $h = 0.01$ and $n = 150$. Find $\theta(1, 1)$, and the point of the diagonal $u = v$ where $\theta$ reaches $\pi$.
3. Run `Surface` on the square $[0, 1.2]^2$. Show that the images of the two sides on the axes are straight lines at a right angle, and explain this with @eq:ccs-frame. Check that $K$ is close to $-1$ with `Curvature`.
:::

::: exercise exr:ccs-lean {level=2 lean=true}
The proof of @prop:ccs-net-area ends with an inequality for four angles in $(0, \pi)$, and @ex:ccs-kink uses the formula for $\sin\theta$ by half angles. Complete the proof of both facts. The lemma `Real.sin_two_mul` says that $\sin(2x) = 2\sin x\cos x$.

```lean
example (a b c d : ℝ) (ha : 0 < a) (ha' : a < Real.pi) (hb : 0 < b) (hb' : b < Real.pi)
    (hc : 0 < c) (hc' : c < Real.pi) (hd : 0 < d) (hd' : d < Real.pi) :
    -(2 * Real.pi) < a - b - c + d ∧ a - b - c + d < 2 * Real.pi ∧
    ∀ x : ℝ, 2 * Real.sin (x / 2) * Real.cos (x / 2) = Real.sin x := by
  sorry
```

Which hypotheses does the upper bound use, and which the lower bound?
:::

::: lean exr:ccs-lean
:::

::: exercise exr:ccs-minding-source {level=4 source=minding1839}
Read Minding's paper of 1839 [@minding1839] and its remarks on the surfaces of constant curvature. His question is when two surfaces can be developed onto each other, that is, when there is an isometry between them. He says that two surfaces with the same constant curvature can be developed onto each other in infinitely many ways. Explain this claim with @thm:ccs-minding: how many free parameters does the choice of $\bar p$ and $L$ give? Minding also gives surfaces of revolution with constant negative curvature. Match them with the three types of @thm:ccs-revolution.
:::

::: exercise exr:ccs-beltrami-source {level=4 source=beltrami1868}
Read Beltrami's essay of 1868 [@beltrami1868]. He uses coordinates in a disc $u^2 + v^2 < a^2$ in which each geodesic is a chord, and he finds Lobachevsky's angle of parallelism $\Delta$ for a point at the distance $\delta$ from a geodesic, with $\tan\frac{\Delta}{2} = e^{-\delta/R}$.

1. Take $R = 1$. In $\mathbb{H}$, let $\gamma$ be the half-circle $u^2 + v^2 = 1$ and let $P = (0, e^\delta)$ with $\delta > 0$. Show that $P$ has the distance $\delta$ from $\gamma$ along the vertical line.
2. Find the geodesic through $P$ that tends to the end $(1, 0)$ of $\gamma$, and show that it makes the angle $\Delta$ with $\tan\Delta\sinh\delta = 1$ with the vertical line. Show that this is Beltrami's formula.
3. Beltrami says that the surface of revolution of the tractrix corresponds to a part of his disc only, and that each point of the surface corresponds to infinitely many points of this part. Explain both statements with @ex:ccs-pseudosphere-map.
:::

::: exercise exr:ccs-liebmann-source {level=4 source=liebmann1899}
Liebmann called his theorem a new property of the sphere [@liebmann1899]. Minding had asked whether a sphere can be bent, that is, deformed through a family of surfaces such that each two of them are isometric.

1. Show with @thm:ccs-liebmann that a sphere of radius $1$ cannot be bent. Which theorem of Chapter 7 does the proof use?
2. Show that a piece of a sphere can be bent, with the spindles and bulges of @ex:ccs-spindle.
3. Show with @thm:gcv-compact-elliptic that no compact surface has a constant curvature $K \le 0$. So the spheres are the only compact surfaces with constant curvature.
:::

::: exercise exr:ccs-hilbert-source {level=4 source=hilbert1901}
Read Hilbert's paper of 1901 [@hilbert1901]. He proves that there is no analytic surface in space with constant negative curvature and without singular points, and he gives a new proof of Liebmann's theorem.

1. Which steps of the proof of @thm:ccs-hilbert use more than the first fundamental form? Which one is the reason that the theorem fails for abstract surfaces like $\mathbb{H}$?
2. The proof of @thm:ccs-hilbert does not use power series. Which hypothesis on the surface does it need instead of analyticity?
3. The pseudosphere has an edge. Show that a meridian reaches the edge after a finite length, and conclude with @thm:ccs-hopf-rinow that the pseudosphere is not complete. Use the principal curvatures of @exr:ccs-pseudosphere-net to show that no regular surface with $K = -1$ contains the pseudosphere and a point of its edge.
:::

::: exercise exr:ccs-flat-torus-source {level=4 source=borrelli2012}
Read the paper of Borrelli, Jabrane, Lazarus and Thibert [@borrelli2012]. The flat square torus is the abstract surface $\mathbb{R}^2/\mathbb{Z}^2$ with $ds^2 = du^2 + dv^2$.

1. Show that no compact regular surface in $\mathbb{R}^3$ is isometric to the flat torus. Why does the embedding of the paper not contradict this?
2. The construction starts with a short map, and each corrugation adds to the metric a term $c\,\ell^2$, where $\ell$ is a linear form in $du$ and $dv$ and $c > 0$. Why can one corrugation not correct a defect of the form $\varepsilon(du^2 + dv^2)$, and why do the authors corrugate in several directions?
3. The abstract of the paper calls the embedding a structure that is at once $C^1$ and fractal. Which properties of the limit surface do the two words describe?
:::
