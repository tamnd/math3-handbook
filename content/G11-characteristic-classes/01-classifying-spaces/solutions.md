---
title: Solutions
---

## Check yourself

::: answer chk:clsp-opening

1. The set of the pairs $(z, v)$ with $v \in \mathbb{R} z$ is the normal bundle of the circle. The map $(z, c) \mapsto (z, c z)$ is an isomorphism from $S^1 \times \mathbb{R}$ onto it, so it is a cylinder. As $t$ goes from $0$ to $2\pi$, the line $\mathbb{R} z$ turns by the angle $2\pi$. So its loop goes twice round $\mathbb{R}P^1$.
2. We have $u(t + 2\pi) = -u(t)$, while $t$ and $t + 2\pi$ give the same point $z$. So $u(t)$ is not a function of $z$.
3. The map $z \mapsto (z, 1)$ is a nowhere zero section of $S^1 \times \mathbb{R}$. A section of the band has the form $(z, c(t) u(t))$, with $c(t) = \langle s(z), u(t) \rangle$ continuous on $[0, 2\pi]$. The points $t = 0$ and $t = 2\pi$ give the same $z$, so $c(2\pi) u(2\pi) = c(0) u(0)$, and $c(2\pi) = -c(0)$. By the intermediate value theorem $c$ has a zero.
:::

::: answer chk:clsp-bundles

1. For $E^*$ the transition functions are $(g_{\alpha\beta}^{T})^{-1}$. For $\Lambda^k E$ they are $\det g_{\alpha\beta}$, matrices of size $1 \times 1$. For $\operatorname{Hom}(E, E)$ they are the maps $h \mapsto g_{\alpha\beta} h g_{\alpha\beta}^{-1}$ on the space of the $k \times k$ matrices.
2. Inner products that we choose fibre by fibre need not depend continuously on the point. Then the metric is not a continuous function on $E \oplus E$, and the orthogonal complement of a subbundle can fail to be a subbundle.
3. The formula does not give a value at the centre $r = 0$ of the cell, so continuity fails there. Property (a) fails too: the set $\{ \lambda_j > 0 \}$ then contains whole radii of the cell, and it can leave $U_{\beta(j)}$.
:::

::: answer chk:clsp-homotopy

1. Steps 3 and 4 use partitions of unity, and @thm:metz-partition gives them on paracompact Hausdorff spaces. Step 4 composes the maps $u_1, u_2, \dots$ in the order of $\mathbb{N}$. Near each point only finitely many of them differ from the identity, so step 5 composes a finite initial part. For the cover $(U_\alpha)$ of step 2 there is no such order in general. Step 3 replaces it by the countable family $(V_m)$.
2. Part 2 of @thm:clsp-homotopy gives $F_1 \cong F_0 \cong E$, a Möbius band. No: for each $s$ the restriction to $S^1 \times \{ s \}$ is isomorphic to $F_0$, by the theorem for $[0, s]$. The Möbius band is not trivial, so $F$ is not trivial over $S^1 \times \{ \tfrac12 \}$.
3. The space $\mathbb{R}^n$ is contractible, and it is a metric space, so it is paracompact and Hausdorff. Part 2 of @cor:clsp-homotopy-equivalence applies.
:::

::: answer chk:clsp-grassmannians

1. The plane $P$ meets $\mathbb{R}^1$ in $0$ and $\mathbb{R}^2$ in the line of $(1, 1, 0, 0)$. It meets $\mathbb{R}^3$ only in this line, and $\mathbb{R}^4$ in $P$. So the symbol is $(2, 4)$. The reduced echelon basis is $w_1 = (1, 1, 0, 0)$ and $w_2 = (0, 0, 1, 1)$, which is the form of @ex:clsp-gr24 with $s = 1$, $t = 0$ and $w = 1$.
2. The map $R(x_1, \mathbf{e}_s)$ of @lem:clsp-rotation divides by $1 + \langle x_1, \mathbf{e}_s \rangle$. On $E(\sigma)$ the vector $x_1$ lies in $H_{\sigma_1}$, so $\langle x_1, \mathbf{e}_s \rangle = (x_1)_s$ is real and not negative, for $s = \sigma_1$.
3. Here $d = 2$, so a cell of dimension $4$ has $\sum_i (\sigma_i - i) = 2$. By @cor:clsp-cell-count there are two such cells, one for each partition $2$ and $1 + 1$. The symbols are $(1, 4)$ and $(2, 3)$.
:::

::: answer chk:clsp-classification

1. Let $A$ be an invertible linear map of $\mathbb{R}^\infty$ that maps each $\mathbb{R}^N$ into some $\mathbb{R}^{N'}$, for example $A = 2 \, \mathrm{id}$ or $A = \mathrm{od}$. Then $g(L, v) = A v$ is injective on the fibres, and its classifying map is $L \mapsto A L$.
2. The largest index with $x_m \neq 0$ is $m = 2$. So $(A_t x)_3 = t x_2 = -t$, which is not $0$ for $t > 0$. We get $A_{1/2} x = \tfrac12 x + \tfrac12 \mathrm{od}(x) = (1, -\tfrac12, -\tfrac12, 0, \dots)$.
3. Over a point there is one bundle of rank $k$ up to isomorphism. So $[\mathrm{pt}, \operatorname{Gr}_k]$ has one element: each two points of $\operatorname{Gr}_k(\mathbb{F}^\infty)$ are joined by a path.
:::

::: answer chk:clsp-clutching

1. The map $z \mapsto \bar{z}^3$ has degree $-3$, so by part 1 of @prop:clsp-over-s2 the bundle has the number $-3$. It is not trivial, and it is not isomorphic to $E_{z^3}$, whose number is $3$.
2. The matrix $\rho$ is orthogonal with $\rho^{-1} = \rho$, so $\rho f \rho$ is orthogonal, and $\det(\rho f \rho) = \det f = 1$. For $k = 2$ and $\rho = \operatorname{diag}(1, -1)$ we get $\rho R(a) \rho = R(-a)$.
3. Path connectedness of $K_k$ comes in for injectivity: it joins the maps $a_\pm$ to $I$. Contractibility of $D_\pm$ comes in twice. For onto, it makes $E|_{D_\pm}$ trivial. For injectivity, the homotopies $H_\pm$ make the maps $a_\pm$ homotopic to constant maps.
:::

::: answer chk:clsp-homotopy-groups

1. All of $\pi_0(\mathbb{Z}) = \mathbb{Z}$. The loop $t \mapsto e^{2\pi i m t}$ lifts to the path $t \mapsto m t$ from $0$, which ends at $m$. So $\partial$ hits each integer $m$.
2. The map $T(w, v)$ of Section 1.6 is defined only for $\operatorname{Re} \langle w, v \rangle > 0$. So the section $\sigma$ is defined on the open set $U_w$ only, and the local trivialization of $q$ lives there.
3. In part 1 the obstruction for a cell $D^n$ is a map from $S^{n-1}$ to $S^{2k-1}$, and @cor:cell-spheres-homotopy needs $n - 1 < 2k - 1$, that is $n < 2k$. In part 2 the bundle over $X \times I$ has rank $k + 1$, with the sphere $S^{2k+1}$. The obstruction for $D^n \times I$ lives on its boundary, a sphere of dimension $n$. So we need $n < 2k + 1$, that is $n \leq 2k$.
:::

::: answer chk:clsp-classifying-spaces

1. Part 3 with $i = 2$ and $G(1) = \mathrm{U}(1)$ gives the isomorphism $\partial \colon \pi_2(BU(1)) \to \pi_1(\mathrm{U}(1))$, and $\mathrm{U}(1) = S^1$.
2. The segment $(1 - t) x + t y$ can be a dependent list. For $k = 1$, $x = -\mathbf{e}_2$ and $y = \mathbf{e}_2$ it is $0$ at $t = \tfrac12$. The list $\mathrm{od}(x)$ uses only the odd coordinates, so the segment from it to $y$ stays independent.
3. It is $\mathrm{od}(\mathbb{R} \mathbf{e}_1) \oplus \mathrm{ev}(\mathbb{R} \mathbf{e}_1) = \mathbb{R} \mathbf{e}_1 \oplus \mathbb{R} \mathbf{e}_2$, the plane $\operatorname{span}(\mathbf{e}_1, \mathbf{e}_2)$.
:::

::: answer chk:clsp-bases

1. The cube $[1/4, 1/2]$. The cells in it are the points $1/4$ and $1/2$ and the open interval $(1/4, 1/2)$.
2. Without $s \leq 1$ each dyadic cube is small, and each one lies in a larger one. So there are no maximal small cubes, and $\mathcal{Q}$ is empty.
3. There are $11$ cells:

- the open square itself;
- the edges $(0, 1/4) \times \{ 1 \}$, $(1/4, 1/2) \times \{ 1 \}$, $\{ 0 \} \times (1, 3/2)$, $\{ 1/2 \} \times (1, 3/2)$ and $(0, 1/2) \times \{ 3/2 \}$;
- the vertices $(0, 1)$, $(1/4, 1)$, $(1/2, 1)$, $(0, 3/2)$ and $(1/2, 3/2)$.

The squares to the left, to the right and above have the same side $1/2$, so these three edges stay whole.
:::

## Exercises

::: solution exr:clsp-mobius-rp1
Write $z = (\cos t, \sin t)$ and $u(t) = (\cos(t/2), \sin(t/2))$, so $g(z) = q(u(t))$. Near each point of $S^1$ the angle $t$ is a continuous function of $z$, and a change of $t$ by $2\pi$ changes only the sign of $u(t)$, which $q$ forgets. So $g$ is continuous. If $g(z) = g(z')$, then $u(t') = \pm u(t)$, so $t'/2 - t/2$ is a multiple of $\pi$, and $z' = z$. The line through $(\cos \alpha, \sin \alpha)$ is $g$ of the point with $t = 2\alpha$. So $g$ is a continuous bijection from a compact space onto the Hausdorff space $\mathbb{R}P^1$, and it is a homeomorphism by @thm:tcpt-homeomorphism.

The map $(z, v) \mapsto (g(z), v)$ from the band $E$ of @eq:clsp-mobius to $\gamma_1(\mathbb{R}^2)$ is continuous and bijective, and it is the identity on each fibre. Its inverse $(Q, v) \mapsto (g^{-1}(Q), v)$ is continuous. So $\gamma_1(\mathbb{R}^2)$ is the Möbius band $E$, with its base renamed by the homeomorphism $g$. In the language of pullbacks, $\gamma_1(\mathbb{R}^2) \cong (g^{-1})^* E$.
:::

::: solution exr:clsp-hom-line
The identity maps $\mathrm{id}_{L_b}$ form a section $s$ of $\operatorname{Hom}(L, L)$. In the local trivialization of @prop:clsp-functors built from a trivialization $\Phi$ of $L$, the section is $\Phi_b \, \mathrm{id} \, \Phi_b^{-1} = 1$. So $s$ is continuous and nowhere zero. The map $(b, c) \mapsto c \, s(b)$ from $B \times \mathbb{F}$ to $\operatorname{Hom}(L, L)$ is the identity in these trivializations, so it is an isomorphism.
:::

::: solution exr:clsp-square-line
By part 2 of @prop:clsp-metric, $L$ has local trivializations $\Phi_\alpha$ whose transition functions take values in $\mathrm{O}(1) = \{ \pm 1 \}$. Let $s_\alpha(b) = \Phi_\alpha^{-1}(b, 1)$. Where two such sets meet, $s_\beta = \pm s_\alpha$, so $s_\beta \otimes s_\beta = s_\alpha \otimes s_\alpha$. These local sections of $L \otimes L$ fit together to one section $\sigma$. In the trivialization of $L \otimes L$ built from $\Phi_\alpha$ it is $1 \otimes 1$, so $\sigma$ is continuous and nowhere zero. As in @exr:clsp-hom-line, $(b, c) \mapsto c \, \sigma(b)$ is an isomorphism $\varepsilon^1 \to L \otimes L$. In other words, the transition functions of $L \otimes L$ are $g_{\alpha\beta}^2 = 1$.
:::

::: solution exr:clsp-gr24-complex
For $\mathbb{F} = \mathbb{C}$ we have $d = 2$ and $n(\sigma) = 2 \sum_i (\sigma_i - i)$. The six symbols give the dimensions $0, 2, 4, 4, 6, 8$, twice the numbers of @ex:clsp-gr24. The top cell $(3, 4)$ has the real dimension $8 = 2 \cdot 2 \cdot 2$, which is the dimension of $\operatorname{Gr}_2(\mathbb{C}^4)$. All cells have even dimension.
:::

::: solution exr:clsp-cone
Let $q \colon Y \times I \to CY$ be the quotient map. The space $CY$ is compact, as the image of a compact space.

*Hausdorff.* Let $\theta$ be the cone point, and write $[y, s] = q(y, s)$. Two points $[y, s]$ and $[y', s']$ with $s < s' \leq 1$ lie in the disjoint open sets $q(Y \times [0, c))$ and $q(Y \times (c, 1])$ for $s < c < s'$. Both sets are images of saturated open sets. If $s = s' < 1$ and $y \neq y'$, take disjoint open sets $V \ni y$ and $V' \ni y'$ in $Y$ and $c \in (s, 1)$. Then $q(V \times [0, c))$ and $q(V' \times [0, c))$ separate the two points.

*Contractible.* Let $H([y, s], t) = [y, s + t (1 - s)]$. It is well defined, since $s = 1$ gives $\theta$ for all $t$. The map $q \times \mathrm{id} \colon Y \times I \times I \to CY \times I$ is a continuous surjection from a compact space onto a Hausdorff space. So it is closed, and hence a quotient map. The map $H \circ (q \times \mathrm{id})$ is continuous, so $H$ is continuous by @thm:spq-quotient-universal. It joins the identity at $t = 0$ to the constant map $\theta$ at $t = 1$.

A compact Hausdorff space is paracompact. So part 2 of @cor:clsp-homotopy-equivalence shows that each bundle over $CY$ is trivial.
:::

::: solution exr:clsp-gr37
By @cor:clsp-cell-count, $c_r$ is the number of partitions of $r$ into at most $3$ parts, each part at most $4$. We list them for $r \leq 6$:

- $r = 0, 1$: the empty partition and $1$, so $c_0 = c_1 = 1$;
- $r = 2$: $2$ and $1 + 1$, so $c_2 = 2$;
- $r = 3$: $3$, $2 + 1$ and $1 + 1 + 1$, so $c_3 = 3$;
- $r = 4$: $4$, $3 + 1$, $2 + 2$ and $2 + 1 + 1$, so $c_4 = 4$;
- $r = 5$: $4 + 1$, $3 + 2$, $3 + 1 + 1$ and $2 + 2 + 1$, so $c_5 = 4$;
- $r = 6$: $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$ and $2 + 2 + 2$, so $c_6 = 5$.

The complement of a partition in the box of $3$ rows and $4$ columns gives $c_r = c_{12 - r}$. So the numbers $c_0, \dots, c_{12}$ are
$$ 1, 1, 2, 3, 4, 4, 5, 4, 4, 3, 2, 1, 1 . $$
Their sum is $35 = \binom{7}{3}$, and the top dimension is $12 = 3 \cdot 4$, as in @thm:clsp-schubert. The alternating sum is $P(-1) = 3$. It is the Euler characteristic of the CW complex $\operatorname{Gr}_3(\mathbb{R}^7)$. The test `TestGr37` in `examples/G11/schubert` checks these numbers. Chapter 2 shows that $c_r$ is also the dimension of the cohomology with coefficients $\mathbb{Z}/2$ in degree $r$.
:::

::: solution exr:clsp-tangent-gr
*Part (a).* Let $P(t)$ be a smooth curve in $\mathcal{P}$ with $P(0) = P$ and $P'(0) = X$. Then $X$ is symmetric, and the derivative of $P(t)^2 = P(t)$ gives $X P + P X = X$. Multiply this equation by $P$ on the left and on the right: $2 P X P = P X P$, so $P X P = 0$. Multiply it by $I - P$ on the left and on the right: $0 = (I - P) X (I - P)$. So
$$ X = P X P + P X (I - P) + (I - P) X P + (I - P) X (I - P) = P X (I - P) + (I - P) X P . $$
Let $W_P$ be the space of the symmetric $X$ of this form. Such an $X$ is determined by $A = (I - P) X P$, since $P X (I - P) = A^T$. Here $A$ is any linear map from $Q = P \mathbb{R}^N$ to $Q^\perp$, extended by $0$ on $Q^\perp$. So $\dim W_P = k (N - k)$. By the proof of @prop:clsp-smooth, $\dim \mathcal{P} = k (N - k)$. Hence the subspace $T_P \mathcal{P}$ of $W_P$ is all of $W_P$.

*Part (b).* For $X \in T_P \mathcal{P}$ and $u \in Q$ we get $X u = (I - P) X P u$, since $(I - P) u = 0$. So $X|_Q$ maps $Q$ into $Q^\perp$. If $X|_Q = 0$, then $A = 0$ and $A^T = 0$, so $X = 0$. The dimensions agree, so $X \mapsto X|_Q$ is an isomorphism on each fibre. Near a point $P_0$ choose continuous orthonormal frames $u_1, \dots, u_k$ of $\gamma_k$ and $w_1, \dots, w_{N-k}$ of $\gamma_k^\perp$. They come from local trivializations by Gram and Schmidt. The matrix of $X|_Q$ has the entries $\langle X u_j, w_i \rangle$, which are continuous in $(P, X)$. The inverse sends a matrix $(a_{ij})$ to $\sum_{i, j} a_{ij} (w_i u_j^T + u_j w_i^T)$, which is continuous too. So the map is an isomorphism of bundles.
:::

::: solution exr:clsp-clutching-sum
Let $h_\pm$ and $h_\pm'$ be the frames of $E_f$ and $E_g$ over $D_\pm$. Then $h_\pm \oplus h_\pm'$ are trivializations of $E_f \oplus E_g$ over $D_\pm$. On the equator
$$ (h_+ \oplus h_+')^{-1} (h_- \oplus h_-')(x, v, w) = (x, f(x) v, g(x) w) , $$
so $f \oplus g$ is a clutching map of $E_f \oplus E_g$. By the converse in the paragraph on clutching maps, $E_f \oplus E_g \cong E_{f \oplus g}$.

For the dual, let $k_\pm(x, w)$ be the linear form on the fibre at $x$ with $k_\pm(x, w)(h_\pm(x, v)) = w^T v$. These are trivializations of $E_f^*$ over $D_\pm$. On the equator $h_-(x, v) = h_+(x, f(x) v)$, so
$$ k_-(x, w)(h_+(x, v)) = w^T f(x)^{-1} v = \big( (f(x)^{-1})^T w \big)^T v . $$
So $k_-(x, w) = k_+(x, (f(x)^T)^{-1} w)$, and the clutching map of $E_f^*$ is $(f^T)^{-1}$. For a unitary matrix this is $\bar{f}$, so $E_f^* \cong E_{\bar{f}}$. Over $S^2$ we have $\det \bar{f} = \overline{\det f}$. If $\det f$ is homotopic to $z \mapsto z^m$, then $\overline{\det f}$ is homotopic to $z \mapsto z^{-m}$, which has degree $-m$. So $E_f^*$ has the number $-m$.
:::

::: solution exr:clsp-rp2-bundles
*Part (a).* At $x = (\cos \theta, \sin \theta, 0)$ the point $-x$ has the angle $\theta + \pi$, so $f(-x) = R(m \theta + m \pi) = R(m \theta)$, since $m$ is even. A reflection reverses rotations: $\rho R(\alpha) = R(-\alpha) \rho$. So $f(-x) \rho f(x) = R(m \theta) R(-m \theta) \rho = \rho$.

*Part (b).* The map $a$ sends $D_+$ to $D_-$ and the equator to itself. Define $\tilde{a}$ on the two pieces by the formula. On the equator the point $(x, v)_-$ equals $(x, f(x) v)_+$. The first form goes to $(-x, \rho v)_+$. The second form goes to $(-x, \rho f(x) v)_-$, which equals $(-x, f(-x) \rho f(x) v)_+ = (-x, \rho v)_+$ by part (a). So $\tilde{a}$ is well defined, and it is continuous by @thm:spq-quotient-universal. It is linear on the fibres, and $\tilde{a} \tilde{a}(x, v)_\pm = (x, \rho^2 v)_\pm = (x, v)_\pm$.

*Part (c).* Let $\pi \colon S^2 \to \mathbb{R}P^2$ and $\pi_E \colon E_f \to E$ be the quotient maps. For an open set $W$, the saturation $W \cup \tilde{a}(W)$ is open, so $\pi_E$ is open, and so is $\pi$. The fibre of $E$ over $\pi(x)$ is the fibre of $E_f$ over $x$, with the points of the fibre over $-x$ identified by the linear map $\tilde{a}$. So it is a vector space. Let $U \subseteq S^2$ be open with $U \cap (-U) = \emptyset$. Then $\pi$ is injective, continuous and open on $U$, so it is a homeomorphism onto $\pi(U)$. In the same way $\pi_E$ maps $E_f|_U$ homeomorphically onto $E|_{\pi(U)}$, linearly on the fibres. Each point of $S^2$ has such a neighbourhood $U$ with $E_f|_U$ trivial. So $E$ is a bundle of rank $2$. The map $e \mapsto (p(e), \pi_E(e))$ from $E_f$ to $\pi^* E$ is continuous and an isomorphism on each fibre. Over each such $U$ its inverse is continuous, by the homeomorphism above. So $\pi^* E \cong E_f$.

*Part (d).* The map $f$ has degree $m$ as a map $S^1 \to SO(2) = S^1$. By part 2 of @prop:clsp-over-s2, $E_f$ has the number $m$. Let $E^{(m)}$ be the bundle of part (c). If $E^{(m)} \cong E^{(m')}$, then $\pi^* E^{(m)} \cong \pi^* E^{(m')}$, so $E_f$ for $m$ and for $m'$ are isomorphic. By part 3 of @prop:clsp-over-s2 we get $m' = \pm m$. For $m, m' \geq 0$ this gives $m = m'$.
:::

::: solution exr:clsp-lean
The map forgets the middle coordinate, and the inverse puts $f(x)$ back. One proof is the following.

```lean
theorem pullback_trivial {X B F : Type*} [TopologicalSpace X] [TopologicalSpace B]
    [TopologicalSpace F] (f : X → B) (hf : Continuous f) :
    Nonempty (pullbackSet (F := F) f ≃ₜ X × F) := by
  refine ⟨{ toFun := fun p => (p.1.1, p.1.2.2)
            invFun := fun q => ⟨(q.1, (f q.1, q.2)), show f q.1 = f q.1 from rfl⟩
            left_inv := by
              rintro ⟨⟨x, b, v⟩, h⟩
              change f x = b at h
              subst h
              rfl
            right_inv := fun q => rfl
            continuous_toFun := (continuous_fst.comp continuous_subtype_val).prodMk
              (continuous_snd.comp (continuous_snd.comp continuous_subtype_val))
            continuous_invFun := (continuous_fst.prodMk
              ((hf.comp continuous_fst).prodMk continuous_snd)).subtype_mk _ }⟩
```

The left inverse needs the condition $f(x) = b$, and `subst` puts $f(x)$ in place of $b$. The right inverse holds by definition. The inverse is continuous because $f$ is, and this is the only use of `hf`.
:::

::: solution exr:clsp-sphere-infinity
By part 1 of @prop:clsp-frames with $k = 1$, the space $S^\infty$ is contractible. Let $H$ be a homotopy from the identity to the constant map $c$. For each map $h \colon X \to S^\infty$ the map $(x, t) \mapsto H(h(x), t)$ is a homotopy from $h$ to $c$. So all maps $X \to S^\infty$ are homotopic, and $[X, S^\infty]$ has one element.

Now let $f = q \circ h$. The homotopy above gives $f \simeq q \circ c$, a constant map. A CW complex is paracompact and Hausdorff by @prop:clsp-cw-paracompact. So part 1 of @cor:clsp-homotopy-equivalence gives $f^* \gamma_1 \cong (q \circ c)^* \gamma_1$. The pullback by a constant map is the product $X \times L_0$ with one line $L_0$, so it is trivial.
:::

::: solution exr:clsp-tangent-sphere
*Part (a).* On $D_+$ we have $\langle \mathbf{e}, x \rangle = x_{n+1} \geq 0$, so $R(\mathbf{e}, x)$ is defined. It is orthogonal and maps $\mathbf{e}$ to $x$, so it maps $\mathbf{e}^\perp$ onto $x^\perp = T_x S^n$. So $h_+$ is a frame over $D_+$, and its inverse is continuous, since $R^{-1} = R^T$. On $D_-$ we have $\langle -\mathbf{e}, x \rangle \geq 0$. The map $R(-\mathbf{e}, x)$ maps $-\mathbf{e}$ to $x$, and $r_{\mathbf{e}_1}$ maps $\mathbf{e}^\perp$ onto itself. So $h_-$ is a frame over $D_-$.

Let $x$ lie on the equator, so $\langle x, \mathbf{e} \rangle = 0$. The formula of @lem:clsp-rotation gives $R(\mathbf{e}, x) \mathbf{e} = x$ and $R(\mathbf{e}, x) x = -\mathbf{e}$. It also gives $R(-\mathbf{e}, x) x = \mathbf{e}$. Both maps fix the vectors orthogonal to $\mathbf{e}$ and $x$. Since $R(\mathbf{e}, x)(-x) = \mathbf{e}$, the map $R(\mathbf{e}, x)^{-1} R(-\mathbf{e}, x)$ sends $x$ to $-x$. So on $\mathbf{e}^\perp$ it is $r_x$. Hence $h_-(x, v) = h_+(x, r_x r_{\mathbf{e}_1} v)$, and the clutching map is $f(x) = r_x r_{\mathbf{e}_1}$. It is a product of two reflections, so $\det f(x) = 1$.

*Part (b).* The map $(f \oplus 1)(x)$ is $r_x r_{\mathbf{e}_1}$ on all of $\mathbb{R}^{n+1}$, since both reflections fix $\mathbf{e}$. Let $x_t = \cos(\pi t/2) \, x + \sin(\pi t/2) \, \mathbf{e}$, a unit vector. The maps $r_{x_t} r_{\mathbf{e}_1}$ lie in $SO(n + 1)$ and depend continuously on $(x, t)$. At $t = 1$ we get the constant map $r_{\mathbf{e}} r_{\mathbf{e}_1}$. The frames $h_\pm \oplus \mathrm{id}$ show, as in @exr:clsp-clutching-sum, that $f \oplus 1$ is a clutching map of $T S^n \oplus \varepsilon^1$. By part 2 of @thm:clsp-clutching, this bundle is isomorphic to the bundle of a constant map. A constant map $A$ is homotopic to $I$ in the path connected group $SO(n + 1)$ (@lem:clsp-groups), and $E_I$ is trivial. So $T S^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$.

For $n = 2$ and $x = (\cos \theta, \sin \theta, 0)$, the map $r_x r_{\mathbf{e}_1}$ is the rotation by $2 \theta$, of degree $2$. This agrees with part 4 of @prop:clsp-over-s2.
:::

::: solution exr:clsp-hopf-cp
*Part (a).* Let $U_j$ be the set of the lines $L$ that are not orthogonal to $\mathbf{e}_j$, an open set. We identify each line $L$ with its projection. For $L \in U_j$ the vector $L \mathbf{e}_j$ is in $L$, and $(L \mathbf{e}_j)_j = |L \mathbf{e}_j|^2 > 0$. So $w(L) = L \mathbf{e}_j / |L \mathbf{e}_j|$ is a unit vector of $L$ that depends continuously on $L$. Each unit vector $z$ of $L$ is $\lambda w(L)$ with $\lambda = z_j / |z_j|$. So $z \mapsto (p(z), z_j / |z_j|)$ is a homeomorphism $p^{-1}(U_j) \to U_j \times S^1$ over $U_j$, with the inverse $(L, \lambda) \mapsto \lambda w(L)$.

*Part (b).* The map $\mathbb{R} \to S^1$, $t \mapsto e^{2\pi i t}$, is a fibre bundle with the discrete fibre $\mathbb{Z}$. By part 3 of @lem:clsp-lifting-cubes it is a Serre fibration. For $i \geq 2$, @thm:clsp-homotopy-sequence gives the exact sequence $\pi_i(\mathbb{R}) \to \pi_i(S^1) \to \pi_{i-1}(\mathbb{Z})$. Both ends are $0$: the space $\mathbb{R}$ is contractible, and a map from a cube into $\mathbb{Z}$ is constant. So $\pi_i(S^1) = 0$.

*Part (c).* The bundle $p$ is a Serre fibration with the fibre $S^1$. For $i \geq 3$ the sequence $\pi_i(S^1) \to \pi_i(S^{2n+1}) \to \pi_i(\mathbb{C}P^n) \to \pi_{i-1}(S^1)$ has $0$ at both ends, by part (b). So $p_*$ is an isomorphism. The proof of @prop:clsp-stable-groups shows $\pi_i(S^m) = 0$ for $1 \leq i < m$, and $2n + 1 \geq 3$. So the sequence $\pi_2(S^{2n+1}) \to \pi_2(\mathbb{C}P^n) \to \pi_1(S^1) \to \pi_1(S^{2n+1})$ has $0$ at both ends. Thus $\partial$ is an isomorphism, and $\pi_2(\mathbb{C}P^n) \cong \pi_1(S^1) \cong \mathbb{Z}$ by @thm:fgrp-circle.
:::

::: solution exr:clsp-projections
*Part (a).* Part 1 of @prop:clsp-tautological identifies $\operatorname{Gr}_k(\mathbb{F}^N)$ with the projections of rank $k$, and the rank of a projection is its trace. So $P$ is a continuous map $X \to \operatorname{Gr}_k(\mathbb{F}^N)$. The pullback $P^* \gamma_k$ is the set of the pairs $(x, (Q, v))$ with $Q = P(x)$ and $Q v = v$. The map $(x, (Q, v)) \mapsto (x, v)$ is a homeomorphism onto $E(P)$, linear on the fibres. So $E(P) \cong P^* \gamma_k$ is a bundle of rank $k$. The same holds for $I - P$, of rank $N - k$. The map $(v, w) \mapsto v + w$ from $E(P) \oplus E(I - P)$ to $X \times \mathbb{F}^N$ is an isomorphism on each fibre, since $\mathbb{F}^N$ is the orthogonal sum of the images of $P(x)$ and $I - P(x)$. Its inverse $v \mapsto (P(x) v, (I - P(x)) v)$ is continuous.

*Part (b).* Let $E$ have rank $k$. By @prop:clsp-complement there is a homomorphism $\iota \colon E \to \varepsilon^N$, injective on each fibre, which is an isomorphism onto the subbundle $\iota(E)$. Let $P(x)$ be the orthogonal projection onto $\iota(E_x)$. Near each point $\iota(E)$ has a frame, and Gram and Schmidt turn it into an orthonormal frame $u_1, \dots, u_k$. Then $P = \sum_i u_i u_i^*$ there, so $P$ is continuous, and $\operatorname{tr} P = k$. We get $E \cong \iota(E) = E(P)$.
:::

::: solution exr:clsp-dual-grassmannian
*Part (a).* The matrix $J$ is symmetric and orthogonal, and $J^2 = I$. If $P$ is the projection onto $Q$, then $I - P$ is the projection onto $Q^\perp$, and $J (I - P) J$ is the projection onto $J(Q^\perp)$, of rank $N - k$. The map is continuous on matrices. The same formula from $\operatorname{Gr}_{N-k}(\mathbb{R}^N)$ to $\operatorname{Gr}_k(\mathbb{R}^N)$ is its inverse, since $J (I - J (I - P) J) J = P$. By part 1 of @prop:clsp-tautological it is a homeomorphism.

*Part (b).* Let $Q$ have the symbol $\sigma$, and let $a(j) = \dim (Q \cap \mathbb{R}^j)$. So $a$ grows by $1$ exactly at the places $j \in \sigma$. Let $Q^* = J(Q^\perp)$. Since $J \mathbb{R}^i$ is the span of $\mathbf{e}_{N+1-i}, \dots, \mathbf{e}_N$, which is $(\mathbb{R}^{N-i})^\perp$, we get
$$ b(i) = \dim (Q^* \cap \mathbb{R}^i) = \dim (Q + \mathbb{R}^{N-i})^\perp = N - k - (N - i) + a(N - i) = i - k + a(N - i) . $$
So $b(i) - b(i - 1) = 1 - (a(N + 1 - i) - a(N - i))$. This is $1$ exactly when $m = N + 1 - i$ is not in $\sigma$. So $Q^*$ has the symbol $\sigma^*$, and the map sends $e(\sigma)$ into $e(\sigma^*)$. The complement of $\sigma^*$ is the set of the numbers $N + 1 - m$ with $m \in \sigma$, so $(\sigma^*)^* = \sigma$. The inverse map sends $e(\sigma^*)$ into $e(\sigma)$, so the map is onto $e(\sigma^*)$.

For the hint, below $\sigma_i$ there are $\sigma_i - 1$ numbers, and $i - 1$ of them are in $\sigma$. So $\sigma_i - i$ counts the $m < \sigma_i$ with $m \notin \sigma$. Now take a pair $(m', s')$ for $\sigma^*$, with $s' \in \sigma^*$, $m' \notin \sigma^*$ and $m' < s'$. Write $s' = N + 1 - s$ and $m' = N + 1 - m$. Then $s \notin \sigma$, $m \in \sigma$ and $s < m$. This is a pair for $\sigma$, with the roles exchanged, and each pair arises once. So $n(\sigma^*) = n(\sigma)$.
:::

::: solution exr:clsp-so4
*Part (a).* Since $|p x| = |p| |x|$, the map $L_p$ is orthogonal. Its determinant is continuous in $p$ with the values $\pm 1$, and it is $1$ at $p = 1$. The group $S^3$ is path connected, so $L_p \in SO(4)$. The map $1 \oplus B$ fixes $1$ and acts by $B$ on the imaginary quaternions $\operatorname{Im} \mathbb{H} = 1^\perp$. So $\Phi(p, B) = L_p (1 \oplus B)$ is a continuous map into $SO(4)$. Let $A \in SO(4)$ and $p = A(1)$, a unit quaternion. Then $L_p^{-1} A$ is in $SO(4)$ and fixes $1$, so it maps $1^\perp$ onto itself. So it is $1 \oplus B$ with $B \in SO(3)$. The map $A \mapsto (A(1), L_{A(1)}^{-1} A|_{\operatorname{Im} \mathbb{H}})$ is continuous, and it is the inverse of $\Phi$.

*Part (b).* We have $\Phi(1, I) = I$. A based map of $(I^3, \partial I^3)$ into a product is a pair of based maps, and the same holds for homotopies. So $\pi_3(SO(4)) \cong \pi_3(S^3) \times \pi_3(SO(3))$. The covering $S^3 \to SO(3)$ of @prop:covr-so3 is a fibre bundle with a fibre of two points. Its exact sequence $\pi_3(F) \to \pi_3(S^3) \to \pi_3(SO(3)) \to \pi_2(F)$ has $0$ at both ends, so $\pi_3(SO(3)) \cong \pi_3(S^3)$.

*Part (c).* Write $S^3 = I^3 / \partial I^3$. The group $S^3$ is path connected, so the remark after @lem:clsp-groups, with $S^3$ in place of $S^1$, identifies $\pi_3(S^3, 1)$ with the free classes $[S^3, S^3]$. By parts 2 and 3 of @thm:oint-hopf-degree, the degree is a bijection from $[S^3, S^3]$ onto $\mathbb{Z}$. It remains to show $\deg(f + g) = \deg f + \deg g$.

Let $c \colon I \to I$ be continuous, $0$ on $[0, \tfrac14]$, $1$ on $[\tfrac34, 1]$, and let $r(s) = (c(s_1), c(s_2), c(s_3))$. The maps $f((1 - t) s + t r(s))$ keep $\partial I^3$ at $1$, so $f \simeq f \circ r$. So we may take $f$ and $g$ equal to $1$ near $\partial I^3$. Fix a diffeomorphism $\psi$ from the open cube onto $S^3$ minus one point. Then $f \circ \psi^{-1}$ is constant near the removed point. @thm:trnv-whitney-approximation, with $A$ a closed neighbourhood of this point, makes it smooth by a homotopy that is fixed near $A$. So we may also take $f \circ \psi^{-1}$ and $g \circ \psi^{-1}$ smooth.

Then $h = (f + g) \circ \psi^{-1}$ is smooth. On the image of the left half it is $f \circ \psi^{-1}$ composed with $\alpha = \psi \circ a \circ \psi^{-1}$, where $a(s) = (2 s_1, s_2, s_3)$. It is $1$ near the wall $s_1 = \tfrac12$. The map $\alpha$ is a diffeomorphism onto its image, and $\det d\alpha > 0$, since $\det da > 0$. The right half works in the same way. Take a regular value $y \neq 1$ of $h$. Its preimages in the left half correspond to those of $f \circ \psi^{-1}$, with the same signs, and those in the right half to those of $g \circ \psi^{-1}$. So $\deg h = \deg f + \deg g$, and $\pi_3(S^3) \cong \mathbb{Z}$. With part (b), $\pi_3(SO(4)) \cong \mathbb{Z}^2$.
:::

::: solution exr:clsp-rank2-low
The complex rank is $k = 2$ and $d \leq 3 < 4 = 2k$. Part 1 of @prop:clsp-stable-range gives $E \cong L \oplus \varepsilon^1$ with a line bundle $L$. Let $s$ be the section $1$ of $\varepsilon^1$. The map $L \to \Lambda^2 (L \oplus \varepsilon^1)$, $v \mapsto v \wedge s(b)$, is linear and injective on each fibre, between line bundles. In the trivializations of @prop:clsp-functors it is multiplication by $1$, so it is an isomorphism. By @prop:clsp-functors, $\Lambda^2 E \cong \Lambda^2 (L \oplus \varepsilon^1) \cong L$.

Now let $E$ and $E'$ be two such bundles. If $E \cong E'$, then $\Lambda^2 E \cong \Lambda^2 E'$ by @prop:clsp-functors. Conversely, $\Lambda^2 E \cong \Lambda^2 E'$ gives $L \cong L'$, so $E \cong L \oplus \varepsilon^1 \cong L' \oplus \varepsilon^1 \cong E'$.
:::

::: solution exr:clsp-stiefel
*Part (a).* Let $q(x_1, \dots, x_k) = x_1$. The fibre over $\mathbf{e}_1$ is the set of the frames $(\mathbf{e}_1, y_2, \dots, y_k)$ with $y_i \in \mathbf{e}_1^\perp = \mathbb{R}^{N-1}$, which is $V_{k-1}(\mathbb{R}^{N-1})$. On $U = S^{N-1} \setminus \{ -\mathbf{e}_1 \}$ the map $R_x = R(\mathbf{e}_1, x)$ is orthogonal, sends $\mathbf{e}_1$ to $x$ and depends continuously on $x$. So
$$ (x, y_2, \dots, y_k) \mapsto (x, R_x y_2, \dots, R_x y_k) $$
is a continuous bijection $U \times V_{k-1}(\mathbb{R}^{N-1}) \to q^{-1}(U)$ over $U$. Its inverse uses $R_x^{-1} = R_x^T$, so it is continuous. On $S^{N-1} \setminus \{ \mathbf{e}_1 \}$ use $R(-\mathbf{e}_1, x) \circ (-I)$ in the same way. This map also sends $\mathbf{e}_1$ to $x$.

*Part (b).* We use induction on $k$. Since $k < N$, we have $N \geq 2$. For $k = 1$ the space is $S^{N-1}$. It is path connected, and $\pi_i(S^{N-1}) = 0$ for $1 \leq i \leq N - 2$ by the proof of @prop:clsp-stable-groups. Let $k \geq 2$, and fix a base point $e$ with $q(e) = b_0$. The fibre over $b_0$ is homeomorphic to $V_{k-1}(\mathbb{R}^{N-1})$, by part (a). By induction its groups $\pi_i$ are $0$ for $i \leq (N - 1) - (k - 1) - 1 = N - k - 1$. The groups $\pi_i(S^{N-1})$ are $0$ for $i \leq N - 2$, and $N - k - 1 < N - 2$. By part 3 of @lem:clsp-lifting-cubes and @thm:clsp-homotopy-sequence, the sequence $\pi_i(F) \to \pi_i(V_k(\mathbb{R}^N)) \to \pi_i(S^{N-1})$ is exact for $i \geq 0$. Both ends are $0$ for $i \leq N - k - 1$, so the middle is $0$.

*Part (c).* The same map $q$ goes to $S^{2N-1}$, with the fibre $V_{k-1}(\mathbb{C}^{N-1})$. For local triviality use the maps $\sigma(x) = T(w, x) A_w$ of the proof of @prop:clsp-stable-groups, on the sets $\operatorname{Re} \langle w, x \rangle > 0$, with $A_w \mathbf{e}_1 = w$. For $k = 1$ the space is $S^{2N-1}$, with $\pi_i = 0$ for $i \leq 2N - 2$. For $k \geq 2$ the fibre is $V_{k-1}(\mathbb{C}^{N-1})$ with $1 \leq k - 1 \leq N - 1$. By induction its groups $\pi_i$ are $0$ for $i \leq 2(N - 1) - 2(k - 1) = 2N - 2k$. The base has $\pi_i = 0$ for $i \leq 2N - 2$. So the exact sequence gives $\pi_i(V_k(\mathbb{C}^N)) = 0$ for $i \leq 2N - 2k$. For $k = N$ this says that $\mathrm{U}(N)$ is path connected.

Hatcher proves both statements with the same bundles [@hatcher2002, Examples 4.53 and 4.54, pp. 381 to 383].
:::
