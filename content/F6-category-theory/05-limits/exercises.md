---
title: Exercises
---

::: exercise exr:lim-grp-terminal {level=1}
Show that the trivial group is both an initial and a terminal object of $\mathsf{Grp}$. Find the initial and the terminal objects of $\mathsf{Ring}$, and show that they are not isomorphic.
:::

::: exercise exr:lim-poset-product {level=1}
Let $P$ and $Q$ be posets. Order $P \times Q$ by $(p, q) \le (p', q')$ when $p \le p'$ and $q \le q'$. Show that $P \times Q$ with the two projections is a product of $P$ and $Q$ in $\mathsf{Pos}$. Is it a total order when $P$ and $Q$ are total orders?
:::

::: exercise exr:lim-z-equalizer {level=1}
Let $f, g \colon \mathbb{Z} \to \mathbb{Z}$ be the homomorphisms $f(n) = 4n$ and $g(n) = 10n$. Find their equalizer and their coequalizer in $\mathsf{Ab}$. Show that the equalizer of two homomorphisms $\mathbb{Z} \to \mathbb{Z}$ is always $\{0\}$ or $\mathbb{Z}$.
:::

::: exercise exr:lim-sets-two-three {level=1}
Let $X$ have $2$ elements and $Y$ have $3$ elements. Write down a coproduct and a product of $X$ and $Y$ in $\mathsf{Set}$. For a set $Z$ with $4$ elements, count the maps $X \sqcup Y \to Z$ and the pairs of maps $X \to Z$, $Y \to Z$, and explain why the two numbers agree.
:::

::: exercise exr:lim-mono-kernel-pair {level=2}
Let $f \colon X \to Y$ be a morphism. Show that $f$ is a monomorphism exactly when the square with $1_X$, $1_X$ on two sides and $f$, $f$ on the other two is a pullback square. In $\mathsf{Set}$, describe the pullback of $f$ along itself when $f$ is not injective.
:::

::: exercise exr:lim-cring-coproduct {level=2}
Let $A$ and $B$ be commutative rings. In outline, show that $A \otimes_{\mathbb{Z}} B$, with the multiplication $(a \otimes b)(a' \otimes b') = a a' \otimes b b'$ and the maps $a \mapsto a \otimes 1$ and $b \mapsto 1 \otimes b$, is a coproduct of $A$ and $B$ in $\mathsf{CRing}$. Find the coproduct of $\mathbb{Z}[x]$ and $\mathbb{Z}[y]$, and the coproduct of $\mathbb{Z}/2$ and $\mathbb{Z}/3$.
:::

::: exercise exr:lim-divisibility-lattice {level=2}
Order $\mathbb{N} = \{0, 1, 2, \dots\}$ by divisibility. Show that this poset is a complete lattice. Find the product and the coproduct of the family of all primes, and the product and the coproduct of the empty family.
:::

::: exercise exr:lim-grp-coproduct {level=2}
Let $U \colon \mathsf{Grp} \to \mathsf{Set}$ be the forgetful functor, and let $\iota_1, \iota_2 \colon \mathbb{Z} \to \mathbb{Z} \ast \mathbb{Z}$ be the inclusions of a coproduct. Show that the map $U(\mathbb{Z}) \sqcup U(\mathbb{Z}) \to U(\mathbb{Z} \ast \mathbb{Z})$ given by $U(\iota_1)$ and $U(\iota_2)$ is neither injective nor surjective. So $U$ does not preserve binary coproducts.
:::

::: exercise exr:lim-wedge-pushout {level=2}
Let $X$ and $Y$ be spaces with points $x_0$ and $y_0$. Prove that the wedge sum $X \vee Y$, with the quotient topology from $X \sqcup Y$, is a pushout in $\mathsf{Top}$ of the maps $\{\ast\} \to X$ and $\{\ast\} \to Y$ with images $x_0$ and $y_0$. Use the universal properties of the disjoint union and of the quotient space.
:::

::: exercise exr:lim-colimits-construction {level=3}
Prove the dual of @thm:lim-products-equalizers: a category with all coproducts of families indexed by sets and all coequalizers is cocomplete. Write down the two morphisms $\coprod_{u \colon i \to j} D(i) \to \coprod_i D(i)$ and check the universal property of their coequalizer. For $\mathsf{Set}$, compare the result with @prop:lim-set.
:::

::: exercise exr:lim-hom-colimits {level=3}
Let $\mathcal{C}$ be locally small, let $X$ be an object, and let $(S, s)$ be a colimit of a diagram $D \colon J \to \mathcal{C}$. Prove that the map $h \mapsto (h \circ s_i)_i$ is a bijection from $\operatorname{Hom}(S, X)$ to $\lim_i \operatorname{Hom}(D(i), X)$. Deduce that $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ sends colimits in $\mathcal{C}$ to limits in $\mathsf{Set}$. What does this say for a coequalizer of groups?
:::

::: exercise exr:lim-pushout-pasting {level=3}
State and prove the pasting lemma for pushouts, the dual of @prop:lim-pasting. Let $A \to B$, $A \to C$ and $C \to E$ be maps of spaces. Use the lemma to show that gluing $B$ to $C$ along $A$, and then gluing the result to $E$ along $C$, gives the same space as gluing $B$ to $E$ along $A$.
:::

::: exercise exr:lim-filtered-groups {level=3}
Let $J$ be small and filtered, and let $D \colon J \to \mathsf{Grp}$ be a diagram. Let $S$ be the colimit of the underlying sets, as in @prop:lim-filtered-set.

1. Show that $[i, x] \cdot [j, y] = [k, D(u)(x) \, D(v)(y)]$, for any $u \colon i \to k$ and $v \colon j \to k$, is a well defined group law on $S$.
2. Show that $S$ with this law is a colimit of $D$ in $\mathsf{Grp}$, and that the forgetful functor creates filtered colimits.
3. Use part 2 to show that the union of a chain of abelian groups is abelian. Give an example to show that the union of a chain of finite groups need not be finite.
:::

::: exercise exr:lim-fields-square {level=3}
Let $\mathbb{F}_4$ be the field with $4$ elements. Show that in the category of fields there is no product of $\mathbb{F}_4$ with itself. Count the homomorphisms $\mathbb{F}_4 \to \mathbb{F}_4$, and compare the homomorphisms from $\mathbb{F}_4$ to a product with the pairs of homomorphisms into the two factors. Why does the argument of @prop:lim-fields not work here?
:::

::: exercise exr:lim-kan {level=4 source=kan1958}
Kan described limits through the diagonal functor $\Delta \colon \mathcal{C} \to [J, \mathcal{C}]$, which sends $T$ to the constant functor $\Delta T$.

1. Show that $\Delta$ is a functor, and that the cones over $D$ with apex $T$ are the natural transformations $\Delta T \Rightarrow D$.
2. Assume that each diagram $D$ of shape $J$ has a limit. Show that $D \mapsto \lim D$ extends to a functor $[J, \mathcal{C}] \to \mathcal{C}$, and that the bijection $\operatorname{Hom}(T, \lim D) \cong \operatorname{Hom}(\Delta T, D)$ is natural in $T$ and in $D$.
3. Describe the functor of part 2 for $J$ the discrete category with two objects, and for $J$ the parallel pair, with $\mathcal{C} = \mathsf{Set}$.

Chapter 6 calls this bijection an adjunction: the limit functor is right adjoint to $\Delta$.
:::

::: exercise exr:lim-compactly-generated {level=4 source=riehl2016}
Call a space $X$ compactly generated when a subset $A \subseteq X$ is closed exactly when $u^{-1}(A)$ is closed for every continuous map $u \colon K \to X$ from a compact Hausdorff space $K$. Let $\mathsf{CG}$ be the full subcategory of $\mathsf{Top}$ of these spaces. In outline:

1. Show that a colimit in $\mathsf{Top}$ of a diagram of compactly generated spaces is compactly generated, so $\mathsf{CG}$ is cocomplete, with the colimits of $\mathsf{Top}$.
2. For a space $X$, let $kX$ be the set $X$ with the closed sets $A$ such that every $u^{-1}(A)$ is closed. Show that $kX$ is compactly generated, that the identity $kX \to X$ is continuous, and that every continuous map from a compactly generated space to $X$ is continuous into $kX$.
3. Deduce that $\mathsf{CG}$ is complete, with the limit of $D$ equal to $k$ applied to the limit of $D$ in $\mathsf{Top}$.
:::

::: exercise exr:lim-coeq-compute {level=2 compute=true}
Let $f, g \colon \{0, \dots, 4\} \to \{0, \dots, 7\}$ be given by the tables $f = (0, 1, 2, 3, 4)$ and $g = (1, 2, 0, 5, 6)$.

1. Find the coequalizer of $f$ and $g$ by hand: list the classes. Run `Coequalizer(8, f, g)` and compare, as the test `TestCoequalizerFiveToEight` does.
2. Let $A = \{0, 1\}$, $B = \{0\}$ and $C = \{0, 1, 2\}$, with $f = (0, 0)$ and $g = (0, 2)$. Find the pushout of $f$ and $g$ by hand, and compare with `Pushout(1, 3, f, g)`.
3. Change $g$ in part 1 so that the coequalizer has exactly $3$ classes, and check it with the program.
:::

::: exercise exr:lim-lean-terminal {level=2 lean=true}
In Mathlib, `IsTerminal T` says that `T` is a terminal object. For `hT : IsTerminal T`, the morphism `hT.from X : X ⟶ T` is the morphism to `T`, and `hT.hom_ext f g` proves that two morphisms `f g : X ⟶ T` are equal. Prove @prop:lim-terminal-unique for terminal objects, with these two names:

```lean
import Mathlib.CategoryTheory.Limits.Shapes.IsTerminal
open CategoryTheory Limits

example {C : Type*} [Category C] {T T' : C} (hT : IsTerminal T) (hT' : IsTerminal T') : T ≅ T' where
  hom := sorry
  inv := sorry
  hom_inv_id := sorry
  inv_hom_id := sorry
```

Then find the one-line proof by `IsTerminal.uniqueUpToIso`.
:::

::: lean exr:lim-lean-terminal
:::

## Talk about it

- A product of groups, of rings and of spaces was defined three times in earlier volumes. Explain to a friend what @def:lim-product adds, and what it does not tell us: it does not say that a product exists, or what its elements are.
- The kernel of a homomorphism is an equalizer, and a quotient group is a coequalizer. Which other constructions of A3 and G1 are limits or colimits, and of which shapes?
- Why does the category of fields have so few limits, when the category of commutative rings has all of them? Discuss what a field cannot do that a ring can.
- The forgetful functor $\mathsf{Top} \to \mathsf{Set}$ preserves all limits and colimits but creates none. Discuss what this says about how much a space is determined by its set of points.
- A small project: with the package `finlim`, find a diagram of finite sets on the parallel pair whose limit and colimit both have one element. Then find one whose limit is empty and whose colimit has one element.
