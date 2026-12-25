---
title: Exercises
---

::: exercise exr:pou-flat-bump {level=1}
Let $g$ be the function of @eq:pou-flat. Show that $f(t) = g(t) \, g(1 - t)$ is smooth on $\mathbb{R}$ and positive exactly on $(0, 1)$. Write $f(t)$ as one exponential for $0 < t < 1$, and find the largest value of $f$.
:::

::: exercise exr:pou-line-partition {level=1}
Cover $\mathbb{R}$ by the intervals $U_k = (k - 1, k + 1)$, $k \in \mathbb{Z}$. Let $S(x) = h(2x + 1/2)$, with the step $h$ of @eq:pou-step. Show that $\psi_k(x) = S(x - k + 1/2) - S(x - k - 1/2)$ is a smooth partition of unity subordinate to this cover. Where is $\psi_k$ equal to $1$?
:::

::: exercise exr:pou-cube-map {level=1}
Let $F(z) = z^3$ on the unit circle $S^1 \subseteq \mathbb{C}$. Find all preimages of a value $w$, and show that each value is regular. What are $\deg_2 F$ and the signed count of @sec:pou-degree-mod-2? Answer the same questions for $G(z) = \bar{z}^3$.
:::

::: exercise exr:pou-height-squared {level=1}
Find the critical points and the critical values of $f(x, y, z) = z^2$ on $S^2$. Describe the level sets $f^{-1}(c)$ for $c < 0$, $c = 0$, $0 < c < 1$, $c = 1$ and $c > 1$. Which of them are smooth submanifolds?
:::

::: exercise exr:pou-graph-null {level=1}
Show that the graph of a continuous function $f \colon [0, 1] \to \mathbb{R}$ has measure zero in $\mathbb{R}^2$. Deduce that the graph of a continuous function $\mathbb{R} \to \mathbb{R}$ has measure zero.
:::

::: exercise exr:pou-proper-maps {level=2}
Which of these maps are proper: $x \mapsto x^2$ from $\mathbb{R}$ to $\mathbb{R}$; $x \mapsto e^x$ from $\mathbb{R}$ to $\mathbb{R}$; the inclusion of $S^1$ in $\mathbb{R}^2$; the projection $(x, y) \mapsto x$ from $\mathbb{R}^2$ to $\mathbb{R}$? Which of the maps to $\mathbb{R}$ are exhaustion functions?
:::

::: exercise exr:pou-homotopy-relation {level=2}
Show that being smoothly homotopic is an equivalence relation on the smooth maps $M \to N$. For transitivity, join a smooth homotopy from $F$ to $G$ and one from $G$ to $K$, after you make both stationary near the ends as in @sec:pou-transversality.
:::

::: exercise exr:pou-veronese {level=2}
Let $V \colon S^2 \to \mathbb{R}^6$ be $V(x, y, z) = (x^2, y^2, z^2, xy, xz, yz)$.

1. Show that $V(\mathbf{p}) = V(\mathbf{q})$ if and only if $\mathbf{q} = \pm \mathbf{p}$.
2. Show that $dV_{\mathbf{p}}$ is injective. Hint: $V(\mathbf{p})$ holds the entries of the matrix $\mathbf{p} \mathbf{p}^{\mathsf T}$, and $\mathbf{v} \mathbf{p}^{\mathsf T} + \mathbf{p} \mathbf{v}^{\mathsf T}$ sends $\mathbf{p}$ to $\mathbf{v}$ when $\mathbf{v} \perp \mathbf{p}$.
3. Deduce that $V$ gives a smooth embedding of $\mathbb{R}P^2$ in $\mathbb{R}^6$, with its image in a hyperplane.
:::

::: exercise exr:pou-degree-powers {level=2}
For $k \in \mathbb{Z}$, let $F_k(z) = z^k$ on $S^1$. Compute $\deg_2 F_k$ for each $k$. Show that $F_2$ is not smoothly homotopic to the identity, and that $F_3$ is not smoothly homotopic to a constant map. Why does $\deg_2$ not show that $F_3$ and the identity are not homotopic?
:::

::: exercise exr:pou-torus-curves {level=2}
On the torus $T^2 = S^1 \times S^1$ let $Z = S^1 \times \{ 1 \}$, and for $k \in \mathbb{Z}$ let $\gamma_k(t) = (e^{it}, e^{ikt})$, a map $S^1 \to T^2$ in the angle $t$. For which $k$ is $\gamma_k \pitchfork Z$? Find the number of points of $\gamma_k^{-1}(Z)$ in that case.
:::

::: exercise exr:pou-compute {level=2 compute=true}
The package `examples/G4/whitney` has the trefoil $\gamma(t) = (\sin t + 2 \sin 2t, \ \cos t - 2 \cos 2t, \ -\sin 3t)$, its unit tangent, the function `NearTangentFraction` and the function `Crossings`.

1. Run `NearTangentFraction` with the tolerances $0.1$, $0.05$ and $0.025$. The directions within the angle $\varepsilon$ of a tangent line form a band of width about $2\varepsilon$ about the two curves $\pm \gamma'/\lVert \gamma' \rVert$ of @fig:pou-whitney-projection. Use this to estimate the length $L$ of each curve.
2. Count the crossings of the projections along $200$ random directions. What is the smallest count you see? Why can no direction give $0$?
3. Use `Count` on the map `Folded` of @fig:pou-degree to find values with $1$ and with $3$ preimages.
:::

::: exercise exr:pou-lean {level=2 lean=true}
In Mathlib the smooth Urysohn lemma of @prop:pou-cutoff is `exists_contMDiffMap_zero_one_of_isClosed`. Use it to show that for disjoint closed sets $s$ and $t$ of $\mathbb{R}$ there is a smooth function that is $0$ on $s$, $1$ on $t$, and takes values in $[0, 1]$.

```lean
open Manifold Set ContDiff in
example {s t : Set ℝ} (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ f : C^∞⟮𝓘(ℝ, ℝ), ℝ; 𝓘(ℝ, ℝ), ℝ⟯, EqOn f 0 s ∧ EqOn f 1 t ∧ ∀ x, f x ∈ Icc 0 1 := by
  sorry
```
:::

::: lean exr:pou-lean
:::

::: exercise exr:pou-sard-line {level=3}
Prove Sard's theorem for a $C^1$ function $f \colon \mathbb{R} \to \mathbb{R}$ directly. Let $C$ be the set of critical points in $[0, 1]$. Given $\varepsilon > 0$, use the uniform continuity of $f'$ on $[0, 1]$ to cover $f(C)$ by intervals of total length at most $\varepsilon$.
:::

::: exercise exr:pou-algebra {level=3}
Let $p$ be a complex polynomial of degree $d \ge 1$. Through the stereographic charts of $S^2$, $p$ gives a smooth map $F \colon S^2 \to S^2$ with $F(\infty) = \infty$.

1. Show that $F$ has only finitely many critical points.
2. Show that the set of regular values of $F$ is connected, and that the number of points of $F^{-1}(y)$ is locally constant on it.
3. Deduce that $F$ is onto, so that $p$ has a root.
:::

::: exercise exr:pou-perron {level=3}
Let $K \subseteq \mathbb{R}^k$ be compact and convex, with an interior point.

1. Show that $K$ is homeomorphic to $\bar{B}^k$, by a map that is radial about an interior point. Deduce that each continuous map $K \to K$ has a fixed point.
2. Let $A$ be an $n \times n$ matrix with positive entries, and $\Delta = \{ \mathbf{x} \in \mathbb{R}^n : x_i \ge 0, \ \sum_i x_i = 1 \}$. Apply part 1 to $\mathbf{x} \mapsto A\mathbf{x} / \sum_i (A\mathbf{x})_i$ on $\Delta$, and deduce that $A$ has an eigenvector with positive entries for a positive eigenvalue.
:::

::: exercise exr:pou-intersection-mod-2 {level=3}
Let $M$ be compact, $Z \subseteq N$ a closed embedded submanifold, and $\dim M + \dim Z = \dim N$. For a smooth map $F \colon M \to N$ with $F \pitchfork Z$, let $I_2(F, Z)$ be the number of points of $F^{-1}(Z)$ modulo $2$.

1. Show that $F^{-1}(Z)$ is finite.
2. Follow the proof of @thm:pou-mod2-degree to show that $I_2(F, Z) = I_2(G, Z)$ when $F$ and $G$ are smoothly homotopic and both are transverse to $Z$.
3. Use the curves of @exr:pou-torus-curves to show that $\gamma_1$ is not smoothly homotopic to a constant map $S^1 \to T^2$.
:::

::: exercise exr:pou-sard-paper {level=4 source=sard1942}
Read Sard's paper of 1942 [@sard1942]. Which class of maps does he treat, and which smoothness does he assume for a map $\mathbb{R}^m \to \mathbb{R}^n$? State his main theorem in your own words. What does he say about maps of class $C^r$ with $r$ too small, and which example does he cite for this?
:::

::: exercise exr:pou-brouwer-paper {level=4 source=brouwer1911}
Read Brouwer's paper of 1911 on maps of manifolds [@brouwer1911]. How does he define the degree of a map, and for which maps? Which form of the fixed point theorem does he prove, and how does he use the degree for it? Compare his approximation of a continuous map with the one in the proof of @thm:pou-brouwer.
:::
