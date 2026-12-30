---
title: Exercises
---

::: exercise exr:pcpt-closed-subset {level=1}
Let $X$ be paracompact and $F \subseteq X$ closed. Show that $F$ is paracompact. Then show that the open subset $[0, \omega_1)$ of the compact space $[0, \omega_1]$ is not paracompact.
:::

::: exercise exr:pcpt-discrete-family {level=1}
Show that a discrete family is locally finite, and that a locally finite family is point-finite. Show that the intervals $(\tfrac{1}{n+1}, \tfrac1n)$ with $n \ge 1$ form a point-finite family in $\mathbb{R}$ that is not locally finite.
:::

::: exercise exr:pcpt-two-sets {level=1}
Let $\mathcal{U} = \{ U, V \}$ be an open cover of $X$ by nonempty sets with $U \cap V \neq \emptyset$, and let $(\varphi_U, \varphi_V)$ be a partition of unity dominated by it. Describe $N(\mathcal{U})$. Identify $|N(\mathcal{U})|$ with $[0, 1]$ by $t \mapsto t_V$, and show that the canonical map becomes $\varphi_V$. What changes when $U \cap V = \emptyset$?
:::

::: exercise exr:pcpt-bary-interval {level=1}
On $[0, 1]$ let $\mathcal{U} = \{ [0, \tfrac12), (\tfrac14, \tfrac34), (\tfrac12, 1] \}$, and let $\mathcal{V}$ be the cover by the sets $(\tfrac{j-1}{8}, \tfrac{j+1}{8}) \cap [0, 1]$ for $j = 0, \ldots, 8$. Show that $\mathcal{V}$ is a barycentric refinement of $\mathcal{U}$ and not a star refinement. Find an open star refinement of $\mathcal{U}$.
:::

::: exercise exr:pcpt-sigma-compact {level=2}
Let $X$ be a locally compact Hausdorff space that is a union of countably many compact sets. Show that each open cover of $X$ has a locally finite open refinement whose members have compact closures. Use compact sets $K_1 \subseteq K_2 \subseteq \cdots$ with union $X$ and $K_n$ in the interior of $K_{n+1}$.
:::

::: exercise exr:pcpt-sorgenfrey-disjoint {level=2}
Show that each open cover of the Sorgenfrey line $\mathbb{R}_{\ell}$ has a refinement by pairwise disjoint open sets. Refine by intervals $[a, b)$, use that $\mathbb{R}_{\ell}$ is Lindelöf (@prop:sax-sorgenfrey), and note that $[a, b)$ is closed. Deduce again that $\mathbb{R}_{\ell}$ is paracompact.
:::

::: exercise exr:pcpt-star-of-star {level=2}
Let $\mathcal{W}$ be a star refinement of $\mathcal{V}$, and $\mathcal{V}$ a star refinement of $\mathcal{U}$. Show that for each $W \in \mathcal{W}$ the set $\operatorname{St}(\operatorname{St}(W, \mathcal{W}), \mathcal{W})$ lies in a member of $\mathcal{U}$.
:::

::: exercise exr:pcpt-star-finite {level=2}
A cover is star-finite when each member meets only finitely many members. Show that in the nerve of a star-finite cover each vertex lies in only finitely many simplices. Then show that the cover of the discrete space $\mathbb{N}$ by $\mathbb{N}$ and the sets $\{ n \}$ is locally finite, while the vertex $\mathbb{N}$ of its nerve lies in infinitely many edges.
:::

::: exercise exr:pcpt-two-partitions {level=2}
Let $(\varphi_s)$ and $(\psi_s)$ be two partitions of unity dominated by the same open cover $\mathcal{U} = (U_s)_{s \in S}$ by nonempty sets, with canonical maps $\varphi$ and $\psi$. Show that $H(x, \lambda) = (1 - \lambda) \varphi(x) + \lambda \psi(x)$ is a continuous map $X \times [0, 1] \to |N(\mathcal{U})|_w$. Apply @thm:pcpt-nerve-map to a cover of $X \times [0, 1]$. So the canonical map is unique up to homotopy.
:::

::: exercise exr:pcpt-sigma-compact-regular {level=2}
Show that a union of countably many compact subspaces is Lindelöf. Deduce that such a space is paracompact when it is regular. Give an example that is not locally compact.
:::

::: exercise exr:pcpt-selection-line {level=2}
Let $X$ be paracompact and Hausdorff, and let $a, b \colon X \to \mathbb{R}$ with $a \le b$, $a$ upper semicontinuous and $b$ lower semicontinuous.

1. Show that $\Phi(x) = [a(x), b(x)]$ is lower semicontinuous in the sense of Section 2.8.
2. Let $\varepsilon > 0$. Use a partition of unity to find a continuous $f$ with $a - \varepsilon < f < b + \varepsilon$.
3. Apply step 2 with $\varepsilon = 2^{-n-1}$ to $\Phi_n(x) = [\max(a, f_n - 2^{-n}), \min(b, f_n + 2^{-n})]$ to find $f_{n+1}$, and show that the $f_n$ converge uniformly to a continuous $f$ with $a \le f \le b$.
:::

::: exercise exr:pcpt-torus-nerve {level=2 compute=true}
Cover the torus $(\mathbb{R} / 4 \mathbb{Z})^2$ by the $16$ open squares $(i, i + 2) \times (j, j + 2)$. Use `TorusSquares`, `Nerve`, `FVector` and `Homology` of examples/G27/nerves to find the numbers of simplices of the nerve and its homology over $\mathbb{Z}$. Explain the numbers by hand, and compare the homology with the nerve theorem of Section 2.9.
:::

::: exercise exr:pcpt-collectionwise {level=3}
A $T_1$ space is *collectionwise normal* when for each discrete family $(F_s)_{s \in S}$ of closed sets there are pairwise disjoint open sets $U_s \supseteq F_s$. Show that each paracompact Hausdorff space is collectionwise normal.
:::

::: exercise exr:pcpt-long-line {level=3}
Let $L$ be the long line of @prop:metz-long-line. Check first that each increasing sequence in $L$ converges to its least upper bound in $L$.

1. Let $f \colon L \to \mathbb{R}$ be continuous. Show that $f$ is constant on a set $\{ p : p \ge q \}$.
2. Let $g$ be a continuous map of $L$ into a metric space $M$. Show that $g$ is constant on a set $\{ p : p \ge q \}$. So $L$ has no injective continuous map into a metric space.
:::

::: exercise exr:pcpt-dowker {level=4 source=dowker1951}
A space is *countably paracompact* when each countable open cover has a locally finite open refinement. Show that if $X \times [0, 1]$ is normal, then $X$ is normal and countably paracompact. First find, for closed sets $F_1 \supseteq F_2 \supseteq \cdots$ of $X$ with empty intersection, open sets $G_n \supseteq F_n$ with $\bigcap_n \overline{G_n} = \emptyset$.
:::

::: exercise exr:pcpt-closed-lean {level=2 lean=true}
Prove in Lean that a closed subset of a paracompact space is paracompact.

```lean
import Mathlib

example {X : Type*} [TopologicalSpace X] [ParacompactSpace X] (s : Set X)
    (hs : IsClosed s) : ParacompactSpace s := by
  sorry
```

The inclusion of a closed set is a closed embedding. Look for a lemma that moves `ParacompactSpace` along a closed embedding.
:::

## Talk about it

- Compactness asks for a finite subcover, and paracompactness for a locally finite refinement. Explain to a friend why the second does not ask for a subcover, using the cover of $\mathbb{R}$ by the intervals $(-n, n)$.
- The proof of @thm:pcpt-stone-star picks the index $\alpha(x)$ by looking at all levels $m$. What goes wrong if you take the least $\alpha$ with $x \in U_\alpha$?
- A paracompact Hausdorff space and a compact space have a paracompact product, and two copies of $\mathbb{R}_{\ell}$ do not. Which step of @thm:pcpt-product-compact breaks for $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$?
- *Teach it.* Draw the cover of $[0, 3]$ of @ex:pcpt-interval-canonical and the graph of its partition of unity on a board. Then trace the canonical map along the path of edges, and show where it rests.
- Project: Extend examples/G27/nerves to covers of the sphere by caps, and find the smallest cover by caps whose nerve has the homology of the sphere.
