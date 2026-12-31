---
title: Exercises
---

::: exercise exr:covd-finite {level=1}
Let $X$ be a nonempty finite $T_1$ space. Show that $\dim X = 0$. Then let $S = \{ 0, 1 \}$ with the open sets $\varnothing$, $\{ 1 \}$ and $S$, the Sierpiński space. Show that each open cover of $S$ has an open refinement of order $0$, although $S$ is connected. Which condition of @def:covd-dim does $S$ fail?
:::

::: exercise exr:covd-discrete {level=1}
Show that each nonempty discrete space has dimension $0$. Then show that a nonempty compact Hausdorff space with a base of clopen sets has dimension $0$.
:::

::: exercise exr:covd-circle {level=1}
Let $S^1 = \{ (u, v) \in \mathbb{R}^2 : u^2 + v^2 = 1 \}$. Show that $\dim S^1 = 1$. Use two closed half circles.
:::

::: exercise exr:covd-invariance {level=1}
Let $h \colon X \to Y$ be a homeomorphism of normal spaces. Show that $\dim X = \dim Y$. Then let $\mathbb{R}_d$ be the set $\mathbb{R}$ with the discrete topology. Show that the identity map $\mathbb{R}_d \to \mathbb{R}$ is a continuous bijection, and compare the dimensions of the two spaces.
:::

::: exercise exr:covd-rationals {level=2}
Show that $\dim \mathbb{Q} = 0$ and $\dim (\mathbb{R} \setminus \mathbb{Q}) = 0$, with the topologies from $\mathbb{R}$. For a point $z$ choose an interval around $z$ whose ends lie outside the subspace.
:::

::: exercise exr:covd-finite-union {level=2}
Let $X$ be a normal space and $X = F_1 \cup \dots \cup F_r$ with each $F_j$ closed. Show that $\dim X = \max_j \dim F_j$. Show by an example that the equality fails when the sets $F_j$ are not closed.
:::

::: exercise exr:covd-zero-dim {level=2}
Let $X$ be a nonempty normal space. Show that $\dim X = 0$ exactly when for each pair of disjoint closed sets $A$ and $B$ there is a clopen set $C$ with $A \subseteq C$ and $C \cap B = \varnothing$.
:::

::: exercise exr:covd-graph {level=2}
Let $K$ be a simplicial complex whose simplices have at most two vertices, with at least one edge, in which each vertex lies on finitely many edges. Give $\lvert K \rvert$ the metric topology of @def:pcpt-space. Show that the closed simplices form a locally finite closed cover of $\lvert K \rvert$, and that $\dim \lvert K \rvert = 1$.
:::

::: exercise exr:covd-open-stars {level=2}
Let $K$ be a finite simplicial complex.

1. Show that the order of the cover of $\lvert K \rvert$ by the open stars $\operatorname{St} v$ of the vertices is one less than the largest number of vertices of a simplex.
2. Let $\mathcal{U}$ be a finite open cover of a normal space $X$ by nonempty sets, of order $n$, and let $\varphi \colon X \to \lvert N(\mathcal{U}) \rvert$ be a canonical map. Show that the sets $\varphi^{-1}(\operatorname{St} s)$ form an open refinement of $\mathcal{U}$ of order at most $n$.
:::

::: exercise exr:covd-open-union {level=2}
Let $X$ be a normal space and $X = G_1 \cup \dots \cup G_r$ with each $G_j$ open. Suppose that each $G_j$ is normal as a subspace and $\dim G_j \le n$. Show that $\dim X \le n$. Start with a closed shrinking of the cover $(G_j)$.
:::

::: exercise exr:covd-grid-compute {level=2 compute=true}
The package examples/G27/covers builds covers of the cube $[0, m]^n$. `Grid(n, m)` is the cover by the open cubes $\prod_i (k_i - 1, k_i + 1)$ with $k \in \{ 0, \dots, m \}^n$, cut to $[0, m]^n$. `Bricks(n, m)` is a cover by closed bricks laid in shifted layers, as in Section 4.1. Use `Order` to find the orders of both covers for $n = 1, 2, 3, 4$ and $m = 3$. Explain the order of the grid cover by hand, and explain the order of the brick cover for $n = 2$.
:::

::: exercise exr:covd-epsilon-compacta {level=2}
Let $X$ be a compactum and $n \ge 0$. Suppose that for each $\varepsilon > 0$ there is an ε-map of $X$ into a compactum $Y_\varepsilon$ with $\dim Y_\varepsilon \le n$. Show that $\dim X \le n$.
:::

::: exercise exr:covd-product-polyhedra {level=3}
Let $K$ and $L$ be finite simplicial complexes whose simplices have at most $n + 1$ and at most $m + 1$ vertices.

1. Show that $\dim (\lvert K \rvert \times \lvert L \rvert) \le n + m$.
2. Let $X$ and $Y$ be compacta, and let $f \colon X \to \lvert K \rvert$ and $g \colon Y \to \lvert L \rvert$ be ε-maps. Give $X \times Y$ the distance $\max(d_X, d_Y)$. Show that $f \times g$ is an ε-map.
3. Deduce @prop:covd-product for compacta from part 1, @thm:covd-epsilon-maps and @exr:covd-epsilon-compacta. Which result of this chapter does part 1 still need?
:::

::: exercise exr:covd-sorgenfrey {level=3}
Let $\mathbb{R}_{\ell}$ be the Sorgenfrey line, with the base of the intervals $[a, b)$.

1. Show from @def:covd-dim that $\dim \mathbb{R}_{\ell} = 0$. Use that $\mathbb{R}_{\ell}$ is a Lindelöf space (@prop:sax-sorgenfrey) and that each interval $[a, b)$ is clopen.
2. Let $Z \subseteq \mathbb{R}_{\ell}$ be nonempty. Show that each cover of $Z$ by sets $[x, b_x) \cap Z$, one for each $x \in Z$, has a countable subcover. Deduce that $Z$ is normal and $\dim Z = 0$.
:::

::: exercise exr:covd-ostrand {level=4 source=engelking1978}
Let $X$ be a normal space and $n \ge 0$. Show that $\dim X \le n$ exactly when for each finite open cover $(U_1, \dots, U_k)$ there are $n + 1$ families $(V_{i, s})_{s = 1, \dots, k}$ of open sets, $i = 1, \dots, n + 1$, with three properties. Each family consists of pairwise disjoint sets, $V_{i, s} \subseteq U_s$, and all the sets $V_{i, s}$ together cover $X$. This is Ostrand's theorem (@rem:covd-ostrand) for finite covers. Start from a partition of unity $(\varphi_t)$ dominated by a refinement of order at most $n$, and compare the values $\varphi_t(x)$.
:::

::: exercise exr:covd-order-lean {level=2 lean=true}
Prove in Lean the statement of @def:covd-order for a finite index set: each point lies in at most $n + 1$ members exactly when each $n + 2$ members have empty intersection.

```lean
import Mathlib

open Classical in
theorem covd_order_iff {ι X : Type*} [Fintype ι] (U : ι → Set X) (n : ℕ) :
    (∀ x, (Finset.univ.filter (fun i => x ∈ U i)).card ≤ n + 1) ↔
      ∀ s : Finset ι, s.card = n + 2 → (⋂ i ∈ s, U i) = ∅ := by
  sorry
```

For one direction compare cardinalities with `Finset.card_le_card`. For the other, take a subset of the right size with `Finset.exists_subset_card_eq`.
:::

## Talk about it

- The definition of $\dim$ asks for refinements of all finite open covers, and not for one good cover. Explain to a friend why one cover of order $0$ says nothing, using the cover $\{ X \}$.
- The proof of @thm:covd-spheres pushes a map off a point. Where does it use that the affine subspaces have dimension at most $n$, and what goes wrong for a map onto a disc?
- A product of two covers of order $1$ has order $3$ (@fig:covd-product). Why does the proof of @prop:covd-product still give $2$?
- *Teach it.* Draw a wall of bricks in three colours on a board, so that bricks of one colour do not touch. Explain how the colours prove Ostrand's theorem for this cover.
- Project: Extend examples/G27/covers to the brick covers of the torus $(\mathbb{R} / m \mathbb{Z})^2$, and find for which $m$ the shifted rows close up.
