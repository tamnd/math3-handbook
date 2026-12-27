---
title: Exercises
---

::: exercise exr:exc-disc-pair {level=1}
Let $n \ge 1$. Write the reduced long exact sequence of the pair $(D^n, S^{n-1})$, and use it to find $H_k(D^n, S^{n-1})$ for all $k$. Check the result with @prop:exc-good-pair-quotient and $D^n / S^{n-1} \cong S^n$.
:::

::: exercise exr:exc-wedge-mv {level=1}
Let $X = S^1 \vee S^1$ with the wedge point $x_0$. Let $U$ be the first circle together with an open arc of the second circle about $x_0$, and let $V$ be the second circle with an open arc of the first. Find the homotopy types of $U$, $V$ and $U \cap V$, and compute $H_n(X)$ with @thm:exc-mayer-vietoris. Compare with @eq:exc-wedge.
:::

::: exercise exr:exc-euler-sphere {level=1}
Compute the Euler characteristic $\sum_k (-1)^k b_k(S^n)$ from @thm:exc-spheres. The boundary of the $(n + 1)$-simplex is a simplicial complex whose space is homeomorphic to $S^n$. Count its simplices of each dimension, and check that the alternating sum of the counts gives the same number.
:::

::: exercise exr:exc-pair-point {level=1}
Let $A = \{ 1, -1 \} \subseteq S^1$. Use the sequence of the pair to compute $H_n(S^1, A)$ for all $n$. Then find the groups again from the quotient $S^1 / A$ and @prop:exc-good-pair-quotient.
:::

::: exercise exr:exc-lean-exact {level=1 lean=true}
Prove in Lean that the sequence $\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2$, multiplication by $2$ and then reduction mod $2$, is exact at the middle term. In Mathlib, `Function.Exact f g` says that the image of `f` is the kernel of `g`, in the form `∀ y, g y = 0 ↔ y ∈ Set.range f`.

```lean
import Mathlib.Algebra.Exact.Basic
import Mathlib.Data.ZMod.Basic

example : Function.Exact (fun n : ℤ => 2 * n) (fun n : ℤ => (n : ZMod 2)) := by
  sorry
```

The lemma `ZMod.intCast_zmod_eq_zero_iff_dvd` turns the reduction mod $2$ into divisibility.
:::

::: lean exr:exc-lean-exact
:::

::: exercise exr:exc-punctured-space {level=2}
Let $n \ge 2$, and let $X$ be $\mathbb{R}^n$ minus $k \ge 1$ points. Show that $\tilde{H}_{n-1}(X) \cong \mathbb{Z}^k$, and that the other reduced groups are $0$. (Use induction on $k$, with an open half-space that contains one of the points.) What changes for $n = 1$?
:::

::: exercise exr:exc-knot-complement {level=2}
Let $C \subseteq S^3$ be an embedded circle. Use @prop:exc-complements to find the homology of $S^3 \setminus C$. The complement of the unknot and the complement of the trefoil thus have the same homology. Show from @prop:svk-trefoil that their fundamental groups are not isomorphic, and check that both groups have the abelianization $\mathbb{Z}$, as @thm:shom-hurewicz requires.
:::

::: exercise exr:exc-four-lemma {level=2}
Take the diagram @eq:exc-five-rows with exact rows.

1. Suppose that $f_2$ and $f_4$ are onto and $f_5$ is injective. Show that $f_3$ is onto.
2. Suppose that $f_2$ and $f_4$ are injective and $f_1$ is onto. Show that $f_3$ is injective.
3. The rows $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ and $0 \to \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ have isomorphic end terms, but their middle terms are not isomorphic. Why does @prop:exc-five-lemma not apply?
:::

::: exercise exr:exc-disc-local {level=2}
Compute the local homology groups $H_k(D^n, D^n - x)$ of the closed disc for a point $x$ with $|x| < 1$ and for a point with $|x| = 1$. Conclude that a homeomorphism of $D^n$ onto itself sends $S^{n-1}$ onto $S^{n-1}$, and that $D^n$ is not homeomorphic to $\mathbb{R}^n$.
:::

::: exercise exr:exc-rp2-mv {level=2}
Write $\mathbb{R}P^2$ as the union of an open Möbius band $U$ and an open disc $V$, with $U \cap V$ an open annulus. Compute $H_n(\mathbb{R}P^2)$ with @thm:exc-mayer-vietoris, and compare with @eq:exc-two-cell.
:::

::: exercise exr:exc-subdivide-compute {level=2 compute=true}
Use the functions `Subdivide` and `Betti` of the Go package `mayervietoris`. Subdivide the boundary of a tetrahedron, the torus with $7$ vertices and the projective plane with $6$ vertices, twice each. List the numbers of simplices of each dimension and the Betti numbers at each level. Check the face counts of @alg:exc-subdivide and the Euler characteristic.
:::

::: exercise exr:exc-mv-compute {level=2 compute=true}
Use the function `Sequence` of the Go package `mayervietoris`. Split the projective plane with $6$ vertices into the star of one vertex and the closed set of the triangles that miss this vertex. Report the numbers $b_n$ of the three pieces and the ranks $\varphi_n$, and check @eq:exc-mv-ranks. Explain why the rational Betti numbers cannot see $H_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$.
:::

::: exercise exr:exc-natural {level=3}
Prove part 2 of @thm:exc-long-exact. Show first that $\beta_*$ and $\gamma_*$ commute with $i_*$ and $j_*$. Then follow an element through the construction @eq:exc-connecting in both rows, and show that the choices made in the second row do not change the class.
:::

::: exercise exr:exc-mv-from-excision {level=3}
Let $A, B \subseteq X$ have interiors that cover $X$. Prove part 1 of @thm:exc-mayer-vietoris from excision, with no small chains. Use the map from the sequence of the pair $(B, A \cap B)$ to the sequence of the pair $(X, A)$. By @thm:exc-excision every third map is an isomorphism. Show that such a map of long exact sequences gives a long exact sequence of the form of @thm:exc-mayer-vietoris.
:::

::: exercise exr:exc-brouwer-variant {level=3}
1. Let $Y \subseteq \mathbb{R}^n$ be compact, convex and with an interior point. Show that each map $Y \to Y$ has a fixed point.
2. Let $g \colon D^n \to \mathbb{R}^n$ be continuous with $g(x) = x$ for $x \in S^{n-1}$. Show that $g(x) = 0$ for some $x$.
3. Show that 2 holds when $g(x) = x$ is replaced by $g(x) \cdot x > 0$ for $x \in S^{n-1}$.
:::

::: exercise exr:exc-boundary-maps {level=3}
Let $M$ be an $n$-manifold with boundary, with the set of boundary points $\partial M$.

1. Show that $\partial M$ is closed in $M$, and that it is an $(n-1)$-manifold with no boundary points.
2. Let $f \colon M \to N$ be a homeomorphism of manifolds with boundary. Show that $f$ restricts to a homeomorphism $\partial M \to \partial N$.
3. Show that the closed annulus $S^1 \times [0, 1]$ and the closed Möbius band are not homeomorphic. Compare their boundaries.
:::

::: exercise exr:exc-brouwer-domain {level=4 source=brouwer1912}
Brouwer stated invariance of domain for manifolds. Let $M$ and $N$ be $n$-manifolds with no boundary points, and let $f \colon M \to N$ be continuous and injective.

1. Show that $f$ is open, so that it is a homeomorphism onto an open subset of $N$.
2. Let $M$ be compact and nonempty, and let $N$ be connected. Show that $f$ is onto.
3. Conclude that $S^n$ does not embed in $\mathbb{R}^n$, and that no $n$-manifold embeds in an $m$-manifold for $m < n$.
:::

::: exercise exr:exc-eilenberg-steenrod {level=4 source=eilenbergsteenrod1952}
A homology theory in the sense of Eilenberg and Steenrod gives groups $h_n(X, A)$ for each pair and homomorphisms $f_*$ for each map of pairs, functorially, with a natural map $\partial \colon h_n(X, A) \to h_{n-1}(A, \varnothing)$. The axioms are: homotopic maps of pairs induce the same maps; the sequence of each pair is exact; excision holds as in @thm:exc-excision; and $h_n(\text{point}) = 0$ for $n \ne 0$.

1. Using only the axioms, compute $h_n(D^k, S^{k-1})$ and $h_n(S^k)$ in terms of $G = h_0(\text{point})$.
2. Show that the axioms give a Mayer-Vietoris sequence for a sphere covered by two open caps. (Use @exr:exc-mv-from-excision.)
3. Let $X$ be a finite Delta complex. Show that $h_n(X^k, X^{k-1})$ is the direct sum of copies of $h_n(D^k, S^{k-1})$, one for each $k$-simplex. Follow the first step of the proof of @thm:shom-simplicial-singular, and check that it uses only the axioms.
:::
