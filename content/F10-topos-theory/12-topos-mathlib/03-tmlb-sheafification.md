---
title: Sheafification and size
---

Chapter 3 builds the [[associated-sheaf-on-site|associated sheaf]] by two [[plus-construction|plus steps]], and it uses that the site is small (@thm:shfs-sheafification). Mathlib does not ask for a small site. It records sizes by universe levels, and the instance that gives sheafification asks for the levels to fit. This section reads the instance, states what it needs, and shows the error that appears when it is missing.

## The class `HasSheafify`

The sheaves are a full subcategory, with the inclusion `sheafToPresheaf J A`. [[sheafification|Sheafification]] is a left [[adjunction|adjoint]] of the inclusion that [[left-exact-functor|preserves finite limits]], and Mathlib asks for its existence by a class.

```lean
class HasSheafify : Prop where
  isRightAdjoint : HasWeakSheafify J A
  isLeftExact : PreservesFiniteLimits ((sheafToPresheaf J A).leftAdjoint)
```

The class `HasWeakSheafify J A` says that the inclusion has a left adjoint. With an instance of `HasSheafify J A`, the functor `presheafToSheaf J A` is the associated sheaf $\mathbf{a}$, and `sheafificationAdjunction J A` is the adjunction $\mathbf{a} \dashv i$ of @thm:shfs-sheafification. As with `HasLimit` (@def:ctml-has-limit), the class is a proposition, and Lean picks the left adjoint by choice. The plus construction of Chapter 3 is `J.plusObj P` in `Sites/Plus.lean`, and `Sites/ConcreteSheafification.lean` proves that `plusPlusSheaf J D` is a left adjoint of the inclusion. The file `Sites/LeftExact.lean` proves that it preserves finite limits.

## What the plus construction needs

Fix a category `C : Type u` with `[Category.{v} C]` and a topology `J`. The levels $u$ and $v$ are the **universe levels of the site**: the objects live in `Type u`, and each set of morphisms lives in `Type v`. A [[covering-sieve|covering sieve]] of `X` is a term of `J.Cover X`, and Mathlib orders these sieves by inclusion. The plus construction takes the colimit of $\operatorname{Match}(S, P)$ over the covering sieves $S$ (@sec:shfs-plus). So the size of the index category decides whether the colimit exists in the category of values.

::: proposition prop:tmlb-small-site (Sheafification on a small site) {lean="none: Mathlib has the instance for types, with no given name, in the file Sites/LeftExact, and this chapter has no Lean ties"}
Let `C : Type u` with `[Category.{v} C]`, let $J$ be a topology on `C`, and let $w$ be a universe level with $u \le w$ and $v \le w$.

1. For each object $c$, the covering sieves of $c$ with the reverse inclusion form a [[filtered-category|filtered]] preorder. Its underlying type lives in the universe $\max(u, v)$.
2. For each presheaf $P \colon$ `Cᵒᵖ ⥤ Type w`, each set $\operatorname{Match}(S, P)$ and each set $P^+(c)$ lives in `Type w`.
3. So $P \mapsto P^{++}$ is a functor from presheaves with values in `Type w` to sheaves with values in `Type w`. It is a left adjoint of the inclusion, and it preserves finite limits.
:::

::: proof
Part 1. The sieve $\top_c$ covers, and the intersection of two covering sieves covers and lies in both (@prop:gtop-saturation). So the preorder is filtered, as in @sec:shfs-plus. A sieve is a predicate on the arrows into $c$, and these arrows form the type of pairs `(Y, f)` with `Y : C` and `f : Y ⟶ c`. This type lives in $\max(u, v)$, so the sieves and the covering sieves form types in $\max(u, v)$.

Part 2. A matching family on $S$ is a family $(x_f)_{f \in S}$ with $x_f \in P(\operatorname{dom} f)$. So $\operatorname{Match}(S, P)$ is a subset of a product of sets in `Type w`, indexed by a type in $\max(u, v)$. This product lives in $\max(u, v, w) = w$. By @prop:lim-filtered-set, $P^+(c)$ is a quotient of the disjoint union of the sets $\operatorname{Match}(S, P)$ over the covering sieves $S$. The index type lives in $\max(u, v) \le w$, so the union and the quotient live in `Type w`.

Part 3. The proof of @thm:shfs-sheafification uses the site in two places. It needs the colimit over the covering sieves, and part 2 gives it in `Type w`. Part 4 of that theorem needs @thm:lim-filtered-commute for this colimit. That theorem asks for a filtered index category that is small for the sets in question. By part 1, the index category lives in $\max(u, v) \le w$, so it is small for `Type w`. With these two facts the proof of Chapter 3 applies word for word.
:::

Mathlib states part 3 at the level $w = \max(u, v)$, the smallest level that the proposition allows.

```lean
instance : HasSheafify J (Type (max u v)) := by
  infer_instance
```

For a small site, `C : Type u` with `[SmallCategory C]`, the levels $u$ and $v$ are equal, and the instance gives sheafification for `Type u`. Our test machine compiled `example : HasSheafify J (Type u) := inferInstance` for a small site, and the adjunction `sheafificationAdjunction J (Type u)`.

For values in a category `D`, the instance in `Sites/LeftExact.lean` asks for the data of the proof one by one. The category `D` must be concrete, with a forgetful functor `forget D` to `Type t`. For each covering sieve, `D` must have the limit that plays the role of $\operatorname{Match}(S, P)$, a multiequalizer, and the forgetful functor must preserve it. For each object `X`, `D` must have the colimits of shape `(J.Cover X)ᵒᵖ`, and the forgetful functor must preserve them. The forgetful functor must reflect isomorphisms, so that a map which is a bijection on the underlying sets is an isomorphism. Last, `D` must have finite limits, the forgetful functor must preserve limits, and each `(J.Cover X)ᵒᵖ` must be small for `Type t`. The last condition, `Small.{t, max u v} (J.Cover X)ᵒᵖ`, takes the place of "the site is small". It asks only that the covering sieves of each object form a set of the size of the values. @fig:tmlb-universes shows which levels pass.

::: figure fig:tmlb-universes {fig=f10-tmlb-universes width=0.95}
The universe levels of a site and the sheafification instance for sheaves of types, at Mathlib commit `fc4f59e5`. A site has objects in `Type` $u$, morphisms in `Type` $v$, and values in `Type` $w$. Lean finds the instance when $w \ge \max(u, v)$. On a large site, with objects in `Type (u+1)` and morphisms in `Type u`, it does not find the instance for values in `Type u`. A site whose category is equivalent to a small category repairs this.
:::

## A large site

The condition on levels is not a defect of the library. On a large site the associated sheaf can fail to exist. Waterhouse gives an example on the opposite of the category of all algebras over a ring $R$, with the flat (fpqc) topology [@waterhouse1975, Theorem 5.5]. For an $R$-algebra $A$ and a prime ideal $\mathfrak{p}$, let $\kappa(\mathfrak{p})$ be the fraction field of $A/\mathfrak{p}$. Read a cardinal as the set of the smaller ordinals. Let $F(A)$ be the set of the locally constant functions $f$ from $\operatorname{Spec} A$ to the ordinals with $f(\mathfrak{p}) < \# \kappa(\mathfrak{p})$ for each $\mathfrak{p}$. For a field $B$ this set has as many elements as $B$. Then $F$ is a functor with no sheafification. The proof compares $F$ with the sheaves $L_n$ of the locally constant functions into a cardinal $n$. The map $F \to L_n$ sends the values that are not below $n$ to $0$. For a given $A$, some $n$ makes $F(A) \to L_n(A)$ injective. If $F$ had a sheafification $G$, this map would factor through $G(A)$, so $F(A) \to G(A)$ would be injective.

Now let $A$ be a field and $B$ a field extension. The elements of $F(B)$ are constant functions, so the two maps $F(B) \to F(B \otimes_A B)$ agree. Thus each element of $F(B)$ gives a matching family in $G$ for the cover of $\operatorname{Spec} A$ by $\operatorname{Spec} B$. So all of $F(B)$ would inject into $G(A)$. But $F(B)$ has the cardinality of $B$, and this is not bounded. Waterhouse also notes that a fixed universe forces $G$ to exist, but $G(A)$ grows with the universe [@waterhouse1975, Remark (c)].

In Lean the large site of the test is `C : Type (u + 1)` with `[Category.{u} C]`. The category of all types `Type u` is such a category. The instance for `Type (u + 1)` exists, since $u + 1 = \max(u + 1, u)$. The instance for `Type u` does not follow from the library. If `C` is equivalent to a small category, the lemma `hasSheafifyEssentiallySmallSite` in `Sites/Equivalence.lean` gives it. It moves the problem to a small model of `C`, and our test machine compiled it with the instance `[EssentiallySmall.{u} C]`.

::: example ex:tmlb-missing (A missing instance and its repair)
On a small site, ask for sheafification of presheaves of groups.

```lean
import Mathlib.CategoryTheory.Sites.LeftExact
import Mathlib.Algebra.Category.Grp.Limits

variable {C : Type u} [SmallCategory C] (J : GrothendieckTopology C)

example : HasSheafify J GrpCat.{u} := inferInstance
```

At commit `fc4f59e5` Lean answers as follows, and then it gives a hint.

```text
error(lean.synthInstanceFailed): failed to synthesize instance of type class
  HasSheafify J GrpCat
```

We tested each condition of the instance in a separate `example`. Only `HasColimitsOfShape (J.Cover X)ᵒᵖ GrpCat.{u}` failed. The file `Algebra/Category/Grp/FilteredColimits.lean` builds a colimit cocone of each small filtered diagram of groups, `GrpCat.FilteredColimits.colimitCoconeIsColimit`, but it states no instance. The repair imports this file and turns the cocone into an instance.

```lean
noncomputable instance (X : C) : HasColimitsOfShape (J.Cover X)ᵒᵖ GrpCat.{u} :=
  ⟨fun F => HasColimit.mk ⟨_, GrpCat.FilteredColimits.colimitCoconeIsColimit.{u, u} F⟩⟩

example : HasSheafify J GrpCat.{u} := inferInstance
```

The commutative case behaves differently: with the import of `Algebra/Category/Grp/Colimits.lean`, Lean found `HasSheafify J AddCommGrpCat.{u}` with no help.
:::

::: check chk:tmlb-sheafification
A site has `C : Type 2` and `[Category.{0} C]`. For which levels `w` does Lean find `HasSheafify J (Type w)` by the instances of this section?
:::
