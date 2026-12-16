---
title: Solutions
---

## Check yourself

::: answer chk:gpc-signed
1. For $(t, t^2)$, $\boldsymbol{\gamma}' = (1, 2t)$ and $\boldsymbol{\gamma}'' = (0, 2)$, so the determinant is $2$ and at $t = 0$, where the speed is $1$, $\kappa_s = 2$. For $(t, -t^2)$ it is $-2$: the first parabola turns left, the second right.
2. $\theta(s) = \arctan s$, so $\mathbf{e}(\theta) = (1, s)/\sqrt{1 + s^2}$. Then $\int_0^s du/\sqrt{1 + u^2} = \operatorname{arsinh} s$ and $\int_0^s u\,du/\sqrt{1 + u^2} = \sqrt{1 + s^2} - 1$. With $x = \operatorname{arsinh} s$ we get $s = \sinh x$ and $y = \cosh x - 1$.
3. The values $0.3 + 2\pi k$ for integers $k$, since two angle functions differ by a constant multiple of $2\pi$.
:::

::: answer chk:gpc-rotation-index
1. $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = \det\big((-3\sin t, -\cos t), (-3\cos t, \sin t)\big) = -3$, so $\kappa_s < 0$ everywhere and the index is negative by @eq:gpc-index-integral. The curve is the mirror image of $(3\cos t, \sin t)$ in the $x$-axis, which has index $1$, so the index is $-1$.
2. $2\pi n = \int_0^{10} \kappa_s\,ds \le 5 < 2\pi$, so $n < 1$, and $n$ is an integer.
3. For $u = 0$ the curve is the constant point $\mathbf{0}$, with $\boldsymbol{\gamma}_0' = \mathbf{0}$, so it is not regular.
:::

::: answer chk:gpc-turning-tangents
1. The figure eight passes the origin twice, at $t = 0$ and $t = \pi$. So $\boldsymbol{\beta}(s_2) = \boldsymbol{\beta}(s_1)$ at a point of $\Delta$ off the diagonal, the third case of @eq:gpc-secant divides by $0$, and @lem:gpc-secant fails.
2. By @thm:gpc-hopf the index is $\pm 1$, and by @eq:gpc-index-integral it has the sign of $\int \kappa_s\,ds > 0$.
3. A square run clockwise turns right by $\pi/2$ at each corner, so each $\varepsilon_i = -\pi/2$. The sides do not turn, and the sum is $4 \cdot (-\pi/2) = -2\pi$.
:::

::: answer chk:gpc-convex
1. The curve is simple, and $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = \det\big((-\sin t, 2\cos t), (-\cos t, -2\sin t)\big) = 2 > 0$, so $\kappa_s > 0$ and the curve is convex.
2. The segments have $\kappa_s = 0$. Each half circle has $\kappa_s = 1$ on the length $\pi$. The total is $2\pi$, as @cor:gpc-plane-total predicts for a convex curve, although the curve is only of class $C^1$.
3. By @thm:gpc-fenchel, $2\pi \le \int_0^L \kappa\,ds \le L$.
:::

::: answer chk:gpc-isoperimetric
1. The rectangle has $A = 2$, $L = 6$ and $Q = 8\pi/36 = 2\pi/9 \approx 0.698$. The equilateral triangle has $Q_3 = \pi/(3\tan(\pi/3)) = \pi/(3\sqrt3) \approx 0.605$.
2. $A \le L^2/4\pi = 10\,000/4\pi \approx 795.8$ m², reached by a circle of radius $50/\pi \approx 15.9$ m.
3. The values $x(0) = r$ and $x(s_1) = -r$ make $\bar y$ continuous, since $\bar y = 0$ at both switching points, and they make the two integrals equal to $F(r) - F(-r) = \pi r^2/2$.
:::

::: answer chk:gpc-four-vertex
1. Between two neighbouring vertices $\kappa_s'$ is continuous and not $0$, so it has one sign. Once around the curve the sign is back at its start, so the number of changes is even.
2. For $b > 1$ the index is $1$, since $\boldsymbol{\gamma}' = ie^{it}(b + e^{it})$ and $b + e^{it}$ stays in the right half plane. The numerator of @eq:gpc-limacon-curvature has its least value $b^2 - 3b + 2 = (b - 1)(b - 2)$ at $t = \pi$. So the limaçon is an oval exactly for $b > 2$.
3. For $(t, t^4)$, $\kappa_s = 12t^2/(1 + 16t^6)^{3/2}$, with $d\kappa_s/dt = 24t(1 - 56t^6)/(1 + 16t^6)^{5/2}$. The vertices are at $t = 0$ and $t = \pm 56^{-1/6}$. The curve is not closed, so the theorem says nothing about it.
:::

::: answer chk:gpc-numeric
1. At each vertex $\mathbf{a}$ and $\mathbf{b}$ are orthogonal with $\det(\mathbf{a}, \mathbf{b}) = 1$, so each turning angle is $\pi/2$. The sum is $2\pi$, and the program returns $1$ and $1$.
2. With $n = 2$ the polygon is the segment from $(1, 0)$ to $(-1, 0)$ and back. At each vertex $\mathbf{b} = -\mathbf{a}$, so the turning angle is $\pi$, a cusp, and $-\pi$ would serve as well. The true tangent turns by $\pi$ between two samples, and the sample carries no information about the direction of the turn.
3. The inscribed polygon has the area $\frac{n}{2}ab\sin(2\pi/n) = \pi ab\big(1 - \frac{2\pi^2}{3n^2} + \dots\big)$, so the error falls like $1/n^2$. For $4000$ points it is about $2.6 \times 10^{-6}$.
:::

## Exercises

::: solution exr:gpc-ellipse-vertices
By @eq:gpc-ellipse-curvature the largest value is $a/b^2$, at the ends $(\pm a, 0)$ of the long axis, and the smallest is $b/a^2$, at $(0, \pm b)$. The osculating circles there have the radii $b^2/a$ and $a^2/b$. The ratio of the two values is $a^3/b^3$, so it is $4$ when $a/b = 4^{1/3} \approx 1.587$.
:::

::: solution exr:gpc-limacon-index
In complex notation $\boldsymbol{\gamma} = be^{it} + \frac12(e^{2it} + 1)$, so $\boldsymbol{\gamma}' = ie^{it}(b + e^{it})$. For $b = 2$ the factor $2 + e^{it}$ lies in the disc of radius $1$ about $2$, and its principal argument is continuous with equal values at the ends. The factor $ie^{it}$ turns once, so the index is $1$. For $b = \frac12$, $\boldsymbol{\gamma}' = ie^{2it}(1 + \frac12 e^{-it})$ gives $2$, as in @ex:gpc-index-examples.

The tangent is horizontal where $y' = 0$. Here $y = b\sin t + \frac12\sin 2t$, so $y' = 2\cos^2 t + b\cos t - 1$ and $\cos t = (-b \pm \sqrt{b^2 + 8})/4$. For $b = 2$ only $\cos t = (\sqrt3 - 1)/2 \approx 0.366$ is possible, at the two points $t \approx \pm 1.196$. For $b = \frac12$ both roots $0.593$ and $-0.843$ are possible, at the four points $t \approx \pm 0.936$ and $t \approx \pm 2.574$.
:::

::: solution exr:gpc-rounded-triangle
1. Over each side of $P$ the curve $C_\rho$ is the side moved out by $\rho$ along its outward normal. About each corner it is an arc of radius $\rho$ from the normal of one side to the normal of the next. So the angle of the arc is the exterior angle $\varepsilon_i$ of the corner. At the joins both pieces have the tangent orthogonal to the same normal, so $C_\rho$ is of class $C^1$. The arcs have $\kappa_s = 1/\rho$ and the lengths $\rho\varepsilon_i$, so the total curvature is $\sum \varepsilon_i = 2\pi$ by @ex:gpc-polygon-angles. Every tangent line of $C_\rho$ is a line $\mathbf{x} \cdot \mathbf{u} = c + \rho$, where $P$ lies in the half plane $\mathbf{x} \cdot \mathbf{u} \le c$ and $\mathbf{u}$ is a unit normal of a side or a corner. All points within $\rho$ of $P$ then satisfy $\mathbf{x} \cdot \mathbf{u} \le c + \rho$, so $C_\rho$ is convex.
2. The segments have the total length $p$ and the arcs $\rho\sum\varepsilon_i = 2\pi\rho$. The region consists of $P$, a rectangle of width $\rho$ over each side, of total area $p\rho$, and a sector of angle $\varepsilon_i$ at each corner, of total area $\frac12\rho^2\sum\varepsilon_i = \pi\rho^2$.
3. With $p = 4$ and $a = 1$, $L^2 - 4\pi A = (4 + 2\pi\rho)^2 - 4\pi(1 + 4\rho + \pi\rho^2) = 16 - 4\pi > 0$, for every $\rho$.
:::

::: solution exr:gpc-reflection-sign
1. The first column of $Q$ is a unit vector $\mathbf{e}(\alpha)$, and the second is a unit vector orthogonal to it, so $\pm J\mathbf{e}(\alpha)$. So $Q$ is the rotation $R_\alpha$, with $\det Q = 1$, or $R_\alpha S$ with $S = \operatorname{diag}(1, -1)$ and $\det Q = -1$. Rotations commute with $J$, which is a rotation too, and $SJ = -JS$ by direct computation. So $QJ = (\det Q)\,JQ$.
2. $\tilde{\mathbf{T}} = Q\mathbf{T}$, and $\tilde{\mathbf{T}}' = Q\mathbf{T}' = \kappa_s QJ\mathbf{T} = (\det Q)\kappa_s\,JQ\mathbf{T} = (\det Q)\kappa_s\,J\tilde{\mathbf{T}}$.
3. For $Q = R_\alpha S$, $Q\mathbf{e}(\theta) = \mathbf{e}(\alpha - \theta)$. So if $\theta$ is an angle function of the curve, $\alpha - \theta$ is one of its mirror image, and its change is $-(\theta(b) - \theta(a))$. This argument needs only class $C^1$.
:::

::: solution exr:gpc-rectangle-ratio
1. $A = ab$ and $L = 2(a + b)$, so $Q = 4\pi ab/4(a + b)^2 = \pi ab/(a + b)^2$. Since $4ab \le (a + b)^2$, with equality only for $a = b$, the square has the largest ratio, $\pi/4$.
2. A disc is convex, so if the curve lies in a closed disc of radius $R$, the region it bounds lies in the disc as well, and $A \le \pi R^2$. Each point of the curve is joined to a fixed point $\mathbf{p}$ of the curve by an arc of length at most $L/2$, and the chord is not longer than the arc. So the curve lies in the disc of radius $L/2$ about $\mathbf{p}$.
:::

::: solution exr:gpc-closed-condition
1. If $\boldsymbol{\beta}$ is closed with period $L$, then $\mathbf{e}(\theta(L)) = \mathbf{T}(L) = \mathbf{T}(0) = \mathbf{e}(\theta(0))$, so $\int_0^L \kappa = \theta(L) - \theta(0) \in 2\pi\mathbb{Z}$.
2. For $\kappa = 0$ the integral is $0$, but $\boldsymbol{\beta}(s) = \mathbf{p}_0 + s\,\mathbf{e}(\theta_0)$ is a line.
3. Since $\kappa$ has period $L$, $\theta(s + L) - \theta(s) = \int_0^L \kappa$ for all $s$. If this is $2\pi n$, then $\mathbf{e}(\theta)$ has period $L$, and $\boldsymbol{\beta}(s + L) - \boldsymbol{\beta}(s) = \int_s^{s+L} \mathbf{e}(\theta) = \int_0^L \mathbf{e}(\theta)$. So $\boldsymbol{\beta}$ has period $L$ if and only if this integral is $\mathbf{0}$. Then $\boldsymbol{\beta}' = \mathbf{e}(\theta)$ has period $L$ too. The converse is part 1 together with $\boldsymbol{\beta}(L) = \boldsymbol{\beta}(0)$.
4. For $\lvert c \rvert < 1$, $\kappa > 0$ and $\int_0^{2\pi} \kappa = 2\pi$. If $\boldsymbol{\beta}$ were closed, it would be an oval. For $c \ne 0$, $\kappa' = -c\sin s$ vanishes only at $s = 0$ and $s = \pi$, so the oval would have two vertices, against @thm:gpc-four-vertex.
:::

::: solution exr:gpc-parallel-curve
1. $\boldsymbol{\beta}_r' = \mathbf{T} - rJ\mathbf{T}' = \mathbf{T} - r\kappa_s J^2\mathbf{T} = (1 + r\kappa_s)\mathbf{T}$. Since $\kappa_s > 0$, the speed $1 + r\kappa_s$ is positive. The unit tangent is $\mathbf{T}$, so the angle function is the same $\theta$, and by @prop:gpc-angle-derivative in the arc length $\sigma$ of $\boldsymbol{\beta}_r$ the signed curvature is $d\theta/d\sigma = \kappa_s/(1 + r\kappa_s)$.
2. The length is $\int_0^L (1 + r\kappa_s)\,ds = L + 2\pi r$, since the index is $1$.
3. $(\boldsymbol{\beta} + rJ\mathbf{T})' = (1 - r\kappa_s)\mathbf{T}$, which is $\mathbf{0}$ where $\kappa_s = 1/r$. So the inner parallel curve is regular if and only if $1/r$ is not a value of $\kappa_s$, that is, $r < 1/\max\kappa_s$ or $r > 1/\min\kappa_s$. In the second case it runs backwards.
:::

::: solution exr:gpc-curvature-bound
1. By @thm:gpc-fenchel, $2\pi \le \int_0^L \kappa \le L/R$.
2. By @eq:gpc-index-integral, $2\pi\lvert n \rvert = \lvert \int_0^L \kappa_s \rvert \le L/R$.
3. The circle of radius $R$ run $\lvert n \rvert$ times has the length $2\pi R\lvert n \rvert$ and $\lvert \kappa_s \rvert = 1/R$.
:::

::: solution exr:gpc-epicycle-proof
1. $\boldsymbol{\gamma}' = ie^{it} + iak\,e^{ikt}$, so $\lVert \boldsymbol{\gamma}' \rVert \ge \lvert 1 - a\lvert k \rvert \rvert > 0$.
2. If $a\lvert k \rvert < 1$, write $\boldsymbol{\gamma}' = ie^{it}\big(1 + ak\,e^{i(k-1)t}\big)$. The second factor lies in the disc of radius $a\lvert k \rvert < 1$ about $1$, in the right half plane, so its principal argument is continuous and returns to its start value. The angle of a product is the sum of the angles, so the index is that of $ie^{it}$, which is $1$. If $a\lvert k \rvert > 1$, write $\boldsymbol{\gamma}' = iak\,e^{ikt}\big(1 + e^{i(1-k)t}/(ak)\big)$. The second factor again stays in the disc of radius $1/(a\lvert k \rvert) < 1$ about $1$, and $iak\,e^{ikt}$ has the angle function $kt + c$. So the index is $k$.
3. Its complex conjugate is $e^{it} + 0.4\,e^{-2it}$, with $k = -2$ and $a\lvert k \rvert = 0.8 < 1$, so of index $1$. Complex conjugation is the reflection in the real axis, so by @exr:gpc-reflection-sign the curve has index $-1$.
:::

::: solution exr:gpc-hemisphere-sharp
1. The equator $(\cos t, \sin t, 0)$ has length $2\pi$. For $\mathbf{m} = \pm\mathbf{e}_3$ all its points have $\mathbf{x} \cdot \mathbf{m} = 0$. Otherwise the projection $\mathbf{m}'$ of $\mathbf{m}$ to the plane $z = 0$ is not $\mathbf{0}$, and the point $-\mathbf{m}'/\lVert \mathbf{m}' \rVert$ of the equator has $\mathbf{x} \cdot \mathbf{m} < 0$.
2. If the curve lies in no open hemisphere, then for every unit $\mathbf{m}$ it has a point with $\mathbf{x} \cdot \mathbf{m} \le 0$ and, using $-\mathbf{m}$, a point with $\mathbf{x} \cdot \mathbf{m} \ge 0$. By the intermediate value theorem it meets the great circle $\mathbf{x} \cdot \mathbf{m} = 0$. Conversely, a curve in the hemisphere $\mathbf{x} \cdot \mathbf{m} > 0$ misses this great circle. The bound on the length is @lem:gpc-hemisphere.
3. By @eq:scv-kappa-tau-any the curvature in any parameter is $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert/\lVert \boldsymbol{\gamma}' \rVert^3$, and the total curvature is $\int_0^{2\pi} \kappa\,\lVert \boldsymbol{\gamma}' \rVert\,dt$. A quadrature with $4 \times 10^5$ points gives $6.462$ for $c = 0.1$, $8.950$ for $c = 0.6$ (@fig:gpc-indicatrix) and $10.107$ for $c = 1$. All exceed $2\pi \approx 6.283$, and the value approaches $2\pi$ as $c \to 0$, where the curve becomes a circle.
:::

::: solution exr:gpc-wirtinger
1. $\int_0^{2\pi} e^{i(l - k)s}\,ds$ is $2\pi$ for $l = k$ and $0$ otherwise. Multiply out $\overline{f}\,g$ and integrate term by term.
2. $f' = \sum ik\,c_k e^{iks}$, so by part 1, $\frac{1}{2\pi}\int \lvert f' \rvert^2 = \sum k^2\lvert c_k \rvert^2 \ge \sum \lvert c_k \rvert^2 = \frac{1}{2\pi}\int \lvert f \rvert^2$, since $c_0 = 0$ and $k^2 \ge 1$ for $k \ne 0$. Equality holds if and only if $c_k = 0$ for $\lvert k \rvert \ge 2$.
3. Integration by parts with the period gives $\frac{1}{2\pi}\int z' e^{-iks} = ik\,\frac{1}{2\pi}\int z\,e^{-iks} = ikc_k$. Since $\lvert z' \rvert = 1$, Parseval gives $1 = \sum k^2\lvert c_k \rvert^2$. Next, $\overline{z}\,z' = (xx' + yy') + i(xy' - yx')$, so by @eq:gpc-area, $A = \frac12\int_0^{2\pi} \operatorname{Im}(\overline{z}\,z')\,ds$. Parseval for the pair $z, z'$ gives $\frac{1}{2\pi}\int \overline{z}\,z' = \sum \overline{c_k}\,ikc_k = i\sum k\lvert c_k \rvert^2$, so $A = \pi\sum k\lvert c_k \rvert^2$.
4. For every integer $k$, $k \le k^2$, with equality only for $k = 0$ and $k = 1$. So $A \le \pi\sum k^2\lvert c_k \rvert^2 = \pi$. Equality forces $c_k = 0$ for all other $k$, so $z = c_0 + c_1e^{is}$, a circle.
:::

::: solution exr:gpc-limacon-vertices
1. With $\mathbf{e} = \mathbf{e}(t)$ and $\mathbf{e}' = J\mathbf{e}$: $\boldsymbol{\gamma}' = r'\mathbf{e} + rJ\mathbf{e}$ and $\boldsymbol{\gamma}'' = (r'' - r)\mathbf{e} + 2r'J\mathbf{e}$. Since $\det(\mathbf{e}, J\mathbf{e}) = 1$, $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = 2r'^2 - r(r'' - r)$, and $\lVert \boldsymbol{\gamma}' \rVert^2 = r'^2 + r^2$. Use @eq:gpc-signed-formula.
2. With $r = b + \cos t$: $r^2 + r'^2 = b^2 + 1 + 2b\cos t = D$ and $r^2 + 2r'^2 - rr'' = b^2 + 2 + 3b\cos t = N$. Then $d\kappa_s/dt = -\sin t\,\big(3bD^{-3/2} - 3bN D^{-5/2}\big) = 3b\sin t\,(N - D)D^{-5/2}$, and $N - D = 1 + b\cos t$.
3. For $b > 2$ the curve is an oval by @chk:gpc-four-vertex. Its vertices are at $\sin t = 0$, the points $t = 0$ and $t = \pi$, and at $\cos t = -1/b$, two more points. At each of the four, $d\kappa_s/dt$ changes sign. For $1 < b < 2$ the limaçon is still simple, since $r > 0$, but $\kappa_s < 0$ near $t = \pi$, so it is not convex. It still has the same four vertices, as Kneser's theorem predicts.
:::

::: solution exr:gpc-rotation-compute
With $2000$ points the program returns $1$, $1$ and $3$, and @exr:gpc-epicycle-proof with $k = 3$ predicts index $1$ for $a < \frac13$ and $3$ for $a > \frac13$. With $100$ points and $a$ in steps of $0.001$, it fails only for $a = 0.334$ and $a = 0.335$, where it returns $1$ instead of $3$. For $a$ a little above $\frac13$ the curve has three small loops, near the points where $\boldsymbol{\gamma}'$ is almost $\mathbf{0}$. The loops are smaller than the distance between two samples, so the polygon has no loops, and its true index is $1$.
:::

::: solution exr:gpc-lean
The integrals are `integral_cos` and `integral_sin` of Mathlib, followed by the values of $\sin$ and $\cos$ at $0$ and $2\pi$:

```lean
open Real in
example : (∫ s in (0:ℝ)..2 * π, cos s) = 0 ∧ (∫ s in (0:ℝ)..2 * π, sin s) = 0 ∧
    (∫ s in (0:ℝ)..2 * π, (1:ℝ)) = 2 * π := by
  refine ⟨?_, ?_, ?_⟩
  · rw [integral_cos]; simp
  · rw [integral_sin]; simp
  · simp
```

The first two integrals are $\boldsymbol{\beta}(2\pi) - \boldsymbol{\beta}(0)$ in @eq:gpc-rebuild with $\kappa = 1$ and $\theta_0 = 0$, so the curve closes. The third is the total curvature $\int_0^{2\pi} \kappa\,ds$, which is $2\pi$, so the index is $1$.
:::

::: solution exr:gpc-hopf-paper
In Nr. 1 Hopf lifts a continuous map from a set that is star shaped about a point to the circle. He lifts along each ray from the centre and proves continuity from uniform continuity, as in our proof of @thm:gpc-lifting, which uses the segments from $\mathbf{p}_0$. In Nr. 2 he takes the triangle of pairs of parameters, starts at a point of the curve with the least ordinate and lets the chord direction run along the two other edges. The chord direction then turns by $\pi$ through the upper half of the circle and by $\pi$ through the lower half, which gives $\pm 2\pi$. He credits the theorem to Riemann, in the *Theorie der Abelschen Funktionen* of 1857, and names G. N. Watson, in 1916, for the first explicit statement with suitable hypotheses and a proof. Nr. 4 treats corners and cusps, as in @thm:gpc-hopf-piecewise.
:::

::: solution exr:gpc-whitney-paper
Theorem 1: two closed regular curves can be deformed into each other through closed regular curves if and only if they have the same rotation number. Whitney says that W. C. Graustein suggested the theorem and its proof. Theorem 2 is for a normal curve, one with finitely many crossing points, each a simple crossing, started at a point on the outside. Its rotation angle is $2\pi(\mu + N^+ - N^-)$. Here $\mu = \pm 1$ depends on the direction of the curve at the start, and $N^+$ and $N^-$ count the crossings of each of two kinds. The kind of a crossing depends on the order in which the two branches are passed. A simple closed curve has no crossings, so its index is $\mu = \pm 1$, which is @thm:gpc-hopf. The figure eight has one crossing, and its index $0$ is $\mu \mp 1$. The limaçon has one crossing, and its index $2$ is $1 + 1$.
:::

::: solution exr:gpc-hurwitz-paper
Nr. 2 is for convex curves. Hurwitz writes $L^2/4\pi - F$ as a sum of nonnegative terms in Fourier coefficients, which gives the inequality, with equality only when all these terms vanish, for the circle. Nr. 6 drops convexity. For any rectifiable closed curve with a parameter in proportion to arc length he expands $x$ and $y$ with the coefficients $a_k, b_k$ and $a'_k, b'_k$, and gets $L^2 = 2\pi^2\sum k^2(a_k^2 + a_k'^2 + b_k^2 + b_k'^2)$ and $F = \pi\sum k(a_k b'_k - a'_k b_k)$. Since $2\lvert a_k b'_k - a'_k b_k \rvert \le a_k^2 + a_k'^2 + b_k^2 + b_k'^2$ and $k \le k^2$, this gives $L^2 \ge 4\pi F$, as in @exr:gpc-wirtinger. Equality forces all coefficients with $k \ge 2$ to vanish, which leaves a circle. Nr. 1 gives the Parseval theorem for bounded integrable functions that this proof needs.
:::

::: solution exr:gpc-four-vertex-survey
Let $C$ be the smallest circle that contains the curve, of radius $R$. If all points of contact lay in an open half of $C$, a small move of $C$ away from them would free the curve, and then a smaller circle would contain it. So the contact set has at least two pieces, or it is an arc of $C$. At a contact point the curve touches $C$ from inside, so its curvature there is at least $1/R$. Between two neighbouring pieces of contact the curve runs inside $C$, and its curvature is less than $1/R$ somewhere. So $\kappa_s$ has a local maximum near each piece and a local minimum between neighbouring pieces, and $n$ pieces give $2n$ vertices. A further argument covers the case of an arc. Both proofs compare the curve with a simple figure. Our proof uses a line through two points where $\kappa_s'$ changes sign and the integrals of @lem:gpc-moment. Osserman uses a circle and the comparison of curvatures at points of contact.
:::
