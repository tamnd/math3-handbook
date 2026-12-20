---
title: Solutions
---

## Check yourself

::: answer chk:drc-definition
1. A form on a disjoint union is a pair of forms, one on each part. So $H^0 \cong \mathbb{R}^2$, one constant for each component. $H^1 \cong H^1(\mathbb{R}) \oplus H^1(S^1) = 0 \oplus \mathbb{R} = \mathbb{R}$, by @ex:drc-line and @prop:drc-circle.
2. Yes. $\eta - \omega = d(\cos\theta)$ is exact. The product $[\omega] \wedge [\eta]$ is the class of a $2$-form on a manifold of dimension $1$, so it is $0$.
3. $F^*d\theta = d(3\theta) = 3 \, d\theta$, so $F^*[d\theta] = 3[d\theta]$.
:::

::: answer chk:drc-homotopy
1. $\mathbb{R}^n$ and each open ball are star-shaped. By @thm:drc-poincare-lemma, $H^0 \cong \mathbb{R}$ and $H^k = 0$ for $k \ge 1$.
2. Let $i \colon S^2 \to \mathbb{R}^3 \setminus \{0\}$ be the inclusion and $r(x) = x / |x|$. Then $r \circ i = \mathrm{id}$, and $H(x, t) = (1 - h(t))x + h(t) \, x/|x|$, with the step $h$ of @eq:pou-step, is a homotopy from $\mathrm{id}$ to $i \circ r$ that misses $0$. By @thm:drc-homotopy-invariance, $i^*$ is an isomorphism. The form $(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy) / |x|^3$ is closed and restricts to the area form.
3. $i_{\partial_t}(t \, dt \wedge dx) = t \, dx$, so $K\omega = \int_0^1 t \, dt \; dx = \frac{1}{2} dx$. As a test of @eq:drc-homotopy-formula: $d\omega = 0$, $dK\omega = 0$, and $i_1^*\omega = i_0^*\omega = 0$, since $dt$ pulls back to $0$.
:::

::: answer chk:drc-mayer-vietoris
1. Let $\sigma$ be $s_A$ on $A$ and $s_B$ on $B$. Counterclockwise, $\rho_U$ rises from $0$ to $1$ in $A$ and falls from $1$ to $0$ in $B$. So $\int_{S^1} \delta[\sigma] = s_A - s_B$. Since the integral is an isomorphism on $H^1(S^1)$, the kernel of $\delta$ is the constants $s_A = s_B$. These are the image of $H^0(U) \oplus H^0(V)$.
2. Then $U \cap V = \emptyset$, all its groups are $0$, and the sequence gives $H^k(M) \cong H^k(U) \oplus H^k(V)$ for each $k$.
3. Let $p \in U \setminus V$. Then $p \notin \operatorname{supp}\rho_V$, a closed set, so $\rho_V\sigma$ is $0$ near $p$, and the extension by $0$ is smooth. The function $\rho_U$ is $1$ near $p$, so $\rho_U\sigma$ does not tend to $0$ there, and $\sigma$ is not defined at $p$.
:::

::: answer chk:drc-spheres-tori
1. $\mathbb{R}^3 \setminus \{0\}$ has the groups of $S^2$ (@chk:drc-homotopy): $\mathbb{R}, 0, \mathbb{R}$. The radial map $x \mapsto x / |x|$ is a deformation of the closed ball without its centre onto its boundary sphere, so it has the same groups.
2. By @eq:drc-kunneth the Betti numbers of a product are the coefficients of the product of the polynomials $\sum_k b_k t^k$. At $t = -1$ this gives $\chi(M \times N) = \chi(M)\chi(N)$. So $\chi(T^3) = 0$ and $\chi(S^2 \times S^2) = 4$.
3. $d(\cos\theta \, d\theta) = -\sin\theta \, d\theta \wedge d\theta = 0$ and $d(3 \, d\varphi) = 0$. Since $\cos\theta \, d\theta = d(\sin\theta)$, $[\omega] = 0 \cdot [d\theta] + 3[d\varphi]$. The periods $\int_a \omega = 0$ and $\int_b \omega = 6\pi$ give the same result in @prop:drc-torus.
:::

::: answer chk:drc-projective
1. No. $a^*$ changes the signs of $x$, $dy$ and $dz$, so $a^*(x \, dy \wedge dz) = -x \, dy \wedge dz$, and the same for the other terms. Thus $a^*\sigma = -\sigma$, as @prop:drc-projective needs for $n = 2$.
2. $\mathbb{R}P^4$ has $1, 0, 0, 0, 0$ and $\chi = 1$. $\mathbb{R}P^5$ has $1, 0, 0, 0, 0, 1$ and $\chi = 0$.
3. $S^1 \times \mathbb{R}P^2$ is compact and connected of dimension $3$. It is not orientable: an orientation of it and the orientation of $S^1$ would orient $\mathbb{R}P^2$, with $(v, w)$ positive when $(\partial_\theta, v, w)$ is positive. So $H^3 = 0$ by part 2 of @thm:drc-top-cohomology.
:::

::: answer chk:drc-degree
1. On $S^1$, $\bar{z} = z^{-1}$, so the map is $z \mapsto z^{-1}$, with the lift $\theta \mapsto -\theta$. The degree is $-1$.
2. If $w$ is not in the image, then $w$ is a regular value with no preimage, and @prop:drc-degree-count gives $\deg F = 0$. On $S^1$, the map with the lift $\theta \mapsto 2\pi \sin\theta$ has degree $0$, since the lift is periodic. It is onto, since the lift takes all values in $[-2\pi, 2\pi]$.
3. For the unit sphere, $N$ is the identity, of degree $1$. As a test, $K = 1$ and $\int K \, dA = 4\pi = \operatorname{Vol}(S^2)$.
:::

::: answer chk:drc-de-rham-theorem
1. On $a$, $\varphi$ is constant and $\int_0^{2\pi} (2 + \cos\theta) \, d\theta = 4\pi$. On $b$, $\int_0^{2\pi} -d\varphi = -2\pi$. On $a + b$ the integral is $4\pi - 2\pi = 2\pi$.
2. The intersection is $S^2$ without the two poles, an annulus. Its $H^1$ is $\mathbb{R}$, so it is not diffeomorphic to $\mathbb{R}^2$.
3. By @prop:drc-poincare-duality, $b_3 = b_1 = 0$ and $b_4 = b_0 = 1$. So $\chi = 1 - 0 + 5 - 0 + 1 = 7$.
:::

::: answer chk:drc-link-g3
1. $\chi = 1 - 1 + 0 = 0$, so $16 - 48 + F = 0$ and $F = 32$. As a test, each triangle has $3$ edges and each edge is on $2$ triangles, so $3F = 2E = 96$.
2. $\chi(\Sigma_3) = -4$, so $\deg N = \frac{1}{2}\chi = -2$ by @eq:drc-gauss-map-degree.
3. $\int_{T^2} K \, dA = 2\pi\chi(T^2) = 0$. By @prop:drc-torus, which proves the injectivity in part 1 of @thm:drc-top-cohomology for $T^2$, the class is $0$, so $K \, dA$ is exact. The positive curvature of the outer part and the negative curvature of the inner part cancel.
:::

## Exercises

::: solution exr:drc-two-circles
$H^0 \cong \mathbb{R}^2$, with the basis of the functions that are $1$ on one circle and $0$ on the other. A $1$-form is a pair of $1$-forms, so $H^1 \cong H^1(S^1) \oplus H^1(S^1) \cong \mathbb{R}^2$ by @prop:drc-circle. A basis is the class of $(d\theta, 0)$ and the class of $(0, d\theta)$.
:::

::: solution exr:drc-winding-twice
Locally $\theta \circ \gamma(t) = 2t + c$, so $\gamma^* d\theta = 2 \, dt$ and $\int_\gamma d\theta = 4\pi$. Each of the two halves $[0, \pi]$ and $[\pi, 2\pi]$ is an orientation preserving reparametrization of the unit circle. So $\int_\gamma \omega = 2\int_{S^1} \omega = 2$.
:::

::: solution exr:drc-circle-cube
The lift of $F$ is $\theta \mapsto 3\theta$, so $F^*d\theta = 3 \, d\theta$ and $\int_{S^1} F^*d\theta = 6\pi = 3 \int_{S^1} d\theta$. So $\deg F = 3$. The preimages of $1$ are the three cube roots of unity. At each, the derivative of the lift is $3 > 0$, so each counts $+1$, and the sum is $3$.
:::

::: solution exr:drc-punctured-plane
1. $P^*\omega$ is closed, since $d$ commutes with pullback (@thm:dfm-pullback-d). The half-plane $(0, \infty) \times \mathbb{R}$ is convex, so star-shaped about $(1, 0)$, and $P^*\omega = dg$ by @thm:drc-poincare-lemma, with the primitive @eq:drc-ray-primitive centred at $(1, 0)$.
2. Let $\tau(r, t) = (r, t + 2\pi)$. Since $P \circ \tau = P$, $d(g \circ \tau) = \tau^*P^*\omega = P^*\omega = dg$. So $g \circ \tau - g$ is constant on the connected half-plane. At $r = 1$ it is $\int_0^{2\pi} \frac{\partial g}{\partial t}(1, t) \, dt = \int_{S^1} \omega = 0$. So $f(P(r, t)) = g(r, t)$ defines a function $f$. It is smooth, since $P$ is a local diffeomorphism, and $P^*(df) = dg = P^*\omega$ gives $df = \omega$.
3. The map $[\omega] \mapsto \int_{S^1} \omega$ is well defined, since exact forms have integral $0$ over closed curves (@prop:stk-exact-zero). It is linear, and onto since $d\theta$ has the integral $2\pi$. Parts 1 and 2 show that its kernel is $0$.
:::

::: solution exr:drc-antipodal-s2
1. As in @chk:drc-projective, $a^*\sigma = -\sigma$. The form $\sigma$ is the area form of $S^2$, with $\int_{S^2} \sigma = 4\pi \ne 0$. So $\int a^*\sigma = -\int \sigma$ and $\deg a = -1$.
2. The only preimage of $(0, 0, 1)$ is $p = (0, 0, -1)$, and $da_p = -\mathrm{id}$. A basis $(u, v)$ of $T_pS^2$ is positive when $(n(p), u, v)$ is positive in $\mathbb{R}^3$, with $n$ the outer normal. Now $n(-p) = -n(p)$, so the triple $\big(n(-p), -u, -v\big)$ is $-\mathrm{id}_{\mathbb{R}^3}$ applied to $(n(p), u, v)$. Its determinant has the sign $(-1)^3 = -1$. So $a$ reverses the orientation at $p$, and $\deg a = -1$.
:::

::: solution exr:drc-torus-mv
All four sets $U$, $V$ and the two parts of $U \cap V$ are connected cylinders. So the sequence is $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R}^2 \to H^1(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2$. The first map is $c \mapsto (c, c)$, of rank $1$. The second is $(a, b) \mapsto (b - a, b - a)$, of rank $1$. By exactness, the kernel of $\delta$ has dimension $1$, so $\delta$ has rank $2 - 1 = 1$. The map $H^1(U) \oplus H^1(V) \to H^1(U \cap V)$ is again $(a, b) \mapsto (b - a, b - a)$ in the basis $[d\varphi]$, with a kernel of dimension $1$. This kernel is the image of $H^1(T^2)$, and the kernel of $H^1(T^2) \to \mathbb{R}^2$ is the image of $\delta$. So $\dim H^1(T^2) = 1 + 1 = 2$.
:::

::: solution exr:drc-poincare-one
1. Differentiation under the integral gives $\partial_j f(x) = \int_0^1 \big( \sum_i t \, x^i \, \partial_j a_i(tx) + a_j(tx) \big) \, dt$. With $\partial_j a_i = \partial_i a_j$, the integrand is $\sum_i t \, x^i \, \partial_i a_j(tx) + a_j(tx) = \frac{d}{dt}\big( t \, a_j(tx) \big)$. So $\partial_j f(x) = 1 \cdot a_j(x) - 0 = a_j(x)$.
2. $f(x, y) = \int_0^1 \big( 2t^2 xy \cdot x + t^2 x^2 \cdot y \big) \, dt = \int_0^1 3t^2 x^2 y \, dt = x^2 y$. As a test, $d(x^2 y) = 2xy \, dx + x^2 \, dy$.
3. The origin is on the removed ray, so the segments from $0$ are not in the domain, and the formula has no meaning. Each segment from $(1, 0)$ to a point of the domain misses the ray. The angle $\theta \in (-\pi, \pi)$, $\theta(x, y) = 2\arctan\big( y / (x + \sqrt{x^2 + y^2}) \big)$, is a smooth primitive. It is the primitive that the formula centred at $(1, 0)$ gives.
:::

::: solution exr:drc-klein
1. The proof of @lem:drc-invariant applies without change. The quotient map $\pi \colon T^2 \to K$ is a local diffeomorphism, and $\pi^*$ maps $\Omega^k(K)$ one to one onto the $g$-invariant forms. If $\pi^*\omega = d\eta$, then $\pi^*\omega = d\big( \frac{1}{2}(\eta + g^*\eta) \big)$, and the averaged form is invariant, so it is $\pi^*$ of a form on $K$. Thus $\pi^* \colon H^k(K) \to H^k(T^2)$ is one to one, with the invariant classes as its image.
2. $g^*d\theta = d\theta$ and $g^*d\varphi = -d\varphi$. So $g^*$ is $\operatorname{diag}(1, -1)$ on $H^1(T^2)$, and $g^*[d\theta \wedge d\varphi] = -[d\theta \wedge d\varphi]$.
3. The invariant classes are $\mathbb{R}$ in degree $0$, $\mathbb{R}[d\theta]$ in degree $1$, and $0$ in degree $2$. So the Betti numbers are $1, 1, 0$. A compact connected oriented surface has $H^2 \cong \mathbb{R}$ by @thm:drc-top-cohomology, so $K$ is not orientable.
:::

::: solution exr:drc-points-removed
1. For $m = 1$, $\mathbb{R}^n \setminus \{p\}$ has the groups of $S^{n-1}$, as in @ex:drc-punctured. For $m \ge 2$, rotate so that the first coordinates are distinct, and let $p_m$ have the largest one. Choose $c$ between the first coordinates of $p_m$ and the others, and $\epsilon > 0$ small. Let $U = \{x_1 < c + \epsilon\} \setminus \{p_1, \dots, p_{m-1}\}$ and $V = \{x_1 > c\} \setminus \{p_m\}$. A half-space is diffeomorphic to $\mathbb{R}^n$, so $U$ is $\mathbb{R}^n$ without $m - 1$ points and $V$ is $\mathbb{R}^n$ without one point. $U \cap V$ is a slab, with the groups of a point. All the sets are connected, since $n \ge 2$. So $H^0(U) \oplus H^0(V) \to H^0(U \cap V)$ is onto, and @eq:drc-mayer-vietoris gives $H^k(M) \cong H^k(U) \oplus H^k(V)$ for $k \ge 1$. By induction, $H^{n-1}(M) \cong \mathbb{R}^{m-1} \oplus \mathbb{R} = \mathbb{R}^m$, and the other groups of positive degree are $0$.
2. Let $C_j$ be a small circle about $p_j$, in a disc that contains no other $p_i$. Let $\theta_i$ be the angle about $p_i$. The form $d\theta_i$ is closed, with $\int_{C_j} d\theta_i = 2\pi$ for $i = j$. For $i \ne j$, $d\theta_i$ is exact on the disc about $p_j$, so the integral is $0$. Thus the linear map $H^1(M) \to \mathbb{R}^m$, $[\omega] \mapsto \big( \int_{C_j} \omega \big)_j$, is onto. Both spaces have dimension $m$, so it is one to one: a closed form with all these integrals $0$ is exact. The converse is @prop:stk-exact-zero.
:::

::: solution exr:drc-genus-two
1. Let $W = T^2 \setminus \{p\}$ and $D$ a disc about $p$. Then $W \cap D = D \setminus \{p\}$, with the groups $\mathbb{R}, \mathbb{R}, 0$. The sequence starts $0 \to \mathbb{R} \to H^0(W) \oplus \mathbb{R} \to \mathbb{R}$, and $W$ is connected, so the last map is onto and the next $\delta$ is $0$. The rest is $0 \to H^1(T^2) \to H^1(W) \to H^1(D \setminus \{p\}) \xrightarrow{\delta} H^2(T^2) \to H^2(W) \to 0$. Let $\sigma = d\theta / 2\pi$ on the punctured disc. By @eq:drc-connecting, $\delta[\sigma]$ is the class of $d\rho_W \wedge \sigma$. In polar coordinates $\rho_W$ rises from $0$ near $p$ to $1$, so the integral is $1$. So $\delta \ne 0$, $\delta$ is onto $\mathbb{R}$, and $H^2(W) = 0$. Then $H^1(W) \to H^1(D \setminus \{p\})$ is $0$, so $H^1(W) \cong H^1(T^2) \cong \mathbb{R}^2$.
2. Let $\bar{D}$ be a closed disc of radius $1$ about $p$, inside a disc $D_2$ of radius $2$. Choose a smooth increasing map $\phi$ of $(0, 2)$ onto $(1, 2)$ with $\phi(r) = r$ near $2$. The map $re^{i\theta} \mapsto \phi(r)e^{i\theta}$ on $D_2 \setminus \{p\}$, and the identity outside $D_2$, is a diffeomorphism of $T^2 \setminus \{p\}$ onto $T^2 \setminus \bar{D}$.
3. $U$ and $V$ have the groups $\mathbb{R}, \mathbb{R}^2, 0$, and $U \cap V$ has $\mathbb{R}, \mathbb{R}, 0$. All are connected, so again the first $\delta$ is $0$. The sequence continues $0 \to H^1(\Sigma_2) \to \mathbb{R}^4 \to \mathbb{R} \xrightarrow{\delta} H^2(\Sigma_2) \to 0$. So $\delta$ is onto, and $H^2(\Sigma_2) \ne 0$ gives $\delta \ne 0$. A nonzero linear map on $\mathbb{R}$ is one to one, so $H^2(\Sigma_2) \cong \mathbb{R}$. Thus $\mathbb{R}^4 \to \mathbb{R}$ is $0$, and $H^1(\Sigma_2) \cong \mathbb{R}^4$. So $b_1(\Sigma_2) = 4$ and $b_2(\Sigma_2) = 1$.
:::

::: solution exr:drc-fixed-points
1. Let $H(x, t) = \big( (1 - t)F(x) - t x \big) / \big| (1 - t)F(x) - t x \big|$. The denominator is $0$ only if $(1 - t)F(x) = t x$. Both are unit vectors, so then $t = \frac{1}{2}$ and $F(x) = x$, which is excluded. So $H$ is a smooth homotopy from $F$ to the antipodal map, and $\deg F = (-1)^{n+1}$ by @thm:drc-homotopy-invariance and @prop:drc-antipodal.
2. The same argument with $(1 - t)F(x) + t x$ gives a homotopy from $F$ to the identity, so $\deg F = 1$.
3. If $F$ has neither point, then $\deg F = (-1)^{n+1} = -1$ by part 1 and $\deg F = 1$ by part 2.
:::

::: solution exr:drc-derham1931
1. By @eq:drc-de-rham-map, the first statement says that $I[\omega] = 0$ implies $[\omega] = 0$: $I$ is one to one. A linear map $H_k(M; \mathbb{R}) \to \mathbb{R}$ is given by its values on a basis. So the second statement says that $I$ is onto.
2. $\omega = \frac{c_1}{2\pi} d\theta + \frac{c_2}{2\pi} d\varphi$. If a closed $\omega$ has the periods $0$ on $a$ and $b$, then $[\omega] = 0$ by the formula of @prop:drc-torus, so $\omega$ is exact.
3. They say that each closed $1$-form on $S^2$ is exact. Let $U$ and $V$ be $S^2$ without the north and without the south pole. Both are diffeomorphic to $\mathbb{R}^2$, and $U \cap V$ is an annulus. In $H^0(U) \oplus H^0(V) \to H^0(U \cap V) \xrightarrow{\delta} H^1(S^2) \to H^1(U) \oplus H^1(V) = 0$, the first map is onto. So $\delta = 0$ and $H^1(S^2) = 0$.
:::

::: solution exr:drc-bott1982
1. Use induction on $m$, for all manifolds with a good cover by $m$ sets. For $m = 1$, $M \cong \mathbb{R}^n$. For the step, let $U = U_1 \cup \dots \cup U_{m-1}$ and $V = U_m$. The sets $U_i \cap U_m$, $i < m$, cover $U \cap V$, and each nonempty intersection of them is an intersection of the $U_i$. So they form a good cover with at most $m - 1$ sets. By exactness at $H^k(M)$ in @eq:drc-mayer-vietoris, $\dim H^k(M) \le \dim H^{k-1}(U \cap V) + \dim H^k(U) + \dim H^k(V)$, which is finite by induction.
2. If $f$ has compact support, then $\int_{\mathbb{R}} f' \, dx = 0$, so $\int$ is defined on $H^1_c(\mathbb{R})$. It is onto, since a bump has a nonzero integral. Let $\omega = g \, dx$ with compact support and $\int g = 0$. Then $f(x) = \int_{-\infty}^x g$ is $0$ left of the support and $\int g = 0$ right of it. So $f$ has compact support and $df = \omega$.
3. Each $g \, dx$ is $d$ of $\int_0^x g$, so $H^1(\mathbb{R}) = 0$. The primitive in part 2 has no compact support when $\int g \ne 0$. The pairing $([\omega], [f]) \mapsto \int_{\mathbb{R}} f \omega$ of $H^1_c(\mathbb{R})$ with $H^0(\mathbb{R})$ is perfect. On a manifold that is not compact, duality pairs $H^k$ with $H^{n-k}_c$.
:::

::: solution exr:drc-compute-betti
1. The torus on $3 \times 4$ squares has the Betti numbers $1, 2, 1$ over both fields. The Klein bottle has $1, 1, 0$ over $\mathbb{Q}$ and $1, 2, 1$ over $\mathbb{Z}/2$. The de Rham groups of @exr:drc-klein match the column of $\mathbb{Q}$. Over $\mathbb{Z}/2$ the Klein bottle looks like a torus, since an orientation plays no part modulo $2$.
2. The octahedron has $1, 0, 1$ over both fields, as the tetrahedron has. Both triangulate $S^2$, and the Betti numbers do not depend on the triangulation.
3. The boundary of the $4$-simplex has $1, 0, 0, 1$ over both fields, as @thm:drc-spheres gives for $S^3$.
:::

::: solution exr:drc-compute-degree
1. For $z^2\bar{z} = |z|^2 z$, `Degree` finds one preimage with a positive sign: $3^{1/3} \approx 1.4422$ for $w = 3$, and $\approx 0.5848 + 1.1696i$ for $w = 1 + 2i$. The map stretches each ray, so the degree is $1$. For $(z^3 - 1)/(z^2 + 4)$ it finds three preimages with positive signs, for example $3.8686$ and $-0.4343 \pm 1.7809i$ for $w = 3$. For $w = 1 + 2i$ they are $2.1975 + 1.6563i$, $-1.0099 + 1.9157i$ and $-0.1876 - 1.5719i$. The map is holomorphic, so $\det dF = |F'|^2 > 0$, and the degree is $3$.
2. $F(z) = z(1 + 0.1/|z|^2)$ maps each ray into itself, with $r \mapsto r + 0.1/r$. For $w = 3$ the preimages are $0.0337$ with the sign $-1$ and $2.9663$ with the sign $+1$. For $w = 1 + 2i$ they are $0.0204 + 0.0408i$ and $0.9796 + 1.9592i$, again $-1$ and $+1$. For $w = 0.5i$ there is no preimage, since $r + 0.1/r \ge 2\sqrt{0.1} \approx 0.632$. Each count is $0$. The preimages of $\infty$ are $0$ and $\infty$. Near $0$, $F$ is close to $0.1/\bar{z}$, which reverses the orientation, and near $\infty$ it is close to $z$. So $\deg F = 0$.
:::

::: solution exr:drc-lean
```lean
example (f : ℝ → ℝ) (s : Set ℝ) (hs : IsOpen s) (hc : IsPreconnected s)
    (hf : DifferentiableOn ℝ f s) (h0 : ∀ x ∈ s, deriv f x = 0) {x y : ℝ}
    (hx : x ∈ s) (hy : y ∈ s) : f x = f y := by
  exact hs.is_const_of_deriv_eq_zero hc hf (fun z hz => h0 z hz) hx hy
```
The lemma asks for `s.EqOn (deriv f) 0`, that is $f' = 0$ at each point of $s$, and the hypothesis `h0` gives it.
:::
