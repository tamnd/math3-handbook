---
title: What w_1 and w_2 say
---

The first two classes have a meaning that we can see. The class $w_1$ says along which loops the fibres turn over, as in Section 2.1. It determines a line bundle, and it vanishes exactly for the orientable bundles. The class $w_2$ of an oriented bundle says whether the bundle is trivial over the $2$-skeleton of a CW complex. This section proves these three facts.

## Line bundles

Let $L$ be a line bundle over $X$ with a metric, and let $S(L)$ be the set of its unit vectors, with the map $p \colon S(L) \to X$. An isometric trivialization $L_U \cong U \times \mathbb{R}$ maps $S(L)_U$ onto $U \times \{ \pm 1 \}$. So $p$ is a covering map with two sheets (@def:covr-covering). Let $\omega$ be a loop at $x_0$, and let $v \in S(L)$ lie over $x_0$. By @cor:covr-path-lifting, $\omega$ has exactly one lift $\tilde{\omega}$ with $\tilde{\omega}(0) = v$, and $\tilde{\omega}(1) = \pm v$. Put $\mu_L(\omega) = 0$ if $\tilde{\omega}(1) = v$, and $\mu_L(\omega) = 1$ if $\tilde{\omega}(1) = -v$.

::: lemma lem:swhc-monodromy (Turning over along loops) {lean="none: Mathlib has covering maps, but not this statement on line bundles"}
Let $X$ be path-connected, with a base point $x_0$.

1. $\mu_L$ is a homomorphism $\pi_1(X, x_0) \to \mathbb{Z}/2$. It does not depend on the metric, and isomorphic line bundles have the same homomorphism.
2. For a map $f \colon (Y, y_0) \to (X, x_0)$ with $Y$ path-connected, $\mu_{f^* L} = \mu_L \circ f_*$.
3. For line bundles $L$ and $L'$ over $X$, $\mu_{L \otimes L'} = \mu_{\operatorname{Hom}(L, L')} = \mu_L + \mu_{L'}$.
:::

::: proof

1. The path $-\tilde{\omega}$ is the lift from $-v$, by uniqueness, so the choice of $v$ does not matter. By @cor:covr-path-homotopy, homotopic loops give the same value. The lift of a product $\omega * \omega'$ is $\tilde{\omega}$ followed by the lift of $\omega'$ from $\pm v$, and the signs multiply. So $\mu_L$ is a homomorphism. An isomorphism $\phi \colon L \to L'$ gives the map $v \mapsto \phi(v) / |\phi(v)|$ from $S(L)$ to $S(L')$ over $X$. It commutes with $v \mapsto -v$ and maps lifts to lifts. Two metrics on one bundle are the case $\phi = \mathrm{id}$.
2. The space $S(f^* L)$ consists of the pairs $(y, v)$ with $v \in S(L)$ over $f(y)$. For a loop $\omega$ in $Y$, the path $t \mapsto (\omega(t), \widetilde{f \omega}(t))$ is the lift of $\omega$.
3. Let $v(t)$ and $v'(t)$ be lifts of $\omega$ to $S(L)$ and $S(L')$. In local isometric trivializations the vectors are numbers $\pm 1$. So $v(t) \otimes v'(t)$ is a continuous path of unit vectors in $L \otimes L'$, and the map $A_t$ with $A_t v(t) = v'(t)$ is a continuous path of unit vectors in $\operatorname{Hom}(L, L')$. At $t = 1$ each of them is the product of the two signs times its value at $t = 0$.
:::

Every CW complex is locally contractible [@hatcher2002, Proposition A.4, p. 522]. So a connected CW complex is path-connected, locally path-connected and semilocally simply connected, and the results on covering spaces of G5 apply to it.

::: proposition prop:swhc-line-bundles (Line bundles are classified by $w_1$) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $X$ be a base. Then $L \mapsto w_1(L)$ is a bijection from the line bundles over $X$, up to isomorphism, onto $H^1(X)$, and $w_1(L \otimes L') = w_1(L) + w_1(L')$. So $\otimes$ makes these line bundles a group, isomorphic to $H^1(X)$. For a path-connected CW complex $X$, the isomorphism $\Theta$ of @prop:coh-h1-hom sends $w_1(L)$ to $\mu_L$.
:::

The plan of the proof is as follows.

1. Over a connected CW complex, $\mu_L = 0$ implies that $L$ is trivial, so $\mu$ is injective.
2. Covering spaces with two sheets make $\mu$ onto.
3. Over the circle, $\mu_L$ and $w_1(L)$ agree, and loops carry this to each $X$.
4. Homotopy equivalence and components give the case of a base.

::: proof
*Step 1.* Let $X$ be a connected CW complex, and let $\mu_L = 0$. Then each loop $\omega$ at $x_0$ lifts to a loop $\tilde{\omega}$ at $v$, so $[\omega] = p_* [\tilde{\omega}]$. By @thm:covr-lifting-criterion the identity of $X$ lifts to a map $s \colon X \to S(L)$ with $p s = \mathrm{id}$. The map $(x, t) \mapsto t s(x)$ from $X \times \mathbb{R}$ to $L$ is continuous and linear on each fibre. Its inverse $v \mapsto (p(v), \langle v, s(p(v)) \rangle)$ is continuous too, so $L$ is trivial. Now let $\mu_L = \mu_{L'}$. By @lem:swhc-monodromy, $\mu_{\operatorname{Hom}(L, L')} = 0$, so $\operatorname{Hom}(L, L')$ has a section $A$ with no zero. Then $v \mapsto A(x) v$ is an isomorphism $L \to L'$.

*Step 2.* Let $\varphi \colon \pi_1(X, x_0) \to \mathbb{Z}/2$ be a homomorphism other than $0$, with kernel $H$ of index $2$. By @thm:covr-classification there is a path-connected covering space $p \colon \tilde{X} \to X$ with two sheets and $p_* \pi_1(\tilde{X}, \tilde{x}_0) = H$. Let $\tau$ exchange the two points of each fibre. Over an evenly covered set with the sheets $V_1, V_2$, it is $(p|_{V_2})^{-1} p$ on $V_1$, so it is continuous. Let $L$ be the quotient of $\tilde{X} \times \mathbb{R}$ by $(y, t) \sim (\tau y, -t)$. Over the same set, $[y, t] \mapsto (p(y), \pm t)$, with $+$ for $y \in V_1$, is a local trivialization. Two such trivializations differ by a sign that is locally constant, so $L$ is a line bundle. The map $y \mapsto [y, 1]$ is a homeomorphism $\tilde{X} \to S(L)$ over $X$ that sends $\tau$ to $v \mapsto -v$. A loop $\omega$ lifts to a loop in $\tilde{X}$ exactly if $[\omega] \in H$, by @cor:covr-path-homotopy. So $\mu_L$ has the kernel $H$, and $\mu_L = \varphi$. The trivial bundle gives $\mu = 0$.

*Step 3.* Let $\sigma(t) = e^{2 \pi i t}$, a loop at $1$ in $S^1$ whose class generates $\pi_1(S^1, 1)$. Over $S^1$ the Möbius band $M$ is not trivial, by @ex:swhc-mobius, so $\mu_M \neq 0$ by Step 1. If $L$ over $S^1$ is not trivial, then $\mu_L \neq 0$, so $\mu_L = \mu_M$ and $L \cong M$ by Step 1. So $w_1(L) \neq 0$ exactly if $L$ is not trivial, exactly if $\mu_L \neq 0$. Since $H^1(S^1) = \mathbb{Z}/2$, this gives $\Theta(w_1(L)) = \mu_L$ over $S^1$. Now let $X$ be a path-connected CW complex, $\omega$ a loop at $x_0$, and $\bar{\omega} \colon S^1 \to X$ the map with $\bar{\omega} \sigma = \omega$. Let a cocycle $\phi$ represent $w_1(L)$. Then $\Theta(w_1(L))[\omega] = \phi(\omega) = (\bar{\omega}^* \phi)(\sigma)$. This is $\Theta(w_1(\bar{\omega}^* L))[\sigma] = \mu_{\bar{\omega}^* L}[\sigma] = \mu_L[\omega]$, by naturality and part 2 of @lem:swhc-monodromy.

*Step 4.* By Steps 1 to 3 and @prop:coh-h1-hom, $w_1 = \Theta^{-1} \mu$ is a bijection over a connected CW complex. A CW complex $X$ is locally path-connected, so its path components $X_j$ are open and closed. Each closed cell is path-connected and lies in one $X_j$, so each $X_j$ is a subcomplex. A line bundle over $X$ is the same as a line bundle over each $X_j$. A singular simplex lies in one $X_j$, so $H^1(X) \cong \prod_j H^1(X_j)$ by restriction. So $w_1$ is a bijection over $X$. A base is homotopy equivalent to a CW complex. Both sides are invariant under homotopy equivalences, by @cor:clsp-homotopy-equivalence and the homotopy axiom, and $w_1$ is natural. The formula for $\otimes$ is @prop:swhc-tensor-lines. Since $w_1$ is a bijection that carries $\otimes$ to $+$, the classes of line bundles form a group under $\otimes$.
:::

In particular a line bundle over a base is trivial exactly if $w_1(L) = 0$. Each line bundle is its own inverse, since $L \otimes L$ has the class $2 w_1(L) = 0$.

## Orientations

An orientation of a bundle is defined in Section 1.2: an orientation of each fibre, such that local trivializations preserve it. For a bundle $E$ of rank $k \geq 1$, the bundle $\Lambda^k E$ with the fibres $\Lambda^k E_b$ is a line bundle by @prop:clsp-functors. The matrix of $\Lambda^k A$ on $\Lambda^k \mathbb{R}^k$ is $\det A$. We call a bundle of rank $0$ orientable.

::: proposition prop:swhc-orientable (Orientable bundles) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
A bundle $E$ over a base $X$ is orientable exactly if $w_1(E) = 0$.
:::

::: proof
For rank $0$ both conditions hold. Let $k \geq 1$, and give $E$ a metric. We show that $E$ is orientable exactly if $\Lambda^k E$ is trivial, and that $w_1(\Lambda^k E) = w_1(E)$. Then @prop:swhc-line-bundles gives the result.

Let $E$ be oriented. Put $\sigma(b) = v_1 \wedge \cdots \wedge v_k$ for a positive orthonormal basis of $E_b$. Two such bases differ by a matrix $A \in SO(k)$, and $\det A = 1$, so $\sigma(b)$ is well defined. Near each point, a trivialization that preserves the orientation gives a frame, and the Gram-Schmidt process makes it a positive orthonormal frame. So $\sigma$ is continuous, and it has no zero. Conversely, let $\sigma$ be a section of $\Lambda^k E$ with no zero. Call a basis of $E_b$ positive if $v_1 \wedge \cdots \wedge v_k$ is a positive multiple of $\sigma(b)$. For a trivialization over $U$ with the frame $e_1, \dots, e_k$, put $e_1 \wedge \cdots \wedge e_k = c \, \sigma$ with $c \colon U \to \mathbb{R} \setminus 0$ continuous. Change the sign of the first coordinate where $c < 0$. This gives trivializations that preserve the orientation.

Let $q \colon \operatorname{Fl}(E) \to X$ be the flag bundle. The rule $v_1 \otimes \cdots \otimes v_k \mapsto v_1 \wedge \cdots \wedge v_k$ is an isomorphism $\ell_1 \otimes \cdots \otimes \ell_k \to \Lambda^k(\ell_1 \oplus \cdots \oplus \ell_k)$. In local trivializations of the $\ell_i$ it is the identity of $U \times \mathbb{R}$. With @eq:swhc-split this gives $q^* \Lambda^k E \cong \ell_1 \otimes \cdots \otimes \ell_k$. By @prop:swhc-tensor-lines and @eq:swhc-split-classes, $q^* w_1(\Lambda^k E) = x_1 + \cdots + x_k = q^* w_1(E)$. The map $q^*$ is injective by @thm:swhc-splitting.
:::

An orientation of a smooth manifold $M$ in the sense of G4 is an orientation of $TM$, since charts give local trivializations of $TM$. Conversely, let $TM$ have an orientation. The charts whose differentials preserve it cover $M$, since a chart on a connected set preserves it after at most one reflection. These charts form an oriented atlas. So a smooth manifold without boundary is orientable exactly if $w_1(TM) = 0$, by @prop:clsp-bases. For example, $w_1(T\mathbb{R}P^n) = (n + 1) a$ by @prop:swhc-projective.

## The second class

From here on, $k \geq 3$. By @lem:cobd-rotations and @prop:coh-h1-hom, $H^1(SO(k)) \cong \operatorname{Hom}(\pi_1(SO(k)), \mathbb{Z}/2) = \mathbb{Z}/2$, since $SO(k)$ is path-connected by part 1 of @lem:clsp-groups. Let $\theta$ be the class in $H^1(SO(k))$ other than $0$. We identify $H^1(S^1)$ with $\mathbb{Z}/2$.

::: lemma lem:swhc-rotation-loops (Loops of rotations and the class theta) {lean="none: Mathlib has no fundamental group of the rotation groups"}
Let $\lambda, \lambda' \colon S^1 \to SO(k)$ be loops.

1. $\lambda$ is nullhomotopic exactly if $\lambda^* \theta = 0$.
2. For the product $(\lambda \lambda')(z) = \lambda(z) \lambda'(z)$, $(\lambda \lambda')^* \theta = \lambda^* \theta + \lambda'^* \theta$.
3. There is a loop $\lambda$ with $\lambda(1) = 1$ and $\lambda^* \theta = 1$.
:::

::: proof
A path from $\lambda(1)^{-1}$ to $1$ gives a homotopy from $\lambda$ to the loop $\lambda(1)^{-1} \lambda$ at $1$. Both claims in parts 1 and 2 are invariant under homotopy, so we may take $\lambda(1) = \lambda'(1) = 1$. By the description of $\Theta$ in @prop:coh-h1-hom, $\lambda^* \theta$ is $1$ exactly if $\Theta(\theta)$ is $1$ on the class $[\lambda \sigma] \in \pi_1(SO(k), 1)$. Since $\Theta(\theta)$ is an isomorphism $\mathbb{Z}/2 \to \mathbb{Z}/2$, this holds exactly if $[\lambda \sigma] \neq 0$.

1. If $[\lambda \sigma] = 0$, then a homotopy rel $\partial I$ from $\lambda \sigma$ to a constant path passes to $I / \partial I = S^1$ by @cor:htpy-quotient-homotopy. It is a homotopy of $\lambda$ to a constant map. Conversely, if $\lambda$ is nullhomotopic, it extends to $\Lambda \colon D^2 \to SO(k)$ by @prop:htpy-nullhomotopic-extends. Then $(t, r) \mapsto \Lambda((1 - r) \sigma(t) + r)$ is a homotopy rel $\partial I$ from $\lambda \sigma$ to a constant path.
2. Let $c$ be the constant path at $1$. Then $\lambda \sigma \simeq (\lambda \sigma) * c$ and $\lambda' \sigma \simeq c * (\lambda' \sigma)$ rel $\partial I$. The pointwise product of these homotopies is a homotopy rel $\partial I$ from $(\lambda \lambda') \sigma$ to $(\lambda \sigma) * (\lambda' \sigma)$. So $[(\lambda \lambda') \sigma] = [\lambda \sigma] + [\lambda' \sigma]$, and $\Theta(\theta)$ is a homomorphism.
3. One full turn in a plane is a loop at $1$ whose class is not $0$, by @lem:cobd-rotations.
:::

Now we need a test bundle over $S^2$. Let $\gamma_{\mathbb{R}}$ be the tautological bundle $\gamma$ over $\mathbb{C}P^1 = \operatorname{Gr}_1(\mathbb{C}^2)$, with each fibre seen as a real plane. The map $[z_0, z_1] \mapsto (2 z_0 \bar{z}_1, |z_0|^2 - |z_1|^2)$, with $|z_0|^2 + |z_1|^2 = 1$, is a homeomorphism $\mathbb{C}P^1 \to S^2 \subseteq \mathbb{C} \times \mathbb{R}$. Indeed it is continuous, and a point $(w, t)$ fixes $|z_0|^2$, $|z_1|^2$ and $z_0 \bar{z}_1$, so it is a bijection from a compact space onto a Hausdorff one.

::: lemma lem:swhc-test-bundle (Bundles over the sphere and $w_2$) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $E$ be a bundle of rank $k \geq 3$ over $S^2$. Then $E$ is trivial exactly if $w_2(E) = 0$. The bundle $\gamma_{\mathbb{R}} \oplus \varepsilon^{k-2}$ is not trivial.
:::

::: proof
The space $E_0$ of nonzero vectors of $\gamma_{\mathbb{R}}$ consists of the pairs $(\mathbb{C} v, v)$ with $v \neq 0$, so $v \mapsto (\mathbb{C} v, v)$ is a homeomorphism $\mathbb{C}^2 \setminus 0 \to E_0$. Hence $P(\gamma_{\mathbb{R}}) = (\mathbb{C}^2 \setminus 0) / \mathbb{R}^\times = \mathbb{R}P^3$, and $\ell_E$ is the tautological bundle $\gamma^1_3$. By @ex:swhc-mobius, $x = w_1(\gamma^1_3)$ is the generator $\alpha$ of $H^1(\mathbb{R}P^3)$. The relation of @prop:swhc-relation for rank $2$ reads $x^2 + \pi^* w_1 \, x + \pi^* w_2 = 0$. Here $w_1(\gamma_{\mathbb{R}}) \in H^1(S^2) = 0$, so $\pi^* w_2(\gamma_{\mathbb{R}}) = \alpha^2 \neq 0$ by @thm:cup-projective. So $w_2(\gamma_{\mathbb{R}} \oplus \varepsilon^{k-2}) = w_2(\gamma_{\mathbb{R}}) \neq 0$, and this bundle is not trivial. By part 3 of @prop:clsp-over-s2 there are exactly two bundles of rank $k$ over $S^2$. So $E$ is trivial or isomorphic to this bundle.
:::

The next lemma reads the bundle over a sphere from a disc. Let $V$ be a bundle of rank $k$ over $B$ with a metric. Let $F \colon D^2 \to B$ map $S^1$ to one point $b_0$, and let $\bar{F} \colon S^2 = D^2 / S^1 \to B$ be the map that it induces. Fix an orthonormal basis $\beta$ of $V_{b_0}$. The bundle $F^* V$ is trivial, since $D^2$ is contractible (@thm:clsp-homotopy). So it has an orthonormal frame $u$, and on $S^1$ we can write $\beta = u(z) \, g(z)$ with $g(z) \in O(k)$. The function $\det g$ is constant on $S^1$. If it is $-1$, change the sign of $u_1$. So we may take $g \colon S^1 \to SO(k)$.

::: lemma lem:swhc-disc (A sphere from a disc) {lean="none: Mathlib has no clutching construction"}
In this situation, $\bar{F}^* V$ is trivial exactly if $g$ is nullhomotopic.
:::

::: proof
Let $g$ extend to $G \colon D^2 \to SO(k)$. The frame $u G$ of $F^* V$ equals $\beta$ at each point of $S^1$. So it induces a frame of $\bar{F}^* V$ over $D^2 / S^1$, which is continuous since $D^2 \to S^2$ is a quotient map. Conversely, let $\bar{F}^* V$ have a frame. Pull it back to $D^2$ and make it orthonormal. This gives a frame $u h$ of $F^* V$, with $h \colon D^2 \to O(k)$, that is a constant basis $\beta c$ on $S^1$. Then $g = h c^{-1}$ on $S^1$. The map $h c^{-1}$ is defined on $D^2$, and its determinant is constant and equal to $1$. So $g$ extends over $D^2$, and it is nullhomotopic by @prop:htpy-nullhomotopic-extends.
:::

::: theorem thm:swhc-w2 (The class $w_2$ and the 2-skeleton) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $X$ be a CW complex, and let $E$ be an oriented bundle of rank $k \geq 3$ over $X$. Then $w_2(E) = 0$ exactly if $E$ is trivial over the $2$-skeleton $X^2$.
:::

The plan of the proof is as follows.

1. Reduce to $X = X^2$, and trivialize $E$ over $X^1$ with a frame $s$.
2. Each $2$-cell $\alpha$ gives a loop $g_\alpha$ of rotations, and $o_\alpha(s) = g_\alpha^* \theta$. @fig:swhc-skeleton shows this loop.
3. Collapse $X^1$ to compute $w_2(E)$ from the numbers $o_\alpha(s)$.
4. A change of the frame over $X^1$ changes these numbers by the coboundary of any class in $H^1(X^1)$.

::: proof
*Step 1.* Let $\Phi_\alpha \colon D^2 \to X$ be the characteristic maps of the $2$-cells, with $\phi_\alpha = \Phi_\alpha|_{S^1}$, and let $j \colon (X, \emptyset) \to (X, X^1)$. By part 3 of @lem:cell-skeleta and @thm:coh-uct, $H^2(X) \to H^2(X^3)$ is an isomorphism, as in the proof of @lem:swhc-rp-products. By part 1 of @lem:cell-skeleta, $H_n(X^3, X^2)$ vanishes for $n \neq 3$, so $H^2(X^3, X^2) = 0$ by @thm:coh-uct. The sequence of the pair then makes $H^2(X^3) \to H^2(X^2)$ injective. So $H^2(X) \to H^2(X^2)$ is injective, and $w_2(E) = 0$ exactly if $w_2(E|_{X^2}) = 0$. A trivial bundle has $w = 1$. So we may take $X = X^2$, and we must show that $w_2(E) = 0$ makes $E$ trivial. Give $E$ a metric.

The bundle $E|_{X^1}$ has a positive orthonormal frame $s$. To build it, choose such a basis at each vertex. For a $1$-cell $e$ with characteristic map $\Phi_e \colon [0, 1] \to X$, the bundle $\Phi_e^* E$ is trivial, with a positive orthonormal frame $u$. At the ends, the chosen bases are $u(0) A_0$ and $u(1) A_1$ with $A_0, A_1 \in SO(k)$. A path $A(t)$ from $A_0$ to $A_1$ in $SO(k)$ gives the frame $u(t) A(t)$ along $e$. These frames fit together, and they are continuous by part 3 of @lem:cw-topology.

*Step 2.* For each $2$-cell $\alpha$, let $u_\alpha$ be a positive orthonormal frame of $\Phi_\alpha^* E$ over $D^2$. On $S^1$ write $s(\phi_\alpha(z)) = u_\alpha(z) \, g_\alpha(z)$ with $g_\alpha \colon S^1 \to SO(k)$, and put $o_\alpha(s) = g_\alpha^* \theta \in \mathbb{Z}/2$. Another frame $u_\alpha h$, with $h \colon D^2 \to SO(k)$, changes $g_\alpha$ to $h^{-1} g_\alpha$ on $S^1$. Here $h|_{S^1}$ is nullhomotopic, so $o_\alpha(s)$ does not change, by @lem:swhc-rotation-loops. If $o_\alpha(s) = 0$ for each $\alpha$, then each $g_\alpha$ is nullhomotopic by part 1 of that lemma. So it extends to $G_\alpha \colon D^2 \to SO(k)$ by @prop:htpy-nullhomotopic-extends. The frames $s$ on $X^1$ and $u_\alpha G_\alpha$ on the cells fit together, by part 2 of @lem:cw-topology. They are continuous by its part 3, so $E$ is trivial.

*Step 3.* Let $N$ be $X$ without the centres $\Phi_\alpha(0)$ of the $2$-cells. Over $N$ there is a frame $t$ with $t = s$ on $X^1$ and $t(\Phi_\alpha(z)) = u_\alpha(z) \, g_\alpha(z / |z|)$ for $0 < |z| \leq 1$. It is continuous by part 3 of @lem:cw-topology, since $N$ is open and each $t \Phi_\alpha$ is continuous on $\Phi_\alpha^{-1}(N)$. Let $W = X / X^1$, with the quotient map $q$ and the point $* = q(X^1)$. By part 3 of @lem:cw-topology and part 3 of @lem:cw-attach, $W$ is the CW complex with one $0$-cell and the $2$-cells $q \Phi_\alpha$. Glue $E$ over $W \setminus * = X \setminus X^1$ to the trivial bundle $q(N) \times \mathbb{R}^k$ along $q(N) \setminus *$, by the frame $t$. This is a bundle $\bar{E}$ over $W$ with $q^* \bar{E} \cong E$. Under this isomorphism the standard basis $\beta$ of $\bar{E}_*$ goes to $s$.

Let $\sigma_\alpha \colon S^2 = D^2 / S^1 \to W$ be induced by $q \Phi_\alpha$. By @lem:swhc-disc with $F = q \Phi_\alpha$, the frame $u_\alpha$ and the loop $g_\alpha$, the bundle $\sigma_\alpha^* \bar{E}$ is trivial exactly if $o_\alpha(s) = 0$. By @lem:swhc-test-bundle, $\sigma_\alpha^* w_2(\bar{E})$ is $0$ exactly if $o_\alpha(s) = 0$. Here $W$ is a base by @prop:clsp-cw-paracompact, and $\bar{E}$ has the metric of $E$, since $t$ is orthonormal. Let $\tilde{w} \in H^2(W, *)$ be the class that goes to $w_2(\bar{E})$. Put $\hat{o} = q^* \tilde{w} \in H^2(X, X^1)$. Then $j^* \hat{o} = q^* w_2(\bar{E}) = w_2(E)$. Let $\pi \colon (D^2, S^1) \to (S^2, *)$ be the quotient map, so that $\Phi_\alpha^* \hat{o} = \pi^* \sigma_\alpha^* \tilde{w}$. The good pair $(D^2, S^1)$ makes $\pi^*$ an isomorphism $H^2(S^2, *) \to H^2(D^2, S^1)$, by @prop:exc-good-pair-quotient and @thm:coh-uct. Let $\delta_D \colon H^1(S^1) \to H^2(D^2, S^1)$ be the isomorphism of the pair, since $D^2$ is contractible. All these groups have two elements, so
$$ \Phi_\alpha^* \hat{o} = \delta_D(o_\alpha(s)) \quad \text{for each } \alpha . $$ {#eq:swhc-obstruction}

*Step 4.* Let $w_2(E) = 0$. Then $\hat{o} = \delta b$ for some $b \in H^1(X^1)$, by the sequence of the pair. Naturality of $\delta$ gives $\Phi_\alpha^* \delta b = \delta_D(\phi_\alpha^* b)$, so $o_\alpha(s) = \phi_\alpha^* b$ by @eq:swhc-obstruction. Suppose that $h \colon X^1 \to SO(k)$ has $h^* \theta = b$, and let $s' = s h$. Then $g'_\alpha = g_\alpha \cdot (h \phi_\alpha)$. By @lem:swhc-rotation-loops, $o_\alpha(s') = o_\alpha(s) + \phi_\alpha^* h^* \theta = 2 \phi_\alpha^* b = 0$ for each $\alpha$. So $E$ is trivial by Step 2.

It remains to find $h$. The group $H^1(X^0)$ is $0$, since $X^0$ is discrete. So $b$ comes from some $\beta \in H^1(X^1, X^0)$. By part 1 of @lem:cell-skeleta and @thm:coh-uct, $\beta$ is determined by the classes $\Phi_e^* \beta \in H^1(I, \partial I) \cong H^1(S^1)$ of the $1$-cells $e$. For each $e$ choose a loop $\lambda_e$ at $1$ with $\lambda_e^* \theta = \Phi_e^* \beta$, by part 3 of @lem:swhc-rotation-loops. Put $h = 1$ on $X^0$ and $h(\Phi_e(t)) = \lambda_e(e^{2 \pi i t})$. Then $h \colon (X^1, X^0) \to (SO(k), 1)$ is continuous, and $\Phi_e^* h^* \tilde{\theta} = \Phi_e^* \beta$ for the class $\tilde{\theta} \in H^1(SO(k), 1)$ that goes to $\theta$. So $h^* \tilde{\theta} = \beta$, and $h^* \theta = b$.
:::

::: figure fig:swhc-skeleton {fig=g11-swhc-skeleton width=0.9}
A $2$-cell $\alpha$ attached to the $1$-skeleton by $\phi_\alpha$. Along $X^1$ the bundle has the frame $s$, and over the disc it has the frame $u_\alpha$. On the boundary circle they differ by the loop $g_\alpha$ of rotations. The cell can be filled exactly if this loop is nullhomotopic.
:::

The proof never uses an orientation of the cells, since the numbers $o_\alpha(s)$ lie in $\mathbb{Z}/2$. If $X$ has no $2$-cells, then $H^2(X^2) = 0$, and the proof shows that $E$ is trivial over $X^1$. For rank $2$ the theorem fails. The bundle $TS^2 \oplus \varepsilon^1$ is trivial by part 4 of @prop:clsp-over-s2, so $w(TS^2) = 1$. But $TS^2$ is not trivial by @thm:vbd-ts2-nontrivial. The proof breaks at @lem:swhc-rotation-loops, since $\pi_1(SO(2))$ is $\mathbb{Z}$ and not $\mathbb{Z}/2$.

Let $E$ be an oriented bundle of rank $k \geq 3$ with a metric. A *spin structure* on $E$ is a double cover of the space of the positive orthonormal frames of $E$ that is connected over each fibre. We state without proof that $E$ has a spin structure exactly if $w_2(E) = 0$ [@milnor1963b, p. 199]. The volume N28 studies these structures.

::: check chk:swhc-low

1. Over the torus $T^2$, how many line bundles are there? Which loops does each of them turn over?
2. The Klein bottle $K$ has $H^1(K) = (\mathbb{Z}/2)^2$. Is the bundle $TK$ orientable? Is $TK \oplus TK$ orientable?
3. Over $\mathbb{C}P^1$, is the bundle $\gamma_{\mathbb{R}} \oplus \gamma_{\mathbb{R}} \oplus \varepsilon^1$ of rank $5$ trivial?
:::
