---
title: Exercises
---

::: exercise exr:mnd-maybe-laws {level=1}
Let $T$ be the maybe monad and $X = \{a\}$. Write down the sets $T(X)$, $T(T(X))$ and $T(T(T(X)))$, and the maps $\eta_X$, $\mu_X$, $\eta_{T(X)}$, $T(\eta_X)$, $\mu_{T(X)}$ and $T(\mu_X)$ as tables. Check the three laws of @def:mnd-monad. Then check the naturality of $\mu$ at the map $\{a, b\} \to \{a\}$.
:::

::: exercise exr:mnd-maybe-algebras {level=1}
Show that each point $x_0 \in X$ gives an algebra $(X, a)$ for the maybe monad with $a(\ast) = x_0$, and that each algebra arises in this way from exactly one point. Show that the morphisms of algebras are the maps that preserve the points.
:::

::: exercise exr:mnd-ab-monad {level=1}
Describe the monad of the adjunction between the free abelian group functor $S \mapsto \mathbb{Z}^{(S)}$ and the forgetful functor $\mathsf{Ab} \to \mathsf{Set}$ (@ex:adj-free-three). For $S = \{x, y\}$, compute $\mu_S$ on the element $2 e_u + 3 e_v$ of $\mathbb{Z}^{(\mathbb{Z}^{(S)})}$, where $u = e_x - e_y$ and $v = e_y$.
:::

::: exercise exr:mnd-two-point {level=1}
Find all the monads on the poset $\{0 < 1\}$, using @prop:mnd-closure-operator. Show that exactly one of them is not the identity, and find its algebras.
:::

::: exercise exr:mnd-kleisli-partial {level=2}
Let $\mathsf{Set}_\ast$ be the category of pointed sets. Use @prop:mnd-maybe-partial to view the comparison functor $L$ of @thm:mnd-initial-terminal for the maybe monad as a functor $\mathsf{Par} \to \mathsf{Set}_\ast$. Show that $L$ is fully faithful and [[essentially-surjective-functor|essentially surjective]], so $\mathsf{Par}$ is equivalent to $\mathsf{Set}_\ast$. Is $L$ an isomorphism of categories?
:::

::: exercise exr:mnd-power-set-algebras {level=2}
Finish the proof of @prop:mnd-power-set-algebras. Let $X$ be a complete lattice with $a(A) = \sup A$. Show that $(X, a)$ is an algebra for the power set monad. Then show that a map between two such algebras is a morphism of algebras exactly when it preserves all least upper bounds, and that such a map is monotone.
:::

::: exercise exr:mnd-action-algebras {level=2}
Let $G$ be a group. Show that the algebras for the monad $G \times -$ are the sets with an action of $G$, and that the morphisms of algebras are the maps $f$ with $f(g x) = g f(x)$. Show that $G \times -$ is the monad of an adjunction between $\mathsf{Set}$ and the category of $G$-sets. Find the $4$ algebras for $\mathbb{Z}/2 \times -$ on $\{0, 1, 2\}$.
:::

::: exercise exr:mnd-ab-monadic {level=2}
Use @thm:mnd-beck to show that the forgetful functor $\mathsf{Ab} \to \mathsf{Set}$ is monadic. Follow the proof of @prop:mnd-grp-monadic, and check that the product on $C$ is commutative.
:::

::: exercise exr:mnd-comonad-product {level=2}
Fix a set $A$. Check that $T(X) = X \times A$ with $\varepsilon_X(x, a) = x$ and $\delta_X(x, a) = ((x, a), a)$ is a comonad on $\mathsf{Set}$. A coalgebra is a map $c \colon X \to T(X)$ with $\varepsilon_X \circ c = 1$ and $T(c) \circ c = \delta_X \circ c$. Show that the coalgebras are the pairs of a set $X$ and a map $X \to A$. Find an adjunction whose comonad is $T$.
:::

::: exercise exr:mnd-from-adjunction {level=3}
Prove the comonad half of @thm:mnd-from-adjunction, and name the triangle identity or the naturality square used at each step. Then compute the comonad $F G$ of the free monoid adjunction: describe $F G(M)$, $\varepsilon_M$ and $\delta_M$ for a monoid $M$, and evaluate $\delta_M$ on the word $(m_1)(m_2)$.
:::

::: exercise exr:mnd-list-monoids {level=3}
Finish the proof of @thm:mnd-list-monoids. Let $M$ be a monoid, and let $a$ send a list to the product of its entries, with $a([\,]) = e$. Prove that $(M, a)$ is an algebra for the list monad, using the general associative law. Show that the two constructions, from algebras to monoids and back, are inverse. Deduce that the comparison functor of the free monoid adjunction is an isomorphism of categories.
:::

::: exercise exr:mnd-initial-terminal {level=3}
Prove part 2 of @thm:mnd-initial-terminal. Show that $L$ is a functor, that $G \circ L = G_T$ and $L \circ F_T = F$, and that no other functor has these two properties. Then show that $L$ is fully faithful, so that $\mathcal{C}_T$ is equivalent to the full subcategory of $\mathcal{D}$ on the objects $F(X)$.
:::

::: exercise exr:mnd-beck {level=3}
Prove the converse half of @thm:mnd-beck. First let $G = U^T$. Let $f, g \colon (A, \alpha) \to (B, b)$ be morphisms of algebras, and let $e \colon B \to C$ with $s$ and $t$ be a split coequalizer of $f$ and $g$ in $\mathcal{C}$. Show that $c = e \circ b \circ T(s)$ makes $(C, c)$ an algebra, that $e$ is then a morphism of algebras, and that it is a coequalizer in $\mathcal{C}^T$. Show that $U^T$ creates this coequalizer. Then pass to any monadic $G$ through the equivalence $K$.
:::

::: exercise exr:mnd-chaus {level=3}
Let $X$ be a set. Give $\beta X$ the topology with the basis of the sets $\widehat{A}$ for $A \subseteq X$. Show that $\beta X$ is compact Hausdorff. Show that each map $f$ from $X$ to a compact Hausdorff space $K$ extends to exactly one continuous map $\beta X \to K$, namely $\mathcal{U} \mapsto \lim f(\mathcal{U})$. Deduce that $X \mapsto \beta X$ is left adjoint to the forgetful functor $\mathsf{CHaus} \to \mathsf{Set}$, and that its monad is the ultrafilter monad. Describe this monad on a finite set.
:::

::: exercise exr:mnd-manes {level=4 source=manes1969}
Prove the converse half of @thm:mnd-manes. Let $(X, a)$ be an algebra for the ultrafilter monad. Call $A \subseteq X$ closed when $a(\mathcal{U}) \in A$ for each ultrafilter $\mathcal{U}$ that contains $A$. Show that the closed sets form a topology, that $\mathcal{U}$ converges to $x$ exactly when $a(\mathcal{U}) = x$, and that this topology is compact Hausdorff. Show that this is the only compact Hausdorff topology with $a = \lim$, and that the morphisms of algebras are continuous.
:::

::: exercise exr:mnd-moggi {level=4 source=moggi1991}
Let $T$ be a monad on $\mathsf{Set}$. Define $t_{X, Y} \colon X \times T(Y) \to T(X \times Y)$ by $t(x, w) = T(y \mapsto (x, y))(w)$. Show that $t$ is natural in $X$ and $Y$, that $t(x, \eta_Y(y)) = \eta_{X \times Y}(x, y)$, and that $t$ commutes with $\mu$. Show that $t$ is the only family that is natural in $X$ and agrees with this formula for $X = \{\ast\}$. Then use $t$ to give a meaning to the program `do let y ← m x; f x y` for $m \colon X \to T(Y)$ and $f \colon X \times Y \to T(Z)$.
:::

::: exercise exr:mnd-compute {level=2 compute=true}
Use the function `Algebras` of the package `monad` with the power set monad to count the algebras on a set with $3$ elements. Explain the answer with @prop:mnd-power-set-algebras: list the complete lattices on $\{0, 1, 2\}$. Then count the algebras of the maybe monad and of $\mathbb{Z}/3 \times -$ on $3$ points, and explain both answers.
:::

::: exercise exr:mnd-lean {level=2 lean=true}
In Mathlib, `Adjunction.toMonad` is the monad of @thm:mnd-from-adjunction. Its unit is `η` and its multiplication is `μ`. Show that the definitions agree with the text, with `rfl`:

```lean
import Mathlib.CategoryTheory.Monad.Adjunction
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) : adj.toMonad.obj X = G.obj (F.obj X) :=
  sorry

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) :
    adj.toMonad.μ.app X = G.map (adj.counit.app (F.obj X)) :=
  sorry
```
:::

::: lean exr:mnd-lean
:::

## Talk about it

- A monad looks like a monoid, with $\mu$ as the product and $\eta$ as the unit. Explain to a friend in what sense a monad is a monoid, and in what category.
- The Kleisli category keeps only the free algebras and the Eilenberg-Moore category keeps all of them. For monoids, which objects are in the first and which are in the second?
- Groups are monadic over $\mathsf{Set}$ and spaces are not, but compact Hausdorff spaces are. Discuss what this says about the difference between an algebraic structure and a topology.
- A Go programmer writes `if err != nil { return err }` after each step. Explain how the maybe monad, or a monad of errors, hides these lines.
- A small project: with the package `monad`, write the monad $M \times -$ for the monoid $\{0, 1\}$ under multiplication, check its laws with `CheckLaws`, and count its algebras on $2$ and $3$ points.
