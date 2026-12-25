---
title: Exercises
---

::: exercise exr:mlch-words {level=1}
Find the plain word and the normal form of these three words over $\{a, b, c\}$:
$$ ((a \otimes I) \otimes b) \otimes (I \otimes (c \otimes b)) , \qquad (a \otimes (I \otimes I)) \otimes a , \qquad I \otimes (I \otimes I) . $$
Between which of them is there a formal morphism?
:::

::: exercise exr:mlch-which-formal {level=1}
Each part gives two morphisms with the same source and target in a monoidal category. Are they the values of two formal morphisms $v \to w$? Are they equal?

1. $\lambda_{I \otimes A}$ and $1_I \otimes \lambda_A$, from $I \otimes (I \otimes A)$ to $I \otimes A$.
2. The map $x \otimes y \mapsto y \otimes x$ and the identity of $V \otimes V$, for the space $V = K^2$.
3. $\alpha_{B, C, D} \circ ((f \otimes 1_C) \otimes 1_D)$ and $(f \otimes (1_C \otimes 1_D)) \circ \alpha_{A, C, D}$, for a morphism $f \colon A \to B$.
4. $\alpha_{T, T, T}$ and $\alpha_{T, T, T} \circ \alpha_{T, T, T}$, for an object with $(T \otimes T) \otimes T = T \otimes (T \otimes T)$.
:::

::: exercise exr:mlch-four {level=1}
Write the five bracketings of four factors $a$, $b$, $c$, $d$ and the five steps between them. Compute the measure $m$ of @prop:mlch-routes for each word. How many routes lead from the first word to the last one, and how long are they?
:::

::: exercise exr:mlch-strict-pentagon {level=1}
1. Let $\mathcal{D}$ be a strict monoidal category. What do the pentagon and the triangle say?
2. Let $M$ be a commutative monoid. It gives a strict monoidal category with one object $\ast$: the morphisms are the elements of $M$, and both $\circ$ and $\otimes$ are the product of $M$. Now replace the associator by an invertible element $a \in M$, and $\lambda$ and $\rho$ by invertible elements $l$ and $r$. For which $a$, $l$ and $r$ do we still have a monoidal category?
:::

::: exercise exr:mlch-group-cayley {level=2}
Let $G$ be a group, seen as a monoidal category with the elements as objects and with identity morphisms only.

1. Describe the objects and the morphisms of $\mathcal{E}(G)$.
2. What does @thm:mlch-strictification say for $G$?
3. Deduce Cayley's theorem: $G$ is isomorphic to a group of permutations of the set $G$. Where do you use inverses?
:::

::: exercise exr:mlch-loops {level=2}
1. Let $f \colon v \to v$ be a formal morphism. Show that $f(X)$ is the identity of $v(X)$ in each monoidal category.
2. Let $K$ have more than two elements, and let $c \in K$ with $c \neq 0, 1$. Multiplication by $c$ is an isomorphism $V \otimes V \to V \otimes V$ that is natural in $V$. Show that it is not the value of a formal morphism $a \otimes a \to a \otimes a$ if $V \neq 0$.
3. Find two different natural isomorphisms $(V \otimes W) \otimes V \to V \otimes (W \otimes V)$ of $K$-spaces that are given by formulas without scalars. Which one is formal?
:::

::: exercise exr:mlch-free-monoid {level=2}
Let $S^*$ be the free monoid on $S$, the set of finite sequences of letters. We see it as a monoidal category with identity morphisms only.

1. Show that $v \mapsto \bar v$ is a strict monoidal functor $\mathcal{F}(S) \to S^*$, and that it is an equivalence.
2. The functor $r \colon S^* \to \mathcal{F}(S)$ sends $p$ to its normal form. Find a structure that makes it strong monoidal. Is it strict?
3. Show that the statement in part 1 implies @thm:mlch-coherence.
:::

::: exercise exr:mlch-invertible {level=2}
Let $G$ be a group and $\omega$ a normalized 3-cocycle of $G$ with values in $K^\times$.

1. Call an object $A$ of a monoidal category invertible if there is an object $B$ with $A \otimes B \cong I \cong B \otimes A$. Show that the invertible objects of a strict skeletal monoidal category form a group under $\otimes$.
2. Let $\mathsf{Vect}_K(G, \omega)$ be monoidally equivalent to a strict skeletal category. Show that $\omega$ is a coboundary.
3. Let $\omega = 1$. Find a strict skeletal monoidal category that is monoidally equivalent to the category of the graded spaces $V$ with $V \cong K_a$ for some $a \in G$.
:::

::: exercise exr:mlch-left-module {level=2}
A left-module endofunctor of $\mathcal{C}$ has natural isomorphisms $\gamma_{X, Y} \colon X \otimes F(Y) \to F(X \otimes Y)$.

1. Let $M$ be a monoid. Find all maps $f \colon M \to M$ with $f(xy) = x f(y)$, and their composition.
2. Let $\mathcal{C}^{\mathrm{rev}}$ be the category $\mathcal{C}$ with the product $A \otimes^{\mathrm{rev}} B = B \otimes A$. Find $\alpha$, $\lambda$ and $\rho$ for it from those of $\mathcal{C}$.
3. Write the two rules that $\gamma$ must satisfy. Show that $- \otimes A$ is a left-module endofunctor.
4. To which monoidal category is the category of left-module endofunctors with composition equivalent?
:::

::: exercise exr:mlch-degree {level=2}
Take the graph of all bracketings of $n \ge 3$ factors.

1. Show that exactly $n - 2$ edges meet at each point.
2. Deduce the number of edges from the number of points for $n = 5, 6, 7$.
:::

::: exercise exr:mlch-count {level=2 compute=true}
Use `LeftBrackets`, `Graph` and `Count` of the package `coherence`. For $n = 3, 4, 5, 6, 7$ find the number of bracketings and the number of steps between them. Then count the routes from all brackets on the left to all brackets on the right, and find the lengths of the shortest and the longest route. Compare with @prop:mlch-routes and @exr:mlch-degree.
:::

::: exercise exr:mlch-lean {level=2 lean=true}
Prove the equation of @ex:mlch-one-line in Lean twice, once with the tactic `monoidal` and once by hand. In Mathlib `f ▷ X` is $f \otimes 1_X$ and `X ◁ f` is $1_X \otimes f$, and `f ≫ g` is first `f` and then `g`.

```lean
import Mathlib.Tactic.CategoryTheory.Monoidal.Basic
open CategoryTheory MonoidalCategory

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  sorry
```
:::

::: exercise exr:mlch-unit-rule {level=3}
Let $F \colon \mathcal{C} \to \mathcal{C}$ be a functor with natural isomorphisms $\gamma_{X, Y} \colon F(X) \otimes Y \to F(X \otimes Y)$ that satisfy @eq:mlch-module-pentagon. Show that they satisfy @eq:mlch-module-unit too. So the second rule in @def:mlch-module-endofunctor follows from the first one.
:::

::: exercise exr:mlch-termination {level=3}
We allow units in the words. A step replaces a part $(x \otimes y) \otimes z$ of a word by $x \otimes (y \otimes z)$, or a part $I \otimes x$ by $x$, or a part $x \otimes I$ by $x$. Here $x$, $y$ and $z$ are any words.

1. Extend the measure $m$ of @prop:mlch-routes to words with units, and show that each step lowers it.
2. Show that a word from which no step starts is a normal form.
3. Let $v$ be a word. Show that each sequence of steps from $v$ ends at $r(\bar v)$ after finitely many steps, in whatever order we do the steps.
:::

::: exercise exr:mlch-composite-functor {level=3}
Let $F \colon \mathcal{C} \to \mathcal{D}$ and $F' \colon \mathcal{D} \to \mathcal{D}_1$ be strong monoidal functors, and let $G_F$, $G_{F'}$ and $G_{F' \circ F}$ be the strict functors of the proof of @prop:mlch-strict-functor. Show that $G_{F' \circ F} = G_{F'} \circ G_F$.
:::

::: exercise exr:mlch-direct {level=4 source=maclane1963natural}
Prove @thm:mlch-coherence for all words, with units, from the pentagon, the triangle and @thm:mnct-kelly, and without a strict category. Use the steps of @exr:mlch-termination and the form of the proof by rewriting in @sec:mlch-rewriting.
:::

## Talk about it

- *Teach it.* Explain to a friend the difference between "all diagrams of associators commute" and "all formal diagrams commute". Use one object $T$ and the sign $-1$.
- In a program, a list can stand for a product of several factors. Which of the two strictifications of this chapter does a list look like? What do you gain, and what must the program compute when it joins two lists?
- Some books say "by Mac Lane's theorem we may assume that $\mathcal{C}$ is strict". Find a statement about monoidal categories for which this sentence is a correct first step of a proof, and one for which it is not.
- Project: extend the package `coherence` to words with units, with the steps of @exr:mlch-termination. Draw the graph of all words that you can reach from $((I \otimes a) \otimes (b \otimes I)) \otimes c$, and mark for each face which axiom or which theorem closes it.
