---
title: Exercises
---

::: exercise exr:fibr-covering {level=1}
Let $p \colon \tilde{X} \to X$ be a covering map in the sense of @def:covr-covering, let $x_0 \in X$, $F = p^{-1}(x_0)$ and $\tilde{x}_0 \in F$.

1. Show that $p$ is a Hurewicz fibration.
2. Show that $\pi_n(F, \tilde{x}_0)$ is trivial for $n \ge 1$.
3. Use @thm:fibr-long-exact to show that $p_* \colon \pi_n(\tilde{X}, \tilde{x}_0) \to \pi_n(X, x_0)$ is an isomorphism for $n \ge 2$ and one to one for $n = 1$. Compare this with @prop:hhgp-covering.
:::

::: exercise exr:fibr-composite {level=1}
Let $p \colon E \to B$ and $q \colon B \to C$ be maps.

1. Show that $q \circ p$ is a Hurewicz fibration if $p$ and $q$ are Hurewicz fibrations, and a Serre fibration if $p$ and $q$ are Serre fibrations.
2. Let $p' \colon E' \to B'$ be a second Hurewicz fibration. Show that $p \times p' \colon E \times E' \to B \times B'$ is a Hurewicz fibration.
:::

::: exercise exr:fibr-sphere-infinite {level=1}
Let $S^\infty$ be the union of the spheres $S^m$ with the weak topology, as in G5, with the base point $e_1$.

1. Let $n \ge 0$ and $f \colon I^n \to S^\infty$. Use @thm:cw-compact-finite to show that $f(I^n)$ lies in some $S^m$ with $m > n$.
2. Deduce that $\pi_n(S^\infty, e_1)$ is trivial for each $n \ge 0$, without @prop:cw-s-infinity.
3. The map $x \mapsto -x$ generates a free action of the group $\{ 1, -1 \}$ on $S^\infty$, and $\mathbb{R}P^\infty$ is the orbit space. Show that $\pi_n(\mathbb{R}P^\infty)$ is trivial for $n \ge 2$.
:::

::: exercise exr:fibr-cp-infinite {level=1}
Let $\mathbb{C}P^\infty$ be the union of the spaces $\mathbb{C}P^m$ with the weak topology, as in G5, with the base point $[1 : 0 : 0 : \cdots]$.

1. Use @thm:cw-compact-finite to show that each map $I^n \to \mathbb{C}P^\infty$, and each map $I^n \times I \to \mathbb{C}P^\infty$, has its image in some $\mathbb{C}P^m$.
2. The inclusion $S^{2m+1} \subseteq S^{2m+3}$ and the inclusion $\mathbb{C}P^m \subseteq \mathbb{C}P^{m+1}$ form a map of Hopf bundles. Use @prop:fibr-les-natural to show that the inclusion induces an isomorphism $\pi_2(\mathbb{C}P^m) \to \pi_2(\mathbb{C}P^{m+1})$ for $m \ge 1$.
3. Show that $\pi_2(\mathbb{C}P^\infty) \cong \mathbb{Z}$, and that $\pi_n(\mathbb{C}P^\infty)$ is trivial for each $n \ne 2$.
:::

::: exercise exr:fibr-fibres-isomorphic {level=2}
Let $p \colon E \to B$ be a Serre fibration, let $b_0, b_1 \in B$, and write $F_b = p^{-1}(b)$.

1. Let $b_0$ and $b_1$ lie in one path component of $B$. Show that there is a bijection $\pi_0(F_{b_0}) \to \pi_0(F_{b_1})$. Show also that for each $x_0 \in F_{b_0}$ there is an $x_1 \in F_{b_1}$ with $\pi_n(F_{b_0}, x_0) \cong \pi_n(F_{b_1}, x_1)$ for all $n \ge 1$. Use the homotopy fibres, which are the fibres of the Hurewicz fibration $E_p \to B$.
2. Let $S = G \cup J$ be the topologist's sine curve of @prop:mcon-sine-curve, let $y_0 \in S^2$, and let $E = (J \times S^2) \cup (G \times \{ y_0 \}) \subseteq S \times S^2$, with the first projection $p \colon E \to S$. Show that $p$ is a Hurewicz fibration over a connected base with fibres that are not homotopy equivalent.
:::

::: exercise exr:fibr-compute-so4 {level=2 compute=true}
(after Chapter 3) This exercise uses the Go package `examples/G10/fibrations` of Section 2.9.

1. Run `Table("SO", 4, 3)` and copy its rows.
2. Give $\pi_i(SO(4))$ for $i \le 3$ from the text, and say why the program prints $\pi_3(SO(4))$ as unknown.
3. In a test file of the package, fill a map `known` by `start("SO", 3, known)`. Record the solved sequence of $SO(3) \to SO(4) \to S^3$ with $N = 4$. Then set `known["pi_3(SO(4))"] = NewGroup(2)`, and solve the sequence of $SO(4) \to SO(5) \to S^4$ with $N = 4$. Which groups does the program find, and why does it leave $\pi_3(SO(5))$ unknown?
:::

::: exercise exr:fibr-loops-real-line {level=2}
Let $P S^1$ be the space of paths in $S^1$ that start at $1$, with the end point map $p \colon P S^1 \to S^1$, and let $e \colon \mathbb{R} \to S^1$ be $e(t) = e^{2 \pi i t}$. For $\gamma \in P S^1$ let $\hat{\gamma}$ be its lift with $\hat{\gamma}(0) = 0$.

1. Show that $\Lambda(\gamma) = \hat{\gamma}(1)$ is a continuous map $P S^1 \to \mathbb{R}$ with $e \circ \Lambda = p$. What does $\Lambda$ do on the fibre $\Omega S^1$?
2. Use @prop:fibr-les-natural and @ex:fibr-les-covering to show that $\deg \colon \pi_0(\Omega S^1) \to \mathbb{Z}$ is a bijection.
3. Show that $\pi_n(\Omega S^1, \gamma)$ is trivial for each $n \ge 1$ and each base point $\gamma \in \Omega S^1$.
:::

::: exercise exr:fibr-path-lifting-only {level=2}
Let $E = (I \times \{ 0 \}) \cup \{ (x, x) : x \in I \} \subseteq I \times \mathbb{R}$, and let $p(x, y) = x$.

1. Show that each path in $I$ lifts to a path in $E$ from each point over its start.
2. Let $G(s, t) = \frac12 (|2 s - 1| + t)$ on $I \times I$. Find a lift $\tilde{g}_0$ of $G(\cdot, 0)$ with $\tilde{g}_0(0) = (\frac12, 0)$ and $\tilde{g}_0(1) = (\frac12, \frac12)$. Show that no lift of $G$ starts at $\tilde{g}_0$.
3. Deduce that $p$ is not a Serre fibration, and compare its fibres with part 3 of @prop:fibr-transport.
:::

::: exercise exr:fibr-lean-path-lift {level=2 lean=true}
In Mathlib, `IsCoveringMap p` says that $p$ is a covering map, and `C(I, X)` is the type of paths $I \to X$. Prove that a covering lifts paths, and that the lift is unique once its start is fixed. The theorems `IsCoveringMap.exists_path_lifts` and `IsCoveringMap.eq_of_comp_eq` are the tools. The second one needs the fact that $I$ is connected, which Mathlib knows as an instance.

```lean
import Mathlib.Topology.Homotopy.Lifting

open unitInterval

variable {E X : Type*} [TopologicalSpace E] [TopologicalSpace X] {p : E → X}

/-- Part 1: a path in the base lifts from each point over its start. -/
example (hp : IsCoveringMap p) (γ : C(I, X)) (e : E) (h : γ 0 = p e) :
    ∃ Γ : C(I, E), p ∘ Γ = γ ∧ Γ 0 = e := by
  sorry

/-- Part 2: two lifts of the same path with the same start are equal. -/
example (hp : IsCoveringMap p) (Γ₁ Γ₂ : C(I, E)) (h : p ∘ Γ₁ = p ∘ Γ₂)
    (h0 : Γ₁ 0 = Γ₂ 0) : Γ₁ = Γ₂ := by
  sorry
```
:::

::: exercise exr:fibr-pi3-s2 {level=2}
(after Chapter 3) Section 3.5 shows that the degree $\pi_n(S^n) \to \mathbb{Z}$ is an isomorphism. Use this fact.

1. Show that $\pi_3(S^2) \cong \mathbb{Z}$, generated by the class $[\eta]$ of the Hopf map.
2. Let $a, b \ge 1$, and let $g_{a, b}$ be the map of @ex:hhgp-hopf-ab. Show that $[g_{a, b}] = a b \, [\eta]$.
3. Deduce that $g_{a, b}$ and $g_{a', b'}$ are homotopic exactly when $a b = a' b'$.
:::

::: exercise exr:fibr-stiefel-two {level=2}
The Stiefel manifold $V_2(\mathbb{R}^n)$ is the space of orthonormal pairs $(v_1, v_2)$ in $\mathbb{R}^n$.

1. Show that $(v_1, v_2) \mapsto (v_1, v_2, v_1 \times v_2)$, with the columns in this order, is a homeomorphism $V_2(\mathbb{R}^3) \to SO(3)$.
2. Identify $\mathbb{R}^4$ with $\mathbb{H}$. Show that $(q, u) \mapsto (q u, q)$ is a homeomorphism from $S^3 \times S^2$ onto $V_2(\mathbb{R}^4)$. Here $S^2$ is the sphere of unit imaginary quaternions.
3. Find $\pi_1$ and $\pi_2$ of $V_2(\mathbb{R}^3)$ and of $V_2(\mathbb{R}^4)$. Check the results against part 4 of @cor:fibr-classical-groups.
:::

::: exercise exr:fibr-hpn {level=2}
Let $n \ge 1$, and let $q \colon S^{4n+3} \to \mathbb{H}P^n$ be the Hopf bundle of part 2 of @prop:fibr-hopf-bundles.

1. Show that the fibre over $[z]$ is $z S^3 = \{ z \lambda : \lambda \in S^3 \}$, and that $\lambda \mapsto z \lambda$ is a homeomorphism $S^3 \to z S^3$.
2. Show that $\mathbb{H}P^n$ is path-connected, that $\pi_i(\mathbb{H}P^n)$ is trivial for $i \le 3$, and that $\pi_i(\mathbb{H}P^n) \cong \pi_{i-1}(S^3)$ for $4 \le i \le 4 n + 2$.
3. Deduce that $\pi_i(S^4) \cong \pi_{i-1}(S^3)$ for $2 \le i \le 6$.
:::

::: exercise exr:fibr-puppe-eta {level=2}
Let $\eta \colon S^3 \to S^2 = \mathbb{C}P^1$ be the Hopf map, with the base points $s_0 = (1, 0)$ and $\eta(s_0)$, and let $C_\eta$ be its mapping cone (@def:fibr-mapping-cone).

1. Write the first six terms of the Puppe sequence of $\eta$, with the spaces up to homeomorphism.
2. Show that $C_\eta$ is homotopy equivalent to $\mathbb{C}P^2$. Use part 2 of @prop:cw-projective and @prop:cw-quotient-contractible.
3. Use @thm:fibr-cofibre-exact with $Z = S^2$ to show that there is no based map $r \colon C_\eta \to S^2$ with $r \circ i \simeq \mathrm{id}$. Section 1.8 shows that $\eta$ is not null-homotopic.
:::

::: exercise exr:fibr-principal-action {level=3 concepts=principal-fibration}
Let $\varphi \colon X \to Y$ be a based map, and let $E_\varphi \to X$ be the principal fibration of @def:fibr-principal. For $\omega \in \Omega Y$ and $(x, \delta) \in E_\varphi$ let $\omega * (x, \delta) = (x, \omega \cdot \delta)$.

1. Show that $(\omega, e) \mapsto \omega * e$ is a continuous map $\Omega Y \times E_\varphi \to E_\varphi$ over $X$.
2. Show that $\omega' * (\omega * e)$ and $(\omega' \cdot \omega) * e$ are homotopic as maps $\Omega Y \times \Omega Y \times E_\varphi \to E_\varphi$, by a homotopy over $X$. Show the same for $c * e$ and $e$, where $c$ is the constant loop.
3. Let $e = (x, \delta)$, and let $F_x$ be the fibre over $x$. Show that $\omega \mapsto \omega * e$ is a homotopy equivalence $\Omega Y \to F_x$, with the homotopy inverse $(x, \delta') \mapsto \delta' \cdot \bar{\delta}$. So each fibre of a principal fibration is homotopy equivalent to $\Omega Y$.
:::

::: exercise exr:fibr-product-action {level=3}
Let $B$ be a space, $b_0, b_1 \in B$ and $\gamma$ a path from $b_0$ to $b_1$.

1. Let $F$ be a space. Show that the projection $B \times F \to B$ is a Hurewicz fibration, and that $\mathrm{id}_F$ is a transport along $\gamma$ under the identification of each fibre with $F$. Deduce that each element of $\pi_1(B, b_0)$ acts as the identity on $[Z, F]$ and on $H_k(F)$.
2. Let $p \colon E \to B$ and $p' \colon E' \to B$ be Hurewicz fibrations, and let $\varphi \colon E \to E'$ be a map over $B$, with the restrictions $\varphi_b$ to the fibres. Use @lem:fibr-square-lift to show that $\varphi_{b_1} \circ L_\gamma \simeq L'_\gamma \circ \varphi_{b_0}$. Deduce that the monodromy action of $p$ on $H_k$ of the fibre is trivial when $p$ is fibre homotopy equivalent to a product $B \times F \to B$.
3. Show that the covering $z \mapsto z^2$ of $S^1$ is not fibre homotopy equivalent to the projection $S^1 \times \{ 1, -1 \} \to S^1$.
:::

::: exercise exr:fibr-image {level=3}
Let $p \colon E \to B$ be a Serre fibration.

1. Show that the image $p(E)$ is a union of path components of $B$. Deduce that the image of $p_* \colon \pi_0(E) \to \pi_0(B)$ is the set of path components of $B$ that meet $p(E)$.
2. Show that $p$ is onto when $B$ is path-connected and $E$ is not empty.
3. Let $S = G \cup J$ be the topologist's sine curve. Show that the inclusions $G \to S$ and $J \to S$ are Hurewicz fibrations. Deduce that the image of a Hurewicz fibration need not be open, and need not be closed.
4. Show that $p(E)$ is open and closed when $B$ is locally path-connected.
:::

::: exercise exr:fibr-so4-cover {level=3}
Identify $\mathbb{R}^4$ with $\mathbb{H}$, and let $\Pi(p, q)$ be the map $x \mapsto p x \bar{q}$, for $p, q \in S^3$.

1. Show that $\Pi$ is a continuous homomorphism $S^3 \times S^3 \to SO(4)$ with the kernel $\{ (1, 1), (-1, -1) \}$.
2. Show that $\Pi$ is onto. Use @prop:covr-so3 for the rotations that fix $1$.
3. Show that $\Pi$ is a covering map with two sheets. Deduce that $\pi_1(SO(4)) \cong \mathbb{Z}/2$, and that $\pi_i(SO(4)) \cong \pi_i(S^3) \times \pi_i(S^3)$ for $i \ge 2$. Compare this with part 2 of @prop:fibr-pi3.
:::

::: exercise exr:fibr-pi3-so {level=3}
(after Chapter 3) This exercise shows that $\pi_3(SO(n)) \cong \mathbb{Z}$ for $n \ge 5$. Section 3.5 shows that the degree $\pi_m(S^m) \to \mathbb{Z}$ is an isomorphism. Use this fact for $m = 3$ and $m = 4$. Write $\mathbb{R}^5 = \mathbb{H} \times \mathbb{R}$ with $e_5 = (0, 1)$. Let $SO(4) \subseteq SO(5)$ be the matrices that fix $e_5$, and let $p \colon SO(5) \to S^4$ be $p(A) = A e_5$. For a unit vector $u$ let $r_u(y) = y - 2 \langle y, u \rangle u$ be the reflection.

1. Let $D = \{ v \in S^4 : v_5 \ge 0 \}$, and let $\Theta(v) = r_v \, r_{(1, 0)}$ for $v \in D$. Show that $\Theta(v) \in SO(5)$, and that $p \circ \Theta$ induces a homeomorphism $D / \partial D \to S^4$ that sends $\partial D$ to $e_5$.
2. Let $w \in S^3$. Show that $\Theta(w, 0)$ fixes $e_5$ and acts on $\mathbb{H}$ by $\phi(w) \colon x \mapsto w x w$.
3. Use @eq:fibr-boundary to show that the image of $\partial \colon \pi_4(S^4) \to \pi_3(SO(4))$ is generated by the class of $\phi$, with $S^3$ as the domain.
4. Use the homeomorphism $\Phi$ of part 2 of @prop:fibr-pi3 to find this class in $\pi_3(S^3) \times \pi_3(SO(3)) \cong \mathbb{Z}^2$.
5. Deduce that $\pi_3(SO(n)) \cong \mathbb{Z}$ for $n \ge 5$. Which multiple of a generator is the image of a generator of $\pi_3(SO(3))$?
:::
