---
title: Solutions
---

## Check yourself

::: answer chk:rmet-opening
1. The speed is $1$, so the length is $2\pi$.
2. It is flat: in the coordinates $(\theta, z)$ its metric is $d\theta^2 + dz^2$. It is not bounded, so it has no point farthest from the origin.
:::

::: answer chk:rmet-frames
1. It is $(dx + x \, dy)^2 + dy^2$. So $\omega^1 = dx + x \, dy$, $\omega^2 = dy$ is an orthonormal coframe, and its frame is $E_1 = \partial_x$, $E_2 = \partial_y - x \, \partial_x$.
2. $\nabla x = e^{-2x} \partial_x$, so $|\nabla x| = e^{x} e^{-2x} = e^{-x}$.
:::

::: answer chk:rmet-warped
1. Yes. The function $\tanh$ is odd and smooth, with the derivative $1$ at $0$.
2. No. For $r > 0$ the function is $r + r^2$. An odd extension would be $r - r^2$ for $r < 0$, and its second derivative jumps from $-2$ to $2$ at $0$.
3. $2\pi \sin \frac{\pi}{6} = \pi$.
:::

::: answer chk:rmet-submersions
1. The horizontal lift of $\partial_t$ is $(\frac12, \frac12)$, with the square $\frac12$. So $c = \frac12$.
2. $2\pi$, since they are great circles of the unit sphere.
3. No. The horizontal lift of $\partial_x$ at $(x, y)$ is $\partial_x$, with the length $\frac1y$, which changes along the fibre.
:::

::: answer chk:rmet-quotients
1. Yes, the two lattices are equal, since $(1, 2) = (1, 0) + (0, 2)$.
2. The basis $(1, 1), (1, -1)$ is reduced, with the numbers $2, 0, 2$. It is a square torus with the side $\sqrt2$.
:::

::: answer chk:rmet-hyperbolic
1. $(\tanh \frac12, 0, \dots, 0)$, with $\tanh \frac12 = 0.4621$.
2. $\kappa(0) = -e + 2e = e$.
3. $\int_1^5 \frac{dy}{y} = \ln 5$.
:::

::: answer chk:rmet-symmetry
1. Yes. Use a rotation in the first factor and a translation in the second.
2. There $R_h = L_h$ for each $h$.
3. $\cosh d = 2$, so $d = \operatorname{arcosh} 2 = 1.3170$.
:::

::: answer chk:rmet-volume
1. $\frac12 \, \mathrm{vol}(S^3) = \pi^2$.
2. $2\pi \int_0^R \sinh r \, dr = 2\pi(\cosh R - 1)$.
3. $\int_0^1 \int_1^\infty \frac{dy}{y^2} \, dx = 1$.
:::

::: answer chk:rmet-computing
1. There are $16$: the $8$ steps for $m = 1$ and the $8$ steps $(\pm 1, \pm 2)$, $(\pm 2, \pm 1)$.
2. A path in the graph is a polygon, a piecewise smooth curve from $p$ to $q$, and the distance is the infimum of the lengths of all such curves.
:::

## Exercises

::: solution exr:rmet-sphere-matrix
The derivatives of the parametrization in $\theta$ and $\varphi$ are orthogonal, with the lengths $1$ and $\sin\theta$. So $(g_{ij}) = \begin{pmatrix} 1 & 0 \\ 0 & \sin^2\theta \end{pmatrix}$.

Let $\rho = \cot\frac{\theta}{2}$. Then $1 + \rho^2 = \sin^{-2}\frac{\theta}{2}$ and $d\rho = -\frac12 \sin^{-2}\frac{\theta}{2} \, d\theta$, so $d\theta = -\frac{2 \, d\rho}{1 + \rho^2}$. Also $\sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = \frac{2\rho}{1 + \rho^2}$. Hence
$$ g = d\theta^2 + \sin^2\theta \, d\varphi^2 = \frac{4}{(1 + \rho^2)^2} \big( d\rho^2 + \rho^2 d\varphi^2 \big) = \frac{4(du^2 + dv^2)}{(1 + u^2 + v^2)^2} , $$
and the matrix is $\frac{4}{(1 + u^2 + v^2)^2}$ times the unit matrix.
:::

::: solution exr:rmet-three-circles
The circle $r = 1$ in $dr^2 + f(r)^2 d\theta^2$ has the length $2\pi f(1)$. In $S^2$ it is $2\pi\sin 1 = 5.2871$, in $\mathbb{R}^2$ it is $2\pi = 6.2832$, and in $\mathbb{H}^2$ it is $2\pi\sinh 1 = 7.3840$.
:::

::: solution exr:rmet-saddle
The derivatives are $(1, 0, y)$ and $(0, 1, x)$. So $g_{11} = 1 + y^2$, $g_{12} = xy$, $g_{22} = 1 + x^2$. The determinant is $(1 + y^2)(1 + x^2) - x^2y^2 = 1 + x^2 + y^2$, and the density is $\sqrt{1 + x^2 + y^2}$.
:::

::: solution exr:rmet-double-sine
The function $f(r) = \sin 2r$ is odd, but $f'(0) = 2$. By @prop:rmet-rotational the metric is not smooth at $r = 0$. Near $0$, $f(r)$ is close to $2r$. So the metric looks like the cone of @ex:rmet-cone with $a = 2$, which has the total angle $4\pi$: two planes, cut along a half-line and glued crosswise.
:::

::: solution exr:rmet-inversion
As in @eq:rmet-inversion, $d\iota_x v = \frac{1}{|x|^2} \big( v - 2\frac{x \cdot v}{|x|^2} x \big)$, and the bracket is a reflection of $v$. So $|d\iota_x v| = |x|^{-2} |v|$, which is the claim. With $e^{2u} = |x|^{-2}$, that is, $u = -\ln|x|$,
$$ \iota^*(e^{2u}\bar{g}) = |\iota(x)|^{-2} \, \iota^*\bar{g} = |x|^2 |x|^{-4} \bar{g} = |x|^{-2} \bar{g} = e^{2u}\bar{g} . $$
In polar coordinates with $t = \ln r$ this metric is $dt^2 + ds^2$, a cylinder, and $\iota$ is $t \mapsto -t$.
:::

::: solution exr:rmet-ball-volume
By @eq:rmet-hyperbolic-polar and @eq:rmet-warped-volume the volume is $4\pi \int_0^r \sinh^2 t \, dt$. Since $\sinh^2 t = \frac12(\cosh 2t - 1)$, this is $4\pi \big( \frac14 \sinh 2r - \frac12 r \big) = \pi(\sinh 2r - 2r)$. By Taylor's formula it is $\frac43\pi r^3 + \frac{4}{15}\pi r^5 + \dots$, so for small $r$ it is a little larger than the volume $\frac43\pi r^3$ of the Euclidean ball. For $r = 2$ it is $73.167$, and the Euclidean ball has $33.510$.
:::

::: solution exr:rmet-lens-volume
The map $S^3 \to L(p, q)$ is a local isometry and a covering with $p$ sheets, so $2\pi^2 = \mathrm{vol}(S^3) = p \, \mathrm{vol}(L(p, q))$. An isometry keeps the volume (@prop:rmet-density). So isometric lens spaces have the same $p$.
:::

::: solution exr:rmet-product-composition
1. The vertical space at $(x_1, x_2)$ is the sum of the two vertical spaces, so the horizontal space is the sum of the two horizontal spaces. The differential $d\pi_1 \oplus d\pi_2$ keeps the inner product on each summand, and the summands are orthogonal.
2. Let $p \in M$. The kernel of $d(\rho \circ \pi)_p$ consists of the $v$ with $d\pi_p v \in \ker d\rho$. It contains $\ker d\pi_p$. So a horizontal vector $v$ of $\rho \circ \pi$ is horizontal for $\pi$. For $w \in \ker d\rho$ with the horizontal lift $\bar{w}$ to $p$, $\bar{w}$ is in the kernel of $d(\rho \circ \pi)_p$, so $\langle d\pi_p v, w \rangle = \langle v, \bar{w} \rangle = 0$. So $d\pi_p v$ is horizontal for $\rho$. Hence $|d\rho \, d\pi_p v| = |d\pi_p v| = |v|$.
:::

::: solution exr:rmet-hopf-volume
The derivatives in $\chi, \alpha, \beta$ are orthogonal with the lengths $1$, $\cos\chi$, $\sin\chi$. So $g = d\chi^2 + \cos^2\chi \, d\alpha^2 + \sin^2\chi \, d\beta^2$, and
$$ \mathrm{vol}(S^3) = \int_0^{2\pi} \! \int_0^{2\pi} \! \int_0^{\pi/2} \cos\chi \sin\chi \, d\chi \, d\alpha \, d\beta = 4\pi^2 \cdot \tfrac12 = 2\pi^2 . $$
The fibres are the curves on which $\alpha$ and $\beta$ grow with the same speed, so $T = \partial_\alpha + \partial_\beta$ is vertical, and $|T| = 1$. The horizontal part of $\partial_\alpha$ is $\partial_\alpha - \cos^2\chi \, T = \sin^2\chi \, \partial_\alpha - \cos^2\chi \, \partial_\beta$, with the square $\sin^4\chi\cos^2\chi + \cos^4\chi\sin^2\chi = \sin^2\chi\cos^2\chi$. It is the horizontal lift of $\partial_\delta$, where $\delta = \alpha - \beta$. So the metric of $\mathbb{C}P^1$ is $d\chi^2 + \frac14 \sin^2 2\chi \, d\delta^2$, and its area is $2\pi \int_0^{\pi/2} \frac12 \sin 2\chi \, d\chi = \pi$. The fibres have the length $2\pi$, and $2\pi \cdot \pi = 2\pi^2$.
:::

::: solution exr:rmet-torus-isometries
By the proof of @prop:rmet-flat-tori each isometry lifts to $x \mapsto Ax + c$ with $A \in O(2)$ and $A\Lambda = \Lambda$. By @eq:rmet-lattice-minima and $|a| < |b|$, the shortest nonzero vectors of $\Lambda$ are $a$ and $-a$. So $Aa = \pm a$. After a change to $-A$ we may assume $Aa = a$. Then $A$ is the identity or the reflection in the line of $a$. The reflection maps $b$ to $\frac{2\langle a, b \rangle}{|a|^2} a - b$. This is in $\Lambda$ only if $\frac{2\langle a, b \rangle}{|a|^2}$ is an integer, but it lies strictly between $0$ and $1$. So $A = \pm 1$.

If $\langle a, b \rangle = 0$, the reflection maps $b$ to $-b$. If $2\langle a, b \rangle = |a|^2$, it maps $b$ to $a - b$. If $|a| = |b|$, the reflection that exchanges $a$ and $b$ maps $\Lambda$ to itself. In these cases there are further isometries. The group of the matrices $A$ has at least $4$ elements, and it has $8$ for the square lattice and $12$ for the hexagonal lattice.
:::

::: solution exr:rmet-sl2
Suppose there is one, and let $h = \begin{pmatrix} 2 & 0 \\ 0 & \frac12 \end{pmatrix}$ and $X = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, a tangent vector at the unit element, since $\det(1 + tX) = 1$. Then $\operatorname{Ad}(h)X = hXh^{-1} = 4X$. By @eq:rmet-ad-invariant, $|X| = |4X| = 4|X|$, so $X = 0$, which is false.
:::

::: solution exr:rmet-so3-invariant
Let $\bar{g}$ be the round metric and $N$ the north pole. The rotations about the axis through $N$ act on $T_NS^2$ as all rotations of this plane. So $g_N(u, u)$ has the same value $c$ for each vector $u$ with $\bar{g}(u, u) = 1$, and $g_N = c \, \bar{g}_N$. For $p \in S^2$ there is $A \in SO(3)$ with $AN = p$. It is an isometry for both metrics, so $g_p = c \, \bar{g}_p$.
:::

::: solution exr:rmet-berger
1. Let the metric have the value $B$ at the unit element $e$. For $h \in SU(2)$ let $C_h(x) = hxh^{-1}$, and let $B'(X, Y) = B(\operatorname{Ad}(h)X, \operatorname{Ad}(h)Y)$. Since $C_h \circ L_x = L_{C_h(x)} \circ C_h$, the map $C_h$ is an isometry from the left-invariant metric of $B'$ to that of $B$: this holds at $e$, and left translations carry it to each point. It remains to choose $h$. On $T_eSU(2)$ the basis $X_1, X_2, X_3$ is orthonormal for $\frac12 \operatorname{Re} \operatorname{tr}(X^*Y)$. By the spectral theorem there is a second orthonormal basis $w_1, w_2, w_3$ for this product that is orthogonal for $B$. After a change of the sign of $w_3$ the map $X_i \mapsto w_i$ is a rotation. By @thm:lgp-su2-so3 each rotation is $\operatorname{Ad}(h)$ for some $h$. For this $h$, $B'(X_i, X_j) = B(w_i, w_j) = 0$ for $i \ne j$.
2. Let $k$ be the diagonal matrix with the entries $\lambda, \bar{\lambda}$, $|\lambda| = 1$. Then $\operatorname{Ad}(k)X_1 = X_1$, and $\operatorname{Ad}(k)$ rotates the plane of $X_2$ and $X_3$. So it keeps $B$, and $R_k$ is an isometry, as in the proof of @eq:rmet-ad-invariant. By @eq:lgp-su2, $Ak$ has the first column $(\lambda\alpha, \lambda\beta)$, so the fibres of $H$ are the sets $\{ Ak \}$. The vertical space at $A$ is spanned by $d(L_A)X_1$, and the horizontal space by $d(L_A)X_2$, $d(L_A)X_3$. Neither depends on $\epsilon$, nor does the metric on the horizontal space. For $\epsilon = 1$ the metric is that of $S^3$, and $\frac12 H$ is a Riemannian submersion. So it is one for each $\epsilon$. The fibre $t \mapsto A \exp(tX_1)$, $0 \le t \le 2\pi$, has the length $2\pi\epsilon$.
:::

::: solution exr:rmet-cpn-isotropic
Let $U \in U(n + 1)$. It is an isometry of $S^{2n+1}$ and maps the circle of $z$ to the circle of $Uz$. So it induces a bijection $[z] \mapsto [Uz]$, which is smooth by @cor:sie-characteristic, as is its inverse. It maps vertical spaces to vertical spaces, so horizontal ones to horizontal ones, and keeps the lengths there. Hence it is an isometry of $\mathbb{C}P^n$.

Let $u$ be a unit tangent vector at $[z]$, and $u'$ one at $[z']$, with the horizontal lifts $v$ to $z$ and $v'$ to $z'$. Then $z, v$ are orthonormal for the complex inner product, and so are $z', v'$. Extend both to orthonormal bases of $\mathbb{C}^{n+1}$. The matrix $U$ that maps the first basis to the second is unitary, and $Uz = z'$, $Uv = v'$. So the isometry maps $u$ to $u'$.
:::

::: solution exr:rmet-isothermal
Let $\omega = E \, dx + (F + iW) \, dy$. Since $F^2 + W^2 = EG$, we have $\omega\bar{\omega} = E^2 dx^2 + 2EF \, dx \, dy + EG \, dy^2 = E g$. We look for a function $w$ such that $dw$ is a multiple of $\omega$.

The power series of $E$, $F$ and $W$ converge for complex $x, y$ near $0$. Let $x = X(y, c)$ be the solution of $\frac{dx}{dy} = -\frac{F + iW}{E}$ with $X(0, c) = c$. It is analytic in $(y, c)$, and $\frac{\partial X}{\partial c} = 1$ at $y = 0$. By the implicit function theorem we can solve $x = X(y, c)$ for $c = w(x, y)$, an analytic function near $0$ with $w(x, 0) = x$. It is constant on each solution, so $-w_x \frac{F + iW}{E} + w_y = 0$. Hence
$$ dw = w_x \, dx + w_y \, dy = \frac{w_x}{E} \, \omega . $$
Now let $x, y$ be real and $w = u + iv$. Then $du^2 + dv^2 = dw \, d\bar{w} = \frac{|w_x|^2}{E^2} \, \omega\bar{\omega} = \frac{|w_x|^2}{E} \, g$. Since $w_x(0, 0) = 1$, the factor is positive near $0$. So $du^2 + dv^2$ is positive definite, $du$ and $dv$ are independent, and $(u, v)$ are coordinates near $0$. In them $g = \lambda(du^2 + dv^2)$ with $\lambda = \frac{E}{|w_x|^2}$.
:::

::: solution exr:rmet-revolution
1. The derivatives of $F$ in $r$ and $\theta$ are orthogonal, with the squares $f'^2 + z'^2$ and $f^2$. So $F$ induces $g$ exactly if $f'^2 + z'^2 = 1$.
2. If $z' > 0$, then $f'^2 = 1 - z'^2 < 1$. Conversely, let $|f'| < 1$ on $(0, L)$. Then $z' = \sqrt{1 - f'^2}$ is smooth and positive, and $F$ is injective, since $z$ increases. We must study the centres. Near $r = 0$, $f'$ is even with $f'(0) = 1$, so $1 - f'(r)^2 = r^2\chi(r)$ with a smooth even $\chi$ (@lem:rmet-even). Since $K = -\frac{f''}{f}$, the curvature at the centre is $-f'''(0)$, and $\chi(0) = -f'''(0) = K > 0$. So $z' = r\sqrt{\chi(r)}$ extends to a smooth odd function, and $z$ to a smooth even function of $r$. The function $\rho = f(r)$ is odd with $f'(0) = 1$, so its inverse is smooth and odd near $0$, and $z$ is a smooth even function $\zeta(\rho)$. By @lem:rmet-even, the surface near the centre is the graph $z = \zeta(\sqrt{x^2 + y^2})$ of a smooth function. The other centre is the same.
3. We have $K \, dV_g = -\frac{f''}{f} f \, dr \, d\theta$, so the integral is $-2\pi(f'(s) - f'(0)) = 2\pi(1 - f'(s))$. By part 1 it lies between $0$ and $4\pi$ for each $s$ if there is an $F$. Take $f(r) = \sin r \, (1 + \sin^2 r)$ on $(0, \pi)$. It is odd, $f'(0) = 1$, and $f(\pi - r) = f(r)$, so $g$ closes to a smooth metric on $S^2$. But $f(r) = r + \frac56 r^3 + \dots$, so $f'(r) > 1$ for small $r > 0$, and there is no $F$. Here $K = -5$ at the centres.
:::

::: solution exr:rmet-grid-error
The outputs are $1.763802$, $1.763767$ and $1.763746$, with the errors $0.001055$, $0.001019$ and $0.000999$. With $m = 10$ and $200$ steps the output is $1.762891$ and the error is $0.000144$, smaller by the factor $6.93$.

The size of this factor has a reason. A direction in a gap of the angle $a$ between two neighbouring steps costs an excess of at most about $a^2/8$. The slope of the geodesic runs through all values from $1$ to $-1$, so the part of the arc with directions in this gap is of order $a$. The gap adds a term of order $a^3$ to the error. The widest gaps lie beside the slopes $0$ and $\pm 1$. Their size is about $1/m$ beside $0$ and about $1/(2m)$ beside $\pm 1$. So the error is of order $1/m^3$, and we expect a factor near $8$ from $m = 5$ to $m = 10$. The mesh also adds an error, and the midpoint rule hides a part of it. With exact weights the factor at $200$ steps is only $2.6$.
:::

::: solution exr:rmet-lean-speed
By the quotient rule the derivatives are $\frac{2(1 - t^2)}{(1 + t^2)^2}$ and $\frac{-4t}{(1 + t^2)^2}$. The sum of the squares is $\frac{4(1 - t^2)^2 + 16t^2}{(1 + t^2)^4} = \frac{4(1 + t^2)^2}{(1 + t^2)^4}$, the square of $\frac{2}{1 + t^2}$.

In Lean the first two parts state the derivatives, and the third is the sum of the squares.

```lean
example (t : ℝ) :
    HasDerivAt (fun s : ℝ => 2 * s / (1 + s ^ 2))
      (2 * (1 - t ^ 2) / (1 + t ^ 2) ^ 2) t ∧
    HasDerivAt (fun s : ℝ => (1 - s ^ 2) / (1 + s ^ 2))
      (-4 * t / (1 + t ^ 2) ^ 2) t ∧
    (2 * (1 - t ^ 2) / (1 + t ^ 2) ^ 2) ^ 2
      + (-4 * t / (1 + t ^ 2) ^ 2) ^ 2 = (2 / (1 + t ^ 2)) ^ 2 := by
  have h : 1 + t ^ 2 ≠ 0 := by positivity
  have hsq : HasDerivAt (fun s : ℝ => s ^ 2) (2 * t) t := by
    simpa using hasDerivAt_pow 2 t
  have hlin : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
    simpa using (hasDerivAt_id t).const_mul 2
  have hd := hsq.const_add 1
  refine ⟨?_, ?_, ?_⟩
  · refine (hlin.div hd h).congr_deriv ?_
    ring
  · refine ((hsq.const_sub 1).div hd h).congr_deriv ?_
    ring
  · field_simp
    ring
```
:::
