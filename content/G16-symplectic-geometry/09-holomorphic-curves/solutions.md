---
title: Solutions
---

## Check yourself

::: answer chk:jhol-opening
1. The area is $\int_{|z| < R} (1 + k^2|z|^{2k - 2}) \, ds \, dt = \pi R^2 + k\pi R^{2k}$.
2. The lengths are the same as for $z^2$, and $u_s$, $u_t$ are again orthogonal with the same length. So the area is $3\pi$. The shadow in the plane of $w$ now has the opposite orientation, so $\int_{S'} \omega_0 = \pi - 2\pi = -\pi$. The tangent planes of $S'$ are not complex lines, except at $z = 0$, so the area and the integral may differ. The boundary curve is $(e^{i\theta}, e^{-2i\theta})$ and not that of $S$.
3. No. It is the area over the disc $|z| < 1$, where $|(z, z^2)|$ comes close to $\sqrt2$. The part in the unit ball is given by $|z|^2 + |z|^4 < 1$, that is, $|z|^2 < \tau = \frac12(\sqrt5 - 1)$. Its area is $\pi(\tau + 2\tau^2) = \pi(2 - \tau)$, about $1.3820\,\pi$.
:::

::: answer chk:jhol-compatible
1. With $-\omega$, since $(-\omega)(v, -Jw) = \omega(v, Jw)$.
2. The restriction to $K$ of a structure in $\mathcal{J}(M, \omega)$ is the restriction of a smooth field. A continuous field over $K$ need not be of this kind. For instance, let $K$ be a closed disc in a surface and let $J'$ be continuous but not differentiable at an interior point of $K$.
3. For a constant map we can take constant frames, so $c_1 = 0$. For $\zeta \mapsto \zeta^d$ we take the frames of @ex:jhol-chern-numbers at the point $\zeta^d$. The loop is $-\zeta^{2d}$, so $c_1 = 2d$.
4. It is $0$. The constant frame of $\mathbb{R}^{2n}$ serves over both $D_+$ and $D_-$, and the loop is constant.
:::

::: answer chk:jhol-integrable
1. We have $JE_2 = -E_1$ and $JE_3 = E_4$. So $N_J(E_2, E_3) = [-E_1, E_4] - J[-E_1, E_3] - J[E_2, E_4] - [E_2, E_3] = -E_4$. This agrees with $N_J(JE_1, E_3) = -JN_J(E_1, E_3) = -JE_3$.
2. Yes. Products of complex charts are complex charts of the product. The form $\omega \oplus \omega'$ is symplectic, and with $J \oplus J'$ it gives the inner product $g_J \oplus g_{J'}$.
3. No. A Kähler manifold has a symplectic form, and $S^1 \times S^3$ has none (@cor:darb-no-sphere).
:::

::: answer chk:jhol-equation
1. We have $u_s = a + b$ and $u_t = i(a - b)$. So $u_t = iu_s$ holds exactly if $b = 0$. The energy is $\frac12\pi(|a + b|^2 + |a - b|^2) = \pi(|a|^2 + |b|^2)$. The integral is $\pi$ times the determinant of $u$ as a real linear map, $\pi(|a|^2 - |b|^2)$. The difference is $2\pi|b|^2$.
2. By @prop:jhol-energy it is $\int (u \circ \varphi)^*\omega = \int \varphi^*(u^*\omega) = d\,E(u)$.
3. No. The form $\omega = d\lambda$ up to the sign is exact, so @cor:jhol-constant applies.
:::

::: answer chk:jhol-minimal
1. We have $\omega_0(v, w) = \langle iv, w\rangle = 1$, $|v|^2 = 1$, $|w|^2 = 2$ and $\langle v, w\rangle = 0$. So $|v \wedge w| = \sqrt2$. The value $1$ is smaller, so the span is not a complex line.
2. Each line gives a disc of the area $\pi s^2$. The quotient is $m\pi$.
3. The sets $\{|u| \le s\}$ have to be compact. This makes $a(s)$ finite and the set $O$ of regular values open. It makes $\{\rho \le s\}$ a compact surface with boundary, so that Stokes applies. And the flow of $\nabla\rho/|\nabla\rho|^2$ exists between two levels because the region between them is compact.
:::

::: answer chk:jhol-spheres
1. The point is $[0 : 1 : 1]$. Three points lie on a common line only if their vectors in $\mathbb{C}^3$ are dependent. So in general there is none.
2. As in the proof, the part in the torus is constant and $\varphi$ is holomorphic of degree $2$. So the spheres are $(\varphi(\zeta), c)$, where $\varphi$ is a holomorphic map of degree $2$. For example, $\varphi$ may be a quotient of two quadratic polynomials without a common zero.
3. Yes. We need only that $v$ is $J_N$-holomorphic with $\int v^*\omega_N = 0$, and this makes $v$ constant. The connectedness of $N$ makes the class $A$ independent of $c$.
:::

::: answer chk:jhol-bubbling
1. In the limit the energy is $\pi + \pi\tau/(1 + \tau)$. This is $\frac32\pi$ for $\tau = 1$.
2. We have $u_\varepsilon(\sqrt\varepsilon\,\eta) = [\varepsilon\eta^2 : \varepsilon : \sqrt\varepsilon\,\eta] = [\sqrt\varepsilon\,\eta : \sqrt\varepsilon/\eta : 1]$. On compact subsets of $\mathbb{C} \setminus \{0\}$ it converges to the constant $o = [0 : 0 : 1]$. This is the neck.
3. No. A sphere in $\mathbb{C}P^2$ has a symplectic area $m\pi$ with an integer $m$, so each nonconstant holomorphic one has at least the energy $\pi$. The sum of the energies is $2\pi$, so at most two are not constant.
:::

::: answer chk:jhol-moduli
1. Here $n = 2$ and $c_1 = 6$, so the dimension is $4 + 12 = 16$. A conic $[P_0 : P_1 : P_2]$ with quadratic polynomials has $9$ complex coefficients. A common factor does not count, and $2 \cdot (9 - 1) = 16$.
2. A line through $[a]$ is a complex plane that contains $a$. These planes are the lines in $\mathbb{C}^{n + 1}/\mathbb{C}a$, so they form a $\mathbb{C}P^{n - 1}$ of the real dimension $2n - 2$. The formula agrees: pairs of a line and a point on it have the dimension $2n + 2(n + 1) - 6 + 2 = 4n - 2$, and fixing the image of the point subtracts $2n$.
3. On a path of structures, spheres may appear or disappear in pairs. This keeps the parity and changes the number.
:::

## Exercises

::: solution exr:jhol-planes
The first plane contains $v = (1, 1)$ and $iv = (i, i)$. It is a complex line, and with $v/\sqrt2$ and $iv/\sqrt2$ the value is $1$. On the second plane all vectors are real, so $\omega_0 = 0$, and the plane is Lagrangian. In the third plane the two vectors are orthogonal, and $(i, 2)$ has the length $\sqrt5$. We have $\omega_0((1, 0), (i, 2)) = \langle (i, 0), (i, 2)\rangle = 1$. So the value on an orthonormal basis is $\frac{1}{\sqrt5}$. It is neither $0$ nor $\pm1$. By @lem:jhol-wirtinger the plane is not a complex line, and it is not Lagrangian.
:::

::: solution exr:jhol-cube
In $\mathbb{C}$ the energy is $\int |3\zeta^2|^2 = 9 \cdot 2\pi\int_0^R r^5 \, dr = 3\pi R^6$. For $\omega_{\mathrm{FS}}$ the map covers the disc $|w| < R^3$ three times. The disc has the area $\pi R^6/(1 + R^6)$ by @ex:darb-fs-chart. So the energy is $3\pi R^6/(1 + R^6)$. For $R = 1$ we get $3\pi$ and $\frac32\pi$. For $R \to \infty$ the first energy grows without a bound and the second tends to $3\pi$, the energy of a rational map of degree $3$.
:::

::: solution exr:jhol-identity
Let $f$ be a coordinate of $u$. If $f$ were not constant, then by the remarks after @lem:jhol-power-series it would not be constant on any open set that is not empty. So each coordinate is constant. If $u$ and $v$ agree on an open set, then $u - v$ is holomorphic and $0$ there, hence $0$ everywhere.
:::

::: solution exr:jhol-line-ball
Let $p$ be the point of $L$ closest to $0$. The points of $L$ in the ball have a distance less than $\sqrt{r^2 - \delta^2}$ from $p$. So $L \cap B^{2n}(r)$ is a round disc with the area $\pi(r^2 - \delta^2)$, and since $L$ is a complex line this is also the integral of $\omega_0$. The bound $\pi r^2$ holds only for $\delta = 0$. For $\delta > 0$ the center is not on the curve, and the theorem asks for this. With $p$ as the center it gives the exact area, since the ball of the radius $\sqrt{r^2 - \delta^2}$ around $p$ lies in $B^{2n}(r)$: if $|x - p| < \sqrt{r^2 - \delta^2}$ and $x \in L$, then $|x|^2 = \delta^2 + |x - p|^2 < r^2$.
:::

::: solution exr:jhol-surface
1. Near each point the Gram-Schmidt process gives a smooth positive orthonormal frame $e_1, e_2$. There $Je_1 = e_2$ and $Je_2 = -e_1$, so $J$ is smooth and $J^2 = -1$. For the area form $\theta$ we have $\theta(e_1, e_2) = 1 = g(Je_1, e_2)$, and both $\theta(v, w)$ and $g(Jv, w)$ are bilinear and antisymmetric. So $\theta(v, w) = g(Jv, w)$. Hence $\theta(v, Jw) = g(Jv, Jw) = g(v, w)$. So $J$ is compatible with $\theta$, and $g_J = g$.
2. Multiplication by $f$ does not change angles or the orientation, so $fg$ gives the same $J$. Conversely let $g$ and $g'$ give the same $J$. For $v \ne 0$ the vectors $v$ and $Jv$ are orthogonal and have the same length for both metrics. So $g(av + bJv, av + bJv) = (a^2 + b^2)g(v, v)$, and the same holds for $g'$. Hence $g' = fg$ with $f = g'(v, v)/g(v, v)$. For a local smooth field $v$ without zeros this shows that $f$ is smooth and positive.
:::

::: solution exr:jhol-s6
1. In a triple $(k, k + 1, k + 3)$ the differences $b - a$, $c - b$ and $a - c$ are $1$, $2$ and $4$ modulo $7$. So for $j - i \in \{1, 2, 4\}$ exactly one triple gives $e_i \times e_j$. For $j - i \in \{3, 5, 6\}$ we have $i - j \in \{4, 2, 1\}$, and antisymmetry gives the product. The number $\langle e_i \times e_j, e_k\rangle$ is $1$ if $(i, j, k)$ is a triple up to a cyclic change, it is $-1$ if $(j, i, k)$ is one, and it is $0$ otherwise. So it changes its sign when two indices are exchanged, and by linearity this holds for all vectors.
2. Both sides are quadratic in $x$, so it is enough to show for basis vectors $x$, $x'$, $y$
$$ x \times (x' \times y) + x' \times (x \times y) = \langle x, y\rangle x' + \langle x', y\rangle x - 2\langle x, x'\rangle y . $$

Let $x = x' = e_i$. For $y = e_i$ both sides are $0$. For $y = e_j$ with $j \ne i$ let $e_i \times e_j = \pm e_k$. Then $e_i \times e_k = \mp e_j$ by the rule for triples, and both sides are $-2e_j$.

Let $x = e_i$ and $x' = e_j$ with $i \ne j$. For $y = e_i$ the left side is $e_i \times (e_j \times e_i) = -e_i \times (e_i \times e_j) = e_j$, and so is the right side. The case $y = e_j$ is the same. If $y = \pm e_i \times e_j$, then both products on the left are $0$, because $e_j \times y$ is a multiple of $e_i$ and $e_i \times y$ one of $e_j$. The right side is $0$ too.

There remain the four other basis vectors $y$, where the right side is $0$. The rule does not change if we add $1$ to all indices. It also does not change if we double them: $(2k, 2k + 2, 2k + 6)$ is a cyclic change of $(m, m + 1, m + 3)$ with $m = 2k - 1$. The two operations take each pair with $j - i \in \{1, 2, 4\}$ to $(1, 2)$, and the claim is symmetric in $i$ and $j$. So let $i = 1$, $j = 2$. Then $e_1 \times e_2 = e_4$ and $y \in \{e_3, e_5, e_6, e_7\}$.

| $y$ | $e_2 \times y$ | $e_1 \times (e_2 \times y)$ | $e_1 \times y$ | $e_2 \times (e_1 \times y)$ |
|---|---|---|---|---|
| $e_3$ | $e_5$ | $e_6$ | $e_7$ | $-e_6$ |
| $e_5$ | $-e_3$ | $-e_7$ | $e_6$ | $e_7$ |
| $e_6$ | $e_7$ | $-e_3$ | $-e_5$ | $e_3$ |
| $e_7$ | $-e_6$ | $e_5$ | $-e_3$ | $-e_5$ |

The third and the fifth column cancel in each row.

3. Let $|x| = 1$ and let $y$ be orthogonal to $x$, that is, $y \in T_xS^6$. Then $\langle x \times y, x\rangle = -\langle x \times x, y\rangle = 0$, so $J_xy \in T_xS^6$. By part 2, $J_x^2y = -y$. The field $J$ is smooth, since the product is bilinear. No symplectic form can tame it, because $S^6$ has no symplectic form (@cor:darb-no-sphere).
:::

::: solution exr:jhol-product
We have $du = (du_1, du_2)$, so $du \circ j = J \circ du$ says $du_k \circ j = J_k \circ du_k$ for $k = 1, 2$. For the tensor, let $a = (a_1, a_2)$ and $b = (b_1, b_2)$ be tangent vectors at a point. Extend $a_k$ and $b_k$ to fields $X_k$ and $Y_k$ on $M_k$, and use $X = (X_1, X_2)$ and $Y = (Y_1, Y_2)$ on the product. The bracket of such fields is $([X_1, Y_1], [X_2, Y_2])$, since the fields of one factor do not depend on the other. So $N_J(a, b) = (N_{J_1}(a_1, b_1), N_{J_2}(a_2, b_2))$. This is $0$ for all $a$ and $b$ exactly if both tensors are $0$.
:::

::: solution exr:jhol-tensor
1. By the definition and $J^2 = -1$,
$$ \begin{aligned} N_J(JX, Y) &= -[X, JY] + J[X, Y] - J[JX, JY] - [JX, Y] \\ &= -J\big( [JX, JY] - J[JX, Y] - J[X, JY] - [X, Y] \big) . \end{aligned} $$
This is $-JN_J(X, Y)$. By antisymmetry $N_J(X, JY) = -N_J(JY, X) = JN_J(Y, X) = -JN_J(X, Y)$.
2. The brackets are $[J\partial_i, J\partial_j] = \sum_{k,l}\big( J^l_i\,\partial_lJ^k_j - J^l_j\,\partial_lJ^k_i \big)\partial_k$, $[J\partial_i, \partial_j] = -\sum_l \partial_jJ^l_i\,\partial_l$ and $[\partial_i, J\partial_j] = \sum_l \partial_iJ^l_j\,\partial_l$. So the coefficient of $\partial_k$ in $N_J(\partial_i, \partial_j)$ is
$$ \sum_l \big( J^l_i\,\partial_lJ^k_j - J^l_j\,\partial_lJ^k_i + J^k_l\,\partial_jJ^l_i - J^k_l\,\partial_iJ^l_j \big) . $$
3. The vectors $v, Jv, w, Jw$ are a basis of $T_xM$. By part 1, $N_J(v, Jv) = -JN_J(v, v) = 0$, and in the same way $N_J(w, Jw) = 0$. Also $N_J(Jv, w) = N_J(v, Jw) = -JN_J(v, w) = 0$ and $N_J(Jv, Jw) = J^2N_J(v, w) = 0$. So $N_J$ is $0$ on all pairs of basis vectors.
:::

::: solution exr:jhol-lagrangian
Let $v \in L \cap JL$. Then $v = Jw$ with $w \in L$, and $\omega(w, Jw) = \omega(w, v) = 0$, because $L$ is Lagrangian. Since $\omega$ tames $J$, $w = 0$ and $v = 0$. A complex line in $L$ would lie in $L \cap JL$, so there is none.

On $\mathbb{R}^4$ let $J\partial_{q_1} = \partial_{q_2}$, $J\partial_{q_2} = -\partial_{q_1}$, $J\partial_{p_1} = \partial_{p_2}$ and $J\partial_{p_2} = -\partial_{p_1}$. Then $J^2 = -1$. The plane of $\partial_{q_1}$ and $\partial_{q_2}$ is Lagrangian and a complex line. The form $\omega_0$ does not tame this $J$, since $\omega_0(\partial_{q_1}, J\partial_{q_1}) = 0$.
:::

::: solution exr:jhol-coordinates
Let $a = u_\zeta$ and $b = u_{\bar\zeta}$. Then $u_s = a + b$ and $u_t = i(a - b)$. The equation $u_t = J(u)u_s$ is $J_0(a - b) = J(a + b)$, that is, $(J + J_0)b = -(J - J_0)a$. At $0$ the matrix $J + J_0$ is $2J_0$. So it is invertible near $0$, and the equation is $b = -Wa$ with $W = (J + J_0)^{-1}(J - J_0)$, a smooth function of the point with $W(0) = 0$.

We have $(J - J_0)J_0 = JJ_0 + 1 = -J(J - J_0)$ and $(J + J_0)J_0 = JJ_0 - 1 = J(J + J_0)$. The second equation gives $(J + J_0)^{-1}J = J_0(J + J_0)^{-1}$. So $WJ_0 = -(J + J_0)^{-1}J(J - J_0) = -J_0W$. Hence $W$ is antilinear over $\mathbb{C}$, and $Wa = Q\bar a$ with a complex matrix $Q$ whose columns are the values of $W$ on the two basis vectors of $\mathbb{C}^2$. This gives $u_{\bar\zeta} + Q(u)\,\overline{u_\zeta} = 0$. For $Q = 0$ it is $u_{\bar\zeta} = 0$, the equations of Cauchy and Riemann.
:::

::: solution exr:jhol-harmonic
1. From $u_t = iu_s$ we get $u_{tt} = iu_{st} = i^2u_{ss} = -u_{ss}$. So $\Delta u = 0$, and this holds for the real and the imaginary parts. Then $\Delta|u|^2 = 2|u_s|^2 + 2|u_t|^2 + 2\langle u, \Delta u\rangle = 4|u_s|^2$.
2. Let $|u|$ have its maximum $R$ at $p$. If $R = 0$, then $u = 0$. Otherwise let $e = u(p)/R$, and let $f = \sum_k u_k\bar e_k$. This function is holomorphic with $|f| \le |u| \le R$ and $f(p) = R$. The image of $f$ lies in the disc of the radius $R$ and contains a boundary point of it, so $f$ is not an open map. Hence $f$ is the constant $R$. Since $|u| \le R$ and the component of $u$ along $e$ has the length $R$, we get $u = Re$.
3. Let the ball have the center $c$ and the radius $R$, and let $v = u - c$. The function $|v|$ has a maximum on the compact $\Sigma$. If it is taken at a boundary point, then $|v| \le R$. If it is taken at a point of the interior, then by part 2 $v$ is constant on the interior, which is connected. By continuity it is constant on $\Sigma$, and its value is a value on $\partial\Sigma$. So $|v| \le R$ again.
:::

::: solution exr:jhol-torus
As in @lem:jhol-least-area the sphere $u$ lifts to a map into $\mathbb{R}^{2n}$, and $\omega_T$ becomes the exact form $\omega_0$. So $\int u^*\omega_T = 0$, and $u$ is constant by @cor:jhol-constant. For $J_0$ take the Riemann surface $\Sigma = \mathbb{C}/(L\mathbb{Z} + iL\mathbb{Z})$ and $u(\zeta) = (\zeta, 0, \dots, 0)$. It is well defined, holomorphic and not constant. Its energy is $L^2$.
:::

::: solution exr:jhol-critical
Let $p \in \Sigma$, and let $\zeta$ be a chart with $\zeta(p) = 0$. Some coordinate of $u$ is not constant, and then it is not constant near $p$. So $u = u(p) + \zeta^kh$ with $k \ge 1$ and a holomorphic $h$ with $h(0) \ne 0$. The derivative is $u' = \zeta^{k - 1}(kh + \zeta h')$. The bracket is $kh(0) \ne 0$ at $p$, so $u' \ne 0$ for all small $\zeta \ne 0$. Hence points with $du = 0$ are isolated.

If $du_p \ne 0$, then some coordinate $f$ of $u$ has $f'(p) \ne 0$. By the inverse function theorem $f$ is injective near $p$, and so is $u$. The map $u(\zeta) = (\zeta^2, \zeta^3)$ has $u'(0) = 0$. It is injective: for $\zeta \ne 0$ the quotient of the two coordinates is $\zeta$, and only $\zeta = 0$ goes to $0$.
:::

::: solution exr:jhol-soap
1. Let $X$ have compact support in the ball, and let $\psi_t$ be its flow. By Sard's theorem there is an $s < r$ such that the support lies in $B(s)$ and $|x|$ has the regular value $s$ on $S$. Then $\Sigma = \{x \in S : |x| \le s\}$ is a compact Riemann surface with boundary, and its inclusion $u$ is holomorphic. The map $\psi_t \circ u$ agrees with $u$ near $\partial\Sigma$, so it is a competitor. By @thm:jhol-minimal its area has a minimum at $t = 0$, and its derivative there is $0$. For an orthonormal basis $e_1, e_2$ of $T_xS$ the vectors $d\psi_te_i = e_i + tD_{e_i}X + O(t^2)$ span a parallelogram with the squared area $1 + 2t\operatorname{div}_SX + O(t^2)$. So the derivative of the area is $\int_S \operatorname{div}_SX \, dA$.
2. Let $\varphi \colon [0, \infty) \to [0, 1]$ be smooth, $1$ near $0$ and $0$ on $[1, \infty)$, with $\varphi' \le 0$. For $s < r$ let $I(s) = \int_S \varphi(|x|/s) \, dA$. This is finite, since $S \cap \{|x| \le s\}$ is compact. The field $X = \varphi(|x|/s)\,x$ is smooth with compact support. With the part $x^T$ of $x$ tangent to $S$,
$$ \operatorname{div}_SX = 2\varphi(|x|/s) + \varphi'(|x|/s)\,\frac{|x^T|^2}{s|x|} . $$
Since $S$ is minimal, $|x^T| \le |x|$ and $\varphi' \le 0$,
$$ 2I(s) = -\int_S \varphi'(|x|/s)\,\frac{|x^T|^2}{s|x|} \, dA \le -\int_S \varphi'(|x|/s)\,\frac{|x|}{s} \, dA = s\,I'(s) . $$
So $I(s)/s^2$ does not fall. Take a sequence of such $\varphi$ that increases to the function that is $1$ on $[0, 1)$ and $0$ elsewhere. Then $I(s) \to a(s)$ by monotone convergence, so $a(s)/s^2$ does not fall. Near $0$ the surface is a graph over $T_0S$ whose derivative is $0$ at $0$. So $a(s) = \pi s^2(1 + o(1))$, and the limit is $\pi$.
3. Both proofs show that $a' \ge 2a/s$ in some form. In @thm:jhol-monotonicity this comes from the primitive $\alpha$ and the length of the boundary. Here it comes from the field $x$, which stretches the surface, and no symplectic form is needed. The second proof covers minimal surfaces in each $\mathbb{R}^m$. The first allows zeros of $du$ and curves that are not embedded.
:::

::: solution exr:jhol-double-line
1. Near a finite $\zeta$ the coordinates in the chart where the third coordinate is $1$ are $\varepsilon\zeta$ and $\zeta^2$. Near $\infty$ let $\eta = 1/\zeta$. Then $u_\varepsilon = [\varepsilon\eta : 1 : \eta^2]$. So $u_\varepsilon$ is holomorphic on $S^2$. The coordinate $\varepsilon\zeta$ determines $\zeta$, and only $\infty$ has the third coordinate $0$, so $u_\varepsilon$ is injective. The equation of the image is $x^2 = \varepsilon^2yz$. For $0 \le \lambda \le \varepsilon$ the maps $[\lambda\zeta : \zeta^2 : 1]$ join $u_\varepsilon$ to $u_0(\zeta) = [0 : \zeta^2 : 1]$. This map covers the line $x = 0$ twice and has the energy $2\pi$ by @ex:jhol-rational. So $E(u_\varepsilon) = 2\pi$.
2. In both charts the coordinates of $u_\varepsilon$ are polynomials in $\varepsilon$ and $\zeta$, or in $\varepsilon$ and $\eta$. So $u_\varepsilon \to u_0$ with all derivatives, uniformly on $|\zeta| \le 1$ and on $|\eta| \le 1$. The energy of the limit is $2\pi$, so nothing concentrates. What is lost is the injectivity: $u_0$ takes each value twice except at $0$ and $\infty$, and there $du_0 = 0$. The equation $x^2 = 0$ remembers the double line, and the set $\{x = 0\}$ does not.
:::

::: solution exr:jhol-rational-curves
1. Write $F = (P_0, P_1, P_2)$. Near a finite $\zeta_0$ some $P_k(\zeta_0) \ne 0$, and the other two quotients are holomorphic. Near $\infty$ we divide $F$ by $\zeta^d$ and get polynomials in $\eta = 1/\zeta$ that are not all $0$ at $\eta = 0$. So $u$ is holomorphic.

Let $G$ be another triple as in the exercise. We join $F$ and $G$ by $F_\lambda = (1 - \lambda)F + \lambda G$ with $\lambda \in \mathbb{C}$, and read values at $\infty$ after the division by $\zeta^d$. If $F(\zeta)$ and $G(\zeta)$ are dependent for infinitely many $\zeta$, then the polynomials $P_iR_j - P_jR_i$ are $0$, where $G = (R_0, R_1, R_2)$. Then $F$ and $G$ give the same map. Otherwise $F_\lambda(\zeta) = 0$ is possible only for finitely many $\zeta$, and for each of them with at most one $\lambda$, since $F(\zeta)$ and $G(\zeta)$ are not $0$. So a path from $0$ to $1$ in $\mathbb{C}$ can avoid these $\lambda$, and the two maps are homotopic.

Hence $u$ has the energy and the number $c_1$ of $\zeta \mapsto [\zeta^d : 1 : 0]$. This is a line composed with $\zeta \mapsto \zeta^d$. Its energy is $d\pi$ by @ex:jhol-rational. With the frames of @ex:jhol-chern-numbers at the point $\zeta^d$ the determinant is $-\zeta^{3d}$, so $c_1 = 3d$.

2. The triples have $3(d + 1)$ complex coefficients, and a common factor does not change $u$. So the maps have $3d + 2$ parameters. The Möbius maps have $3$, and $3d - 1$ remain. By @eq:jhol-dimension the expected real dimension without the parametrization is $4 + 6d - 6 = 2(3d - 1)$. The two numbers agree. This is a count of parameters. It does not prove that for another structure $J$ the space of spheres is a manifold.

3. The count suggests $3d - 1$ points, that is, $2$ points for $d = 1$ and $5$ points for $d = 2$. The proof is separate.

*Two points.* For $d = 1$ we have $F = \zeta a + b$. The vectors $a$ and $b$ are independent, since $b = ca$ would give the common zero $-c$, and $a = 0$ is excluded. So the image is a line, and each line occurs. By @prop:jhol-lines exactly one line goes through two points.

*Five points.* A conic is the zero set of a quadratic form $q \ne 0$ on $\mathbb{C}^3$. Such forms have $6$ coefficients, and each point gives one linear equation. So there is a form $q \ne 0$ that is $0$ at the five points $p_1, \dots, p_5$. Suppose that there are two independent ones. Let $\ell$ be the line through $p_1$ and $p_2$, and let $r$ be a third point of $\ell$. Some combination $q' \ne 0$ of the two forms is $0$ at $r$. On $\ell$ the form $q'$ is quadratic in two variables and has three zeros, so it is $0$ on $\ell$. Hence $q' = l\,l'$ with linear forms $l$, $l'$, where $\ell = \{l = 0\}$. The points $p_3, p_4, p_5$ are not on $\ell$, so they lie on the line $l' = 0$, against the assumption. So $q$ is unique up to a factor.

If the matrix of $q$ had a determinant $0$, then $q$ would be a product of two linear forms, and one of the two lines would contain three of the points. So $q$ is nondegenerate, and a linear change of coordinates makes it $xy - z^2$. The conic $xy = z^2$ is the image of $[\zeta^2 : 1 : \zeta]$: a point with $y \ne 0$ has the form $[z^2 : 1 : z]$, and $y = 0$ gives $[1 : 0 : 0]$, the value at $\infty$. The linear change turns this map into a triple of polynomials of degree at most $2$ as in the exercise.
:::

::: solution exr:jhol-hyperbola
The map is $u(\zeta) = (\zeta, \varepsilon/\zeta)$ with $|u'|^2 = 1 + \varepsilon^2|\zeta|^{-4}$. The condition $|\zeta|^2 + \varepsilon^2|\zeta|^{-2} < 1$ means $\tau_- < |\zeta|^2 < \tau_+$ with $\tau_\pm = \frac12(1 \pm \sqrt{1 - 4\varepsilon^2})$. With $|\zeta| = e^\sigma$ the area is
$$ 2\pi\int_{\sigma_-}^{\sigma_+} \big( e^{2\sigma} + \varepsilon^2e^{-2\sigma} \big) \, d\sigma , \qquad \sigma_\pm = \frac12\log\tau_\pm . $$
An antiderivative of the integrand is $\frac12(e^{2\sigma} - \varepsilon^2e^{-2\sigma})$. Since $\tau_+\tau_- = \varepsilon^2$, the integral is $\pi\big( (\tau_+ - \tau_-) - (\tau_- - \tau_+) \big) = 2\pi\sqrt{1 - 4\varepsilon^2}$.

| $\varepsilon$ | Simpson, $200$ intervals | $2\pi\sqrt{1 - 4\varepsilon^2}$ |
|---|---|---|
| $0.1$ | $6.156239$ | $6.156239$ |
| $0.01$ | $6.281929$ | $6.281929$ |
| $0.001$ | $6.283174$ | $6.283173$ |

The difference is less than $10^{-6}$ in each row. The limit is $2\pi$, the area of the two discs in which the lines $x = 0$ and $y = 0$ meet the ball. The function `Neck` in `examples/G16/curves` does this computation, with $\sigma$ shifted by $\frac12\log\varepsilon$.
:::

::: solution exr:jhol-lean
Let $m_{ij} = v_iw_j - v_jw_i$. The identity of Lagrange says that the right side is the sum of the six squares $m_{ij}^2$ with $i < j$, and the left side is $(m_{02} + m_{13})^2$. Since $m_{01}m_{23} - m_{02}m_{13} + m_{03}m_{12} = 0$, the difference of the two sides is $(m_{01} - m_{23})^2 + (m_{03} - m_{12})^2$. This is at least $0$. The program needs only these two squares as a hint.

```lean
example (v w : Fin 4 → ℝ) :
    (v 0 * w 2 + v 1 * w 3 - v 2 * w 0 - v 3 * w 1) ^ 2 ≤
      (∑ i, v i ^ 2) * (∑ i, w i ^ 2) - (∑ i, v i * w i) ^ 2 := by
  simp only [Fin.sum_univ_four]
  linarith [sq_nonneg (v 0 * w 1 - v 1 * w 0 - (v 2 * w 3 - v 3 * w 2)),
    sq_nonneg (v 0 * w 3 - v 3 * w 0 - (v 1 * w 2 - v 2 * w 1))]
```
:::
