---
title: Exercises
---

::: exercise exr:adj-free-abelian-counit {level=1}
Let $F \colon \mathsf{Set} \to \mathsf{Ab}$ send $S$ to $\mathbb{Z}^{(S)}$, left adjoint to the forgetful functor $U$. Describe the unit at $S = \{a, b\}$. For $A = \mathbb{Z}/3$, describe the counit $\varepsilon_A \colon \mathbb{Z}^{(U(A))} \to A$, compute it on $2 e_1 + e_2$, and show that it is onto but not one to one.
:::

::: exercise exr:adj-coproduct-count {level=1}
Let $X$, $Y$ and $Z$ be sets with $2$, $1$ and $3$ elements. Count the maps $X \sqcup Y \to Z$ and the pairs of maps $X \to Z$ and $Y \to Z$. Count the maps $Z \to X \times Y$ and the pairs of maps $Z \to X$ and $Z \to Y$. Which adjunctions of @sec:adj-gallery explain the two equalities?
:::

::: exercise exr:adj-floor {level=1}
Use the Galois connection $i \dashv \lfloor - \rfloor$ between $\mathbb{Z}$ and $\mathbb{R}$ to prove that $\lfloor r + n \rfloor = \lfloor r \rfloor + n$ for $n \in \mathbb{Z}$, and that $\lfloor \lfloor r \rfloor / m \rfloor = \lfloor r/m \rfloor$ for each integer $m \ge 1$. Hint: show that an integer $k$ is at most the left side exactly when it is at most the right side.
:::

::: exercise exr:adj-dihedral {level=1}
Let $D_4$ be the dihedral group of order $8$, with the rotation $r$ of order $4$ and a reflection $s$. Compute $D_4^{\mathrm{ab}}$, and use @prop:adj-abelianization to count the homomorphisms from $D_4$ to the multiplicative group $\mathbb{C}^{\times}$.
:::

::: exercise exr:adj-group-ring {level=2}
Let $G$ be a group and $R$ a ring. Show that a ring homomorphism $h \colon \mathbb{Z}[G] \to R$ restricts to a group homomorphism $g \mapsto h(e_g)$ from $G$ to $R^{\times}$, and that each group homomorphism $G \to R^{\times}$ arises from exactly one $h$. Show that this bijection is natural, so that $\mathbb{Z}[-] \dashv (-)^{\times}$. Describe the unit and the counit.
:::

::: exercise exr:adj-pi0 {level=2}
Let $X$ be a locally path-connected space, and let $\pi_0(X)$ be the set of its path components.

1. Show that each path component of $X$ is open, and that a map from $X$ to a discrete space is continuous exactly when it is constant on each path component.
2. Deduce that $\mathsf{Top}(X, D(S)) \cong \mathsf{Set}(\pi_0(X), S)$, naturally in $X$ and $S$, so that $\pi_0$ is left adjoint to $D$ on the locally path-connected spaces.
3. Show that this fails for $X = \mathbb{Q}$: its path components are points, but not every map $\mathbb{Q} \to \{0, 1\}$ is continuous.
:::

::: exercise exr:adj-fractions {level=2}
Let $\mathsf{Dom}_1$ be the category of integral domains with the one to one ring homomorphisms, and let $\mathsf{Field}$ be the category of fields, a full subcategory of $\mathsf{Dom}_1$. Use A4, @thm:idom-universal to show that the [[field-of-fractions|field of fractions]] is left adjoint to the inclusion, with the unit $a \mapsto a/1$. Is $\mathsf{Field}$ reflective in $\mathsf{Dom}_1$? Describe $\operatorname{Frac}$ on a morphism $\mathbb{Z} \to \mathbb{Z}[i]$.
:::

::: exercise exr:adj-ring-forgetful {level=2}
Show that the forgetful functor $\mathsf{Ring} \to \mathsf{Set}$ has no right adjoint, and that the forgetful functor $\mathsf{Ab} \to \mathsf{Set}$ has no right adjoint. Show in two ways that the inclusion $\mathsf{Ab} \to \mathsf{Grp}$ preserves products and equalizers: by @thm:adj-preserves-limits, and by a direct computation.
:::

::: exercise exr:adj-mono {level=2}
Let $F \dashv G$ with $G \colon \mathcal{D} \to \mathcal{C}$. Show directly from @eq:adj-natural that $G$ sends monomorphisms to monomorphisms. Deduce that each monomorphism of $\mathsf{Grp}$ is a one to one map. Give an example of a left adjoint that does not keep monomorphisms.
:::

::: exercise exr:adj-two-origins {level=2}
Compute the Hausdorff reflection (@prop:adj-hausdorff) of the line with two origins of G1, @prop:spq-two-origins. Compute the Hausdorff reflection of $\mathbb{R}$ with the cofinite topology.
:::

::: exercise exr:adj-representable {level=3}
Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor between locally small categories. Show that $G$ has a left adjoint exactly when, for each object $X$ of $\mathcal{C}$, the functor $\mathcal{C}(X, G(-)) \colon \mathcal{D} \to \mathsf{Set}$ is representable. Show that a universal element of this functor (@def:yon-universal-element) is a universal arrow from $X$ to $G$.
:::

::: exercise exr:adj-polarity {level=3}
Let $R \subseteq X \times Y$ be a relation. For $A \subseteq X$ and $B \subseteq Y$ put
$$ A' = \{ y : (a, y) \in R \text{ for all } a \in A \} , \qquad B' = \{ x : (x, b) \in R \text{ for all } b \in B \} . $$

1. Show that $A \subseteq B'$ exactly when $B \subseteq A'$, so that the two maps form a Galois connection between $\mathcal{P}(X)$ and $\mathcal{P}(Y)^{\mathrm{op}}$.
2. Show that the closed sets $A = A''$ form a complete lattice, and that it is anti-isomorphic to the lattice of the closed sets $B = B''$.
3. Take $X = Y = \{1, 2, 3, 4, 6, 12\}$ and $(x, y) \in R$ when $x$ divides $y$. Compute $A'$ and $A''$ for $A = \{2, 3\}$ and for $A = \{4\}$, and describe all the closed sets.
:::

::: exercise exr:adj-faithful {level=3}
Let $F \dashv G$ with the counit $\varepsilon$. Show that $G$ is faithful exactly when each $\varepsilon_Y$ is an epimorphism. State the dual statement for $F$ and the unit. Check the statement on the adjunction $D \dashv U$ between sets and spaces.
:::

::: exercise exr:adj-reflective-limits {level=3}
Let $\mathcal{A}$ be a reflective subcategory of $\mathcal{C}$, with the reflection $R$ and the inclusion $I$.

1. Let $D$ be a diagram in $\mathcal{A}$ such that $I \circ D$ has a limit $(L, p)$ in $\mathcal{C}$. Show that $\eta_L$ is an isomorphism, so that $L$ is isomorphic to an object of $\mathcal{A}$, and that $\mathcal{A}$ has a limit of $D$.
2. Show that if $I \circ D$ has a colimit $S$ in $\mathcal{C}$, then $R(S)$ is a colimit of $D$ in $\mathcal{A}$.
3. Deduce that $\mathsf{CHaus}$ is complete and cocomplete. Describe the coproduct of two compact Hausdorff spaces, and the coproduct of countably many one-point spaces.
:::

::: exercise exr:adj-kan {level=4 source=kan1958}
Kan's paper used the tensor product and Hom of abelian groups as a main example. For abelian groups $A$, $B$ and $C$, let $\operatorname{Hom}(B, C)$ be the group of homomorphisms $B \to C$.

1. Show that $\operatorname{Hom}(A \otimes B, C) \cong \operatorname{Hom}(A, \operatorname{Hom}(B, C))$, naturally in $A$ and $C$, so that $- \otimes B \dashv \operatorname{Hom}(B, -)$ on $\mathsf{Ab}$.
2. Deduce that $- \otimes B$ preserves direct sums and cokernels, and that $\operatorname{Hom}(B, -)$ preserves products and kernels.
3. Use part 2 and the cokernel of multiplication by $m$ on $\mathbb{Z}$ to compute $\mathbb{Z}/m \otimes \mathbb{Z}/n$.
:::

::: exercise exr:adj-lawvere {level=4 source=lawvere1969}
Lawvere read the quantifiers of logic as adjoints. Let $p \colon X \times Y \to Y$ be the projection, and let $p^\ast \colon \mathcal{P}(Y) \to \mathcal{P}(X \times Y)$ be the inverse image.

1. Show that $\exists_p \dashv p^\ast \dashv \forall_p$, where $\exists_p(A) = \{ y : (x, y) \in A \text{ for some } x \}$ and $\forall_p(A) = \{ y : (x, y) \in A \text{ for all } x \}$.
2. Deduce that $\exists_p$ preserves unions and $\forall_p$ preserves intersections. Give an example with $X = Y = \{0, 1\}$ in which $\forall_p$ does not preserve a union.
3. Let $g \colon Y' \to Y$ be a map, and let $p' \colon X \times Y' \to Y'$ be the projection. Show that $g^\ast \circ \exists_p = \exists_{p'} \circ (1_X \times g)^\ast$. In logic, this says that substitution commutes with the quantifier.
:::

::: exercise exr:adj-galois-compute {level=2 compute=true}
Let $f \colon \{0, 1, 2, 3\} \to \{0, 1, 2\}$ be the map with the table $(0, 0, 1, 2)$.

1. Build the posets of the subsets with `subsets(4)` and `subsets(3)`, as the test `TestImages` does, and the table of the inverse image $f^\ast$ on the bit masks. Find $f_\ast(\{0, 3\})$ and $\forall_f(\{0, 1, 2\})$ by hand, and compare with `LeftAdjoint` and `RightAdjoint`.
2. Use `Closure` to list the closed subsets of $\{0, 1, 2, 3\}$, and `Closure` with the two maps swapped, as in the test `TestFixedPoints`, to list those of $\{0, 1, 2\}$. Check that both lists have the same length.
3. Let $G$ be the constant map from the subsets of $\{0, 1, 2\}$ to the full set $\{0, 1, 2, 3\}$. Predict whether `LeftAdjoint` finds a lower adjoint, and what it is. Check it with the program.
:::

::: exercise exr:adj-lean-triangle {level=2 lean=true}
In Mathlib, an adjunction `adj : F ⊣ G` is a structure with the fields `unit` and `counit`, and the field `right_triangle_components` states the second triangle identity at each object. The bijection of hom-sets is `adj.homEquiv X Y`, and `Adjunction.homEquiv_unit` states @eq:adj-transpose. Prove the second triangle identity, and then prove that the transpose of the counit $\varepsilon_Y$ is the identity of $G(Y)$:

```lean
import Mathlib.CategoryTheory.Adjunction.Basic
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  sorry

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.homEquiv (G.obj Y) Y (adj.counit.app Y) = 𝟙 (G.obj Y) := by
  sorry
```

Note that Mathlib writes composition in the order of the arrows: `f ≫ g` is $g \circ f$.
:::

::: lean exr:adj-lean-triangle
:::

## Talk about it

- The free group, the free abelian group, the free module and the polynomial ring were four constructions in earlier volumes. Explain to a friend what @def:adj-adjunction says about all four at once, and why naturality is part of the definition.
- An adjunction can be given by hom-sets, by a unit and a counit, or by universal arrows. Which definition is easiest to check in the examples of @sec:adj-gallery, and which is easiest to use in proofs?
- A right adjoint preserves limits. Discuss why the forgetful functors of algebra have left adjoints, while the forgetful functor from fields to sets does not.
- Galois connections appear in topology, algebra, order theory and logic. Find one more in a subject you know, and describe its closed elements.
- A small project: with the package `galois`, find all pairs of monotone maps between the chain $0 < 1 < 2$ and the poset of the subsets of $\{0, 1\}$ that form Galois connections, and count them.
