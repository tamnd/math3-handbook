---
title: Solutions
---

## Check yourself

::: answer chk:momt-opening
1. By @eq:momt-zone the part above the height $h$ has the area $2\pi(1 - h)$. It must be one third or two thirds of $4\pi$. So $1 - h = \frac23$ or $1 - h = \frac43$, and $h = \pm\frac13$.
2. The Hamiltonian is $H = 4\pi h$, since the field is twice the field of $2\pi h$. The interval of its values has the length $8\pi$, but the area is $4\pi$. A point comes back already after the time $\frac12$, so the zone between two heights is swept twice in the time $1$.
:::

::: answer chk:momt-definition
1. We have $H^1(\mathbb{R}^{2n}; \mathbb{R}) = 0$, so there is a moment map by part 1 of @prop:momt-existence. The torus is compact, so the mean of @thm:momt-equivariant gives an equivariant one.
2. The new function is $\mu_\xi + \beta(\xi_M)$. The flow of $\xi_M$ keeps $\beta$ and $d\beta = 0$, so $d(\beta(\xi_M)) = 0$ by @thm:dfm-cartan. On a connected $M$ the change is a constant $\eta \in \mathfrak{g}^*$. Both maps are equivariant, so $\eta$ is fixed by $G$.
:::

::: answer chk:momt-linear
1. The action is the one of @ex:momt-torus with the time multiplied by $-k$. So $\mu(z) = -\pi k\lvert z\rvert^2$.
2. The middle point is $(\frac\pi2, \frac\pi2)$. The points over it are $[0 : z_1 : z_2]$ with $\lvert z_1\rvert = \lvert z_2\rvert$. They are the points $[0 : 1 : e^{i\theta}]$, a circle in the line $z_0 = 0$.
:::

::: answer chk:momt-coadjoint
1. The group is connected, so the orbit is a point exactly if $\xi \cdot \eta = 0$ for all $\xi$. By @eq:momt-coadjoint-field this says $\eta([\xi, \zeta]) = 0$ for all $\xi$ and $\zeta$.
2. The dimension is even and at most $3$, so it is $0$ or $2$. For $SO(3)$ both occur.
:::

::: answer chk:momt-unitary-orbits
1. The stabilizer is $U(2) \times U(2) \times U(1)$ of the dimension $4 + 4 + 1 = 9$. The orbit has the dimension $25 - 9 = 16$.
2. The fixed points are the diagonal matrices of the orbit, so they are the different orders of the eigenvalues. There are six for $(3, 1, 0)$ and three for $(1, 1, 0)$.
:::

::: answer chk:momt-homogeneous
1. The preimage of a point $\eta$ is closed in $M$, and it is discrete, because $\mu$ is a local diffeomorphism onto the orbit. A closed discrete subset of a compact space is finite.
2. It is used twice. The image of $\mu$ is one orbit because $\mu(g \cdot x) = g \cdot \mu(x)$. And the derivative of this rule, $d\mu(\xi_M) = \xi \cdot \mu$, gives $\omega(\xi_M, \zeta_M) = \langle\mu, [\xi, \zeta]\rangle$. So $\omega$ is the pullback of the form of the orbit.
:::

::: answer chk:momt-obstruction
1. Yes. The field is $\partial_x$, and $i_{\partial_x}(dx \wedge dy) = dy$. On the cylinder $y$ is a function, and it is a moment map. On the torus the closed form $dy$ is not exact.
2. Yes. The components are $\mu_a(z) = \omega_0(a, z)$, and $\{\mu_a, \mu_b\} = \omega_0(a, b) = 0$ on a Lagrangian subspace. So $\mu$ is constant along the group, and the coadjoint action of a commutative group is trivial.
:::

::: answer chk:momt-image
1. The orbit of $u$ is the whole sphere, so the kernel is $0$. The stabilizer consists of the rotations around $u$, and its Lie algebra is $\mathbb{R}u$. So the image is the plane perpendicular to $u$, the tangent plane of the sphere.
2. No. The manifold is connected and has the dimension $4$, so $n = 2$, and @thm:momt-torus-dimension gives $\dim T \le 2$.
:::

## Exercises

::: solution exr:momt-space-translations
For $c \in \mathbb{R}^3$ the field is $\sum_j c_j\partial_{q_j}$, and $i_{\partial_{q_j}}\omega_0 = dp_j$. So $\mu_c = c \cdot p + \text{const}$, and the moment maps are $\mu(q, p) = p + \eta$ with $\eta \in \mathbb{R}^3$. The group is commutative, so its coadjoint action does not move a point, and equivariant means invariant. The translations do not change $p$. So all these maps are equivariant.
:::

::: solution exr:momt-diagonal-circle
The circle is the diagonal in $T^2$, so $\mu = \pi\lvert z_1\rvert^2 + \pi\lvert z_2\rvert^2 = \pi\lvert z\rvert^2$ by @eq:momt-torus. The image is $[0, \infty)$. The level set of $c > 0$ is the sphere $S^3$ of the radius $\sqrt{c/\pi}$, and the level set of $0$ is one point. We have $d\mu = 0$ only at $z = 0$, the only fixed point.
:::

::: solution exr:momt-weights
The element $1$ of the Lie algebra goes to $(1, 2)$ in $\mathbb{R}^2$. So @eq:momt-torus gives $\mu = \pi(\lvert z_1\rvert^2 + 2\lvert z_2\rvert^2)$.

If $z_1 \ne 0$, the stabilizer is $\{0\}$. If $z_1 = 0$ and $z_2 \ne 0$, then $e^{-4\pi it} = 1$, and the stabilizer is $\{0, \frac12\}$. The stabilizer of $0$ is $T^1$. On $S^3$ we have $\mu = \pi(1 + \lvert z_2\rvert^2)$, and $\lvert z_2\rvert^2$ takes all values in $[0, 1]$. The image is $[\pi, 2\pi]$.
:::

::: solution exr:momt-constant
We have $(\mu + \eta)(g \cdot x) = g \cdot \mu(x) + \eta$ and $g \cdot (\mu + \eta)(x) = g \cdot \mu(x) + g \cdot \eta$, because the coadjoint action is linear. The two are equal exactly if $g \cdot \eta = \eta$. For $SO(3)$ the orbit of $\eta \ne 0$ is a sphere (@ex:momt-so3), so only $\eta = 0$ is possible. A torus is commutative, so each $\eta$ is possible.
:::

::: solution exr:momt-subgroup
1. For $\xi \in \mathfrak{h}$ the function $(\rho \circ \mu)_\xi$ is $\mu_\xi$, and its differential is $\omega(\xi_M, \cdot)$. For $h \in H$ and $\xi \in \mathfrak{h}$ the vector $\operatorname{Ad}_{h^{-1}}\xi$ is the same in $H$ and in $G$. So $\rho(h \cdot \eta) = h \cdot \rho(\eta)$, and $\rho \circ \mu$ is equivariant.
2. The element $1$ of the Lie algebra of the circle is $(1, 2)$. So the moment map is $a_1 + 2a_2$ with $(a_1, a_2)$ from @eq:momt-simplex. On the triangle with the corners $(0, 0)$, $(\pi, 0)$ and $(0, \pi)$ its values fill $[0, 2\pi]$. The circle multiplies the coordinates by $1$, $e^{-2\pi is}$ and $e^{-4\pi is}$. These are three different factors, so a fixed point has only one coordinate that is not $0$. The fixed points are the three points over the corners, with the values $0$, $\pi$ and $2\pi$.
:::

::: solution exr:momt-products
1. The field at $(x_1, x_2)$ is $(\xi_{M_1}(x_1), \xi_{M_2}(x_2))$. So $\mu(x_1, x_2) = \mu_1(x_1) + \mu_2(x_2)$ is a moment map, and it is equivariant if $\mu_1$ and $\mu_2$ are.
2. On the unit sphere with its area form $\mu_1(u) = u$ (@ex:momt-so3 with $r = 1$). So $\mu(u, v) = u + v$. The length $\lvert u + v\rvert$ takes all values in $[0, 2]$, and rotations turn the sum in each direction. So the image is the closed ball of the radius $2$. The preimage of $0$ is $\{ (u, -u) \}$, a sphere of dimension $2$. For tangent vectors $(w, -w)$ and $(w', -w')$ the form is $u \cdot (w \times w') + (-u) \cdot (w \times w') = 0$. So it is a Lagrangian submanifold.
:::

::: solution exr:momt-sl2-plane
1. We have $\xi z = (aq + bp, cq - ap)$, and so
$$ \mu_\xi(q, p) = \tfrac12\omega_0(\xi z, z) = \tfrac12\bigl( (aq + bp)p - (cq - ap)q \bigr) = aqp + \tfrac12bp^2 - \tfrac12cq^2 . $$
The oscillator belongs to $a = 0$, $b = 1$, $c = -1$.

2. The functions $qp$, $p^2$ and $q^2$ are a basis of the quadratic forms, so the map is a bijection. By @prop:momt-linear $\mu$ is equivariant, and @prop:momt-poisson-map gives $\{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]}$.

3. The basis with $a = 1$, or $b = 1$, or $c = 1$ gives $x = qp$, $y = \frac12p^2$ and $w = -\frac12q^2$. So $x^2 = -4yw$ with $y \ge 0$ and $w \le 0$. With $Y = y - w$ and $Z = y + w$ this is $x^2 + Z^2 = Y^2$, $Y \ge 0$: one half of a cone, with its vertex. Each point of it occurs, since $q^2$, $p^2$ and the sign of $qp$ determine $\pm(q, p)$. Each point other than the vertex comes from two points $\pm z$.
:::

::: solution exr:momt-sl2-orbits
1. We have $(g \cdot \eta)(\xi) = \operatorname{tr}(Ag^{-1}\xi g) = \operatorname{tr}(gAg^{-1}\xi)$.

2. The number $\det A = z^2 - x^2 - y^2$ is constant on the orbits. The matrix $A = 0$ is an orbit. Let $A \ne 0$.

- *$\det A = -s^2 < 0$.* The eigenvalues are $\pm s$. Take eigenvectors as the columns of $P$, and scale one of them such that $\det P = 1$. Then $A = P\operatorname{diag}(s, -s)P^{-1}$. So this is one orbit, a hyperboloid of one sheet.
- *$\det A = s^2 > 0$.* There is no real eigenvector, so $\det(v, Av) \ne 0$ for all $v \ne 0$. The plane without $0$ is connected, so the sign $\varepsilon$ of this number depends only on $A$. It is constant on the orbit, since $\det(gv, gAg^{-1}gv) = \det(v, Av)$. Scale $v$ such that $\det(v, Av) = \varepsilon s$. Then $P$ with the columns $v$ and $\frac{\varepsilon}{s}Av$ lies in $G$. By $A^2 = -s^2I$ the matrix $P^{-1}AP$ depends only on $s$ and $\varepsilon$. So there are two orbits, the two sheets of a hyperboloid. For $v = (1, 0)$ the number is $y - z$, and it has the sign of $-z$.
- *$\det A = 0$.* Now $A^2 = 0$. For $v$ outside the line $\ker A$ we have $\det(v, Av) \ne 0$. The map $v \mapsto -v$ exchanges the two sides of the line and keeps the number. So its sign $\varepsilon$ depends only on $A$. Scale $v$ such that the number is $\varepsilon$, and take $P$ with the columns $v$ and $\varepsilon Av$. Then $P^{-1}AP$ depends only on $\varepsilon$. So there are two orbits, the two halves of the cone $z^2 = x^2 + y^2$ without the vertex.

In all, three orbits have $\det A = 0$: the vertex and two half-cones.

3. The two half-cones are not closed, because $0$ is a limit point. The other orbits are closed: each is a connected component of a closed level set of $\det$ that does not contain $0$, or it is $\{0\}$.
:::

::: solution exr:momt-spectrum-two-ones
The matrix $P = I - A$ has the eigenvalues $0$, $0$ and $1$. So it is the projection onto a line, and these matrices form the orbit $\mathcal{O}'$ of $\operatorname{diag}(1, 0, 0)$. By @eq:momt-fs-orbit this orbit is $\mathbb{C}P^2$ with $\omega_{\mathrm{FS}}$. The map is the restriction of an affine map of the Hermitian matrices, and it is its own inverse. So it is a diffeomorphism.

It commutes with $U(3)$, so it takes $\xi \cdot A$ to $\xi \cdot P$. Since $\operatorname{tr}[\xi, \zeta] = 0$, we have $\langle I - A, [\xi, \zeta]\rangle = -\langle A, [\xi, \zeta]\rangle$. So the pullback of $\omega_{\mathrm{FS}}$ is $-\omega_{\mathcal{O}}$: the map turns the sign of the form.

The diagonals of the projections $P$ are the points with $a_j \ge 0$ and $a_1 + a_2 + a_3 = 1$. So the diagonals of the matrices $A$ are the points $(1, 1, 1) - a$. They fill the triangle with the corners $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$.
:::

::: solution exr:momt-one-map
Let $\mu$ and $\mu'$ be equivariant. By part 3 of @prop:momt-existence $\mu' = \mu + \eta$, and by @exr:momt-constant $g \cdot \eta = \eta$ for all $g$. The derivative at $g = e$ gives $\eta([\xi, \zeta]) = 0$ for all $\xi$ and $\zeta$ (@eq:momt-coadjoint-field). Since $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$, $\eta = 0$. So there is at most one.

If $G$ is compact, part 2 of @prop:momt-existence gives a moment map, and @thm:momt-equivariant makes it equivariant. The word is needed: if $\mathfrak{g} \ne 0$, then $\mu + \eta$ with $\eta \ne 0$ is another moment map, and it is not equivariant.
:::

::: solution exr:momt-conjugation
The field of $\xi \in \mathfrak{u}(n)$ is $\xi Z - Z\xi$. The action is linear, so $\mu_\xi(Z) = \frac12\omega_0(\xi Z - Z\xi, Z)$ by @prop:momt-linear. This is the sum of the two functions of @ex:momt-unitary, and
$$ \mu(Z) = ZZ^* - Z^*Z . $$
With $Z = A + iB$ and $Z^* = A - iB$ we get $ZZ^* = A^2 + B^2 - i(AB - BA)$ and $Z^*Z = A^2 + B^2 + i(AB - BA)$. So $\mu = -2i(AB - BA)$. It is $0$ exactly if $A$ and $B$ commute, that is, if $Z$ is a normal matrix. By the spectral theorem these are the matrices with an orthonormal basis of eigenvectors.
:::

::: solution exr:momt-line-area
1. $\mu([z]) = \pi\lvert z_1\rvert^2/\lvert z\rvert^2$, and the image is $[0, \pi]$.
2. For $0 < s < \pi$ and $t \in \mathbb{R}/\mathbb{Z}$ let $F(s, t) = [\sqrt{\pi - s} : e^{-2\pi it}\sqrt s]$. This is a smooth bijection onto $\mathbb{C}P^1$ without the two fixed points, and $\mu(F(s, t)) = s$. The vector $\partial_tF$ is the field $\xi_M$ of $\xi = 1$. So
$$ \omega_{\mathrm{FS}}(\partial_tF, \partial_sF) = d\mu(\partial_sF) = 1 , \qquad F^*\omega_{\mathrm{FS}} = dt \wedge ds . $$
So $F$ is a diffeomorphism. Its domain has the area $\pi \cdot 1$, the length of the image times the period. The two points have the area $0$.
3. The moment map is $2\mu$, with the image $[0, 2\pi]$. The points with the times $t$ and $t + \frac12$ are equal, so the domain is $0 < t < \frac12$. The area is $2\pi \cdot \frac12 = \pi$, half of the length.
:::

::: solution exr:momt-orbit-volume
The stabilizer of $\Lambda$ is the group $T$ of the diagonal unitary matrices, since the $\lambda_j$ are different. So $F_\lambda(gT) = g\Lambda g^*$ is a diffeomorphism $U(n)/T \to \mathcal{O}_\lambda$ that commutes with $U(n)$. The form $F_\lambda^*\omega$ is invariant under $U(n)$, so we know it when we know it at the point $eT$. There the tangent space is $\mathfrak{u}(n)/\mathfrak{t}$, with the coordinates $v_{jk} = \xi_{kj} \in \mathbb{C}$ for $j < k$.

We have $\operatorname{tr}(\Lambda[\xi, \zeta]) = \sum_{j < k}(\lambda_j - \lambda_k)(\xi_{jk}\zeta_{kj} - \zeta_{jk}\xi_{kj})$. With $\xi_{jk} = -\bar v_{jk}$, and with $w_{jk} = \zeta_{kj}$, the last factor is $-\bar vw + \bar wv = -2i\operatorname{Im}(\bar vw)$. So
$$ \omega(\xi \cdot \Lambda, \zeta \cdot \Lambda) = \tfrac i2\operatorname{tr}(\Lambda[\xi, \zeta]) = \sum_{j < k}(\lambda_j - \lambda_k)\operatorname{Im}(\bar v_{jk}w_{jk}) . $$
Each summand is $\lambda_j - \lambda_k$ times the area form of one plane. The power $\omega^m/m!$ is the product of these $m$ commuting $2$-forms. So at $eT$ it is $P(\lambda) = \prod_{j < k}(\lambda_j - \lambda_k)$ times a form that does not depend on $\lambda$.

Let $\kappa = (n, n - 1, \dots, 1)$. The two forms $F_\lambda^*(\omega^m/m!)/P(\lambda)$ and $F_\kappa^*(\omega^m/m!)/P(\kappa)$ agree at $eT$, and both are invariant. So they are equal on $U(n)/T$. Both numbers $P$ are positive, so the orientations agree too. The integral gives the volume $C_nP(\lambda)$, where $C_n$ is the volume of $\mathcal{O}_\kappa$ divided by $P(\kappa)$. By @ex:momt-two-by-two the area for $n = 2$ is $\pi(\lambda_1 - \lambda_2)$, so $C_2 = \pi$.
:::

::: solution exr:momt-cotangent-group
Let $L_g(h) = gh$ and $R_g(h) = hg$.

1. The fields on $G$ at $g$ are $\frac{d}{dt}\exp(t\xi)g = dR_g\xi$ and $\frac{d}{dt}g\exp(-t\xi) = -dL_g\xi$. So @eq:momt-lifted gives
$$ \langle\mu_L(\alpha), \xi\rangle = \alpha(dR_g\xi) , \qquad \langle\mu_R(\alpha), \xi\rangle = -\alpha(dL_g\xi) . $$
Since $dL_g\operatorname{Ad}_{g^{-1}}\xi = dR_g\xi$, we get $\langle -g \cdot \mu_R(\alpha), \xi\rangle = \alpha(dL_g\operatorname{Ad}_{g^{-1}}\xi) = \langle\mu_L(\alpha), \xi\rangle$.

2. The map is smooth, and its inverse $(g, \eta) \mapsto \eta \circ (dR_g)^{-1}$ is smooth too. By @prop:momt-exact $\mu_L$ is equivariant for the left action, so $h$ acts by $(g, \eta) \mapsto (hg, h \cdot \eta)$. The other action takes $\alpha \in T_g^*G$ to $\alpha \circ dR_h$ at $gh^{-1}$. There $\mu_L$ has the value $\alpha(dR_h\,dR_{gh^{-1}}\xi) = \alpha(dR_g\xi)$. So $h$ acts by $(g, \eta) \mapsto (gh^{-1}, \eta)$.

3. By part 1, or by the same calculation for the left action, $\mu_R$ does not change when we move $\alpha$ by a left translation. So a function of $\mu_R$ is invariant under the left action, and $\mu_L$ is constant along its flow. For a rigid body $G = SO(3)$, and $\mu_L$ is the angular momentum in space. It is constant, but $-\mu_R$, the angular momentum in the body, moves on a sphere.
:::

::: solution exr:momt-genus-two
1. Let $\theta_t$ be the action of $t$, and $\bar\beta = \int_0^1\theta_t^*\beta\,dt$. By @thm:dfm-cartan and $d\beta = 0$ we have $\frac{d}{ds}\theta_s^*\beta = d\bigl( \beta(X) \circ \theta_s \bigr)$. The integral over $0 \le s \le t$ and then over $t$ shows that $\bar\beta - \beta = dh$ with a smooth function $h$. The form $\bar\beta$ is closed and invariant. So $0 = L_X\bar\beta = d(\bar\beta(X))$, and $\bar\beta(X)$ is constant on $\Sigma$. The surface is compact, so $\mu$ has a maximum. There $d\mu = 0$ and $X = 0$. So the constant is $0$.

2. By part 1 and @prop:stk-exact-zero $\int\beta \wedge \gamma = \int\bar\beta \wedge \bar\gamma$. At a point with $X \ne 0$ take a basis $X, w$ of the tangent plane. Then $(\bar\beta \wedge \bar\gamma)(X, w) = \bar\beta(X)\bar\gamma(w) - \bar\beta(w)\bar\gamma(X) = 0$. So $\bar\beta \wedge \bar\gamma = 0$ where $X \ne 0$. The points with $X = 0$ are the fixed points of the circle. If they contained an open set, the circle would fix all of $\Sigma$ by step 3 in the proof of @thm:momt-torus-dimension. So the points with $X \ne 0$ are dense, and $\bar\beta \wedge \bar\gamma = 0$ everywhere.

3. The surface $\Sigma$ contains an open set $V$ that is a torus $T^2$ without a closed disc $B$ (@ex:drc-genus). On $T^2$ take the forms $dx$ and $dy$, and coordinates $x$ and $y$ in a larger disc $B'$. Let $\chi$ be a smooth function with support in $B'$ that is $1$ near $B$. The forms $\beta = dx - d(\chi x)$ and $\gamma = dy - d(\chi y)$ are closed on $T^2$ and vanish near $B$. We extend them by $0$ from $V$ to $\Sigma$. By @prop:stk-exact-zero on $T^2$
$$ \int_\Sigma\beta \wedge \gamma = \int_{T^2}\beta \wedge \gamma = \int_{T^2}dx \wedge dy = \pm 1 . $$
This contradicts part 2, so the action is trivial. The moment map was used for the existence of a point with $X = 0$. The same proof works for each genus $g \ge 1$. For $T^2$ the translations have no moment map, and they are not trivial.
:::

::: solution exr:momt-space-motions
1. The bracket of the fields gives $[(w, v), (w', v')] = (w \times w', w \times v' - w' \times v)$ in $\mathfrak{g}$. For $g = (R, b)$ we have $\operatorname{Ad}_{g^{-1}}(w, v) = (R^{-1}w, R^{-1}(v + w \times b))$, by @lem:momt-fields for the action on $\mathbb{R}^3$. So
$$ \langle g \cdot (L, p), (w, v)\rangle = L \cdot R^{-1}w + p \cdot R^{-1}(v + w \times b) = (RL + b \times Rp) \cdot w + Rp \cdot v , $$
because $Rp \cdot (w \times b) = w \cdot (b \times Rp)$. The functions $\lvert p\rvert$ and $L \cdot p$ are constant on the orbits. For $p = 0$ the group acts by $L \mapsto RL$. So the orbits are the point $0$ and the spheres $\lvert L\rvert = r$. Let $\lvert p\rvert = \rho > 0$, $p = \rho u$ and $L = su + \ell$ with $\ell \perp u$. The vectors $b \times p$ are all vectors perpendicular to $u$. So a translation makes $\ell = 0$, and a rotation gives $u$ each direction. So there is one orbit for each $\rho > 0$ and each $s = L \cdot p/\rho \in \mathbb{R}$.

2. The map $(u, \ell) \mapsto (su + \ell, \rho u)$ is an embedding of $TS^2$, as the set of the pairs with $\ell \perp u$, into $\mathbb{R}^6$, and its image $N$ is the orbit. The orbit has the dimension $4$: at $\ell = 0$ its tangent vectors are $(sw \times u + \rho v \times u, \rho w \times u)$. So the inclusion of the orbit is a bijective immersion to $N$ between manifolds of the same dimension, and it is a diffeomorphism.

3. Send $(su + \ell, \rho u)$ to the covector $y = \ell \times u$ at $u$. The form of $T^*S^2$ is $du \wedge dy$, that is, $\delta u \cdot \delta'y - \delta'u \cdot \delta y$. We compare the two forms at $\ell = 0$. The vector of $(w, v)$ with $w, v \perp u$ has $\delta u = w \times u$ and $\delta\ell = \rho v \times u$, so $\delta y = -\rho v$. These vectors span the tangent space. By @eq:momt-kks
$$ \omega = su \cdot (w \times w') + \rho u \cdot (w \times v') - \rho u \cdot (w' \times v) . $$
The first term is $s\sigma(\delta u, \delta'u)$. The second one is $\delta u \cdot \delta'y$, because $(w \times u) \cdot (-\rho v') = \rho u \cdot (w \times v')$. The third one is $-\delta'u \cdot \delta y$ in the same way. So the forms agree at $\ell = 0$. The group keeps $\omega$. A rotation acts on $T^*S^2$ as the lift of a rotation of $S^2$, and it keeps both terms. The translation by $b$ adds $(b \times \rho u) \times u = -\rho(b - (b \cdot u)u)$ to $y$. This is the differential of the function $-\rho b \cdot u$ on $S^2$. By @sec:lagr-cotangent adding an exact $1$-form keeps the form of $T^*S^2$, and it keeps $\pi$. So the group keeps both sides, and it moves each point to a point with $\ell = 0$. The two forms are equal everywhere.

4. The integral of $\omega$ over the zero section is $4\pi s$. An exact form has the integral $0$, so $\omega$ is not exact for $s \ne 0$. For $s = 0$ it is the form of $T^*S^2$, which is exact. The model $T^*S^2$ with $\omega_{T^*S^2} + s\,\pi^*\sigma$ does not contain $\rho$. So all $\mathcal{O}_{\rho, s}$ with the same $s$ are symplectomorphic, although they are different orbits.

Arathoon and Montaldi [@arathoonmontaldi2018] describe the orbits of the motions of $\mathbb{R}^n$ for general $n$. For $n = 3$, with reflections included, they find points, spheres, and one or two copies of $TS^2$.
:::

::: solution exr:momt-hull
The package in `examples/G16/moment` has the functions `Cloud`, `Hull` and `Area`. With a fixed seed the test prints the areas of the hulls:

| Spectrum | $2000$ matrices | $20000$ matrices | polygon |
|---|---|---|---|
| $(3, 1, 0)$ | $5.95$ | $6.31$ | $6.5$ |
| $(2, 2, 0)$ | $1.98$ | $2.00$ | $2$ |

The polygon is a hexagon for three different eigenvalues, and a triangle if two of them are equal. The hull always lies in the polygon. The area grows slowly to the area of the polygon, because few matrices have a diagonal near a corner. Near the corners of the hexagon the cloud is thinner than near those of the triangle.
:::

::: solution exr:momt-lean-linear
The product rule is not needed. In $\omega(\xi z + t\xi v, z + tv)$ the terms with $t$ are $\omega(\xi z, v) + \omega(\xi v, z)$. By the rule for $\xi$ and the skew symmetry $\omega(\xi v, z) = -\omega(v, \xi z) = \omega(\xi z, v)$. So half of the sum is $\omega(\xi z, v)$. The term with $t^2$ is $\frac12\omega(\xi v, v) = f(v)$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (X : V →ₗ[ℝ] V)
    (skew : ∀ u w, B u w = -B w u)
    (sp : ∀ u w, B (X u) w + B u (X w) = 0) (z v : V) :
    HasDerivAt (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2)
      (B (X z) v) 0 := by
  have e : (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2) =
      fun t => B (X z) z / 2 + t * B (X z) v + t ^ 2 * (B (X v) v / 2) := by
    funext t
    have h : B (X v) z = B (X z) v := by
      linarith [sp v z, skew v (X z)]
    simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, h]
    ring
  rw [e]
  have h1 := ((hasDerivAt_id (0 : ℝ)).mul_const (B (X z) v)).const_add (B (X z) z / 2)
  have h2 := ((hasDerivAt_id (0 : ℝ)).pow 2).mul_const (B (X v) v / 2)
  exact (h1.add h2).congr_deriv (by simp)
```
:::
