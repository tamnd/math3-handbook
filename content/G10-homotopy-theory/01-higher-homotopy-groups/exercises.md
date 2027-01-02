---
title: Exercises
---

::: exercise exr:hhgp-contractible {level=1}
Let $X$ be a contractible space, and let $x_0 \in X$.

1. Show that $\pi_n(X, x_0)$ has one element for each $n \ge 0$.
2. Let $C \subseteq \mathbb{R}^m$ be convex, and let $x_0 \in C$. For a map $f \colon (I^n, \partial I^n) \to (C, x_0)$, write a homotopy rel $\partial I^n$ from $f$ to the constant map.
3. Let $m \ge 1$ and $x_0 \in S^{m-1}$. Show that $\pi_n(\mathbb{R}^m \setminus \{ 0 \}, x_0) \cong \pi_n(S^{m-1}, x_0)$ for $n \ge 1$, and that this group has one element for $n < m - 1$.
:::

::: exercise exr:hhgp-retract {level=1}
Let $A \subseteq X$, let $r \colon X \to A$ be a retraction, let $i \colon A \to X$ be the inclusion, and let $x_0 \in A$ and $n \ge 1$.

1. Show that $i_* \colon \pi_n(A, x_0) \to \pi_n(X, x_0)$ is injective and that $r_*$ is onto.
2. Let $n \ge 2$. Show that $\pi_n(X, x_0) \cong \pi_n(A, x_0) \oplus \ker r_*$.
3. Use part 1 to show that $S^m$ is not a retract of $D^{m+1}$ for $m \ge 1$.
:::

::: exercise exr:hhgp-sphere-classes {level=1}
Let $n \ge 1$, let $g \colon (S^n, s_0) \to (X, x_0)$ be a based map, and let $[g] = [g \circ \varphi_n]$ be its class in $\pi_n(X, x_0)$, as in @lem:hhgp-cube-sphere.

1. Show that $[g] = 0$ exactly when $g$ extends to a map $D^{n+1} \to X$.
2. Let $\rho(y_1, y_2, y_3, \ldots, y_{n+1}) = (y_1, -y_2, y_3, \ldots, y_{n+1})$ on $S^n$. Show that $\rho(\varphi_n(s)) = \varphi_n(1 - s_1, s_2, \ldots, s_n)$, and deduce that $-[g] = [g \circ \rho]$.
3. Find the degree of $-\iota_n$ in two ways.
:::

::: exercise exr:hhgp-disc-sequence {level=1}
Let $n \ge 1$, and let $x_0 \in S^{n-1}$. Use @thm:hhgp-pair-sequence for the pair $(D^n, S^{n-1})$.

1. Show that $\partial \colon \pi_i(D^n, S^{n-1}, x_0) \to \pi_{i-1}(S^{n-1}, x_0)$ is an isomorphism for $i \ge 2$.
2. Show that the pair $(D^n, S^{n-1})$ is $(n - 1)$-connected, but not $n$-connected.
3. For $n = 1$ and $x_0 = 1$, show that $\pi_1(D^1, S^0, 1)$ has two elements.
:::

::: exercise exr:hhgp-wedge-summand {level=1}
Let $X$ and $Y$ be spaces with points $x_0$ and $y_0$, and let $X \vee Y = X \times \{ y_0 \} \cup \{ x_0 \} \times Y$ as in @def:hhgp-smash, with the base point $(x_0, y_0)$. Let $i_X(x) = (x, y_0)$ and $i_Y(y) = (x_0, y)$, and let $r_X$ and $r_Y$ be the two projections, restricted to $X \vee Y$. Let $n \ge 2$.

1. Show that $\Phi(a, b) = i_{X*} a + i_{Y*} b$ is an injective homomorphism $\pi_n(X) \oplus \pi_n(Y) \to \pi_n(X \vee Y)$, and that its image is a direct summand.
2. Why does the proof fail for $n = 1$? Find $\pi_1(S^1 \vee S^1)$ and the image of $\Phi$ there.
:::

::: exercise exr:hhgp-compute-link {level=2 compute=true}
Let $g(z, w) = [z^2 : w^3]$ on $S^3$.

1. Show that the fibre of $g$ over $[c : 1]$, for $c \ne 0$, is one closed curve on a torus $|z| = r$, $|w| = s$. Show that on it $z$ goes $3$ times round and $w$ goes $2$ times round.
2. Use the function `FibreLink` of `examples/G10/degrees` to find the linking number of the fibres over $[i : 1]$ and $[-2 : 1]$, with $1000$ vertices on each curve. Compare it with $H(g)$ from @ex:hhgp-hopf-ab.
:::

::: exercise exr:hhgp-relative-action {level=2}
Let $n \ge 2$, let $x_0 \in A \subseteq X$, and let $\gamma$ be a loop in $A$ at $x_0$. Let $c = (\frac12, \ldots, \frac12, 0)$, write $s = (s', s_n)$ and $c = (c', 0)$, and put $m(s) = \max(2 \| s' - c' \|_\infty, s_n)$. For a map of triples $f$ let $\gamma f(s) = f(c' + 2(s' - c'), 2 s_n)$ where $m(s) \le \frac12$, and $\gamma f(s) = \gamma(2 - 2 m(s))$ where $m(s) \ge \frac12$.

1. Show that $\gamma f$ is a map of triples, and that $\gamma \cdot [f] = [\gamma f]$ is a well defined action of $\pi_1(A, x_0)$ on $\pi_n(X, A, x_0)$ by automorphisms.
2. Show that $\partial(\gamma \cdot a) = \gamma \cdot \partial a$ for $a \in \pi_n(X, A, x_0)$, and that $j_*(i_*\gamma \cdot b) = \gamma \cdot j_* b$ for $b \in \pi_n(X, x_0)$.
:::

::: exercise exr:hhgp-relative-pi1 {level=2}
Let $A \subseteq X$ be path-connected, and let $x_0 \in A$. Let $K = i_* \pi_1(A, x_0) \subseteq \pi_1(X, x_0)$.

1. Show that $j_* \colon \pi_1(X, x_0) \to \pi_1(X, A, x_0)$ is onto, and that $j_*[\gamma] = j_*[\gamma']$ exactly when $[\gamma] \in K [\gamma']$. So $\pi_1(X, A, x_0)$ is the set of cosets $K \backslash \pi_1(X, x_0)$.
2. Let $X = S^1 \vee S^1$ and let $A$ be the first circle. Show that no group law on $\pi_1(X, A, x_0)$ makes $j_*$ a homomorphism.
:::

::: exercise exr:hhgp-group-abelian {level=2}
Let $G$ be a topological group with unit $e$. Do not assume that $G$ is path-connected.

1. Let $\gamma$ be a loop at $e$ and $f \colon (I^n, \partial I^n) \to (G, e)$. Use @lem:hhgp-track with $F(s, t) = \gamma(1 - t) f(s)$ to show that $\gamma \cdot [f] = [f]$.
2. Show that $\pi_n(G, e) \cong \pi_n(G, g)$ for each $g \in G$ and $n \ge 1$.
3. Show that the path component $G_0$ of $e$ is a normal subgroup, and that $\pi_0(G)$ is the group $G / G_0$.
:::

::: exercise exr:hhgp-lean-product {level=2 lean=true}
In Mathlib, `π_ n X x` is `HomotopyGroup.Pi n X x`, the quotient of the cube maps `Ω^ (Fin n) X x` by homotopy rel the boundary. Build the bijection of @prop:hhgp-product for two factors. The theorem `ContinuousMap.HomotopicRel.comp_continuousMap` composes a homotopy with a map, and `ContinuousMap.HomotopyRel.prod` pairs two homotopies.

```lean
import Mathlib.Topology.Homotopy.HomotopyGroup
import Mathlib.Topology.Homotopy.Product

open scoped Topology Topology.Homotopy

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {x : X} {y : Y}

example (n : ℕ) : Nonempty (π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y) := by
  sorry
```
:::

::: exercise exr:hhgp-wedge-action {level=2}
(after Chapter 3) Let $X = S^1 \vee S^2$, let $\gamma$ generate $\pi_1(X)$ as in @ex:hhgp-wedge-pi2, and let $\iota \in \pi_2(X)$ be the class of the inclusion of $S^2$. Section 3.5 shows that $\pi_n$ of a wedge of $n$-spheres, for $n \ge 2$, is free abelian on the classes of the inclusions. Use this fact.

1. Show that $D \circ (p_*)^{-1}$ is an isomorphism. So each element of $\pi_2(X)$ is $\sum_k a_k \, \gamma^k \cdot \iota$ for unique integers $a_k$, almost all $0$.
2. Show that $\gamma^k \cdot a = a$ with $a \ne 0$ implies $k = 0$. Deduce again that $X$ is not abelian.
3. Show that the proof works for $S^1 \vee S^n$ with $n \ge 2$.
:::

::: exercise exr:hhgp-whitehead-action {level=2}
(after Chapter 3) Let $n \ge 2$. Show that there is a sign $d = \pm 1$, which depends only on $n$, such that
$$ [\alpha, \beta] = d \, (\beta - \alpha^{-1} \cdot \beta) $$
for each space $X$, each $\alpha \in \pi_1(X, x_0)$ and each $\beta \in \pi_n(X, x_0)$. Deduce that $[\alpha^{-1}, \beta] = d \, (\beta - \alpha \cdot \beta)$. Use @exr:hhgp-wedge-action for $S^1 \vee S^n$. For $n = 1$, write the right side as $(\alpha^{-1} \cdot \beta)^{-1} \beta$, and compare it with the commutator of Section 1.8.
:::

::: exercise exr:hhgp-whitehead-h-space {level=2}
Let $(X, x_0, \mu)$ be an H-space, and let $k, l \ge 1$. Show that $[\alpha, \beta] = 0$ for all $\alpha \in \pi_k(X, x_0)$ and $\beta \in \pi_l(X, x_0)$. Use the map $G(a, b) = \mu(f(a), g(b))$ on $I^{k+l}$.
:::

::: exercise exr:hhgp-wedge-s2 {level=3}
Let $i_1, i_2 \colon S^2 \to S^2 \vee S^2$ be the two inclusions, let $r_1, r_2 \colon S^2 \vee S^2 \to S^2$ collapse the other sphere, and let $\nabla$ be the identity on each sphere. Let $w = [i_{1*} \iota_2, i_{2*} \iota_2]$.

1. Show that $\Lambda(a) = (H(r_{1*} a), H(r_{2*} a), H(\nabla_* a))$ is a homomorphism $\pi_3(S^2 \vee S^2) \to \mathbb{Z}^3$.
2. Find $\Lambda$ on $i_{1*}[\eta]$, $i_{2*}[\eta]$ and $w$.
3. Deduce that these three classes are a basis of a subgroup of $\pi_3(S^2 \vee S^2)$ isomorphic to $\mathbb{Z}^3$.
:::

::: exercise exr:hhgp-moore-loops {level=3}
Let $x_0 \in X$. Let $\Omega' X$ be the set of pairs $(\gamma, r)$ with $r \ge 0$ and $\gamma \colon [0, \infty) \to X$ a map with $\gamma(0) = x_0$ and $\gamma(t) = x_0$ for $t \ge r$. Give it the topology of a subspace of $C([0, \infty), X) \times [0, \infty)$. Let $(\gamma, r) * (\delta, s) = (\varepsilon, r + s)$, where $\varepsilon(t) = \gamma(t)$ for $t \le r$ and $\varepsilon(t) = \delta(t - r)$ for $t \ge r$.

1. Show that $*$ is continuous and strictly associative, with the strict unit $(c, 0)$.
2. Show that $\Omega X$ and $\Omega' X$ are homotopy equivalent.
:::

::: exercise exr:hhgp-whitehead-odd {level=3}
1. Show that $S^1$, $S^3$ and $S^7$, with the base point $s_0$, are H-spaces. For $S^7$ use the octonions of [@hatcher2002, Example 4.47], with the product $(a_1, a_2)(b_1, b_2) = (a_1 b_1 - \bar{b}_2 a_2, a_2 \bar{b}_1 + b_2 a_1)$ on $\mathbb{H} \times \mathbb{H}$ and the fact $|z w| = |z| |w|$ stated there.
2. Deduce that $[\iota_n, \iota_n] = 0$ for $n = 1, 3, 7$.
3. Show that $S^n$ is not an H-space for even $n \ge 2$.
:::

::: exercise exr:hhgp-wedge-orbits {level=3}
(after Chapter 3) Let $n \ge 2$ and $X = S^1 \vee S^n$. Use @exr:hhgp-wedge-action.

1. Find the orbits of $\pi_1(X)$ on $\pi_n(X) \cong \mathbb{Z}[t, t^{-1}]$.
2. Use @prop:hhgp-free-classes to show that $[S^n, X]$ is in bijection with the set made of $0$ and the polynomials $q \in \mathbb{Z}[t]$ with $q(0) \ne 0$.
:::
