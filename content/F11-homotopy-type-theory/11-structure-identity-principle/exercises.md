---
title: Exercises
---

::: exercise exr:sipr-inverse-laws {level=1}
In a precategory let $f : a \cong b$ and $g : b \cong c$. Write out the paths that make $f^{-1} \circ g^{-1}$ an inverse of $g \circ f$, naming each law. Then prove $(f^{-1})^{-1} = f$ as isomorphisms.
:::

::: exercise exr:sipr-opening-iso {level=1}
Find both isomorphisms from $T_1$ to $T_2$ in @fig:sipr-tables. Then find an isomorphism from $T_3$ to $T_4$ other than the one in @sec:sipr-opening.
:::

::: exercise exr:sipr-commutative {level=1}
Let $Q(G)$ be the type $\prod_{x, y} m(x, y) = m(y, x)$ for a group $G = (X, m)$. Show that $Q(G)$ is a proposition. Prove $Q(G) \to Q(G')$ for $\varphi : G \cong G'$ twice: by transport along the path of @cor:sipr-groups, and by hand. Which proof uses univalence?
:::

::: exercise exr:sipr-thin {level=2}
Let $\mathcal{A}$ be a univalent category in which each $\mathrm{hom}(a, b)$ is a proposition. Prove that $\mathcal{A}_0$ is a set and that $a \le b := \mathrm{hom}(a, b)$ is a partial order on it.
:::

::: exercise exr:sipr-groupoid {level=2}
Let $X$ be a $1$-type. Define a precategory with objects $X$, $\mathrm{hom}(x, y) := (x = y)$, $1_x := \mathrm{refl}_x$ and $q \circ p := p \bullet q$. Prove $\mathrm{idtoiso}(p) = p$ for all $p$, and conclude that it is a univalent category.
:::

::: exercise exr:sipr-given-equivalence {level=2}
Let $W := \sum_{G : \mathrm{Group}_{\mathcal{U}_0}} (X_G \simeq \mathrm{Fin}(4))$. Prove that $W$ is equivalent to the set $\mathrm{Grp}(\mathrm{Fin}(4))$ of group structures on $\mathrm{Fin}(4)$, which has $16$ elements. Which univalence axiom do you use?
:::

::: exercise exr:sipr-two-element {level=2}
Let $\mathcal{T}$ be the full subcategory of $\mathsf{Set}_0$ on the sets $X$ with $\| X \simeq \mathbf{2} \|$. Prove that $\mathcal{T}$ is univalent, that any two objects are merely equal, and that the loops at $\mathbf{2}$ form a set with two elements.
:::

::: exercise exr:sipr-injections {level=2}
Let $\mathsf{Inj}_i$ have the sets of $\mathcal{U}_i$ as objects and the injective maps as morphisms. Prove that it is a precategory with the same isomorphisms as $\mathsf{Set}_i$, and that it is univalent.
:::

::: exercise exr:sipr-pointed {level=2}
Use @cor:sipr-principle-sets for pointed sets with pointed maps. Show that $(X, x) = (Y, y)$ is equivalent to $\sum_{f : X \cong Y} (f(x) = y)$, and count the loops at $(\mathrm{Fin}(3), 0)$.
:::

::: exercise exr:sipr-topology {level=2}
Complete part 4 of @ex:sipr-more-structures: check parts 2 to 4 of @def:sipr-notion-of-structure for topologies with continuous maps, and name the axioms that you use.
:::

::: exercise exr:sipr-two-operations {level=2}
Let $m, m'$ be binary operations on a set $X$ such that $\mathrm{id}_X$ is a homomorphism from $(X, m)$ to $(X, m')$. Prove $m = m'$. Then give two partial orders on $\mathbf{2}$ with $\mathrm{id}$ monotone in one direction only.
:::

::: exercise exr:sipr-opposite-product {level=2}
Let $\mathcal{A}$ and $\mathcal{B}$ be univalent. Compare the isomorphisms of $\mathcal{A}^{\mathrm{op}}$ with those of $\mathcal{A}$, and prove that $\mathcal{A}^{\mathrm{op}}$ is univalent. Then prove that $\mathcal{A} \times \mathcal{B}$, with pairs as objects and morphisms, is univalent.
:::

::: exercise exr:sipr-magma-count {level=2 compute=true}
Count magmas up to isomorphism with the program of `examples/F11/structures`. Confirm: on $2$ names, $10$ classes among $16$ tables; on $3$ names, $3330$ among $19683$; associative ones, $5$ among $8$ and $24$ among $113$. Check $3330$ by Burnside's lemma, and check that $\sum 1/|\mathrm{Aut}|$ over the classes is $16/2$ and $19683/6$.
:::

::: exercise exr:sipr-sixteen {level=2}
Count the group structures on $\mathrm{Fin}(4)$ without the orbit-stabilizer theorem: choose the unit, and then the rest. Show $12$ cyclic and $4$ Klein tables.
:::

::: exercise exr:sipr-groups-direct {level=3}
Prove that the precategory of groups in $\mathcal{U}_i$ with homomorphisms is univalent, from @def:sipr-univalent-category and @thm:sipr-sets-univalent, without @thm:sipr-principle.
:::

::: exercise exr:sipr-equivalence-path {level=3}
Let $\mathcal{A}$ and $\mathcal{B}$ be univalent categories with objects in $\mathcal{U}_i$ and morphisms in $\mathcal{U}_j$, and let $F : \mathcal{A} \to \mathcal{B}$ be fully faithful and essentially surjective. Prove that $F_0$ is an equivalence. Then build a path from $\mathcal{A}$ to $\mathcal{B}$ in the type of such precategories, and say which univalence axioms you use.
:::

::: exercise exr:sipr-lean {level=2 lean=true}
In Lean with Mathlib, carry "commutative" along an isomorphism of groups. Fill in the proof, and compare the work with @cor:sipr-groups and @exr:sipr-commutative.

```lean
import Mathlib.Algebra.Group.Equiv.Defs

example {G H : Type} [Mul G] [Mul H] (e : G ≃* H)
    (hG : ∀ a b : G, a * b = b * a) : ∀ x y : H, x * y = y * x := by
  sorry
```
:::

## Talk about it

- Explain to a friend why "isomorphic groups are equal" is false in set theory and a theorem here. What is the role of the univalence axiom?
- @sec:sipr-opening says that there are two paths from $T_1$ to $T_2$. Is a path between groups a renaming, or more than that?
- *Teach it.* Draw @fig:sipr-skeleton, and explain why $\mathcal{F}$ and $\mathsf{FinSet}$ have the same morphisms but not the same paths.
- Project: extend `examples/F11/structures` to the partial orders on $4$ names, and list the classes with their automorphism groups.
