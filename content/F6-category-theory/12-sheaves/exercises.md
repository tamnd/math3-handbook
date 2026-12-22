---
title: Exercises
---

::: exercise exr:shv-continuous-presheaf {level=1}
Show that the continuous functions form a presheaf of rings $C$ on $\mathbb{R}$, with ring homomorphisms as restriction maps. Show that the restriction $C(\mathbb{R}) \to C((0, 1))$ is neither injective nor onto.
:::

::: exercise exr:shv-two-components {level=1}
Let $X = (0, 1) \cup (2, 3)$ and let $P$ be the constant presheaf on $X$ with the value $\{0, 1\}$. For the cover of $X$ by its two intervals, count the compatible families and the elements of $P(X)$. How many elements does $P^{\#}(X)$ have?
:::

::: exercise exr:shv-constant-stalks {level=1}
Show that each stalk of the constant sheaf $\underline{A}$ is $A$, and that two locally constant functions have the same germ at $x$ exactly when they take the same value at $x$.
:::

::: exercise exr:shv-section-restriction {level=1}
Let $E \subseteq X$ be a subspace and $p \colon E \to X$ its inclusion. Show that $\Gamma(U, p)$ is a point when $U \subseteq E$ and empty otherwise, and give the restriction maps. Show that the stalk at $x$ is a point when $x$ is an interior point of $E$, and empty otherwise.
:::

::: exercise exr:shv-indiscrete {level=2}
Let $X$ carry the topology with the open sets $\varnothing$ and $X$ only. Show that $F \mapsto F(X)$ is an equivalence from $\mathsf{Sh}(X)$ to $\mathsf{Set}$, and compute the stalks of a sheaf.
:::

::: exercise exr:shv-sierpinski-morphisms {level=2}
Prove @prop:shv-sierpinski. Show that a morphism of sheaves on the Sierpiński space is a commutative square, and count by hand the $8$ sheaves on $S$ whose sets have $1$ or $2$ elements.
:::

::: exercise exr:shv-locally-bounded {level=2}
Let $B'(U)$ be the set of all bounded functions $U \to \mathbb{R}$, continuous or not. Show that the locally bounded functions, bounded on an open set around each point, form a sheaf, and that it is the sheafification of $B'$. Give a section over $(0, 1)$ that is not in $B'((0, 1))$.
:::

::: exercise exr:shv-skyscraper-image {level=2}
Let $i \colon \{x\} \to X$ be the inclusion of a point. Show that $i_\ast A \cong x_\ast A$. For the presheaf $O$ of open subsets on the span space and $|A| = 2$, count the morphisms $O \to a_\ast A$ with @thm:shv-image-adjunction.
:::

::: exercise exr:shv-germ-units {level=2}
The stalk $C_x$ of the sheaf of continuous functions on $\mathbb{R}$ is a ring. Show that the germ of $f$ is a unit exactly when $f(x) \ne 0$. Deduce that the germs with $f(x) = 0$ form the only maximal ideal of $C_x$.
:::

::: exercise exr:shv-equalizer-ab {level=3}
Let $F$ be a presheaf of abelian groups. Show that $F$ is a sheaf exactly when, for each cover of each open set $U$, the sequence $0 \to F(U) \to \prod F(U_i) \to \prod F(U_i \cap U_j)$ is exact, with the maps $e$ and $p - q$ of @eq:shv-equalizer.
:::

::: exercise exr:shv-separated {level=3}
Show that a presheaf $F$ satisfies the locality condition of @def:shv-sheaf exactly when each map $\eta_U \colon F(U) \to F^{\#}(U)$ is injective.
:::

::: exercise exr:shv-double-cover {level=3}
Let $p \colon S^1 \to S^1$ be the map $z \mapsto z^2$ of the unit circle in $\mathbb{C}$. Show that $p$ is a local homeomorphism, and that its sheaf of sections has $2$ elements over each open arc $A \ne S^1$ and none over $S^1$. Deduce that it is locally constant and not constant.
:::

::: exercise exr:shv-polynomial {level=3}
Let $\mathrm{Pol}(U)$ be the set of the functions on an open set $U \subseteq \mathbb{R}$ that are restrictions of polynomials. Show that $\mathrm{Pol}$ is a presheaf that satisfies locality, and that its sheafification is the sheaf of the functions that are polynomial near each point. Show that the two agree on each open interval and differ on $(0, 1) \cup (2, 3)$.
:::

::: exercise exr:shv-images-compose {level=3}
Let $f \colon X \to Y$ and $g \colon Y \to Z$ be continuous. Prove that $(g \circ f)_\ast = g_\ast \circ f_\ast$ and $(g \circ f)^{-1} \cong f^{-1} \circ g^{-1}$. For the inclusion $j$ of an open set $U$, show that $j^{-1} j_\ast F \cong F$.
:::

::: exercise exr:shv-leray {level=4 source=leray1946}
Leray's first sheaves assigned modules to the closed sets of a space. For a closed set $K \subseteq \mathbb{R}$, show that each continuous function on $K$ extends to $\mathbb{R}$, by linear interpolation on the bounded gaps. Show that the map from $\operatorname{colim}_{U \supseteq K} C(U)$ to $C(K)$ is onto, and that it is not injective for $K = \{0\}$.
:::

::: exercise exr:shv-godement {level=4 source=godement1958}
Godement's book builds the sheaf cohomology that measures the failure of gluing in @prop:shv-exponential. Let $Q$ be the presheaf cokernel of $\exp$ there. Show that $Q(D) = 0$ for each open disk $D \subseteq \mathbb{C} \setminus \{0\}$. For $g \in C(X, \mathbb{C}^\times)$, lift $t \mapsto g(e^{it})$ along $\exp$ to a continuous $L$ on $[0, 2 \pi]$, and show that $g \mapsto (L(2 \pi) - L(0)) / (2 \pi i)$ gives an isomorphism $Q(X) \cong \mathbb{Z}$.
:::

::: exercise exr:shv-compute {level=2 compute=true}
With the package `sheaf`, list the presheaves on the span space whose sets have $1$ or $2$ elements, and check that $26$ of the $904$ are sheaves. Explain the number $26$ with @ex:shv-span. Repeat for the Sierpiński space, with $36$ presheaves and $8$ sheaves, and for a topology on $3$ points of your choice.
:::

::: exercise exr:shv-lean {level=2 lean=true}
In Mathlib, a sheaf of types on a space `X` is a `TopCat.Sheaf (Type) X`, and `Opens.leSupr U i` is the inclusion of `U i` into the union. Prove the locality condition of @def:shv-sheaf with `TopCat.Sheaf.eq_of_locally_eq`.

```lean
import Mathlib.Topology.Sheaves.SheafCondition.UniqueGluing
open CategoryTheory TopologicalSpace Opposite

example {X : TopCat.{0}} (F : TopCat.Sheaf (Type 0) X) {ι : Type} (U : ι → Opens X)
    (s t : F.1.obj (op (iSup U)))
    (h : ∀ i, F.1.map (Opens.leSupr U i).op s = F.1.map (Opens.leSupr U i).op t) :
    s = t := by
  sorry
```
:::

::: lean exr:shv-lean
:::

## Talk about it

- Continuity, differentiability and local constancy are local, and boundedness is not. Find another condition on functions, and decide whether it gives a sheaf.
- A sheaf is a functor, a space over $X$, and a family of stalks glued by sections. Which of the three views made each proof of the chapter easiest?
- A small project: with the package `sheaf`, compute the sheafifications of random presheaves on the $29$ topologies on $3$ points, and check that each unit map $\eta \colon P \to P^{\#}$ is a bijection on stalks.
