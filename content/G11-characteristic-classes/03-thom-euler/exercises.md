---
title: Exercises
---

::: exercise exr:thsm-torus {level=1}
(a) Let $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$. Show that $e(TT^2) = 0$ in two ways: with a tangent field without zeros, and with @thm:thsm-tangent.

(b) Show that the tangent bundle of the torus $T^n = S^1 \times \cdots \times S^1$ is trivial.

(c) Let $M$ be a closed oriented smooth manifold. Show that $e(T(S^1 \times M)) = 0$, and deduce that $\chi(S^1 \times M) = 0$.
:::

::: exercise exr:thsm-dual-line {level=1}
Let $E$ be a complex line bundle over a base $B$, with the complex orientation of Section 3.2, and let $E^* = \operatorname{Hom}_{\mathbb{C}}(E, \mathbb{C})$ be its dual, also with the complex orientation.

(a) Let $g$ be a metric on $E$, as a real bundle. Put $g'(v, w) = g(v, w) + g(i v, i w)$ and $h(v, w) = g'(v, w) + i \, g'(v, i w)$. Show that $h$ is a Hermitian metric: it is complex linear in $v$, conjugate linear in $w$, and $h(w, w) > 0$ for $w \neq 0$.

(b) Show that $\Phi(w) = h(\cdot, w)$ is an isomorphism of real bundles $E \to E^*$ that reverses the orientations. Deduce that $e(E^*) = -e(E)$.

(c) Check (b) against the classes $e(\gamma)$ and $e(\gamma^*)$ over $\mathbb{C}P^1$ in Section 3.6.
:::

::: exercise exr:thsm-rank-three {level=1}
Let $k$ be odd, and let $E$ be an oriented bundle of rank $k$ over a base $B$, such that $H^k(B; \mathbb{Z})$ has no element of order $2$. Show that $e(E) = 0$. Deduce that each oriented bundle of rank $3$ over $S^3$, over $\mathbb{R}P^3$ or over $\mathbb{C}P^n$ has the Euler class $0$. @exr:thsm-odd-rank shows that the condition on $H^k(B)$ is necessary.
:::

::: exercise exr:thsm-product {level=1}
(a) Use the Gysin sequence of the trivial bundle $\varepsilon^3$ over $S^3$ to find $H^*(S^3 \times S^2)$.

(b) Do the same with the trivial bundle $\varepsilon^4$ over $S^2$. In each case, which generators come from the base by $p^*$?
:::

::: exercise exr:thsm-stable {level=1}
(a) Let $E$ be an oriented bundle of rank $k \geq 1$ over a base, with $e(E) \neq 0$. Show that $E$ is not isomorphic to $F \oplus \varepsilon^1$ for any bundle $F$.

(b) Find two oriented plane bundles $E$ and $F$ over $S^2$ with $E \oplus \varepsilon^1 \cong F \oplus \varepsilon^1$ and $e(E) \neq e(F)$. So the Euler class is not determined by $E \oplus \varepsilon^1$, unlike the Stiefel-Whitney classes.

(c) For which $n$ does (a) show that $TS^n$ does not split off a trivial line?
:::

::: exercise exr:thsm-unit-sphere {level=1}
Let $n \geq 2$, and let $S = S(TS^n)$ be the unit tangent bundle of $S^n$. Use the Gysin sequence of @thm:thsm-gysin and @thm:thsm-tangent to compute $H^*(S)$. Show that for even $n$ the groups are $\mathbb{Z}$, $\mathbb{Z}/2$ and $\mathbb{Z}$ in the degrees $0$, $n$ and $2n - 1$. Show that for odd $n$ they are $\mathbb{Z}$ in the degrees $0$, $n - 1$, $n$ and $2n - 1$. All other groups are $0$. Compare with Section 3.5 for $n = 2$.
:::

::: exercise exr:thsm-top-sum {level=1}
Let $E$ and $F$ be bundles of ranks $k$ and $l$ over a base.

(a) Show in two ways that $w_{k+l}(E \oplus F) = w_k(E) \, w_l(F)$: with the Whitney formula, and with @prop:thsm-top-class and part 4 of @prop:thsm-euler for $e_2$.

(b) Let $n \geq 1$ and $m \geq 1$, and let $m \gamma$ be the sum of $m$ copies of $\gamma^1_n$ over $\mathbb{R}P^n$. Show that $m \gamma$ has a section without zeros exactly if $m > n$.

(c) Let $M$ be a closed oriented manifold of dimension $n$, and let $E$ be an oriented bundle of rank $n$ over $M$. Show that $\langle w_n(E), [M] \rangle$ is the Euler number $\langle e(E), [M] \rangle$ modulo $2$. Which oriented plane bundles over $S^2$ have $w_2 = 0$?
:::

::: exercise exr:thsm-antiholomorphic {level=1}
Use the charts $z$ and $w$ of $S^2$ from Section 3.9.

(a) Let $V$ be the field that is $\bar{z}$ in the chart $z$. Show that it extends to a continuous field on $S^2$ with one more zero, at $w = 0$, and find the two indices.

(b) Let $m \geq 1$, and let $V_m$ be the field $\bar{z}^m / (1 + |z|^2)^{m-1}$ in the chart $z$. Show that $V_m$ is continuous on $S^2$, with two zeros of the indices $-m$ and $m + 2$. Check the sum with @prop:thsm-index.
:::

::: exercise exr:thsm-rpn {level=2}
Let $n \geq 2$, and let $\gamma = \gamma^1_n$ be the tautological line bundle over $\mathbb{R}P^n$, with its metric from $\mathbb{R}^{n+1}$. All coefficients are $\mathbb{Z}/2$.

(a) Show that $(L, v) \mapsto v$ is a homeomorphism $S(\gamma) \to S^n$, under which $p$ becomes the quotient map.

(b) Use the Gysin sequence for $e_2 = e_2(\gamma)$ to show that $e_2^j$ spans $H^j(\mathbb{R}P^n)$ for $0 \leq j \leq n - 1$. Then use @prop:cell-rpn and @thm:coh-uct for the degrees $n$ and higher, and conclude that $H^*(\mathbb{R}P^n) \cong \mathbb{Z}/2[e_2] / (e_2^{n+1})$.

(c) Deduce that $e_2(\gamma) = \alpha$, and that $\gamma \oplus \cdots \oplus \gamma$, with $m \leq n$ summands, has $e_2 \neq 0$.
:::

::: exercise exr:thsm-thom-space {level=2}
Let $E$ be a bundle over a compact base $B$, with a metric, and let $\operatorname{Th}(E) = D(E) / S(E)$ be its Thom space (@def:cobd-thom-space), with the point $\infty = [S(E)]$. Let $q \colon D(E) \to \operatorname{Th}(E)$ be the quotient map.

(a) Show that $q^* \colon H^*(\operatorname{Th}(E), \infty) \to H^*(D(E), S(E))$ is an isomorphism. *Hint:* let $D_{>}$ be the set of the vectors with $\tfrac12 < |v| \leq 1$, and compare both sides with the pairs $(D(E), D_{>})$ and $(\operatorname{Th}(E), q(D_{>}))$.

(b) Let $\gamma$ be the tautological line bundle over $\mathbb{C}P^n$. For a unit vector $u \in L$ and $t \in \mathbb{C}$ with $|t| \leq 1$ put $G(L, t u) = [(1 - |t|) u : \bar{t}] \in \mathbb{C}P^{n+1}$. Show that $G$ is well defined and that it induces a homeomorphism $\operatorname{Th}(\gamma) \to \mathbb{C}P^{n+1}$.

(c) Use (a), (b) and the Thom isomorphism to find $H^*(\mathbb{C}P^{n+1})$ from $H^*(\mathbb{C}P^n)$, and compare with @thm:cup-projective.
:::

::: exercise exr:thsm-lean {level=2 lean=true}
The Gysin sequence cuts into exact sequences $0 \to U \to V \to W \to X \to 0$ of four terms, one for each map $\cup e(E)$ with its kernel and cokernel.

(a) Prove in Lean that over a field the alternating sum of the dimensions in such a sequence is $0$.

```lean
import Mathlib

open Module

theorem alternating_sum_four {K U V W X : Type*} [Field K]
    [AddCommGroup U] [Module K U] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [AddCommGroup X] [Module K X]
    [FiniteDimensional K U] [FiniteDimensional K V]
    [FiniteDimensional K W] [FiniteDimensional K X]
    (f : U →ₗ[K] V) (g : V →ₗ[K] W) (h : W →ₗ[K] X)
    (hf : Function.Injective f) (hfg : LinearMap.range f = LinearMap.ker g)
    (hgh : LinearMap.range g = LinearMap.ker h) (hh : Function.Surjective h) :
    (finrank K U : ℤ) - finrank K V + finrank K W - finrank K X = 0 := by
  sorry
```

(b) Let $B$ be a finite CW complex, and let $E$ be an oriented bundle of rank $k \geq 1$ over $B$, with a metric. Write $\chi(Y) = \sum_j (-1)^j \dim H^j(Y; \mathbb{Q})$. Use (a) and the Gysin sequence with $R = \mathbb{Q}$ to show that
$$ \chi(S(E)) = \bigl( 1 - (-1)^k \bigr) \, \chi(B) . $$
Check the formula for $S(TS^2)$, for $S(\gamma) \cong S^{2n+1}$ over $\mathbb{C}P^n$, and for the trivial line bundle.
:::

::: exercise exr:thsm-circle-cpn {level=2 compute=true}
Let $n \geq 1$ and $k \in \mathbb{Z}$.

(a) Show that there is an oriented plane bundle $E$ over $\mathbb{C}P^n$ with $e(E) = k h$. *Hint:* the maps $g_l$ of Section 3.9 work for each $n$.

(b) Let $k \neq 0$. Show that $H^*(S(E))$ is $\mathbb{Z}$ in the degrees $0$ and $2n + 1$, $\mathbb{Z}/k$ in the degrees $2, 4, \dots, 2n$, and $0$ in the other degrees. Find the groups for $k = 0$.

(c) Let $x = p^* h$. Show that $x^j$ generates $H^{2j}(S(E))$ for $1 \leq j \leq n$, and that $k x = 0$ and $x^{n+1} = 0$.

(d) Write a program with the package `examples/G11/gysin` that prints the groups for $n = 3$ and $k = 0, 1, 2, 6$. Compare its output with (b).
:::

::: exercise exr:thsm-circle-surface {level=2}
Let $g \geq 0$ and $m \in \mathbb{Z}$. By Section 3.9 there is an oriented plane bundle $E$ over $M_g$ with the Euler number $m$.

(a) Compute $H^*(S(E))$. Show that for $m \neq 0$ the groups are $\mathbb{Z}$, $\mathbb{Z}^{2g}$, $\mathbb{Z}^{2g} \oplus \mathbb{Z}/m$ and $\mathbb{Z}$ in the degrees $0$ to $3$, and find them for $m = 0$.

(b) Show that for $m = 0$ the bundle $E$ is trivial. Deduce that $S(E)$ has the cohomology groups of $M_g \times S^1$ exactly if $m = 0$. Compare (a) for $m = 2 - 2g$ with the unit tangent bundle in Section 3.9.

(c) Let $m \neq 0$. Show that $p^* \colon H^1(M_g) \to H^1(S(E))$ is an isomorphism, and that $p^* \sigma$ has the order $|m|$.
:::

::: exercise exr:thsm-degree-two {level=2}
Let $g \colon \mathbb{C}P^1 \to \mathbb{C}P^1$ be the map $g[x_0 : x_1] = [x_0^2 : x_1^2]$, and let $E = g^* \gamma^*$, a complex line bundle with the complex orientation. Use the holomorphic charts $z = x_0 / x_1$ and $w = x_1 / x_0$.

(a) Let $F \colon \mathbb{C}^2 \setminus 0 \to \mathbb{C}$ be smooth with $F(\lambda x) = \lambda^2 F(x)$ for all $\lambda \in \mathbb{C} \setminus 0$. Show that $F$ gives a smooth section $s_F$ of $E$. In the chart $z$ and the frame dual to $(z^2, 1)$ it is $\sigma(z) = F(z, 1)$, and in the chart $w$ and the frame dual to $(1, w^2)$ it is $\sigma'(w) = F(1, w)$. With $F = x_0^2 - x_1^2$ show that $\langle e(E), [\mathbb{C}P^1] \rangle = 2$.

(b) For $t \geq 0$ let $F_t(x) = x_0^2 - x_1^2 + t \, x_0^3 \bar{x}_1 / |x|^2$. Find the coordinates $\sigma_t$ and $\sigma'_t$ of $s_{F_t}$ in the two charts. Show that a zero of a section with the coordinate $\sigma$ in these charts and frames is nondegenerate if $|\partial \sigma| \neq |\bar\partial \sigma|$, and that then its sign is the sign of $|\partial \sigma|^2 - |\bar\partial \sigma|^2$. Here $\partial$ and $\bar\partial$ are the complex derivatives.

(c) Let $t \geq 10$. Show that $\sigma'_t$ has a zero $w_0$ with $-2/t < w_0 < 0$, and that its sign is $-1$. If $s_{F_t}$ is transverse to the zero section, deduce that it has at least four zeros.
:::

::: exercise exr:thsm-odd-dim {level=2}
Let $M$ be a closed smooth manifold of odd dimension $n$.

(a) Let $M$ be oriented. Show that $\chi(M) = 0$ with @thm:thsm-tangent.

(b) Let $M$ be arbitrary. Show that $\chi(M) = 0$ with the fields $V$ and $-V$, for a field $V$ with nondegenerate zeros, and with @thm:oint-poincare-hopf.
:::

::: exercise exr:thsm-stable-mod-two {level=2}
(a) Let $K$ be the quotient of $\mathbb{R}^2$ by the group generated by $(x, y) \mapsto (x + 1, -y)$ and $(x, y) \mapsto (x, y + 1)$. Find a tangent field without zeros on $K$, and deduce $\chi(K) = 0$.

(b) Let $n$ be even. Find $\chi(\mathbb{R}P^n)$ and $\langle w_n(T\mathbb{R}P^n), [\mathbb{R}P^n] \rangle$. Show that each tangent field on $\mathbb{R}P^n$ has a zero, and that a tangent field that is transverse to the zero section has an odd number of zeros.

(c) Let $M$ be a closed manifold of dimension $n$ with $\chi(M)$ odd, and let $E$ be a bundle with $E \oplus \varepsilon^1 \cong TM \oplus \varepsilon^1$. Show that $E$ has no section without zeros. Why does the same argument with the Euler class fail, as in @exr:thsm-stable?
:::

::: exercise exr:thsm-odd-rank {level=2}
Let $\gamma = \gamma^1_2$ over $\mathbb{R}P^2$, let $X = \mathbb{R}P^2 \times \mathbb{R}P^2$, and let $a$ and $b$ be the pullbacks of $\alpha$ by the two projections. Let
$$ E = \mathrm{pr}_1^* \gamma \oplus \mathrm{pr}_2^* \gamma \oplus \bigl( \mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma \bigr) , $$
a bundle of rank $3$.

(a) Show that $E$ is orientable.

(b) Show that $w_3(E) = a^2 b + a b^2 \neq 0$.

(c) Orient $E$. Show that $e(E) \neq 0$ and $2 e(E) = 0$, and that $E$ has no section without zeros.
:::

::: exercise exr:thsm-low-dim {level=2}
(a) Let $X$ be a CW complex of dimension $d$, and let $E$ be a bundle of rank $r > d$ over $X$. Show that $E \cong E' \oplus \varepsilon^{r-d}$ for a bundle $E'$ of rank $d$.

(b) Let $k \geq 3$. Show that each bundle of rank $k$ over $S^2$ is isomorphic to $E_m \oplus \varepsilon^{k-2}$ for some $m \in \mathbb{Z}$. Here $E_m$ is the bundle $E_f$ of Section 3.9 for the integer $m$, with the Euler number $m$ by @eq:thsm-clutching.

(c) Show that $E_m \oplus \varepsilon^{k-2}$ and $E_{m'} \oplus \varepsilon^{k-2}$ are not isomorphic if $m - m'$ is odd. With part 2 of @prop:clsp-over-s2, deduce that they are isomorphic exactly if $m - m'$ is even. Check this against $TS^2 \oplus \varepsilon^1$.
:::

::: exercise exr:thsm-linear-forms {level=2}
Let $1 \leq m \leq n$, and let $\gamma = \gamma^1_n$ over $\mathbb{R}P^n$, with the metric from $\mathbb{R}^{n+1}$. For a linear form $\ell$ on $\mathbb{R}^{n+1}$ let $s_\ell(L) = \ell(v) \, v$, where $v$ is a unit vector in $L$. Let $s = (s_{\ell_1}, \dots, s_{\ell_m})$ be a section of $m \gamma$, for the coordinate forms $\ell_i(x) = x_{n-m+i}$.

(a) Show that $s_\ell$ is a well defined smooth section of $\gamma$, and that $s^{-1}(0)$ is the subspace $\mathbb{R}P^{n-m} = \{ x_{n-m+1} = \cdots = x_n = 0 \}$.

(b) Show that $s$ is transverse to the zero section. *Hint:* at a zero $L_0 = \mathbb{R} v_0$ use the chart $u \mapsto \mathbb{R}(v_0 + u)$ on $v_0^\perp$ and the frame $v_0 + u$.

(c) Use @lem:thsm-mod-two-zeros to show that $w_m(m \gamma) \neq 0$. For $m = n$, how many zeros has $s$? Compare with the Whitney formula.
:::

::: exercise exr:thsm-s2xs2 {level=2}
Let $x$ and $y$ be the pullbacks to $S^2 \times S^2$ of a generator $\sigma$ of $H^2(S^2)$ by the two projections. Let $E$ be an oriented plane bundle over $S^2 \times S^2$ with $e(E) = a x + b y$ with $a, b \in \mathbb{Z}$, and let $d = \gcd(a, b)$.

(a) Compute $H^*(S(E))$ by @eq:thsm-sphere-split. Show that for $(a, b) \neq (0, 0)$ the groups are $\mathbb{Z}$, $0$, $\mathbb{Z} \oplus \mathbb{Z}/d$, $\mathbb{Z}$, $\mathbb{Z}/d$ and $\mathbb{Z}$ in the degrees $0$ to $5$, and find them for $(a, b) = (0, 0)$.

(b) Let $x' = p^* x$ and $y' = p^* y$. Show that $a x' + b y' = 0$, $x'^2 = y'^2 = 0$, and that $x' y'$ generates $H^4(S(E))$.

(c) For each $a \in \mathbb{Z}$, find a bundle $E$ with $e(E) = a x$. Compare (a) with the output of the program `examples/G11/gysin/cmd/circles` in the solution of @exr:thsm-circle-cpn.
:::

::: exercise exr:thsm-hyperplane {level=3}
Let $n \geq 1$, orient $\mathbb{C}P^n$ as a complex manifold, and let $h = e(\gamma^*) \in H^2(\mathbb{C}P^n)$. Let $s$ be the section $L \mapsto (v \mapsto v_n)$ of $\gamma^*$, and let $H = \{ v_n = 0 \} \cong \mathbb{C}P^{n-1}$, with the inclusion $i$.

(a) Show that $s$ is transverse to the zero section, with $s^{-1}(0) = H$.

(b) Show that the orientation of $H$ from part 2 of @thm:thsm-zeros is its complex orientation. *Hint:* moving a pair of vectors past other vectors is an even permutation.

(c) Deduce that $h \frown [\mathbb{C}P^n] = i_* [\mathbb{C}P^{n-1}]$, and then by induction that $\langle h^n, [\mathbb{C}P^n] \rangle = 1$.
:::

::: exercise exr:thsm-self-intersection {level=3}
Let $S$ be a closed oriented submanifold of an oriented manifold $X$, with a normal bundle $\nu_S$ that is oriented by the rule @eq:thsm-normal-first. As in Section 3.6, write $S \cdot S = \langle e(\nu_S), [S] \rangle$.

(a) Let $E$ be an oriented smooth bundle of rank $n$ over a closed oriented smooth manifold $M$. Orient the total space of $E$ so that at the zero section a positive basis of the fibre, followed by a positive basis of $TM$, is positive. Show that the zero section has $M \cdot M = \langle e(E), [M] \rangle$ in $E$. *Hint:* the vertical vectors at the zero section form a normal bundle.

(b) Let $d \geq 1$, and let $L_d = g_d^* \gamma^*$ over $\mathbb{C}P^2$, with the map $g_d$ of Section 3.9. As in @exr:thsm-degree-two, the polynomial $F = z_0^d + z_1^d + z_2^d$ gives a section $s_F$ of $L_d$: its value at $[z]$ maps $(z_0^d, z_1^d, z_2^d)$ to $F(z)$. Show that $s_F$ is transverse to the zero section. Let $C = s_F^{-1}(0)$, with the orientation from @thm:thsm-zeros.

(c) Show that $C \cdot C = d^2$ in $\mathbb{C}P^2$. Compare the case $d = 1$ with the line $S$ of Section 3.6.
:::

::: exercise exr:thsm-diagonal {level=3}
Let $M$ be a closed oriented smooth manifold of dimension $n$ in some $\mathbb{R}^K$.

(a) Let $Z \subseteq M$ be a compact submanifold with an oriented normal bundle $\nu$ and the inclusion $i$. Show that $i^* \tau_Z = e(\nu)$.

(b) Let $\Delta \subseteq M \times M$ be the diagonal. Show that its normal bundle is $\nu_{(x, x)} = \{ (-w, w) : w \in T_xM \}$, so that $\nu \cong TM$ under $\Delta \cong M$. Orient $\nu$ by this isomorphism, and show that the rule @eq:thsm-normal-first gives $\Delta$ the orientation of $M$ times $(-1)^n$.

(c) Deduce that $\langle \tau_\Delta \cup \tau_\Delta, [M \times M] \rangle = \chi(M)$.
:::

::: exercise exr:thsm-hopf {level=3}
Let $k \geq 2$, and let $E$ be an oriented bundle of rank $k$ over $S^k$, with a metric and a homeomorphism $\psi \colon S^{2k-1} \to S(E)$. Let $f = p \circ \psi \colon S^{2k-1} \to S^k$.

(a) Show that the Thom space $\operatorname{Th}(E)$ is homeomorphic to the space $C_f = S^k \cup_f e^{2k}$ of @def:cup-hopf-invariant.

(b) Show that the Hopf invariant is $H(f) = \pm \langle e(E), [S^k] \rangle$. *Hint:* use (a) of @exr:thsm-thom-space and part 6 of @prop:thsm-euler.

(c) Use the Gysin sequence to show that $\langle e(E), [S^k] \rangle = \pm 1$, so that $H(f) = \pm 1$.

(d) Apply this to $\gamma$ over $\mathbb{C}P^1$ and to $\gamma_{\mathbb{H}}$ over $\mathbb{H}P^1$ from Section 3.5. Which maps $S^3 \to S^2$ and $S^7 \to S^4$ do you get?
:::

::: exercise exr:thsm-one-zero {level=3}
Let $M$ be a closed connected oriented smooth manifold of dimension $n \geq 2$, with a CW structure that has only one $n$-cell $\alpha$. An example is $M_g$ with the structure of @prop:cell-surfaces. Let $E$ be an oriented bundle of rank $n$ over $M$ with the Euler number $m = \langle e(E), [M] \rangle$.

(a) Show that $E$ has a section with exactly one zero, at $\Phi_\alpha(0)$.

(b) Show that the index of this zero is $m$.

(c) Let $s$ be the unit section over $Q = M^{n-1}$ in (a). Show that $|\deg f_\alpha| = |m|$. *Hint:* show that $[M]$ maps to $\pm e_\alpha$ in $H_n(M, Q)$.
:::

::: exercise exr:thsm-cp2-split {level=3}
Show that $T\mathbb{C}P^2$ has no subbundle of rank $1$, $2$ or $3$.

*Hint:* a subbundle has a complement. For a line bundle use @prop:swhc-line-bundles. For a sum $A \oplus B$ of two plane bundles, compare $e(A) \cup e(B)$ with $e(T\mathbb{C}P^2)$, and compare $w_2$ of both sides over the line $S = \{ z_2 = 0 \}$ of Section 3.6.
:::

::: exercise exr:thsm-complexified {level=3}
Let $E = TS^2 \otimes_{\mathbb{R}} \mathbb{C}$, seen as a real bundle of rank $4$.

(a) Show that $E \cong TS^2 \oplus TS^2$ as real bundles.

(b) Show that $E$ is trivial. *Hint:* use @thm:swhc-w2.

(c) Why can the Euler class not decide (b)?
:::

## Talk about it

- The Euler class changes when we add a trivial line, and the top Stiefel-Whitney class does not. Which of the two would you use to show that a bundle has no section without zeros, and when does only one of them work?
- Section 3.6 counts zeros with signs, and Section 3.7 counts them modulo $2$. Explain to a friend why the second count needs no orientation, and what it loses.
- The obstruction class of Section 3.8 lives on the cells, and only its class in $H^n(X)$ is the Euler class. Why is the class on the cells not an invariant of the bundle?

*Project.* Take the surface $M_2$ of genus $2$ as an octagon with its sides glued. Draw on it a tangent field with one zero, as in @exr:thsm-one-zero, and find its index from the turning of the field along the boundary of the octagon. Then draw a field with two zeros of index $-1$, and check both pictures against $\chi(M_2) = -2$.
