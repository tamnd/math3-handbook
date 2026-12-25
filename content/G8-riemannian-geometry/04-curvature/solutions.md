---
title: Solutions
---

## Check yourself

::: answer chk:rcur-opening
1. There are $9$ second derivatives and $8$ coefficients $c$, and the difference is $1$.
2. The coefficients $c$ add $c^j_{ikl} + c^i_{jkl}$ to $\partial_k \partial_l g_{ij}(0)$. So the three terms change by $c^2_{112} + c^1_{122}$, $-c^2_{112}$ and $-c^1_{122}$, with the sum $0$.
:::

::: answer chk:rcur-tensor
1. $R_{1122} = 0$ and $R_{1123} = 0$, since the form is skew in the first two indices. The other two are $\mp K$ of a plane times an area squared.
2. $R$ is a symmetric form on $\Lambda^2$, which has the basis $e_1 \wedge e_2$, $e_1 \wedge e_3$, $e_2 \wedge e_3$. So $R_{1212}, R_{1313}, R_{2323}, R_{1213}, R_{1223}, R_{1323}$ are enough.
3. No. In an open set of the plane the transport along each closed curve is the identity. Around the vertex of a cone it is a rotation that is not the identity.
:::

::: answer chk:rcur-sectional
1. With $f = e^r$ we get $K = -f''/f = -1$.
2. All values from $0$ to $1/r^2$.
3. Take $\beta = 90^\circ - \alpha$. Then $K = 2 \sin^2\alpha \cos^2\alpha = \frac{1}{2} \sin^2 2\alpha$, and this is $\frac{1}{4}$ for $\alpha = 22.5^\circ$.
:::

::: answer chk:rcur-ricci
1. $\operatorname{Ric}$ is the metric of $S^2$ on the first factor and $0$ on $\mathbb{R}$, and $\operatorname{scal} = 2$. It is not Einstein.
2. $\operatorname{Ric} = \frac{3}{r^2} g$, so $r = \sqrt{3}$.
3. In the step from $d\lambda = \frac{n}{2} d\lambda$ to $d\lambda = 0$.
:::

::: answer chk:rcur-small
1. It is longer. By @eq:rcur-circle the length is about $0.2\pi (1 + \frac{0.01}{6})$, so the difference is about $0.00105$.
2. Their volume is $\omega_4 r^4 (1 + O(r^4))$. The first correction vanishes, although the manifold is not flat.
3. $g_{ij} = \delta_{ij} - \frac{k}{3} \big( |x|^2 \delta_{ij} - x^i x^j \big) + O(|x|^3)$.
:::

::: answer chk:rcur-submanifolds
1. Let $\nu = (x, y, 0)$ and let $\partial_\theta$ be the unit field along the circles. Then $\mathrm{II}(\partial_\theta, \partial_\theta) = -\nu$, and $\mathrm{II}(\partial_\theta, \partial_z) = \mathrm{II}(\partial_z, \partial_z) = 0$. So $K = \langle -\nu, 0 \rangle - 0 = 0$.
2. It is $1$, by @eq:rcur-gauss-sectional with $\mathrm{II} = 0$.
3. For an orthonormal basis $\mathrm{II}(e_2, e_2) = -\mathrm{II}(e_1, e_1)$. So $K = -|\mathrm{II}(e_1, e_1)|^2 - |\mathrm{II}(e_1, e_2)|^2 \le 0$.
:::

::: answer chk:rcur-computing
1. For $f'' = 0$, so $f(r) = ar + b$.
2. $\Delta u = 4$ and the plane has $K = 0$. So $K' = -4 e^{-2(x^2 + y^2)}$.
3. In such a chart $W = 0$. The metric is Einstein, so $R$ would be a multiple of $g \odot g$, and $K$ would be constant. But $K$ takes the values $0$ and $1$.
:::

::: answer chk:rcur-groups
1. The plane of $X = (X_1, X_2)$ and $Y = (Y_1, Y_2)$ is flat if $[X_1, Y_1] = 0$ and $[X_2, Y_2] = 0$. In the Lie algebra of $SU(2)$ this means that $X_i$ and $Y_i$ are proportional. So the flat planes are those spanned by some $(A, 0)$ and $(0, B)$.
2. $K_M \le K_N \le 0$ on them.
3. $\operatorname{Ric}(e_1, e_1) = \operatorname{Ric}(e_2, e_2) = 4 - 2\varepsilon^2$ and $\operatorname{Ric}(e_3, e_3) = 2\varepsilon^2$. So for $\varepsilon < \sqrt{2}$.
:::

::: answer chk:rcur-gauss-bonnet
1. $\chi(\mathbb{R}P^2) = 1$, so the integral is $2\pi$.
2. Those with $\chi < 0$. This excludes the sphere, $\mathbb{R}P^2$, the torus and the Klein bottle.
3. There are $4$ zeros of index $1$ at the vertices, $6$ of index $-1$ on the edges and $4$ of index $1$ in the faces. The sum is $2$.
:::

## Exercises

::: solution exr:rcur-sphere-line
Let $w$ be the unit vector along $\mathbb{R}$, and let $u, v$ be an orthonormal basis of the plane. As in @eq:rcur-product, $K = |u_1 \wedge v_1|^2$, the square of the area of the projection to $T S^2$. This is $\langle \nu, w \rangle^2$. All values from $0$ to $1$ occur.
:::

::: solution exr:rcur-sphere-ricci
$K = 1/r^2$, so $\operatorname{Ric} = \frac{n-1}{r^2} g$ and $\operatorname{scal} = \frac{n(n-1)}{r^2}$. We have $\operatorname{Ric} = g$ for $r = \sqrt{n-1}$.
:::

::: solution exr:rcur-r-fourth
With $f = r^2$ we get $K = -f''/f = -2/r^2$. It has no limit for $r \to 0$, so the metric does not extend. The condition $f'(0) = 1$ of Section 1.3 also fails.
:::

::: solution exr:rcur-ball-scal
$\sin r \cos r = \frac{1}{2} \sin 2r = r - \frac{2}{3} r^3 + \frac{2}{15} r^5 - \frac{4}{315} r^7 + \dots$. So the ratio is $1 - \frac{1}{5} r^2 + \frac{2}{105} r^4 - \dots$. By @eq:rcur-ball $\frac{\operatorname{scal}}{6 \cdot 5} = \frac{1}{5}$, and $\operatorname{scal} = 6$.
:::

::: solution exr:rcur-pair-symmetry
Write $xyzw$ for $R(x, y, z, w)$. Property 2 for the four cyclic orders of $x, y, z, w$ says
$$ \begin{aligned} xyzw + yzxw + zxyw &= 0 , & \quad yzwx + zwyx + wyzx &= 0 , \\ zwxy + wxzy + xzwy &= 0 , & \quad wxyz + xywz + ywxz &= 0 . \end{aligned} $$
Add all four. Since the form is skew in the last two arguments, $xyzw + xywz = 0$, and in the same way the terms that start with $yz$, $zw$ and $wx$ cancel. What remains is $zxyw + xzwy + wyzx + ywxz = 0$. By property 1 $xzwy = zxyw$ and $wyzx = ywxz = -ywzx$. So $2 \, zxyw - 2 \, ywzx = 0$, which is property 3 for $z, x, y, w$.
:::

::: solution exr:rcur-einstein-three
Let $\operatorname{Ric} = \lambda g$, and let $K_{ij} = K(e_i, e_j)$ for an orthonormal basis. Then $K_{12} + K_{13} = K_{12} + K_{23} = K_{13} + K_{23} = \lambda$. So $K_{12} = K_{13} = K_{23} = \frac{\lambda}{2}$. Each plane is spanned by the first two vectors of such a basis, so it has $K = \frac{\lambda}{2}$. By definition $\lambda$ is a constant.
:::

::: solution exr:rcur-product
1. By @exr:lcc-product $R(X, Y)Z = R_1(X_1, Y_1)Z_1 + R_2(X_2, Y_2) Z_2$. So $\operatorname{Ric}(Y, Z) = \operatorname{Ric}_1(Y_1, Z_1) + \operatorname{Ric}_2(Y_2, Z_2)$ and $\operatorname{scal} = \operatorname{scal}_1 + \operatorname{scal}_2$.
2. If and only if $\operatorname{Ric}_1 = \lambda g_1$ and $\operatorname{Ric}_2 = \lambda g_2$ with the same constant $\lambda$.
3. The product metric cannot: for $X$ tangent to $M_1$ and $Y$ tangent to $M_2$ we have $R(X, Y)Y = 0$, so $K(X, Y) = 0$.
:::

::: solution exr:rcur-torus-four
The fields $x_s = (-\sin s, \cos s, 0, 0)$ and $x_t = (0, 0, -\sin t, \cos t)$ are orthonormal. The second derivatives $x_{ss} = -(\cos s, \sin s, 0, 0)$ and $x_{tt} = -(0, 0, \cos t, \sin t)$ are normal to the torus, and $x_{st} = 0$. So $\mathrm{II}(x_s, x_s) = x_{ss}$, $\mathrm{II}(x_t, x_t) = x_{tt}$, $\mathrm{II}(x_s, x_t) = 0$ and $\vec{H} = -x$. Hence $K = \langle x_{ss}, x_{tt} \rangle - 0 = 0$.
:::

::: solution exr:rcur-so-three
1. The metric at the identity is an inner product on the Lie algebra, a space of dimension $3$, that all $\operatorname{Ad}(h)$ keep. By @thm:lgp-su2-so3 these maps are all rotations for the inner product of @ex:rmet-su2. They are transitive on its unit sphere. So the new norm is constant on this sphere, and the metric is a constant multiple $c^2$ of the metric of the unit sphere $S^3$. It has $K = 1/c^2$.
2. The three matrices $E_i$ of the rotations around the axes, with $E_i v = e_i \times v$, are orthonormal, and $[E_1, E_2] = E_3$ with its cyclic copies. For orthonormal $X, Y$ the bracket is the cross product, of length $1$. So $K = \frac{1}{4}$. Hence $SU(2)$ with the pulled back metric is a sphere of radius $2$ and has the volume $2\pi^2 \cdot 8$. It covers $SO(3)$ twice, so the volume of $SO(3)$ is $8\pi^2$.
:::

::: solution exr:rcur-zero-weyl
For constant curvature $k$ we have $R = \frac{k}{2} g \odot g$. This is $P \odot g$ with $P = \frac{k}{2} g$, so $W = 0$ by the uniqueness in @prop:rcur-decomposition.

The metric of $\mathbb{R}^n \setminus \{ 0 \}$ is $dr^2 + r^2 ds^2 = r^2 (dt^2 + ds^2)$ with $t = \log r$. So the metric $dt^2 + ds^2$ of $\mathbb{R} \times S^{n-1}$ is $e^{-2t}$ times a flat metric, and $W = 0$ by @prop:rcur-conformal. The product $S^1 \times S^{n-1}$ is locally isometric to $\mathbb{R} \times S^{n-1}$.

For $S^2 \times \mathbb{H}^2$ let $g_1$ and $g_2$ be the metrics of the factors, as forms on the product. Then $R = \frac{1}{2} g_1 \odot g_1 - \frac{1}{2} g_2 \odot g_2 = \frac{1}{2} (g_1 - g_2) \odot (g_1 + g_2)$. So $R = P \odot g$ with $P = \frac{1}{2}(g_1 - g_2)$, and $W = 0$.

For $S^2 \times S^2$ we have $\operatorname{Ric} = g$, so $P$ is a multiple of $g$. If $W$ were $0$, then $K$ would be constant. But it takes the values $0$ and $1$.
:::

::: solution exr:rcur-motions
1. Left translation by $(z_0, \varphi_0)$ is $(z, \varphi) \mapsto (e^{i\varphi_0} z + z_0, \varphi + \varphi_0)$. As complex numbers $E_1 = e^{i\varphi}$ and $E_2 = i e^{i\varphi}$, and the differential multiplies them by $e^{i\varphi_0}$. So they go to the same fields at the image point, and so does $E_3$. The metric is $dx^2 + dy^2 + d\varphi^2$, because $E_1, E_2$ is a rotated basis. This is flat.
2. We have $[E_1, E_2] = 0$, $[E_3, E_1] = E_2$ and $[E_2, E_3] = E_1$. For $e_1 = E_1$, $e_2 = \frac{1}{c} E_2$, $e_3 = E_3$ this is $[e_2, e_3] = \frac{1}{c} e_1$, $[e_3, e_1] = c \, e_2$, $[e_1, e_2] = 0$. In the notation of @exr:rcur-milnor $\mu_1 = \frac{1}{2}(c - \frac{1}{c}) = -\mu_2$ and $\mu_3 = \frac{1}{2}(c + \frac{1}{c})$. So the matrix of $\operatorname{Ric}$ is diagonal with the entries $-\frac{1}{2}(c^2 - c^{-2})$, $\frac{1}{2}(c^2 - c^{-2})$ and $-\frac{1}{2}(c - \frac{1}{c})^2$. The metric is flat only for $c = 1$.
:::

::: solution exr:rcur-heisenberg
1. Let $\theta^3 = dz - \frac{1}{2}(x \, dy - y \, dx)$. Under left translation by $(a, b, c)$ the form $dz$ becomes $dz + \frac{1}{2}(a \, dy - b \, dx)$, and $\frac{1}{2}(x \, dy - y \, dx)$ becomes $\frac{1}{2}((a + x) dy - (b + y) dx)$. So $\theta^3$ does not change, and $dx$, $dy$ do not either. The frame dual to $dx, dy, \theta^3$ is $E_1 = \partial_x - \frac{y}{2} \partial_z$, $E_2 = \partial_y + \frac{x}{2} \partial_z$, $E_3 = \partial_z$. Its only nonzero bracket is $[E_1, E_2] = \frac{1}{2} \partial_z + \frac{1}{2} \partial_z = E_3$.
2. This is the case $\lambda_1 = \lambda_2 = 0$, $\lambda_3 = 1$ of @exr:rcur-milnor, with $\mu_1 = \mu_2 = \frac{1}{2}$ and $\mu_3 = -\frac{1}{2}$. So $K(E_1, E_2) = -\frac{3}{4}$ and $K(E_1, E_3) = K(E_2, E_3) = \frac{1}{4}$. $\operatorname{Ric}$ is diagonal with $-\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}$. Both signs occur.
3. At $(at, bt, 0)$ the velocity is $a \partial_x + b \partial_y = aE_1 + bE_2$, since the terms with $\partial_z$ cancel. By the formula of Koszul $\nabla_{E_1} E_1 = \nabla_{E_2} E_2 = 0$ and $\nabla_{E_1} E_2 = \frac{1}{2} E_3 = -\nabla_{E_2} E_1$. So the derivative of $aE_1 + bE_2$ along itself is $\frac{1}{2} ab E_3 - \frac{1}{2} ab E_3 = 0$.
:::

::: solution exr:rcur-flat-hypersurface
Let $M \subseteq \mathbb{R}^{n+1}$ be compact, and let $p \in M$ be a point where $|x|$ is greatest. Then $p \ne 0$, since $M$ has more than one point. Let $v \in T_pM$ be a unit vector and $\gamma$ a curve in $M$ with $\gamma(0) = p$, $\gamma'(0) = v$. The function $|\gamma|^2$ has a maximum at $0$. So $\langle p, v \rangle = 0$, and $0 \ge \frac{1}{2} (|\gamma|^2)''(0) = |v|^2 + \langle \gamma''(0), p \rangle$. The first equation says that $\nu = -p/|p|$ is a unit normal vector. The second one says $\langle \mathrm{II}(v, v), \nu \rangle \ge \frac{1}{|p|}$, since $\langle \gamma''(0), \nu \rangle = \langle \mathrm{II}(v, v), \nu \rangle$. So all eigenvalues $\kappa_i$ of $S_\nu$ at $p$ are positive. By @eq:rcur-hypersurface $K(e_1, e_2) = \kappa_1 \kappa_2 > 0$, and $M$ is not flat.
:::

::: solution exr:rcur-warped-einstein
1. The derivative of $f'^2 + kf^2$ is $2f'(f'' + kf) = 0$. By @eq:rcur-warped-ricci $\operatorname{Ric}(\partial_r, \partial_r) = (n-1)k$ and $\operatorname{Ric}(\partial_r, X) = 0$. On $TN$ we get
$$ \operatorname{Ric} = \big( (n-2)(f'^2 + kf^2) + kf^2 - (n-2) f'^2 \big) g_N = (n-1) k f^2 g_N . $$
So $\operatorname{Ric} = (n-1) k \, g$.
2. Take $n = 5$, $k = 1$ and $f = \sin r$ for $0 < r < \pi$. The condition is $\operatorname{Ric}_N = 3 g_N$. The product $N = S^2(\frac{1}{\sqrt{3}}) \times S^2(\frac{1}{\sqrt{3}})$ satisfies it, because each factor has $K = 3$. Then $\operatorname{Ric} = 4g$. A plane with one direction from each factor has $K_N = 0$, so by @eq:rcur-warped it has $K = -\cot^2 r \ne 1$. But the planes with $\partial_r$ have $K = 1$.
:::

::: solution exr:rcur-milnor
1. The dual forms have $d\theta^1 = -\lambda_1 \theta^2 \wedge \theta^3$ and the cyclic copies. We have $\mu_1 + \mu_2 = \lambda_3$, and so on. The forms $\omega^1_2 = -\mu_3 \theta^3$, $\omega^2_3 = -\mu_1 \theta^1$, $\omega^3_1 = -\mu_2 \theta^2$ satisfy the first structure equation:
$$ -\omega^1_2 \wedge \theta^2 - \omega^1_3 \wedge \theta^3 = \mu_3 \, \theta^3 \wedge \theta^2 - \mu_2 \, \theta^2 \wedge \theta^3 = -\lambda_1 \, \theta^2 \wedge \theta^3 . $$
Then $\Omega^1_2 = d\omega^1_2 + \omega^1_3 \wedge \omega^3_2 = \mu_3 \lambda_3 \, \theta^1 \wedge \theta^2 + \mu_2 \mu_1 \, \theta^2 \wedge \theta^1$. So $K(e_1, e_2) = \mu_3(\mu_1 + \mu_2) - \mu_1 \mu_2$. In the same way $K(e_1, e_3) = \mu_2 (\mu_1 + \mu_3) - \mu_1 \mu_3$. The sum is $\operatorname{Ric}(e_1, e_1) = 2\mu_2 \mu_3$. Each $\Omega^i_j$ contains only $\theta^i \wedge \theta^j$, so $\operatorname{Ric}(e_i, e_j) = 0$ for $i \ne j$.
2. The product of the three numbers is $8 (\mu_1 \mu_2 \mu_3)^2 \ge 0$. If no $\mu_i$ is $0$, then an even number of them is negative: $(+, +, +)$ or $(+, -, -)$. If only $\mu_3 = 0$, then $2\mu_1 \mu_2 \ne 0$, and the other two vanish. If two $\mu_i$ are $0$, then all three numbers vanish.
3. The sum of two of the $\mu_i$ is some $\lambda_k > 0$, so at most one $\mu_i$ is $\le 0$. If all are positive, we get $(+, +, +)$, for example for $\lambda = (1, 1, 1)$. If one is negative, we get $(+, -, -)$, for example for $\lambda = (1, 1, 3)$. If one is $0$, we get $(+, 0, 0)$, for example for $\lambda = (1, 1, 2)$. The other two cases do not occur.
4. $\mu = (1, -1, 0)$, so $\lambda = (-1, 1, 0)$, gives $(-, 0, 0)$. $\mu = (1, 0, 0)$, so $\lambda = (0, 1, 1)$, gives $(0, 0, 0)$. Up to the order this is the flat metric of @exr:rcur-motions. The identity of Jacobi holds for all $\lambda_i$, because $[[e_1, e_2], e_3] = \lambda_3 [e_3, e_3] = 0$ and the cyclic copies vanish too.
:::

::: solution exr:rcur-chern
1. Let $(f_1, f_2)$ be a positive orthonormal frame on $U \subseteq M$ and $\beta = \langle \nabla f_1, f_2 \rangle$. Each unit vector over $U$ is $e = \cos\psi \, f_1 + \sin\psi \, f_2$, so $\pi^{-1}(U)$ has the coordinates of $U$ and the angle $\psi$. Along a curve $D_t e = (\psi' + \beta(\pi \circ e)') Je$. So $\alpha = d\psi + \pi^* \beta$. This is smooth, and $d\alpha = \pi^* d\beta = -\pi^*(K \, dA)$ as in the proof of @lem:rcur-index-sum. On a fibre $\alpha = d\psi$, with the integral $2\pi$.
2. Take $U$ around $p_j$, and let $C_r$ be the positive circle of radius $r$ around $p_j$ in a chart. Then $X^* \alpha = d(\psi \circ X) + \beta$. The integral of the first term is $2\pi$ times the index of $X$ at $p_j$, for all small $r$. The integral of $\beta$ over $C_r$ goes to $0$.
3. Let $M_r$ be $M$ without the open discs of radius $r$. Since $\pi \circ X$ is the identity, $d(X^* \alpha) = X^* d\alpha = -K \, dA$. The theorem of Stokes gives $\int_{M_r} K \, dA = \sum_j \int_{C_r} X^* \alpha$, where the circles have the orientation of the discs. For $r \to 0$ the left side goes to $\int_M K \, dA$, and the right side to $2\pi \sum_j \operatorname{ind}_{p_j}(X)$. If $X$ is a smooth field with isolated zeros, apply this to $X/|X|$.
:::

::: solution exr:rcur-schwarzschild
1. The program gives $\operatorname{scal} = 0$ up to $10^{-12}$. For a unit vector the values of $\operatorname{Ric}$ are $-\frac{2}{r^3}$ in the direction of $\partial_r$ and $\frac{1}{r^3}$ tangent to the spheres. The guess for all $m$ is $-\frac{2m}{r^3}$ and $\frac{m}{r^3}$.
2. Let $\rho$ be the arc length with $d\rho = (1 - \frac{2m}{r})^{-1/2} dr$, and let $f(\rho) = r$. Then $f' = (1 - \frac{2m}{r})^{1/2}$ and $f'' = \frac{m}{r^2}$, since $(f'^2)' = \frac{2m}{r^2} f'$. By @eq:rcur-warped with $K_N = 1$ the planes with $\partial_\rho$ have $K = -\frac{m}{r^3}$, and the planes tangent to the spheres have $K = \frac{1 - f'^2}{f^2} = \frac{2m}{r^3}$. The sums are $-\frac{2m}{r^3}$ and $-\frac{m}{r^3} + \frac{2m}{r^3} = \frac{m}{r^3}$, and $\operatorname{scal} = 0$.
:::

::: solution exr:rcur-lean
The solution of @exr:rcur-pair-symmetry, for the vectors $y, z, x, w$, adds four instances of property 2 and eight instances of property 1. The tactic `linarith` finds the coefficients.

```lean
example {V : Type*} (R : V → V → V → V → ℝ)
    (h₁ : ∀ x y z w, R x y z w = -R y x z w) (h₂ : ∀ x y z w, R x y z w = -R x y w z)
    (h₃ : ∀ x y z w, R x y z w + R y z x w + R z x y w = 0) (x y z w : V) :
    R x y z w = R z w x y := by
  linarith [h₃ y z x w, h₃ z x w y, h₃ x w y z, h₃ w y z x, h₂ z x y w, h₂ x w y z,
    h₂ w y z x, h₂ y z x w, h₁ x y z w, h₂ y x z w, h₁ w z x y, h₂ z w x y]
```
:::
