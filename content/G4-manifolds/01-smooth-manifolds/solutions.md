---
title: Solutions
---

## Check yourself

::: answer chk:smf-four-examples
1. With $(x, y, z) = (2, -4, 2)$ we get $(x/z, y/z) = (1, -2)$ and $(y/x, z/x) = (-2, 1)$. A second point of the line, such as $(-1, 2, -1)$, gives the same numbers.
2. The value $u = \pi$ is missed, so the map misses the circle $u = \pi$, the points $\big( -(a + b\cos v), 0, b\sin v \big)$. The value $v = 0$ is missed, so it also misses the outer circle $v = 0$, the points $\big( (a + b)\cos u, (a + b)\sin u, 0 \big)$. These two circles meet at the one point $(-(a + b), 0, 0)$.
3. The torus is compact, so the image of a homeomorphism would be a compact open set of $\mathbb{R}^2$, and it is not empty. A compact set of $\mathbb{R}^2$ is closed and bounded. A nonempty set that is open and closed in the connected space $\mathbb{R}^2$ is all of $\mathbb{R}^2$, which is not bounded.
:::

::: answer chk:smf-charts
1. Here $1 - z = 0.2$ and $1 + z = 1.8$. So $\varphi_N(0, 0.6, 0.8) = (0, 3)$ and $\varphi_S(0, 0.6, 0.8) = (0, 1/3)$. The first point has the length squared $9$, and $(0, 3)/9 = (0, 1/3)$.
2. By @eq:smf-stereo-inverse with $\lVert \mathbf{u} \rVert^2 = 1$, $\varphi_N^{-1}(1, 0) = (2, 0, 0)/2 = (1, 0, 0)$, a point of the equator. With $\mathbf{u} = \mathbf{0}$, $\varphi_N^{-1}(0, 0) = (0, 0, -1)$, the south pole.
3. No. Suppose that a neighbourhood of the origin is homeomorphic to an open set of $\mathbb{R}$. The preimage of the interval about the image of the origin is a neighbourhood $U$ homeomorphic to an open interval. So $U$ with the origin removed has exactly two components. But $U$ contains a short segment of each of the four half axes, so $U$ with the origin removed falls into at least four disjoint open pieces.
:::

::: answer chk:smf-atlases
1. By @eq:smf-inversion, $\varphi_S \circ \varphi_N^{-1}(3, 4) = (3, 4)/25 = (0.12, 0.16)$. The Jacobian determinant is $-1/\lVert \mathbf{u} \rVert^4 = -1/625$.
2. Yes. The map $\psi$ is smooth, and $\psi'(t) = 3t^2 + 1 > 0$. So $\psi$ is a bijection of $\mathbb{R}$ onto $\mathbb{R}$, and its inverse is smooth by the inverse function theorem in one variable. Both transition maps $\psi \circ \mathrm{id}^{-1} = \psi$ and $\mathrm{id} \circ \psi^{-1} = \psi^{-1}$ are smooth.
3. Yes. The transition maps with the identity chart are $\log$ on $(0, \infty)$ and $\exp$ on $\mathbb{R}$, and both are smooth. A chart that is compatible with each chart of $\mathcal{A}$ is in the maximal atlas.
:::

::: answer chk:smf-examples
1. No. The matrix $\mathrm{diag}(1, 0)$ has rank $1$, and $\mathrm{diag}(1, \varepsilon)$ has rank $2$ for each $\varepsilon \ne 0$. So no ball about $\mathrm{diag}(1, 0)$ lies in the set.
2. The products $\alpha \times \beta \times \gamma$ of three of the two angle charts give $2^3 = 8$ charts. The dimension is $1 + 1 + 1 = 3$.
3. By @eq:smf-stereographic with $z$ replaced by $-z$, $\varphi_S^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, 1 - \lVert \mathbf{u} \rVert^2 \big)/(1 + \lVert \mathbf{u} \rVert^2)$. Its third coordinate is positive exactly when $\lVert \mathbf{u} \rVert < 1$. On this set $\gamma_3^+ \circ \varphi_S^{-1}(\mathbf{u}) = 2\mathbf{u}/(1 + \lVert \mathbf{u} \rVert^2)$.
:::

::: answer chk:smf-projective
1. For the line through $(2, -4, 2)$: $\varphi_1 = (-4/2, 2/2) = (-2, 1)$, $\varphi_2 = (2/(-4), 2/(-4)) = (-1/2, -1/2)$ and $\varphi_3 = (2/2, -4/2) = (1, -2)$.
2. A point $[x : y : z]$ lies in neither chart when $x = 0$ and $y = 0$. So it is the one point $[0 : 0 : 1]$.
3. The matrix $X$ has the rows $(1, 0)$, $(1, 1)$, $(0, 1)$ and $(1, 0)$. Here $X_I$ has the rows $(1, 0)$ and $(1, 1)$, with the inverse of rows $(1, 0)$ and $(-1, 1)$. The rows $3$ and $4$ of $X X_I^{-1}$ are $(-1, 1)$ and $(1, 0)$. So the chart value is $\begin{pmatrix} -1 & 1 \\ 1 & 0 \end{pmatrix}$.
:::

::: answer chk:smf-rotations
1. The matrix sends $\mathbf{e}_1 \mapsto \mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$, so it fixes $(1, 1, 1)$. Its trace is $0 = 1 + 2\cos\theta$, so $\theta = 2\pi/3$. The skew part $(A - A^{\mathsf T})/2$ is $\sin\theta \, K$ with $K$ the hat matrix of $\mathbf{n} = (1, 1, 1)/\sqrt{3}$. So $A$ is the rotation by $2\pi/3$ about $(1, 1, 1)/\sqrt{3}$.
2. It is the rotation by $\pi$ about $\mathbf{e}_3$. In the ball it is the pair of opposite points $\pm \pi \mathbf{e}_3$ of the boundary sphere, which the quotient glues together. @alg:smf-axis-angle returns $\pi \mathbf{e}_3$.
3. By @eq:smf-cayley with $\theta = \pi/2$ and $\mathbf{n} = \mathbf{e}_1$, the Cayley vector is $-\tan(\pi/4) \, \mathbf{e}_1 = (-1, 0, 0)$.
:::

::: answer chk:smf-boundary
1. Yes. The identity map of $[0, 1)$ is a chart onto the open set $[0, 1)$ of $\mathbb{H}^1 = [0, \infty)$. It maps $0$ to $\partial \mathbb{H}^1$ and the other points into $x > 0$. So the boundary is $\{ 0 \}$.
2. Both circles $\lVert \mathbf{x} \rVert = 1$ and $\lVert \mathbf{x} \rVert = 2$. Near the outer circle use the chart of @ex:smf-closed-ball with $2 - \lVert \mathbf{x} \rVert$ as the last coordinate, and near the inner circle use $\lVert \mathbf{x} \rVert - 1$.
3. The points of the open ball $\lVert \mathbf{x} \rVert < 1$ are interior points, by the identity chart. The points of the sphere $S^2$ are boundary points, by @ex:smf-closed-ball.
:::

::: answer chk:smf-link-g3
1. The parametrization is the inverse of the graph chart $\gamma_3^+(x, y, z) = (x, y)$ on the open upper hemisphere $z > 0$.
2. Yes. Without its vertex the cone is the union of the two disjoint sets $z = \sqrt{x^2 + y^2}$ and $z = -\sqrt{x^2 + y^2}$ over $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. The function $\sqrt{x^2 + y^2}$ is smooth there. So the two graph charts form a smooth atlas, by @prop:smf-graph-charts, and the cone without its vertex is a smooth $2$-manifold with two components.
:::

## Exercises

::: solution exr:smf-circle-graph
The inverse of $\gamma_2^+$ is $x \mapsto (x, \sqrt{1 - x^2})$ on $(-1, 1)$. The overlap of the domains is the arc with $x > 0$ and $y > 0$, and $\gamma_2^+$ maps it onto $(0, 1)$. So
$$ \gamma_1^+ \circ (\gamma_2^+)^{-1}(x) = \sqrt{1 - x^2} , \qquad 0 < x < 1 . $$
Its derivative is $-x/\sqrt{1 - x^2}$, which is negative on $(0, 1)$. The map is a bijection of $(0, 1)$ onto $(0, 1)$, and its inverse $y \mapsto \sqrt{1 - y^2}$ has the same form. So it is a diffeomorphism. The other transition maps have the same form, with some signs changed.
:::

::: solution exr:smf-circle-one-chart
Suppose that $\varphi$ is a homeomorphism of $S^1$ onto an open set $W$ of $\mathbb{R}$.

With compactness: $W$ is compact, so it is closed and bounded. It is not empty, and it is open and closed in the connected space $\mathbb{R}$. So $W = \mathbb{R}$, which is not bounded.

With connectedness: $W$ is connected, so it is an open interval $(a, b)$. Take a point $p \in S^1$. Then $S^1 \setminus \{ p \}$ is connected, since it is the image of an open interval of angles. But its image $(a, b) \setminus \{ \varphi(p) \}$ has two components.
:::

::: solution exr:smf-gr-small
The dimension of $\mathrm{Gr}(k, \mathbb{R}^n)$ is $k(n - k)$, and there is one coordinate chart for each set $I$ of $k$ indices, so $\binom{n}{k}$ charts. For $\mathrm{Gr}(2, \mathbb{R}^4)$: dimension $4$ and $6$ charts. For $\mathrm{Gr}(3, \mathbb{R}^5)$: dimension $6$ and $10$ charts. For $k = n - 1$: dimension $n - 1$ and $n$ charts. Each hyperplane is fixed by its normal line, so $\mathrm{Gr}(n - 1, \mathbb{R}^n)$ is $\mathbb{R}P^{n-1}$ again, as @exr:smf-gr-dual shows for $n = 3$.
:::

::: solution exr:smf-odd-powers
The inverse of $\psi_k$ is the real $k$-th root, $t \mapsto t^{1/k}$, with the sign of $t$. So $\psi_m \circ \psi_k^{-1}(t) = t^{m/k}$, read with the sign of $t$. If $m/k$ is not an integer, this map is not smooth at $0$: some derivative of order at most $\lceil m/k \rceil$ is not bounded near $0$. If $m/k$ is an integer larger than $1$, the map is smooth, but its inverse $t^{k/m}$ is not. So $\psi_k$ and $\psi_m$ are compatible exactly when $k = m$.

So the charts give infinitely many smooth structures, one maximal atlas for each odd $k$, and all of them differ. Chapter 2 shows that each of them is diffeomorphic to the standard structure of $\mathbb{R}$, by the map $\psi_k$.
:::

::: solution exr:smf-stereo-sn
Write $s = \lVert \mathbf{u} \rVert^2$. As in @eq:smf-stereo-inverse, $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$. Then $1 + x^{n+1} = 2s/(s + 1)$, and
$$ \varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \frac{2\mathbf{u}}{s + 1} \cdot \frac{s + 1}{2s} = \frac{\mathbf{u}}{s} . $$
The partial derivatives of $u^i/s$ are $\delta^i_j/s - 2u^i u^j/s^2$. So the Jacobian matrix is $s^{-1}(I - 2\mathbf{v}\mathbf{v}^{\mathsf T})$ with the unit vector $\mathbf{v} = \mathbf{u}/\lVert \mathbf{u} \rVert$. The matrix $I - 2\mathbf{v}\mathbf{v}^{\mathsf T}$ is the reflection in the hyperplane orthogonal to $\mathbf{v}$, with the determinant $-1$. So the Jacobian determinant is $-s^{-n} = -\lVert \mathbf{u} \rVert^{-2n}$.
:::

::: solution exr:smf-circle-charts
First the identity. With $h = \theta/2$,
$$ \tan\Big( \frac{\pi}{4} + h \Big) = \frac{\cos h + \sin h}{\cos h - \sin h} = \frac{(\cos h + \sin h)^2}{\cos^2 h - \sin^2 h} = \frac{1 + \sin\theta}{\cos\theta} = \frac{\cos\theta}{1 - \sin\theta} , $$
where the last step uses $(1 + \sin\theta)(1 - \sin\theta) = \cos^2\theta$.

The domain of $\alpha_\pi$ is $S^1 \setminus \{ (-1, 0) \}$, and that of $\varphi_N$ is $S^1 \setminus \{ (0, 1) \}$. So the overlap has the angles $\theta \in (-\pi, \pi/2) \cup (\pi/2, \pi)$, and the transition map is $\theta \mapsto \tan(\pi/4 + \theta/2)$ there. On $(-\pi, \pi/2)$ the angle $\pi/4 + \theta/2$ runs through $(-\pi/4, \pi/2)$, and on $(\pi/2, \pi)$ through $(\pi/2, 3\pi/4)$. On each piece $\tan$ is smooth with the positive derivative $\frac12 \sec^2$, and its inverse is $s \mapsto 2\arctan s - \pi/2$ plus $0$ or $2\pi$, which is smooth. The images are $(-1, \infty)$ and $(-\infty, -1)$, so the transition map is a diffeomorphism onto $\mathbb{R} \setminus \{ -1 \} = \varphi_N(\text{overlap})$.
:::

::: solution exr:smf-rp1
1. Multiplying $(x, y)$ by $\lambda \ne 0$ multiplies the numerator and the denominator of $Q$ by $\lambda^2$. So $Q$ is well defined. With $x + iy = re^{i\theta}$, the numerator is the pair of the real and imaginary parts of $(x + iy)^2 = r^2 e^{2i\theta}$. So $Q[x : y]$ is the point $e^{2i\theta}$ of $S^1$. A line of $\mathbb{R}^2$ fixes $\theta$ up to a multiple of $\pi$, so $2\theta$ is fixed up to a multiple of $2\pi$. Each point $e^{i\beta}$ of $S^1$ comes from exactly one line, with $\theta = \beta/2$. So $Q$ is a bijection.
2. Here $\varphi_1^{-1}(s) = [1 : s]$, and $Q[1 : s] = (1 - s^2, 2s)/(1 + s^2)$. Its first coordinate is larger than $-1$, so it lies in the domain of $\sigma_-$. Then $1 + x = 2/(1 + s^2)$, and $\sigma_-(Q[1 : s]) = 2s/2 = s$. In the same way $Q[s : 1] = (s^2 - 1, 2s)/(s^2 + 1)$ and $1 - x = 2/(s^2 + 1)$, so $\sigma_+(Q[s : 1]) = s$.
3. Part 2 says $\sigma_- \circ Q = \varphi_1$ on $U_1$ and $\sigma_+ \circ Q = \varphi_2$ on $U_2$. Also $Q[0 : 1] = (-1, 0)$ and $Q[1 : 0] = (1, 0)$, so $Q(U_1)$ and $Q(U_2)$ are the domains of $\sigma_-$ and $\sigma_+$. So $Q$ is a homeomorphism, and it carries the atlas $\{ \varphi_1, \varphi_2 \}$ to the atlas $\{ \sigma_-, \sigma_+ \}$ of $S^1$. The charts $\sigma_\pm$ are the stereographic charts from $(\pm 1, 0)$, and they are compatible with $\varphi_N$ and $\varphi_S$. For example, $\sigma_+ \circ \varphi_N^{-1}(t) = (t + 1)/(t - 1)$ for $t \ne 1$, a smooth map with the smooth inverse of the same form. Chapter 2 calls such a map $Q$ a diffeomorphism.
:::

::: solution exr:smf-torus-quotient
1. Two points of an open square of side $1$ differ by a vector with both coordinates in $(-1, 1)$. So they never differ by a nonzero vector of $\mathbb{Z}^2$, and $q$ is one to one on $W_{\mathbf{a}}$. The map $q$ is open, since $q^{-1}(q(O))$ is the union of the translates $O + \mathbf{n}$, $\mathbf{n} \in \mathbb{Z}^2$. So $q|_{W_{\mathbf{a}}}$ is a homeomorphism onto the open set $q(W_{\mathbf{a}})$, and $\chi_{\mathbf{a}}$ is a homeomorphism onto $W_{\mathbf{a}}$. The four squares with the centres $(0, 0)$, $(\frac12, 0)$, $(0, \frac12)$ and $(\frac12, \frac12)$ already cover $T$. For two charts, $\chi_{\mathbf{b}} \circ \chi_{\mathbf{a}}^{-1}(\mathbf{x})$ is the point of $W_{\mathbf{b}}$ that differs from $\mathbf{x}$ by a vector of $\mathbb{Z}^2$. So on each of the disjoint open sets $W_{\mathbf{a}} \cap (W_{\mathbf{b}} - \mathbf{n})$ it is $\mathbf{x} \mapsto \mathbf{x} + \mathbf{n}$, which is smooth.
2. $E$ is well defined, since $e^{2\pi i(s + n)} = e^{2\pi i s}$, and it is a bijection, since $e^{2\pi i s}$ fixes $s$ up to an integer. It is continuous, as $E \circ q$ is. Each point of $S^1 \times S^1$ has a product of angle charts $\alpha \times \beta$ near it. In such a chart, $(\alpha \times \beta) \circ E \circ \chi_{\mathbf{a}}^{-1}(s, t) = (2\pi s + c_1, 2\pi t + c_2)$ near each point, with constants $c_1, c_2$ that are multiples of $2\pi$. This map is smooth with a smooth inverse. So $E$ is a homeomorphism, as it is one in charts, and $T$ is Hausdorff because $S^1 \times S^1$ is. The charts $\chi_{\mathbf{a}} \circ E^{-1}$ are compatible with the products of angle charts.
:::

::: solution exr:smf-hemisphere
Near a point of the equator with $x > 0$, let $\varphi(x, y, z) = (y, z)$ on $H \cap \{ x > 0 \}$. It maps this set onto the half-disc $\{ y^2 + z^2 < 1, z \ge 0 \}$, an open set of $\mathbb{H}^2$, with the inverse $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, y, z)$. The inverse extends to a smooth map on the open disc, so it is smooth in the sense of @sec:smf-boundary. In the same way, $(x, y, z) \mapsto (y, z)$ on $x < 0$ and $(x, y, z) \mapsto (x, z)$ on $y > 0$ and on $y < 0$ are charts. With $\gamma_3^+$ on $z > 0$ they cover $H$.

The transition maps are smooth. From the chart on $x > 0$ to $\gamma_3^+$ it is $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, y)$ on $z > 0$. From the chart on $x > 0$ to the chart on $y > 0$ it is $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, z)$ on $y > 0$. The others have the same form. The charts map the points with $z = 0$ to $\partial \mathbb{H}^2$, and the points with $z > 0$ to the open half-plane. So $\partial H$ is the equator.
:::

::: solution exr:smf-two-subspaces
Take $\mathbf{a} \notin A$. If $\mathbf{a} \notin B$, then $\mathbf{a} \notin A \cup B$. Otherwise $\mathbf{a} \in B$. Take $\mathbf{b} \notin B$. If $\mathbf{b} \notin A$, we are done again. Otherwise $\mathbf{b} \in A$. Now look at $\mathbf{a} + \mathbf{b}$. If it were in $A$, then $\mathbf{a} = (\mathbf{a} + \mathbf{b}) - \mathbf{b} \in A$. If it were in $B$, then $\mathbf{b} = (\mathbf{a} + \mathbf{b}) - \mathbf{a} \in B$. Both are false, so $\mathbf{a} + \mathbf{b} \notin A \cup B$.
:::

::: solution exr:smf-gr-dual
The orthogonal complement of a plane through $0$ in $\mathbb{R}^3$ is a line through $0$, and the complement of a line is a plane. Since $(S^\perp)^\perp = S$, the map $D$ is a bijection with the inverse $L \mapsto L^\perp$.

The plane $z = ax + by$ is the set of the points orthogonal to $(a, b, -1)$. So $D$ maps it to $[a : b : -1]$, and $\varphi_3[a : b : -1] = (-a, -b)$. The chart domain is the set of the planes that do not contain the $z$-axis, and $D$ maps it onto the set $U_3$ of the lines with a nonzero third coordinate. In the two charts $D$ is $(a, b) \mapsto (-a, -b)$, a linear map with a linear inverse. The other charts give the same result after a permutation of the coordinates, so $D$ is smooth with a smooth inverse.
:::

::: solution exr:smf-chart-lemma-conditions
1. Let $M$ be the line with two origins, with the charts $\varphi_1, \varphi_2$ from the two copies onto $\mathbb{R}$. Each chart is a bijection onto $\mathbb{R}$, and $\varphi_1(U_1 \cap U_2) = \mathbb{R} \setminus \{ 0 \}$ is open. The transition maps are the identity of $\mathbb{R} \setminus \{ 0 \}$, and two charts cover. So conditions 1 to 4 hold. For the two origins $0_1$ and $0_2$, no chart contains both, and the only chart domains that contain them are $U_1$ and $U_2$, which meet. So condition 5 fails. The topology is not Hausdorff, by @prop:smf-two-origins.
2. Now the point $t \ne 0$ of the first copy is the point $1/t$ of the second. Conditions 1 to 4 hold as before, and the transition map $t \mapsto 1/t$ on $\mathbb{R} \setminus \{ 0 \}$ is smooth. The points $0_1$ and $0_2$ again lie in no common chart, and $U_1, U_2$ meet. So condition 5 fails for the two charts. Add the restrictions of $\varphi_1$ and $\varphi_2$ to the sets $U'_1 = \varphi_1^{-1}(-1, 1)$ and $U'_2 = \varphi_2^{-1}(-1, 1)$. A point of $U'_1$ other than $0_1$ is the point $1/t$ of the second copy, with $\lvert 1/t \rvert > 1$. So $U'_1$ and $U'_2$ are disjoint, and they separate $0_1$ from $0_2$. Two points different from $0_2$ lie in $U_1$ together, and two points different from $0_1$ lie in $U_2$ together. Conditions 2 and 3 for the new charts hold, as $\varphi_1(U_1 \cap U'_2) = \{ \lvert t \rvert > 1 \}$ and so on. The map from the first copy by $\varphi_N^{-1}$ of $S^1$, and from the second copy by $\varphi_S^{-1}$, is a bijection onto $S^1$, since $\varphi_S \circ \varphi_N^{-1}(t) = 1/t$. It carries the charts to the stereographic charts.
3. Take $M = \mathbb{R} \times \mathbb{R}$ as a set, and for each $a \in \mathbb{R}$ the chart $U_a = \mathbb{R} \times \{ a \}$, $\varphi_a(t, a) = t$. The charts are bijections onto $\mathbb{R}$, distinct charts have disjoint domains, and the transition map of a chart with itself is the identity. So conditions 1, 2, 3 and 5 hold. No countable family of the $U_a$ covers $M$, so condition 4 fails. With the topology of the lemma, $M$ is an uncountable union of disjoint open lines. It is not second countable.
:::

::: solution exr:smf-gr-atlas
The rows of $X$ with the indices in $J = \{ 1, 3 \}$ form $X_J = \begin{pmatrix} 1 & 0 \\ a & b \end{pmatrix}$, with $\det X_J = b$. So the domain is the set $b \ne 0$. There $X_J^{-1} = \begin{pmatrix} 1 & 0 \\ -a/b & 1/b \end{pmatrix}$. The rows $2$ and $4$ of $X X_J^{-1}$ are $(0, 1) X_J^{-1} = (-a/b, 1/b)$ and $(c, d) X_J^{-1} = (c - ad/b, d/b)$. So the transition map is
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix} \mapsto \begin{pmatrix} -a/b & 1/b \\ c - ad/b & d/b \end{pmatrix} , \qquad b \ne 0 . $$
It is a rational map with the denominator $b$, so it is smooth on its domain, as @prop:smf-grassmannian-dimension says.
:::

::: solution exr:smf-gr-compact
The set $\mathcal{V}$ is closed in $\mathbb{R}^{nk}$, as the set where the continuous map $X \mapsto X^{\mathsf T} X$ takes the value $I$. It is bounded, since each column of $X$ is a unit vector. So $\mathcal{V}$ is compact. Each $k$-dimensional subspace has an orthonormal basis, by the Gram-Schmidt process, and the matrix of its columns lies in $\mathcal{V}$. So $\pi$ is onto.

For a coordinate chart with the index set $I$, the set $\mathcal{V}_I = \{ X \in \mathcal{V} : \det X_I \ne 0 \}$ is open in $\mathcal{V}$, and $\pi(X) \in U_I$ exactly when $X \in \mathcal{V}_I$. On $\mathcal{V}_I$, the chart value $\varphi_I(\pi(X))$ is the matrix of the rows of $X X_I^{-1}$ outside $I$. Its entries are rational functions of the entries of $X$, so this is continuous. Since $\varphi_I$ is a homeomorphism of the open set $U_I$, the map $\pi$ is continuous on each $\mathcal{V}_I$, and these sets cover $\mathcal{V}$. So $\pi$ is continuous, and $\mathrm{Gr}(k, \mathbb{R}^n) = \pi(\mathcal{V})$ is compact.
:::

::: solution exr:smf-log-chart
By @prop:smf-so3-ball, $F$ is continuous and one to one on $B$. A rotation of angle $\theta < \pi$ about $\mathbf{n}$ is $F(\theta\mathbf{n})$, so $F(B) = V$. By @eq:smf-cayley, with $\theta = \lVert \mathbf{v} \rVert$ and $\mathbf{n} = \mathbf{v}/\lVert \mathbf{v} \rVert$,
$$ h(\mathbf{v}) = c \circ F(\mathbf{v}) = -\tan(\lVert \mathbf{v} \rVert/2) \, \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} , \qquad h(\mathbf{0}) = \mathbf{0} . $$
The function $r \mapsto \tan(r/2)$ increases from $0$ to $\infty$ on $[0, \pi)$. So $h$ is a bijection of $B$ onto $\mathbb{R}^3$, with the inverse $\mathbf{w} \mapsto -2\arctan(\lVert \mathbf{w} \rVert) \, \mathbf{w}/\lVert \mathbf{w} \rVert$. Away from $\mathbf{0}$ both maps are smooth. At $\mathbf{0}$, write $h(\mathbf{v}) = -g(\lVert \mathbf{v} \rVert^2) \, \mathbf{v}$, where $g(r^2) = \tan(r/2)/r$. The power series of $\tan(r/2)/r$ has only even powers of $r$, so $g$ is smooth near $0$, and $h$ is smooth. The inverse is smooth at $\mathbf{0}$ in the same way, since $\arctan(r)/r$ has only even powers too.

So $h$ is a diffeomorphism of $B$ onto $\mathbb{R}^3$. Since $c$ is a homeomorphism of $V$ onto $\mathbb{R}^3$ by @prop:smf-cayley, $F = c^{-1} \circ h$ is a homeomorphism of $B$ onto $V$. The transition maps of $(V, F^{-1})$ with the Cayley chart $(V, c)$ are $h$ and $h^{-1}$, which are smooth. For a second Cayley chart $c_B$ the transition map is $(c_B \circ c^{-1}) \circ h$, which is smooth by @thm:smf-so3, and so is its inverse. So $(V, F^{-1})$ is compatible with the atlas of @thm:smf-so3, and it lies in the maximal atlas.
:::

::: solution exr:smf-product-boundary
For a chart $(U, \varphi)$ of $M$, let
$$ \Phi_0(p, t) = (\varphi(p), t) \text{ on } U \times [0, 1) , \qquad \Phi_1(p, t) = (\varphi(p), 1 - t) \text{ on } U \times (0, 1] . $$
Both map onto open sets of $\mathbb{R}^n \times [0, \infty) = \mathbb{H}^{n+1}$, and they are homeomorphisms. They cover $M \times [0, 1]$, which is Hausdorff and second countable as a product. A transition map is $(\mathbf{x}, t) \mapsto (\psi \circ \varphi^{-1}(\mathbf{x}), t)$ or $(\psi \circ \varphi^{-1}(\mathbf{x}), 1 - t)$, which is smooth, with a smooth extension to an open set of $\mathbb{R}^{n+1}$. So these charts form a smooth atlas. They send the points with $t = 0$ or $t = 1$ to $\partial \mathbb{H}^{n+1}$, and the others to the open half-space. So $\partial(M \times [0, 1]) = M \times \{ 0, 1 \}$.

For the square, the first factor $[0, 1]$ has a boundary too. The product chart at the corner $(0, 0)$ maps a neighbourhood onto a piece $\{ x \ge 0, y \ge 0 \}$ of a quarter-plane, which is not an open set of $\mathbb{H}^2$. So the product charts are not charts in the sense of @def:smf-manifold-with-boundary. There are homeomorphisms of a neighbourhood of the corner onto an open set of $\mathbb{H}^2$, but by the pitfall of @sec:smf-boundary none of them is smooth with a smooth inverse in the product coordinates.
:::

::: solution exr:smf-riemann
In Part I, §1, Riemann separates discrete manifoldnesses from continuous ones, and calls the special cases of a continuous one its points. In §2 he builds the extended manifolds step by step. A point that moves in a determined way through a continuous manifold gives a one-fold extended manifold. A one-fold extended manifold that passes into a different one in a determined way gives a two-fold extended manifold. In general an $n$-fold extended manifold comes from an $(n - 1)$-fold one in this way.

In §3 he goes the other way. A continuous function of position whose level sets are manifolds of one fewer dimension cuts the manifold into these level sets. Repeating this step reduces the determination of a position to $n$ determinations of quantity, the $n$ coordinates.

Absent are the topology, with the Hausdorff property and second countability, the charts as homeomorphisms onto open sets, and any condition on the coordinate changes, such as their smoothness. Riemann works with one coordinate system at a time, and the passage between systems is not his topic in Part I.

At the end of §3 he names manifolds in which a position needs no finite number of determinations of quantity, but an infinite series of them or a continuous manifold of them. His examples are the possible determinations of a function on a given region, and the possible shapes of a spatial figure. In German: "Solche Mannigfaltigkeiten bilden z. B. die möglichen Bestimmungen einer Function für ein gegebenes Gebiet, die möglichen Gestalten einer räumlichen Figur u. s. w."
:::

::: solution exr:smf-whitney
Whitney's maps $\phi_i \colon Q \to M$ are one to one, with the images $U_i$. Their inverses $\phi_i^{-1} \colon U_i \to Q$ are charts onto the open ball $Q$, as in condition 1. Assumption $(\alpha)$, that the $U_i$ cover $M$, with finitely or denumerably many maps, is condition 4. Assumption $(\beta)$, that each $Q_{ij} = \phi_i^{-1}(U_j)$ is open, is condition 2. Assumption $(\delta)$, that $h_{ij} = \phi_j^{-1}\phi_i$ is of class $C^r$ with a Jacobian that is never $0$, is condition 3, with $C^r$ in place of smooth. For a smooth $h_{ij}$ with the smooth inverse $h_{ji}$, the Jacobian condition follows from the chain rule.

Assumption $(\gamma)$ forbids a sequence $x_k$ in $Q_{ij}$ with $x_k \to x \in Q - Q_{ij}$ and $h_{ij}(x_k) \to x' \in Q - Q_{ji}$. In such a case the points $\phi_i(x)$ and $\phi_j(x')$ would be two different points that are limits of the same sequence $\phi_i(x_k)$. So $(\gamma)$ makes $M$ Hausdorff, as condition 5 does. In the line with two origins, with $x_k = 1/k$, the sequence $h_{12}(x_k) = 1/k$ tends to $0 \notin Q_{21}$, which $(\gamma)$ excludes. Whitney then defines the limit points in $M$ from the maps, as the lemma defines the topology.

In the introduction the "first fundamental theorem" is that the first definition, by neighbourhoods with differentiable changes of coordinates, is no more general than the second, by subsets of a Euclidean space. Each differentiable manifold can be imbedded in a Euclidean space, and in fact made an analytic manifold in some $E_n$. Chapter 4 proves the embedding part. In a footnote he names "the manifold of $k$-planes through a point in $n$-space", the Grassmannian of @def:smf-grassmannian.
:::

::: solution exr:smf-compute
1. By @eq:smf-stereo-inverse, $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$ with $s = \lVert \mathbf{u} \rVert^2$. Its third coordinate is positive exactly when $s > 1$, and there $\gamma_3^+ \circ \varphi_N^{-1}(\mathbf{u}) = 2\mathbf{u}/(s + 1)$. The Jacobian matrix is $\frac{2}{s + 1} \big( I - \frac{2\mathbf{u}\mathbf{u}^{\mathsf T}}{s + 1} \big)$. In dimension $2$ its determinant is $\frac{4}{(s + 1)^2} \big( 1 - \frac{2s}{s + 1} \big) = \frac{4(1 - s)}{(1 + s)^3}$.
2. The test `TestNorthToUpperGraph` compares the closed forms with `Transition` and `Jacobian` at $1000$ random points of $[-3, 3]^2$, and checks that `Transition` reports the overlap exactly when $s > 1$. At $\mathbf{u} = (2, 0)$ the determinant is $4(1 - 4)/125 = -12/125 = -0.096$.
3. `TestGraphAtlas` runs `Check` on the $56$ ordered pairs of distinct charts. All the pairs overlap except the $6$ ordered pairs of opposite graph charts, $\gamma_i^+$ and $\gamma_i^-$ for $i = 1, 2, 3$, whose domains are opposite open hemispheres. So $50$ pairs overlap, and each of them passes.
:::

::: solution exr:smf-lean
Mathlib has the instance `EuclideanSpace.instIsManifoldSphere`, which makes each sphere in a Euclidean space a smooth manifold, with the stereographic charts. So `inferInstance` finds it. The second proof is the lemma `mem_chart_source`, which holds in each charted space:

```lean
open Manifold in
example : IsManifold (𝓡 2) ⊤ (Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) := by
  exact inferInstance

example (p : Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) :
    p ∈ (chartAt (EuclideanSpace ℝ (Fin 2)) p).source := by
  exact mem_chart_source _ p
```
:::
