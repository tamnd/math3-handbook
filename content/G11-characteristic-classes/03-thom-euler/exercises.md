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
Let $k$ be odd, and let $E$ be an oriented bundle of rank $k$ over a base $B$, such that $H^k(B; \mathbb{Z})$ has no element of order $2$. Show that $e(E) = 0$. Deduce that each oriented bundle of rank $3$ over $S^3$, over $\mathbb{R}P^3$ or over $\mathbb{C}P^n$ has the Euler class $0$. @exr:obst-odd-rank shows that the condition on $H^k(B)$ is necessary.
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

::: exercise exr:thsm-hyperplane {level=3}
Let $n \geq 1$, orient $\mathbb{C}P^n$ as a complex manifold, and let $h = e(\gamma^*) \in H^2(\mathbb{C}P^n)$. Let $s$ be the section $L \mapsto (v \mapsto v_n)$ of $\gamma^*$, and let $H = \{ v_n = 0 \} \cong \mathbb{C}P^{n-1}$, with the inclusion $i$.

(a) Show that $s$ is transverse to the zero section, with $s^{-1}(0) = H$.

(b) Show that the orientation of $H$ from part 2 of @thm:thsm-zeros is its complex orientation. *Hint:* moving a pair of vectors past other vectors is an even permutation.

(c) Deduce that $h \frown [\mathbb{C}P^n] = i_* [\mathbb{C}P^{n-1}]$, and then by induction that $\langle h^n, [\mathbb{C}P^n] \rangle = 1$.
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

::: exercise exr:thsm-complexified {level=3}
Let $E = TS^2 \otimes_{\mathbb{R}} \mathbb{C}$, seen as a real bundle of rank $4$.

(a) Show that $E \cong TS^2 \oplus TS^2$ as real bundles.

(b) Show that $E$ is trivial. *Hint:* use @thm:swhc-w2.

(c) Why can the Euler class not decide (b)?
:::
