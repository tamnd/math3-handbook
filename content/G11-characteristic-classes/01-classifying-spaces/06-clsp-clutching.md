---
title: Bundles over spheres
---

A sphere is two discs that meet along the equator. A bundle over a disc is trivial, so a bundle over $S^n$ is determined by one map on the equator, the map that glues the two trivial pieces. This section makes this exact, and it counts the bundles over $S^2$.

Let $n \geq 1$. Let $D_+$ and $D_-$ be the closed halves of $S^n$ where $x_{n+1} \geq 0$ and $x_{n+1} \leq 0$, and let $S^{n-1} = D_+ \cap D_-$ be the equator. Write $\mathrm{GL}_k$ for $\mathrm{GL}_k(\mathbb{F})$. For a space $T$ and a map $f \colon S^{n-1} \times T \to \mathrm{GL}_k$, let $E_f$ be the quotient of $D_+ \times T \times \mathbb{F}^k \sqcup D_- \times T \times \mathbb{F}^k$ by the relation
$$ (x, t, v)_- \sim (x, t, f(x, t) v)_+ \qquad \text{for } x \in S^{n-1} , $$
with the projection to $S^n \times T$. We use $T$ equal to a point or to $I$, and for a point we omit $t$.

*$E_f$ is a bundle.* Let $s = -\mathbf{e}_{n+1}$, and let $r(y) = (y_1, \dots, y_n, 0) / |(y_1, \dots, y_n)|$ for $y \in D_- \setminus \{ s \}$. Over $(S^n \setminus \{ s \}) \times T$ let $\Phi$ send $(x, t, v)_+$ to $(x, t, v)$ and $(y, t, w)_-$ to $(y, t, f(r(y), t) w)$. The two formulas agree on the equator, where $r(y) = y$. The preimage of this open set in the disjoint union is open and saturated, so the quotient map restricted to it is a quotient map. So $\Phi$ is continuous by @thm:spq-quotient-universal. Its inverse is continuous on the two closed pieces, so it is continuous. Over $(S^n \setminus \{ -s \}) \times T$ we exchange the roles of $D_+$ and $D_-$ and use $f^{-1}$. So $E_f$ is a bundle of rank $k$. For $T = I$, the map $(x, v)_\pm \mapsto (x, t, v)_\pm$ from $E_{f_t}$ to the restriction of $E_f$ to $S^n \times \{ t \}$ is the identity in these trivializations, so it is an isomorphism.

*Clutching maps.* Let $T$ be a point, and let $h_\pm(x, v) = (x, v)_\pm$. These are trivializations of $E_f$ over $D_\pm$, and on the equator $h_+^{-1} h_-(x, v) = (x, f(x) v)$. Conversely, let $E$ be a bundle over $S^n$ with trivializations $h_\pm$ over $D_\pm$, and let $f(x) v$ be the second component of $h_+^{-1} h_-(x, v)$ for $x \in S^{n-1}$. Then $(x, v)_\pm \mapsto h_\pm(x, v)$ is well defined, and it is continuous by @thm:spq-quotient-universal. It is linear and bijective on the fibres, and its inverse is $h_\pm^{-1}$ on the closed sets $E|_{D_\pm}$. So it is an isomorphism $E_f \to E$. We call $f$ a *clutching map* of $E$.

For $n = 2$ and $\mathbb{F} = \mathbb{R}$ this agrees with @def:vbd-clutching. There $h_+$ comes from the chart on $S^2 \setminus \{ S \}$, which contains $D_+$, and $h_-$ from the chart on $S^2 \setminus \{ N \}$, which contains $D_-$. On the equator $\varphi_N(p) = p$, so $f = g_{SN} = c$.

## The unitary and the rotation groups

Let $K_k$ be $\mathrm{U}(k)$ for $\mathbb{F} = \mathbb{C}$ and $SO(k)$ for $\mathbb{F} = \mathbb{R}$, and let $S_k$ be the unit sphere of $\mathbb{F}^k$. For unit vectors $u, v$ with $\operatorname{Re} \langle u, v \rangle > 0$ let $\mu = \langle u, v \rangle / |\langle u, v \rangle|$, and let
$$ T(u, v) = D(v, \bar{\mu}) \, R(u, \mu v) , \qquad D(v, \lambda) x = x + (\lambda - 1) \langle x, v \rangle v , $$
with $R$ from @lem:clsp-rotation. This is defined since $\langle u, \mu v \rangle = |\langle u, v \rangle|$ is real and positive. The map $D(v, \lambda)$ is $\lambda$ on $v$ and the identity on $v^\perp$, so it is unitary for $|\lambda| = 1$. So $T(u, v)$ is unitary, it maps $u$ to $v$, it is continuous in $(u, v)$, and $T(u, u) = I$. In the real case $\mu = 1$ and $T(u, v) = R(u, v)$.

::: lemma lem:clsp-columns (Moving the first column) {lean="none: Mathlib has Matrix.unitaryGroup and Matrix.specialOrthogonalGroup, but not this lemma"}
Let $Y$ be a compact metric space, let $c \colon Y \times I \to S_k$ be continuous, and let $\gamma_0 \colon Y \to K_k$ be continuous with $\gamma_0(y) \mathbf{e}_1 = c(y, 0)$. Then there is a continuous $\gamma \colon Y \times I \to K_k$ with $\gamma(y, 0) = \gamma_0(y)$ and $\gamma(y, t) \mathbf{e}_1 = c(y, t)$.
:::

::: proof
The space $Y \times I$ is compact and metric, so $c$ is uniformly continuous. Choose $0 = t_0 < t_1 < \dots < t_m = 1$ with $|c(y, t) - c(y, t')| < 1$ for $t, t'$ in one interval $[t_j, t_{j+1}]$. For unit vectors, $|u - v|^2 = 2 - 2 \operatorname{Re} \langle u, v \rangle$, so $|u - v| < 1$ gives $\operatorname{Re} \langle u, v \rangle > \tfrac12$. For $t \in [t_j, t_{j+1}]$ put $\gamma(y, t) = T(c(y, t_j), c(y, t)) \, \gamma(y, t_j)$, by induction on $j$. At $t = t_j$ both definitions agree, since $T(u, u) = I$. So $\gamma$ is continuous on the finitely many closed sets $Y \times [t_j, t_{j+1}]$, hence on $Y \times I$. It maps $\mathbf{e}_1$ to $T(c(y, t_j), c(y, t)) c(y, t_j) = c(y, t)$. In the real case $\det \gamma(y, t)$ is $\pm 1$ and continuous in $t$, and it is $1$ at $t_j$, so it is $1$.
:::

::: lemma lem:clsp-groups (Connectedness and loops of unitary matrices) {lean="none: Mathlib has Matrix.unitaryGroup and ContinuousMap.Homotopic, but not this lemma"}

1. The group $K_k$ is path connected.
2. There is a continuous map $\varrho \colon \mathrm{GL}_k \to \mathrm{GL}_k$ with image in $\mathrm{U}(k)$ or $\mathrm{O}(k)$, equal to the identity there, and homotopic to the identity through invertible maps. In the real case $\det \varrho(A)$ has the sign of $\det A$. So $\mathrm{GL}_k(\mathbb{C})$ and the group $\mathrm{GL}_k^+(\mathbb{R})$ of the real matrices with $\det > 0$ are path connected.
3. The map $\gamma \mapsto \deg(\det \circ \gamma)$ is a bijection from the free homotopy classes $[S^1, \mathrm{U}(k)]$ onto $\mathbb{Z}$.
:::

::: proof
*Part 1.* We use induction on $k$. The group $K_1$ is $S^1$ or a point. Let $k \geq 2$ and $A \in K_k$. The sphere $S_k$ is path connected, so there is a path $c$ from $A \mathbf{e}_1$ to $\mathbf{e}_1$. @lem:clsp-columns, with $Y$ a point, gives a path from $A$ to a matrix $B \in K_k$ with $B \mathbf{e}_1 = \mathbf{e}_1$. Then $B$ maps $\mathbf{e}_1^\perp$ to itself, so $B = 1 \oplus B'$ with $B' \in K_{k-1}$, and $B'$ is joined to $I$ by induction.

*Part 2.* Gram and Schmidt on the columns of $A$ give $A = Q R$, with $Q$ unitary or orthogonal and $R$ upper triangular with positive diagonal. Both depend continuously on $A$. Put $\varrho(A) = Q$. If $A$ is unitary, then $Q = A$. Since $\det R > 0$, $\det Q$ has the sign of $\det A$. The matrices $Q((1 - t) R + t I)$ are invertible and join $A$ to $Q$. With part 1 this joins each matrix of $\mathrm{GL}_k(\mathbb{C})$ or $\mathrm{GL}_k^+(\mathbb{R})$ to $I$.

*Part 3.* Homotopic loops have homotopic determinants, so they have the same degree by part 2 of @thm:oint-hopf-degree with $n = 1$. Let $\delta_m(z) = \operatorname{diag}(z^m, 1, \dots, 1)$. The map $z \mapsto z^m$ has degree $m$: for $m \neq 0$ the value $1$ has $|m|$ preimages, all with the sign of $m$. So the map is onto. We show by induction on $k$ that each loop $\gamma$ is homotopic to $\delta_m$, with $m = \deg \det \gamma$. For $k = 1$ this is part 2 of @thm:oint-hopf-degree. Let $k \geq 2$. By @cor:cell-spheres-homotopy the map $\gamma \mathbf{e}_1 \colon S^1 \to S^{2k - 1}$ is homotopic to a constant, and so to $\mathbf{e}_1$. @lem:clsp-columns, with $Y = S^1$, gives a homotopy from $\gamma$ to a loop $1 \oplus \beta$, and $\deg \det \beta = m$. By induction $\beta \simeq \delta_m$, so $\gamma \simeq \operatorname{diag}(1, z^m, 1, \dots, 1)$. Let $P_s$ be the rotation by the angle $s \pi / 2$ in the plane of $\mathbf{e}_1, \mathbf{e}_2$. Then $P_s \operatorname{diag}(1, z^m, 1, \dots) P_s^{-1}$ is a homotopy to $\delta_m$.
:::

In a path connected group $G$ the free classes $[S^1, G]$ are the elements of $\pi_1(G, e)$. A loop $\gamma$ is freely homotopic to the loop $\gamma \cdot \gamma(1)^{-1}$ at $e$, through $\gamma \cdot p(t)^{-1}$ for a path $p$ from $e$ to $\gamma(1)$. A free homotopy $F_t$ of loops at $e$ gives the homotopy $F_t \cdot F_t(1)^{-1}$ at $e$. So part 3 gives $\pi_1(\mathrm{U}(k)) \cong \mathbb{Z}$ as sets, and @lem:cobd-rotations describes $[S^1, SO(k)]$.

## The classification over spheres

::: theorem thm:clsp-clutching (Bundles over spheres) {lean="none: Mathlib has ContinuousMap.Homotopic and Bundle.Trivialization, but no clutching construction"}
Let $n \geq 1$ and $k \geq 1$, and let $[\cdot, \cdot]$ be free homotopy classes.

1. The map $[f] \mapsto E_f$ is a bijection from $[S^{n-1}, \mathrm{U}(k)]$ onto the set of the complex bundles of rank $k$ over $S^n$ up to isomorphism.
2. Orient $E_f$ by the frames $h_\pm$. Then $[f] \mapsto E_f$ is a bijection from $[S^{n-1}, SO(k)]$ onto the oriented real bundles of rank $k$ over $S^n$, up to isomorphisms that preserve the orientations.
:::

::: proof
*Plan.* The discs are contractible and $K_k$ is path connected. The map $\varrho$ of @lem:clsp-groups brings homotopies in $\mathrm{GL}_k$ back to $K_k$.

*Orientations.* For $f$ in $SO(k)$, the frames $h_\pm$ agree in orientation on the equator, since $\det f > 0$. The maps $\Phi$ above have $\det f(r(y)) > 0$, so they preserve these orientations.

*Well defined.* A homotopy $F \colon S^{n-1} \times I \to K_k$ gives a bundle $E_F$ over $S^n \times I$, oriented in the same way, with ends $E_{f_0}$ and $E_{f_1}$. The space $S^n$ is compact Hausdorff, so it is paracompact. So $E_{f_0} \cong E_{f_1}$ by parts 2 and 3 of @thm:clsp-homotopy.

*Onto.* Let $E$ have rank $k$ over $S^n$. By @prop:clsp-metric it has a metric. The map $H_\pm(x, s) = ((1 - s) x \pm s \mathbf{e}_{n+1}) / |(1 - s) x \pm s \mathbf{e}_{n+1}|$ contracts $D_\pm$, so $E|_{D_\pm}$ is trivial by part 2 of @cor:clsp-homotopy-equivalence. Gram and Schmidt make the frames orthonormal, so $f$ is unitary or orthogonal. If $E$ is oriented, a frame over the connected set $D_\pm$ is positive at all points or at none. Where it is at none, change the sign of its first vector. Then $f$ lies in $K_k$, and the isomorphism $E_f \to E$ above preserves the orientations.

*Injective.* Let $u \colon E_f \to E_g$ be an isomorphism, and let $h^f_\pm$, $h^g_\pm$ be the frames. Put $a_\pm(x) = (h^g_\pm)^{-1} u \, h^f_\pm$ on the fibre over $x \in D_\pm$. These are maps $D_\pm \to \mathrm{GL}_k$, with $\det > 0$ if $u$ preserves the orientations. On the equator $g = a_+ f a_-^{-1}$. The maps $a_\pm(H_\pm(x, s))$ join $a_\pm$ to constants, and @lem:clsp-groups joins these constants to $I$. This gives a homotopy from $g$ to $f$ through maps into $\mathrm{GL}_k$, or into $\mathrm{GL}_k^+(\mathbb{R})$. Its image under $\varrho$ is a homotopy in $K_k$, with the same ends.
:::

@fig:clsp-clutching shows the two discs and the gluing. The map $\varrho$ is a deformation retraction, so the theorem also holds with $\mathrm{GL}_k(\mathbb{C})$ and $\mathrm{GL}_k^+(\mathbb{R})$ in place of $K_k$. For $n = 1$ the equator $S^0$ is two points, and $[S^0, K_k]$ has one element by @lem:clsp-groups. So each complex bundle and each oriented real bundle over $S^1$ is trivial. Section 1.7 treats $S^3$.

For the real bundles of rank $k$ over $S^1$ we drop the orientations. The halves $D_\pm$ are arcs, and $S^0 = \{ \pm \mathbf{e}_1 \}$. As in the proof, each bundle is $E_f$ for a map $f \colon S^0 \to \mathrm{O}(k)$. Let $\epsilon(f)$ be the product of the signs of $\det f(\mathbf{e}_1)$ and $\det f(-\mathbf{e}_1)$. An isomorphism changes $f$ to $a_+ f a_-^{-1}$, and $\det a_\pm$ has one sign on the connected arc $D_\pm$. So $\epsilon(f)$ depends only on the bundle. If $\epsilon(f) = 1$, a change of sign of the first vector of $h_-$, if needed, puts $f$ into $SO(k)$, so the bundle is trivial. If $\epsilon(f) = -1$, the same change, if needed, gives $\det f(\mathbf{e}_1) < 0 < \det f(-\mathbf{e}_1)$. The sets $\mathrm{GL}_k^+(\mathbb{R})$ and $\rho \, \mathrm{GL}_k^+(\mathbb{R})$, with $\rho = \operatorname{diag}(-1, 1, \dots, 1)$, are path connected by @lem:clsp-groups. So two such maps are homotopic through such maps. As in the step *Well defined*, the homotopy gives a bundle over $S^1 \times I$, and part 2 of @thm:clsp-homotopy makes the two bundles isomorphic. For the Möbius band of Section 1.1 take the frame $u(t)$ on both arcs. Then $f(-\mathbf{e}_1) = 1$, and $f(\mathbf{e}_1) = -1$ since $u(2\pi) = -u(0)$. So there are exactly two real bundles of rank $k$ over $S^1$, the trivial bundle and the sum of the Möbius band and $\varepsilon^{k-1}$. For $k = 1$ these are the cylinder and the Möbius band, as in the smooth case of @thm:vbd-line-bundles-circle.

::: figure fig:clsp-clutching {fig=g11-clsp-clutching width=0.97}
Clutching. The upper disc $D_+$ and the lower disc $D_-$ each carry a trivial bundle, drawn as a product. Over a point $x$ of the equator the fibre of the lower piece is glued to the fibre of the upper piece by the matrix $f(x)$. Here $k = 1$ and $f(x) = -1$, so the arrows cross.
:::

::: proposition prop:clsp-over-s2 (Bundles over the sphere $S^2$) {lean="none: Mathlib has FundamentalGroup, but not the fundamental groups of the unitary and rotation groups"}

1. The map $E_f \mapsto \deg \det f$ is a bijection from the complex bundles of rank $k \geq 1$ over $S^2$ onto $\mathbb{Z}$.
2. Each real bundle over $S^2$ is orientable. There is one oriented bundle of rank $1$. The oriented bundles of rank $2$ correspond to $\mathbb{Z}$, by the degree of $f \colon S^1 \to SO(2) = S^1$. For each rank $k \geq 3$ there are two, by $\pi_1(SO(k)) = \mathbb{Z}/2$.
3. Without orientations, the bundles of rank $2$ with the numbers $m$ and $-m$ are isomorphic, and no others. For $k \geq 3$ there are still two.
4. With one of its orientations $TS^2$ has the number $2$, so it is not trivial. The bundle $TS^2 \oplus \varepsilon^1$ is trivial.
:::

::: proof
*Part 1* follows from @thm:clsp-clutching and part 3 of @lem:clsp-groups.

*Part 2.* As in the proof of @thm:clsp-clutching, there are trivializations $h_\pm$ over $D_\pm$. Then $\det f$ has one sign on the connected equator. If it is negative, change the sign of the first vector of $h_-$. Then the frames $h_\pm$ agree in orientation on the equator, and they orient $E$. The rest follows from @thm:clsp-clutching, since $SO(1)$ is a point, and from the remark after @lem:clsp-groups with @lem:cobd-rotations.

*Part 3.* An isomorphism over the connected space $S^2$ preserves the orientations at all points or at none. Reversing the orientation of $E_f$ means using the frames $h_\pm \rho$ with $\rho = \operatorname{diag}(-1, 1, \dots, 1)$. The clutching map becomes $\rho f \rho$. For $k = 2$, $\rho$ turns the rotation by the angle $a$ into the rotation by $-a$, so $m$ becomes $-m$. For $k \geq 3$, conjugation by $\rho$ induces an automorphism of $\mathbb{Z}/2$, and this is the identity.

*Part 4.* By the comparison with @def:vbd-clutching, the chart frames of $TS^2$ restrict to frames $h_\pm$ with the clutching map $c_{TS^2}$ of @eq:vbd-ts2-clutching, which has $\det = -1$ by @prop:vbd-clutching-degree. Replace $h_-$ by $h_- \operatorname{diag}(1, -1)$. The new clutching map is
$$ c_{TS^2}(\theta) \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} -\cos 2\theta & \sin 2\theta \\ -\sin 2\theta & -\cos 2\theta \end{pmatrix} , $$
the rotation by the angle $2 \theta + \pi$. As a map to $S^1$ it is $z \mapsto -z^2$, of degree $2$, and its first column turns twice, as in @prop:vbd-clutching-degree. The trivial bundle has $f = I$ and the number $0$. The frames $h_\pm$ with the third vector $\mathbf{e}_3$ give the clutching map $f \oplus 1$ of $TS^2 \oplus \varepsilon^1$. By @lem:cobd-rotations the map $\pi_1(SO(2)) = \mathbb{Z} \to \pi_1(SO(3)) = \mathbb{Z}/2$ is onto, so it maps $2$ to $0$. So $f \oplus 1$ is null homotopic, and $TS^2 \oplus \varepsilon^1$ is trivial, as @prop:vbd-ts2-sum says for smooth bundles.
:::

::: example ex:clsp-spheres-stable (The tangent bundle of a sphere is stably trivial)
Let $TS^n = \{ (x, v) \in S^n \times \mathbb{R}^{n+1} : \langle x, v \rangle = 0 \}$. The map $((x, v), (x, t)) \mapsto (x, v + t x)$ from $TS^n \oplus \varepsilon^1$ to $\varepsilon^{n+1}$ is linear and bijective on each fibre. Its inverse $(x, w) \mapsto ((x, w - \langle w, x \rangle x), (x, \langle w, x \rangle))$ is continuous. So $TS^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$, although $TS^2$ is not trivial. So two bundles of rank $2$ with different numbers can become isomorphic after we add $\varepsilon^1$.
:::

::: check chk:clsp-clutching

1. Which complex line bundle over $S^2$ has the clutching map $z \mapsto \bar{z}^3$?
2. Why is $\rho f \rho$ in $SO(k)$ when $f$ is? Compute it for $k = 2$ and the rotation by the angle $a$.
3. In the proof of @thm:clsp-clutching, where do we use that $K_k$ is path connected, and where that $D_\pm$ is contractible?
:::
