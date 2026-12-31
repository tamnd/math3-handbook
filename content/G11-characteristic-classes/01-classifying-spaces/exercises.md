---
title: Exercises
---

::: exercise exr:clsp-mobius-rp1 {level=1}
Show that the loop $g$ of @eq:clsp-mobius-loop is a homeomorphism $S^1 \to \mathbb{R}P^1$. Deduce that the tautological bundle $\gamma_1(\mathbb{R}^2)$ over $\mathbb{R}P^1$ is isomorphic to a Möbius band.
:::

::: exercise exr:clsp-hom-line {level=1}
Let $L$ be a line bundle over a space $B$. Show that $\operatorname{Hom}(L, L)$ is trivial.
:::

::: exercise exr:clsp-square-line {level=1}
Let $L$ be a real line bundle with a metric. Show that $L \otimes L$ is trivial. *Hint:* use part 2 of @prop:clsp-metric.
:::

::: exercise exr:clsp-gr24-complex {level=1}
List the Schubert cells of $\operatorname{Gr}_2(\mathbb{C}^4)$ with their dimensions, in the order $(1, 2)$, $(1, 3)$, $(2, 3)$, $(1, 4)$, $(2, 4)$, $(3, 4)$. Compare with @ex:clsp-gr24.
:::

::: exercise exr:clsp-cone {level=1}
Let $Y$ be a compact Hausdorff space, and let $CY$ be the cone $Y \times I$ with $Y \times \{ 1 \}$ collapsed to one point. Show that $CY$ is compact, Hausdorff and contractible. Deduce that each bundle over $CY$ is trivial.
:::

::: exercise exr:clsp-gr37 {level=2 compute=true}
Write a program that lists the Schubert symbols of $\operatorname{Gr}_3(\mathbb{R}^7)$, or use the package `examples/G11/schubert`. Let $c_r$ be the number of cells of dimension $r$, and let $P(t) = \sum_r c_r t^r$ be the *cell count polynomial*. Find all $c_r$, the total number of cells and $P(-1)$. Compare the numbers with @cor:clsp-cell-count.
:::

::: exercise exr:clsp-tangent-gr {level=2}
Let $\mathbb{F} = \mathbb{R}$, and view $\operatorname{Gr}_k(\mathbb{R}^N)$ as the submanifold $\mathcal{P}$ of part 1 of @prop:clsp-smooth.

(a) Let $P \in \mathcal{P}$. Show that the tangent space $T_P \mathcal{P}$ is the space of the symmetric matrices $X$ with $X = P X (I - P) + (I - P) X P$.

(b) Show that $X \mapsto X|_{P \mathbb{R}^N}$ gives an isomorphism of bundles from $T \mathcal{P}$ onto $\operatorname{Hom}(\gamma_k, \gamma_k^\perp)$, where $\gamma_k^\perp$ is the complement of $\gamma_k$ in $\varepsilon^N$.
:::

::: exercise exr:clsp-clutching-sum {level=2}
Let $f \colon S^{n-1} \to \mathrm{U}(k)$ and $g \colon S^{n-1} \to \mathrm{U}(l)$ be maps. Show that $E_f \oplus E_g \cong E_{f \oplus g}$ and that the dual bundle $E_f^*$ is isomorphic to $E_{\bar{f}}$. Which number does $E_f^*$ have over $S^2$ if $E_f$ has the number $m$?
:::

::: exercise exr:clsp-rp2-bundles {level=3}
This exercise builds infinitely many real bundles of rank $2$ over $\mathbb{R}P^2$. Let $a(x) = -x$ on $S^2$, let $\rho = \operatorname{diag}(1, -1)$, and for an even integer $m$ let $f(x) = R(m \theta)$ at the point $x = (\cos \theta, \sin \theta, 0)$ of the equator, where $R(\alpha)$ is the rotation by the angle $\alpha$.

(a) Show that $f(-x) \rho f(x) = \rho$.

(b) Show that $\tilde{a}(x, v)_\pm = (-x, \rho v)_\mp$ is a well defined map $E_f \to E_f$, linear on the fibres, with $\tilde{a} \circ \tilde{a} = \mathrm{id}$.

(c) Let $E$ be the quotient of $E_f$ by $\tilde{a}$. Show that $E$ is a bundle of rank $2$ over $\mathbb{R}P^2$ whose pullback to $S^2$ is $E_f$.

(d) Deduce with @prop:clsp-over-s2 that the bundles for $m = 0, 2, 4, \dots$ are pairwise not isomorphic.
:::

::: exercise exr:clsp-lean {level=2 lean=true}
This is the product case of @def:vbd-pullback in Lean, without the linear structure. The set `pullbackSet f` is the pullback of the product $B \times F$ by $f$. Show that it is homeomorphic to $X \times F$.

```lean
import Mathlib.Topology.Constructions
import Mathlib.Topology.Constructions.SumProd
import Mathlib.Topology.Homeomorph.Defs

def pullbackSet {X B F : Type*} (f : X → B) : Set (X × (B × F)) :=
  {p | f p.1 = p.2.1}

theorem pullback_trivial {X B F : Type*} [TopologicalSpace X] [TopologicalSpace B]
    [TopologicalSpace F] (f : X → B) (hf : Continuous f) :
    Nonempty (pullbackSet (F := F) f ≃ₜ X × F) := by
  sorry
```
:::

::: exercise exr:clsp-sphere-infinity {level=2}
Let $S^\infty = V_1(\mathbb{R}^\infty)$, and let $X$ be a CW complex. Show that $[X, S^\infty]$ has exactly one element. Deduce that a map $X \to \mathbb{R}P^\infty$ that is $q \circ h$ for a map $h \colon X \to S^\infty$ classifies a trivial line bundle. Here $q$ is the map of @prop:clsp-frames.
:::

::: exercise exr:clsp-tangent-sphere {level=2}
Let $n \geq 1$, let $\mathbf{e} = \mathbf{e}_{n+1}$, identify $\mathbb{R}^n$ with $\mathbf{e}^\perp$, and let $r_u(y) = y - 2 \langle y, u \rangle u$ be the reflection for a unit vector $u$. Use $R$ of @lem:clsp-rotation.

(a) Show that $h_+(x, v) = R(\mathbf{e}, x) v$ on $D_+$ and $h_-(x, v) = R(-\mathbf{e}, x) r_{\mathbf{e}_1} v$ on $D_-$ are frames of $TS^n$. Show that the clutching map is $f(x) = r_x r_{\mathbf{e}_1}$, a map $S^{n-1} \to SO(n)$.

(b) Show that $f \oplus 1 \colon S^{n-1} \to SO(n + 1)$ is homotopic to a constant map. Deduce with @thm:clsp-clutching that $TS^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$. This is a second proof of @ex:clsp-spheres-stable.
:::

::: exercise exr:clsp-hopf-cp {level=2}
Let $n \geq 1$, let $\mathbb{C}P^n = \operatorname{Gr}_1(\mathbb{C}^{n+1})$, and let $p \colon S^{2n+1} \to \mathbb{C}P^n$ send $z$ to the line $\mathbb{C} z$.

(a) Show that $p$ is a fibre bundle with the fibre $S^1$.

(b) Show that $\pi_i(S^1) = 0$ for $i \geq 2$.

(c) Deduce that $\pi_i(S^{2n+1}) \cong \pi_i(\mathbb{C}P^n)$ for $i \geq 3$ and that $\pi_2(\mathbb{C}P^n) \cong \mathbb{Z}$.
:::

::: exercise exr:clsp-projections {level=2}
Let $X$ be compact and Hausdorff. Let $P \colon X \to M_N(\mathbb{F})$ be continuous, with $P(x)^2 = P(x) = P(x)^*$ and $\operatorname{tr} P(x) = k$ for all $x$.

(a) Show that $E(P) = \{ (x, v) \in X \times \mathbb{F}^N : P(x) v = v \}$ is a bundle of rank $k$, and that $E(P) \oplus E(I - P) \cong \varepsilon^N$.

(b) Show that each bundle of rank $k$ over $X$ is isomorphic to $E(P)$ for some $N$ and some such $P$.
:::

::: exercise exr:clsp-dual-grassmannian {level=3}
Let $J$ be the matrix with $J \mathbf{e}_i = \mathbf{e}_{N+1-i}$. For a symbol $\sigma$ of $\operatorname{Gr}_k(\mathbb{R}^N)$, let $\sigma^*$ list the numbers $N + 1 - m$ with $m \notin \sigma$ in increasing order.

(a) Show that $P \mapsto J (I - P) J$ is a homeomorphism $\operatorname{Gr}_k(\mathbb{R}^N) \to \operatorname{Gr}_{N-k}(\mathbb{R}^N)$. On planes it sends $Q$ to $J(Q^\perp)$.

(b) Show that it maps $e(\sigma)$ onto $e(\sigma^*)$, and that $n(\sigma^*) = n(\sigma)$. *Hint:* the sum $\sum_i (\sigma_i - i)$ counts the pairs $(m, s)$ with $s \in \sigma$, $m \notin \sigma$ and $m < s$.
:::

::: exercise exr:clsp-so4 {level=3}
Identify $\mathbb{R}^4$ with the quaternions $\mathbb{H}$. Then $S^3$ is the group of the unit quaternions, which is $SU(2)$. For $p \in S^3$ let $L_p x = p x$.

(a) Show that $(p, B) \mapsto L_p (1 \oplus B)$ is a homeomorphism $S^3 \times SO(3) \to SO(4)$.

(b) Deduce $\pi_3(SO(4)) \cong \pi_3(S^3) \times \pi_3(S^3)$ with @prop:covr-so3.

(c) Show $\pi_3(S^3) \cong \mathbb{Z}$ with part 2 of @thm:oint-hopf-degree. Pass from free to based maps as after @lem:clsp-groups, and show that the degree is additive. So $\pi_3(SO(4)) \cong \mathbb{Z}^2$.
:::

::: exercise exr:clsp-rank2-low {level=3}
Let $X$ be a CW complex of dimension at most $3$, and let $E$ be a complex bundle of rank $2$ over $X$. Show that $E \cong L \oplus \varepsilon^1$ for a line bundle $L$, and that $L \cong \Lambda^2 E$. So two such bundles are isomorphic exactly if their determinant line bundles are.
:::

::: exercise exr:clsp-stiefel {level=4 source=hatcher2002}
Let $1 \leq k < N$, and let $V_k(\mathbb{R}^N)$ be the space of the orthonormal lists of $k$ vectors in $\mathbb{R}^N$.

(a) Show that $(x_1, \dots, x_k) \mapsto x_1$ is a fibre bundle $V_k(\mathbb{R}^N) \to S^{N-1}$ with the fibre $V_{k-1}(\mathbb{R}^{N-1})$. *Hint:* use $R(\mathbf{e}_1, x)$ of @lem:clsp-rotation on $S^{N-1} \setminus \{ -\mathbf{e}_1 \}$.

(b) Show that $\pi_i(V_k(\mathbb{R}^N)) = 0$ for $0 \leq i \leq N - k - 1$.

(c) Let $1 \leq k \leq N$. Show that $\pi_i(V_k(\mathbb{C}^N)) = 0$ for $0 \leq i \leq 2N - 2k$.
:::

## Talk about it

- A bundle over $X$ is a map to $\operatorname{Gr}_k$ up to homotopy. Which questions about bundles become easier in this form, and which become harder?
- Over $S^1$ there are two real line bundles, but $\mathbb{R}P^1$ has a loop for each integer. Why does the chapter need $\mathbb{R}P^\infty$ and not $\mathbb{R}P^1$?
- The chapter proves that each manifold is a base with cubes and not with a smooth tool. What would a proof with a Morse function need?

*Project.* Make a strip of paper with one half turn and one with two half turns, and draw a line across the strip at eight places. Lay each strip around a circle in the table and read off the lines as directions. How often does the direction turn when you go once round? Compare with @fig:clsp-mobius and with the loop of @eq:clsp-mobius-loop. Then cut the strip with one half turn along its middle circle. Is the result a Möbius band? Count its half turns, and compare with @exr:clsp-square-line.
