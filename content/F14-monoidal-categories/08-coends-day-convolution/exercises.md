---
title: Exercises
---

::: exercise exr:cody-constant {level=1}
Let $\mathcal{C}$ be small, and let $D \colon \mathcal{C} \to \mathcal{E}$ be a functor to a category with limits and colimits. Put $T(c', c) = D(c)$, a functor that does not depend on its first variable. Show that $\int^c T(c, c) = \operatorname{colim} D$ and $\int_c T(c, c) = \lim D$.
:::

::: exercise exr:cody-end-hom {level=1}
Take the category with one arrow $f \colon 0 \to 1$ and the functor $F$ of @sec:cody-co-yoneda. Let $G(0) = \{1, 2, 3\}$ and $G(1) = \{m, n\}$ with $f 1 = f 2 = m$ and $f 3 = n$. Describe the end $\int_c \mathsf{Set}(F(c), G(c))$ and count its elements.
:::

::: exercise exr:cody-cauchy-product {level=1}
1. Two sequences of finite sets have the sizes $(1, 2, 1)$ and $(1, 1, 0, 3)$, with empty sets after them. Compute the sizes of their product @eq:cody-cauchy-product.
2. Which pairs $(i, j)$ give the elements of degree $3$?
:::

::: exercise exr:cody-idempotents {level=1}
Let $M$ be the monoid of all maps of the set $\{1, 2\}$ to itself. Find its idempotents. Describe the Karoubi envelope of the category with one object and the endomorphisms $M$, up to equivalence.
:::

::: exercise exr:cody-ring-tensor {level=2}
Let $R$ be a ring, seen as a category with one object $\ast$. Let $M$ be a right module and $N$ a left module. Put $T(\ast, \ast) = M \otimes_{\mathbb{Z}} N$, where $r \in R$ acts in the first variable by $m \otimes n \mapsto m r \otimes n$ and in the second one by $m \otimes n \mapsto m \otimes r n$. Show that the coend of $T$ in abelian groups is $M \otimes_R N$.
:::

::: exercise exr:cody-loops-group {level=2}
Let $G$ be a group, $\mathcal{C} = \mathsf{B}G$, and $F$ the functor of a left $G$-set $X$.

1. Show that $\int^x F(x) \times \mathcal{C}(x, x)$ is the set of the orbits of $G$ on $X \times G$ for the action $f \cdot (s, k) = (f s, f k f^{-1})$.
2. What is it if $X$ has one point? Count it for $G = S_3$.
3. Count it for the group with two elements that exchanges $1$ and $2$ in $X = \{1, 2, 3\}$.
:::

::: exercise exr:cody-matrices {level=2}
Let $A$ and $B$ be sets, seen as categories with identity morphisms only. Describe the profunctors from $A$ to $B$ and their composition as matrices of sets. Which of them have a right adjoint?
:::

::: exercise exr:cody-projective {level=2}
Let $R$ be a ring, and let $\mathcal{C}$ be the category of the right modules $R^n$, $n \ge 0$. Show that $(R^n, e) \mapsto e(R^n)$ is an equivalence from $\operatorname{Kar}(\mathcal{C})$ to the category of finitely generated projective right modules.
:::

::: exercise exr:cody-double-dual {level=2}
For $K$-spaces write $V^* = \operatorname{Hom}_K(V, K)$. Use the bijection $\operatorname{Hom}_K(V, \operatorname{Hom}_K(U, K)) \cong \operatorname{Hom}_K(U, \operatorname{Hom}_K(V, K))$ and the calculus to show that the natural transformations $V \to V^{**}$ form a set in bijection with $K$. Which one belongs to $1 \in K$?
:::

::: exercise exr:cody-unit {level=2}
Show $J * F \cong F$ with the rules of @sec:cody-co-yoneda, and name the rule for each step. Follow the element $1_I * x$ through your chain.
:::

::: exercise exr:cody-compute {level=2 compute=true}
Write a program that computes $W \otimes_{\mathcal{C}} F$ for a finite category $\mathcal{C}$ and finite sets: start with all pairs and join the classes of $(w f, x)$ and $(w, f x)$. Test it on the examples of @sec:cody-opening and @sec:cody-co-yoneda. Then let $S_4$ act on the set $X$ of the subsets with two elements of $\{1, 2, 3, 4\}$, and let $x g = g^{-1} x$ be the right action. How many elements has $X \times_{S_4} X$, and what do they mean?
:::

::: exercise exr:cody-lean {level=2 lean=true}
Prove part 1 of @thm:cody-co-yoneda in Lean, in the form with cowedges.

```lean
import Mathlib.CategoryTheory.Types.Basic
open CategoryTheory

example {C : Type*} [Category C] (F : C ⥤ Type*) (a : C) {Z : Type*}
    (v : ∀ x, (x ⟶ a) → F.obj x → Z)
    (hv : ∀ x y (g : x ⟶ y) (h : y ⟶ a) (s : F.obj x),
      v x (g ≫ h) s = v y h (F.map g s)) :
    ∃! u : F.obj a → Z, ∀ x (h : x ⟶ a) (s : F.obj x),
      u (F.map h s) = v x h s := by
  sorry
```
:::

::: exercise exr:cody-rooted-trees {level=3}
A *rooted tree* on a finite set $U$ is a tree with the vertices $U$ and a chosen vertex, the root. Let $T(U)$ be the set of the rooted trees on $U$, and let $E(T)(U)$ be the set of the *forests*: partitions of $U$ with a rooted tree on each block. Let $X(U)$ have one element if $|U| = 1$, and none otherwise.

1. Show $T \cong X * E(T)$.
2. Let $t_n$ and $f_n$ be the numbers of rooted trees and of forests on $n$ points. Find a formula for $f_n$ from $t_1, \ldots, t_n$ and $f_0, \ldots, f_{n - 1}$. Compute $t_1, \ldots, t_4$.
:::

::: exercise exr:cody-morita {level=3}
Let $R$ and $S$ be rings, and let $\Phi$ be an equivalence from the right $R$-modules to the right $S$-modules, with the inverse $\Psi$. Both are additive. Show that there are bimodules $P$ and $Q$ with $\Phi \cong - \otimes_R P$, $\Psi \cong - \otimes_S Q$, $P \otimes_S Q \cong R$ and $Q \otimes_R P \cong S$. (Compare @thm:mrt-morita.)
:::

::: exercise exr:cody-graded-hom {level=3}
Let $G$ be a group. For $G$-graded spaces let $(V * W)_c = \bigoplus_{a b = c} V_a \otimes W_b$.

1. Find a graded space $[W, Z]$ with $\operatorname{Hom}(V * W, Z) \cong \operatorname{Hom}(V, [W, Z])$, natural in $V$. Find the internal hom on the other side too.
2. Let $G$ be finite and let all $W_b$ have finite dimension. Show $[W, Z] \cong Z * W^{\vee}$ with $(W^{\vee})_a = (W_{a^{-1}})^*$.
:::

::: exercise exr:cody-monoidal-adjunction {level=4 source=imkelly1986}
In the situation of part 1 of @thm:cody-day-universal let $N(Z) = \mathcal{E}(F(-), Z)$, a presheaf on $\mathcal{A}$. Show that $N$ is a lax monoidal functor, that $\widehat{F}$ is left adjoint to $N$, and that the unit and the counit are monoidal transformations. Give the structure maps of $N$ by a formula.
:::

## Talk about it

- *Teach it.* Explain to a friend why $M \otimes_R N$, the colimit of a functor and the composite of two relations are cases of one construction.
- Where does the comparison of $\int^c$ with a sum end?
- Project: add the species of cycles to the package `species`, and check $\operatorname{Per} \cong E(\operatorname{Cyc})$, the splitting of a permutation into its cycles, on sets with at most six points.
