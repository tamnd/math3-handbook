---
title: Solutions
---

## Check yourself

::: answer chk:tgt-smooth-maps
1. Here $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$, so $h \circ \varphi_S^{-1}(\mathbf{u}) = (1 - s)/(1 + s)$. Its gradient is $-4\mathbf{u}/(1 + s)^2$, which vanishes only at $\mathbf{u} = \mathbf{0}$, the north pole. The chart $\varphi_N$ gives the south pole as the second such point.
2. Yes. The local representative is $s \mapsto \psi\big( 2\psi^{-1}(s) \big) = (2s^{1/3})^3 = 8s$, which is smooth.
3. By @def:smf-real-projective-space, $\mathbb{R}P^2$ has the topology of the orbit space $S^2/\{ \pm 1 \}$. The map $S^2 \to \mathbb{R}P^2$ is the orbit map, which is continuous by the definition of the quotient topology.
:::

::: answer chk:tgt-velocities
1. The gradient of $x^2 + y^2$ at $(0, 1)$ is $(0, 2)$, so the tangent space is its kernel, the line of the vectors $(a, 0)$. The curve $t \mapsto (\sin 3t, \cos 3t)$ has the velocity $(3, 0)$ at $t = 0$.
2. The gradient of $xy$ is $(y, x, 0)$, which is $\mathbf{0}$ at $\mathbf{p}$, so $D_{\mathbf{v}} f(\mathbf{p}) = 0$. The gradient of $xyz$ is $(yz, xz, xy)$, also $\mathbf{0}$ at $\mathbf{p}$, so the answer is again $0$.
3. The curve is $\cos t \, \mathbf{p} + \sin t \, \mathbf{v}$, so its second derivative is $-\cos t \, \mathbf{p} - \sin t \, \mathbf{v}$. At $t = 0$ it is $-\mathbf{p}$, which points to the centre of the sphere.
:::

::: answer chk:tgt-derivations
1. Only the first. The second sends the constant $1$ to $1$, against @prop:tgt-constants. For the third, take $f = x$ and $g = y$: then $\partial_1 \partial_2 (xy)(\mathbf{0}) = 1$, while $f(\mathbf{0}) v(g) + g(\mathbf{0}) v(f) = 0$.
2. By @thm:tgt-basis, $v = 2 \, \partial/\partial x|_{\mathbf{0}} - \partial/\partial y|_{\mathbf{0}}$. The partial derivatives of $e^x \cos y$ at $\mathbf{0}$ are $1$ and $0$. So $v(e^x \cos y) = 2$.
3. Write $h = x - 1$ and $k = y - 1$. The formula of the proof gives $g_1 = \int_0^1 2(1 + th)(1 + tk) \, dt = 2 + h + k + 2hk/3$ and $g_2 = \int_0^1 (1 + th)^2 \, dt = 1 + h + h^2/3$. The factoring $x^2 y - 1 = (x - 1)(x + 1)y + (y - 1)$ gives a second answer, $g_1 = (x + 1)y$ and $g_2 = 1$. Both pairs have $g_1(\mathbf{a}) = 2$ and $g_2(\mathbf{a}) = 1$.
:::

::: answer chk:tgt-differential
1. The Jacobian matrix of $F$ is $\begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, which is $\begin{pmatrix} 2 & -2 \\ 2 & 2 \end{pmatrix}$ at $(1, 1)$. Its first column gives $dF_{(1, 1)}(\partial/\partial x) = 2 \, \partial/\partial x + 2 \, \partial/\partial y$ at $F(1, 1) = (0, 2)$.
2. By @eq:tgt-change-basis with $r = \sqrt{x^2 + y^2}$ and $\theta$ the angle, $\partial r/\partial x = \cos\theta$ and $\partial\theta/\partial x = -\sin\theta/r$. So $\partial/\partial x = \cos\theta \, \partial/\partial r - (\sin\theta/r) \, \partial/\partial\theta$.
3. The curve is $\gamma(t) = (2t, 0, t^2 - 1)/(t^2 + 1)$, with $\gamma(0) = (0, 0, -1)$, the south pole. Its derivative at $0$ is $(2, 0, 0)$.
:::

::: answer chk:tgt-tangent-bundle
1. Let $\tau(x, y) = (r, \theta)$ be the transition map from the Cartesian chart to the polar chart. At $(x, y) = (2, 0)$, $D\tau = \begin{pmatrix} x/r & y/r \\ -y/r^2 & x/r^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1/2 \end{pmatrix}$. So @eq:tgt-bundle-transition sends $(2, 0, v^1, v^2)$ to $(2, 0, v^1, v^2/2)$.
2. Yes. In a chart of $M$ and its natural chart of $TM$, the zero section has the local representative $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, which is smooth.
3. $TM$ has the dimension $2n$, so $T(TM)$ has the dimension $4n$.
:::

::: answer chk:tgt-inverse
1. The Jacobian determinant is $e^{2x} > 0$, so $F$ is a local diffeomorphism at each point of $\mathbb{R}^2$ by @thm:tgt-inverse-function. It is not one to one, since $F(x, y + 2\pi) = F(x, y)$. So it is not a diffeomorphism onto its image $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$.
2. In an angle chart on the source and a suitable angle chart on the target, the map is $\theta \mapsto 2\theta$, with the derivative $2 \ne 0$. So it is a local diffeomorphism. Each point $e^{i\alpha}$ has the two preimages $e^{i\alpha/2}$ and $-e^{i\alpha/2}$.
3. A homeomorphism need not have a derivative at any point, so the chain rule says nothing about it. The statement for homeomorphisms is the invariance of dimension of Brouwer [@brouwer1911b], and its proof needs algebraic topology.
:::

::: answer chk:tgt-cotangent
1. $df = 2xy \, dx + x^2 \, dy$, so $df_{(1, 2)} = 4 \, dx + dy$. On $\mathbf{v} = (1, -1)$ it gives $4 - 1 = 3$.
2. From $x = r\cos\theta$ and @eq:tgt-covector-change, $dx = \cos\theta \, dr - r\sin\theta \, d\theta$.
3. $SO(3)$ has the dimension $3$, so $T^*_pSO(3)$ has the dimension $3$. $T^*S^2$ has the dimension $4$, so each of its cotangent spaces has the dimension $4$.
:::

::: answer chk:tgt-link-g3
1. The point $(1, 0, 0)$ has $u = v = 0$. The partial derivatives are $\mathbf{x}_u = (-\sin u\cos v, \cos u\cos v, 0) = (0, 1, 0)$ and $\mathbf{x}_v = (-\cos u\sin v, -\sin u\sin v, \cos v) = (0, 0, 1)$. These are $d\iota(\partial/\partial u)$ and $d\iota(\partial/\partial v)$.
2. The rotation is the linear map $(x, y, z) \mapsto (-y, x, z)$, so its differential at $\mathbf{p}$ is the same linear map on the plane $\mathbf{p}^\perp$, the $yz$-plane. It maps this plane onto the $xz$-plane, the tangent plane at $(0, 1, 0)$, with $\mathbf{e}_2 \mapsto -\mathbf{e}_1$ and $\mathbf{e}_3 \mapsto \mathbf{e}_3$.
:::

## Exercises

::: solution exr:tgt-height-south
In the chart $\varphi_S$, $\hat{h}(\mathbf{u}) = (1 - s)/(1 + s)$ with $s = \lVert \mathbf{u} \rVert^2$. So
$$ \frac{\partial \hat{h}}{\partial u^i} = \frac{-2u^i (1 + s) - 2u^i (1 - s)}{(1 + s)^2} = -\frac{4u^i}{(1 + s)^2} . $$
By @eq:tgt-differential-coordinates, the matrix of $dh_p$ is the row $-4(u^1, u^2)/(1 + s)^2$. It vanishes only at $\mathbf{u} = \mathbf{0}$, the north pole. On the $u^1$-axis, $\lvert dh_p(\partial/\partial u^1|_p) \rvert = 4\lvert u \rvert/(1 + u^2)^2$. The derivative of $u/(1 + u^2)^2$ is $(1 - 3u^2)/(1 + u^2)^3$, so the largest value is at $u = \pm 1/\sqrt{3}$. The value is $3\sqrt{3}/4$, at the points $(\pm\sqrt{3}/2, 0, 1/2)$ of latitude $\pi/6$.
:::

::: solution exr:tgt-spherical
The coordinate vectors are the columns of the Jacobian matrix of $(\rho, \theta, \phi) \mapsto (x, y, z)$, by @eq:tgt-change-basis:
$$ \frac{\partial}{\partial\rho} = \cos\phi\cos\theta \, \frac{\partial}{\partial x} + \cos\phi\sin\theta \, \frac{\partial}{\partial y} + \sin\phi \, \frac{\partial}{\partial z} , \qquad \frac{\partial}{\partial\theta} = -\rho\cos\phi\sin\theta \, \frac{\partial}{\partial x} + \rho\cos\phi\cos\theta \, \frac{\partial}{\partial y} , $$
$$ \frac{\partial}{\partial\phi} = -\rho\sin\phi\cos\theta \, \frac{\partial}{\partial x} - \rho\sin\phi\sin\theta \, \frac{\partial}{\partial y} + \rho\cos\phi \, \frac{\partial}{\partial z} . $$
With the components as vectors of $\mathbb{R}^3$, the dot products are $-\rho\cos^2\phi \sin\theta\cos\theta + \rho\cos^2\phi\sin\theta\cos\theta = 0$, then $-\rho\sin\phi\cos\phi(\cos^2\theta + \sin^2\theta) + \rho\sin\phi\cos\phi = 0$, and $\rho^2\cos\phi\sin\phi(\sin\theta\cos\theta - \sin\theta\cos\theta) = 0$. The lengths squared are $1$, $\rho^2\cos^2\phi$ and $\rho^2$.
:::

::: solution exr:tgt-powers
For $k = 1$ the formula reads $v(f) = v(f)$. If it holds for $k - 1$, then @eq:tgt-leibniz gives
$$ v(f^k) = v(f \cdot f^{k-1}) = f(p) \, (k - 1) f(p)^{k-2} v(f) + f(p)^{k-1} v(f) = k f(p)^{k-1} v(f) . $$
If $f(p) \ne 0$, then $f \ne 0$ on an open set $U \ni p$, and $1/f$ is smooth on $U$. By @prop:tgt-local and @prop:tgt-open-subset, $v$ acts on smooth functions on $U$. From $f \cdot (1/f) = 1$ on $U$ and @prop:tgt-constants, $0 = f(p) \, v(1/f) + v(f)/f(p)$. So $v(1/f) = -v(f)/f(p)^2$.
:::

::: solution exr:tgt-equator
On the equator $z = 0$, so $\varphi_N(\gamma(t)) = (\cos t, \sin t)/(1 - 0) = (\cos t, \sin t)$. Its derivative gives
$$ \gamma'(t) = -\sin t \, \frac{\partial}{\partial u^1}\Big|_{\gamma(t)} + \cos t \, \frac{\partial}{\partial u^2}\Big|_{\gamma(t)} . $$
The inverse chart is $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$. At a point with $s = 1$ its partial derivatives give the matrix with the rows $(1 - (u^1)^2, \, -u^1 u^2)$, $(-u^1 u^2, \, 1 - (u^2)^2)$ and $(u^1, u^2)$. So $d\iota(\mathbf{w}) = \big( \mathbf{w} - (\mathbf{u} \cdot \mathbf{w})\mathbf{u}, \, \mathbf{u} \cdot \mathbf{w} \big)$. With $\mathbf{u} = (\cos t, \sin t)$ and $\mathbf{w} = (-\sin t, \cos t)$, $\mathbf{u} \cdot \mathbf{w} = 0$, and $d\iota\big( \gamma'(t) \big) = (-\sin t, \cos t, 0)$. This is the derivative of $\iota \circ \gamma$, as @prop:tgt-level-set says.
:::

::: solution exr:tgt-antipodal
The map $a$ sends $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$ to $(-2\mathbf{u}, 1 - s)/(s + 1)$. This point has $1 + z = 2/(1 + s)$, and $\varphi_S(x, y, z) = (x, y)/(1 + z)$. So $\varphi_S \circ a \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. The matrix of $da_p$ in these charts is $-I$, with the determinant $1$. The map $a$ is the restriction of the linear map $-I$ of $\mathbb{R}^3$. So $da_{\mathbf{p}}$ is $\mathbf{v} \mapsto -\mathbf{v}$, from $\mathbf{p}^\perp$ onto $(-\mathbf{p})^\perp = \mathbf{p}^\perp$. Chapter 9 shows that $a$ reverses the orientation of $S^2$; the determinant $1$ here comes from the two charts, which have opposite orientations.
:::

::: solution exr:tgt-odd-powers
Let $F = \psi_l^{-1} \circ \psi_k \colon \mathbb{R}_k \to \mathbb{R}_l$, the map $t \mapsto (t^k)^{1/l}$ with the real odd root. Its local representative in the charts $\psi_k$ and $\psi_l$ is $\psi_l \circ F \circ \psi_k^{-1} = \mathrm{id}$, and that of $F^{-1}$ is also the identity. So $F$ is a diffeomorphism. The identity map $\mathbb{R}_k \to \mathbb{R}_l$ has the local representative $s \mapsto (s^{1/k})^l = s^{l/k}$. If $k$ divides $l$, this is the power $s^m$ with $m = l/k$, which is smooth. If $l$ divides $k$ and $l < k$, it is $s^{1/m}$ with the odd integer $m = k/l > 1$, which has no derivative at $0$. So in the second case the identity is smooth only when $k = l$.
:::

::: solution exr:tgt-rp1
On $(-\pi/2, \pi/2)$ the angle chart is the inverse of $\theta \mapsto (\cos\theta, \sin\theta)$, onto the points with $x > 0$. Then $\pi(\cos\theta, \sin\theta) = [\cos\theta : \sin\theta]$ has the affine coordinate $\sin\theta/\cos\theta = \tan\theta$. Its derivative is $\sec^2\theta \ge 1$, so $\pi$ is a local diffeomorphism at each point with $x > 0$. On $(\pi/2, 3\pi/2)$ the representative is again $\tan$, for the points with $x < 0$. At $(0, \pm 1)$ use the angle chart on $(0, \pi)$ or $(\pi, 2\pi)$ and the chart $[x : y] \mapsto x/y$. The representative is $\cot$, with the derivative $-\csc^2\theta \ne 0$. By @exr:smf-rp1, the map $Q$ of Chapter 1 sends $[\cos\theta : \sin\theta]$ to $(\cos 2\theta, \sin 2\theta)$. So $Q \circ \pi$ is the map $z \mapsto z^2$ of $S^1$ in complex notation.
:::

::: solution exr:tgt-circle-bundle
1. For $\mathbf{p} = (\cos\theta, \sin\theta)$, a vector $\mathbf{v}$ is orthogonal to $\mathbf{p}$ exactly when $\mathbf{v} = t(-\sin\theta, \cos\theta)$, and then $t = -p^2 v^1 + p^1 v^2$. So $\chi$ is a bijection onto $\theta(W) \times \mathbb{R}$, with the inverse $(\theta, t) \mapsto \big( (\cos\theta, \sin\theta), \, t(-\sin\theta, \cos\theta) \big)$. This inverse is smooth into $\mathbb{R}^4$. An angle function is smooth on the open cone over $W$ in $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, so $\chi$ is the restriction of a smooth map on an open set of $\mathbb{R}^4$. Thus each $\chi$ is a homeomorphism, the charts cover $E$, and $E$ is Hausdorff and second countable as a subset of $\mathbb{R}^4$. By @lem:smf-ambient-charts any two of these charts are smoothly compatible.
2. In the natural chart of the angle chart, a point of $TS^1$ is $(\theta, a)$, the vector $a \, \partial/\partial\theta$. Its image under the first map is $\big( \mathbf{p}, a(-\sin\theta, \cos\theta) \big)$, whose chart $\chi$ gives $(\theta, a)$. So the local representative is the identity, and the map is a diffeomorphism. The second map has the representative $(\theta, t) \mapsto (\theta, t)$ in the angle chart and $\chi$, so it is a diffeomorphism too.
:::

::: solution exr:tgt-column-e1
For small $\mathbf{w}$, $c^{-1}(\mathbf{w}) = I - 2\hat{\mathbf{w}} + O(\lVert \mathbf{w} \rVert^2)$, as in @ex:tgt-column-differential. Since $\hat{\mathbf{w}}\mathbf{e}_1 = \mathbf{w} \times \mathbf{e}_1 = (0, w^3, -w^2)$, the local representative is
$$ \mathbf{w} \mapsto (y, z) = (-2w^3, \, 2w^2) + O(\lVert \mathbf{w} \rVert^2) . $$
So the matrix of $dG_I$ is $\begin{pmatrix} 0 & 0 & -2 \\ 0 & 2 & 0 \end{pmatrix}$. It has rank $2$, and its kernel is spanned by $\partial/\partial w^1|_I$. These are the velocities at $I$ of the rotations about the $x$-axis, which fix $\mathbf{e}_1$.
:::

::: solution exr:tgt-integral
$L(f) = f(1) - f(0)$ by the fundamental theorem of calculus, so $L$ is linear. Suppose $L$ is a derivation at $p$. With $f = g = x$, @eq:tgt-leibniz gives $L(x^2) = 1 = 2p \cdot L(x) = 2p$, so $p = 1/2$. With $f = x$ and $g = x^2$ it gives $L(x^3) = 1 = p \cdot L(x^2) + p^2 L(x) = 1/2 + 1/4$, a contradiction.

Now let $v$ be a derivation at $p$ and at $q$, with $p \ne q$. For each $f$, the Leibniz rules with $g = f$ give $2f(p) v(f) = v(f^2) = 2f(q) v(f)$. So $v(f) = 0$ when $f(p) \ne f(q)$. In particular $v(x) = 0$. If $f(p) = f(q)$, then $f + x$ takes different values at $p$ and $q$, so $v(f) = v(f + x) - v(x) = 0$.
:::

::: solution exr:tgt-dtheta
At $\mathbf{p} = (\cos\theta, \sin\theta)$, $\omega_{\mathbf{p}}(\mathbf{v}) = -p^2 v^1 + p^1 v^2$ is a linear form on $\mathbb{R}^2$. The map $\omega_{\mathbf{p}} \circ d\iota_p$ is a linear form on $T_pS^1$, the covector of the statement. By @ex:tgt-circle-bundle, $d\iota(\partial_\theta|_p) = (-\sin\theta, \cos\theta)$, so $\omega_p(\partial_\theta|_p) = \sin^2\theta + \cos^2\theta = 1$. For an angle chart $\theta$, $d\theta_p(\partial_\theta|_p) = 1$ too, and $T^*_pS^1$ has the dimension $1$. So $\omega_p = d\theta_p$ for each angle chart at $p$. In the natural chart of an angle chart, the map $S^1 \times \mathbb{R} \to T^*S^1$, $(p, t) \mapsto (p, t\omega_p)$, has the representative $(\theta, t) \mapsto (\theta, t)$. So it is a diffeomorphism. The covector field $\omega$ is defined on all of $S^1$, but no function $\theta$ is, and Chapter 10 makes this precise.
:::

::: solution exr:tgt-hadamard-star
1. For $\mathbf{x} \in U$ the segment $\mathbf{a} + t(\mathbf{x} - \mathbf{a})$, $0 \le t \le 1$, lies in $U$. Let
$$ g_i(\mathbf{x}) = \int_0^1 \frac{\partial f}{\partial x^i}\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt . $$
The integrand is smooth in $(t, \mathbf{x})$, so $g_i$ is smooth by @lem:tech-differentiate-under, and $g_i(\mathbf{a}) = \partial f/\partial x^i(\mathbf{a})$. By the fundamental theorem of calculus and the chain rule, $f(\mathbf{x}) - f(\mathbf{a}) = \int_0^1 \frac{d}{dt} f\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt = \sum_i (x^i - a^i) g_i(\mathbf{x})$.
2. For $n = 1$ and $x \ne a$, $g(x) = (f(x) - f(a))/(x - a)$ is forced, and $g(a)$ is forced by continuity. For $f(x, y) = xy$, both $(g_1, g_2) = (y, 0)$ and $(g_1, g_2) = (0, x)$ work. The integral of part 1 gives a third pair, $(y/2, x/2)$.
3. If $x\lvert x \rvert = x g(x)$, then $g(x) = \lvert x \rvert$ for $x \ne 0$, and continuity gives $g(0) = 0$. So $g = \lvert x \rvert$, which has no derivative at $0$. The function $f$ is $C^1$ but not $C^2$, so the lemma does not apply.
:::

::: solution exr:tgt-curve-classes
1. Let $\psi$ be a second chart at $p$, and $\tau = \psi \circ \varphi^{-1}$ near $\varphi(p)$. By the chain rule in $\mathbb{R}^n$, $(\psi \circ \gamma)'(0) = D\tau\big( \varphi(p) \big) (\varphi \circ \gamma)'(0)$, and the same for $\sigma$. So equal derivatives in $\varphi$ give equal derivatives in $\psi$.
2. By @prop:tgt-velocity-derivation, the components of $\gamma'(0)$ in the basis $\partial/\partial x^i|_p$ are the entries of $(\varphi \circ \gamma)'(0)$. So equivalent curves have the same velocity, and the map is well defined. It is one to one for the same reason. For $v = \sum_i v^i \, \partial/\partial x^i|_p$, the curve $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t\mathbf{v} \big)$, for small $\lvert t \rvert$, has the velocity $v$. So the map is onto.
3. In the chart $\varphi$, the sum is the class of the curve $t \mapsto \varphi^{-1}\big( \varphi(\gamma(t)) + \varphi(\sigma(t)) - \varphi(p) \big)$, for small $\lvert t \rvert$. Its derivative in the chart is the sum of the two derivatives.
:::

::: solution exr:tgt-product
Let $(U, \varphi)$ and $(V, \psi)$ be charts at $p$ and $q$. Then $\varphi \times \psi$ is a chart at $(p, q)$ with the coordinates $(x^1, \dots, x^m, y^1, \dots, y^n)$. In these charts, $\pi_1$ and $\pi_2$ have the representatives $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{x}$ and $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{y}$. Their Jacobian matrices are $(I_m \ 0)$ and $(0 \ I_n)$. So the map of the statement has the identity matrix $I_{m+n}$ in the bases of coordinate vectors, and it is an isomorphism.

For the torus, $T_{(p, q)}(S^1 \times S^1) \cong T_pS^1 \oplus T_qS^1$, with the basis $\partial_\theta|_p$, $\partial_\phi|_q$ of the two angles. The same chart computation shows that $T(M \times N) \to TM \times TN$, $v \mapsto (d\pi_1(v), d\pi_2(v))$, has the representative $(\mathbf{x}, \mathbf{y}, \mathbf{v}, \mathbf{w}) \mapsto (\mathbf{x}, \mathbf{v}, \mathbf{y}, \mathbf{w})$ in natural charts. So it is a diffeomorphism. With @ex:tgt-circle-bundle, $T(S^1 \times S^1) \cong (S^1 \times \mathbb{R}) \times (S^1 \times \mathbb{R}) \cong S^1 \times S^1 \times \mathbb{R}^2$.
:::

::: solution exr:tgt-boundary-diffeo
Let $p \in \operatorname{Int} M$, with a chart $\varphi$ that maps a neighbourhood of $p$ into $\{ x^m > 0 \}$. Suppose that $F(p) \in \partial N$, with a chart $\psi$ such that $\psi(F(p)) \in \partial\mathbb{H}^n$. Let $\tau = \psi \circ F \circ \varphi^{-1}$ near $\varphi(p)$, and let $\sigma = \varphi \circ F^{-1} \circ \psi^{-1}$ near $\psi(F(p))$. Both are smooth, and $\sigma$ extends to a smooth map $\tilde{\sigma}$ on an open set of $\mathbb{R}^n$. From $\tilde{\sigma} \circ \tau = \mathrm{id}$ and $\tau \circ \sigma = \mathrm{id}$, the chain rule gives $D\tilde{\sigma} \, D\tau = I_m$ and $D\tau \, D\tilde{\sigma} = I_n$ at the two points. So $m = n$ and $D\tau(\varphi(p))$ is invertible. The proof of part 2 of @thm:tgt-invariance now applies word for word. The map $\tau$ sends a neighbourhood of $\varphi(p)$ onto an open set of $\mathbb{R}^n$ that contains a point of $\partial\mathbb{H}^n$, but its values lie in $\mathbb{H}^n$.

So $F(\operatorname{Int} M) \subseteq \operatorname{Int} N$, and the same argument for $F^{-1}$ gives $F^{-1}(\operatorname{Int} N) \subseteq \operatorname{Int} M$. Thus $F(\operatorname{Int} M) = \operatorname{Int} N$. By @thm:tgt-invariance, $\partial M$ and $\partial N$ are the complements, so $F(\partial M) = \partial N$. By @ex:smf-closed-ball the boundary of $\bar B^n$ is $S^{n-1}$, so each diffeomorphism of $\bar B^n$ maps $S^{n-1}$ onto itself.
:::

::: solution exr:tgt-sphere-bundle
1. By @prop:tgt-level-set, $d\iota_p$ is one to one, with the image $\mathbf{p}^\perp$. So $\Phi$ maps the fibre $T_pS^2$ one to one onto the set of the $(\mathbf{p}, \mathbf{v}) \in E$, and $\Phi$ is a bijection.
2. The natural chart of $\varphi_N$, moved to $E$, has the inverse $(\mathbf{u}, \mathbf{w}) \mapsto \big( \varphi_N^{-1}(\mathbf{u}), \, D\varphi_N^{-1}(\mathbf{u}) \mathbf{w} \big)$, which is smooth into $\mathbb{R}^6$. The chart $\varphi_N$ is the restriction of $\Phi_N(x, y, z) = (x, y)/(1 - z)$, smooth on $z < 1$. From $\Phi_N \circ \varphi_N^{-1} = \mathrm{id}$, $\mathbf{w} = D\Phi_N(\mathbf{p}) \mathbf{v}$. So the moved chart is the restriction of $(\mathbf{p}, \mathbf{v}) \mapsto \big( \Phi_N(\mathbf{p}), D\Phi_N(\mathbf{p})\mathbf{v} \big)$, smooth on $\{ z < 1 \} \times \mathbb{R}^3$. The chart of $\varphi_S$ is the same with $z$ replaced by $-z$.
3. The transition map is $\tau(\mathbf{u}) = \mathbf{u}/s$ with $s = \lVert \mathbf{u} \rVert^2$, by @eq:smf-inversion. Its partial derivatives are $\partial(u^i/s)/\partial u^j = \delta_{ij}/s - 2u^i u^j/s^2$. So @eq:tgt-bundle-transition reads
$$ (\mathbf{u}, \mathbf{v}) \mapsto \Big( \frac{\mathbf{u}}{s}, \ \frac{1}{s}\Big( \mathbf{v} - \frac{2(\mathbf{u} \cdot \mathbf{v})}{s} \mathbf{u} \Big) \Big) , \qquad \mathbf{u} \ne \mathbf{0} . $$
The vector part is the reflection of $\mathbf{v}$ in the line orthogonal to $\mathbf{u}$, scaled by $1/s$.
:::

::: solution exr:tgt-milnor
Milnor takes the $3$-sphere bundles over $S^4$ with the group $SO(4)$, which are classified by pairs of integers $(h, j)$. For $h + j = 1$ the total space $M_k$, with $k = h - j$, carries a smooth function with exactly two critical points, both nondegenerate. By a theorem of Reeb, $M_k$ is then homeomorphic to $S^7$. Each closed smooth $7$-manifold $M$ of this kind bounds a smooth $8$-manifold $W$. The invariant is $\lambda(M) \equiv 2p_1^2[W] - \sigma(W) \pmod 7$, where $p_1$ is the first Pontryagin class and $\sigma$ the signature. The signature theorem of Hirzebruch shows that $\lambda$ does not depend on $W$, and $\lambda(S^7) = 0$. For $M_k$ one gets $\lambda(M_k) \equiv k^2 - 1 \pmod 7$. So $M_3$, for example, is homeomorphic to $S^7$ but not diffeomorphic to it.
:::

::: solution exr:tgt-kervaire
Kervaire builds a closed $10$-dimensional manifold. He plumbs two copies of the disc bundle of the tangent bundle of $S^5$, which gives a smooth manifold whose boundary is a homotopy $9$-sphere. He then closes it up with a cone on the boundary. The result has a combinatorial triangulation, but no smooth structure, and it is not even homotopy equivalent to a smooth manifold. The invariant is $\Phi(M) \in \mathbb{Z}/2$, defined for each closed $4$-connected $10$-manifold from a quadratic form on $H^5(M; \mathbb{Z}/2)$. His manifold has $\Phi = 1$. The step that needs smoothness is the proof that $\Phi(M) = 0$ for each smooth such manifold. It uses the tangent bundle of $M$ and its characteristic classes, and a topological manifold need not have a tangent bundle in this sense.
:::

::: solution exr:tgt-compute
1. With $c = 2/(s - 1)$ and $\partial s/\partial u^j = 2u^j$,
$$ \frac{\partial}{\partial u^j} \frac{2u^i}{s - 1} = \frac{2\delta_{ij}}{s - 1} - \frac{4u^i u^j}{(s - 1)^2} , $$
which is the stated matrix. Since $\det(I - a\mathbf{u}\mathbf{u}^{\mathsf T}) = 1 - as$ for a $2 \times 2$ matrix, the determinant is $\frac{4}{(s - 1)^2}\big( 1 - \frac{2s}{s - 1} \big) = -\frac{4(s + 1)}{(s - 1)^3}$, which is @eq:tgt-double-cover-det.
2. The test `TestQuotient` compares the two at $1000$ random points of $[-3, 3]^2$, with the relative tolerance $10^{-5}$ for the entries and $10^{-4}$ for the determinant. At $\mathbf{u} = (2, 0)$, $s = 4$ and the determinant is $-20/27 \approx -0.740741$. At $\mathbf{u} = (0.5, 0)$, $s = 1/4$ and it is $320/27 \approx 11.851852$. The opposite signs come from the two hemispheres: $s > 1$ is the upper one and $s < 1$ the lower one.
3. At $\mathbf{u} = (2, 0)$ the matrix is $\frac{2}{3}\begin{pmatrix} 1 - 8/3 & 0 \\ 0 & 1 \end{pmatrix}$, so $d\pi(\partial/\partial u^1)$ is $-10/9$ times the first coordinate vector of the chart $\varphi_3$. The test checks this with `Pushforward`. The map commutes with the reflection $u^2 \mapsto -u^2$, which fixes the point $(2, 0)$ and the vector $\mathbf{e}_1$. So the image of $\mathbf{e}_1$ is fixed by the reflection too, and its second component is $0$.
:::

::: solution exr:tgt-lean
The lemma `mfderiv_id` of Mathlib says that the differential of the identity at each point is the identity.

```lean
open Manifold in
example : mfderiv 𝓘(ℝ, ℝ) 𝓘(ℝ, ℝ) (id : ℝ → ℝ) 0 = ContinuousLinearMap.id ℝ ℝ :=
  mfderiv_id
```

This is the case $F = \mathrm{id}$ of @thm:tgt-chain-rule. The tangent space of $\mathbb{R}$ at $0$ is $\mathbb{R}$ itself in Mathlib, so the two sides have the same type.
:::
