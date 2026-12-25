---
title: "Types as spaces"
---

The groupoid laws of Section 11.3 hold up to paths, and these paths between paths have their own laws, one level up. Read a type as a space, a term as a point and a path as a path. Then a path between paths is a homotopy, as in @fig:idty-opening, and the levels go on without end. In this reading a type is an ∞-groupoid, and the groupoid model of Section 11.4 keeps the first level only. The reading sorts the types by the level at which their paths stop carrying information.

::: definition def:idty-contractible (Contractible types, propositions and sets)
A type $A$ is a **contractible type** if it has a term of
$$ \mathrm{isContr}(A) = \Sigma c{:}A.\,\Pi x{:}A.\,\mathrm{Id}_A(c, x). $$
It is a proposition if it has a term of $\mathrm{isProp}(A) = \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y)$, and a set if it has a term of $\mathrm{isSet}(A) = \Pi x\,y{:}A.\,\mathrm{isProp}(\mathrm{Id}_A(x, y))$.
:::

::: lean def:idty-contractible
:::

A contractible type has one point up to a path, with the center $c$ and a path to every point. A proposition has at most one point up to a path, so a proposition with a point is contractible. A set is a type whose identity types are propositions. So $\mathrm{isSet}(A)$ is UIP for $A$, in the form of @def:idty-uip. These are the first three h-levels: $A$ has level $n + 1$ when each identity type $\mathrm{Id}_A(x, y)$ has level $n$, and the contractible types have level 0. @fig:idty-hlevels draws the three levels. By Hedberg's theorem, `Nat` and `Bool` are sets, and the universe of the groupoid model is not.

::: figure fig:idty-hlevels {fig=f7-idty-hlevels width=1.0}
The first three h-levels. A contractible type is one point with a path to each point. A proposition, such as the empty type or a single point, is contractible as soon as it has a point. A set may have many points, and between two points there is at most one path up to a homotopy. A type outside the three levels, such as the universe of the groupoid model, has two different loops at one point.
:::

A function between spaces that has an inverse up to homotopy is an equivalence. In type theory the inverse must come with its paths, and the form of this data matters.

::: definition def:idty-equivalence (Bi-invertible maps and equivalences)
A function $f : A \to B$ is a **bi-invertible map** if it has a term of
$$ \mathrm{biinv}(f) = (\Sigma g{:}B \to A.\,\Pi x{:}A.\,\mathrm{Id}(g\,(f\,x), x)) \times (\Sigma h{:}B \to A.\,\Pi y{:}B.\,\mathrm{Id}(f\,(h\,y), y)). $$
The type of equivalences is $A \simeq B = \Sigma f{:}A \to B.\,\mathrm{biinv}(f)$.
:::

::: lean def:idty-equivalence
:::

The definition asks for a left inverse $g$ and a right inverse $h$, which may differ. Then $g\,y = g\,(f\,(h\,y)) = h\,y$ by paths for each $y$, so each one is a two-sided inverse up to paths. One inverse with both paths gives the same equivalences, but its type is not a proposition in general. With function extensionality, the type $\mathrm{biinv}(f)$ is a proposition, so an equivalence is $f$ with a property and no extra structure [@hottbook2013, Chapter 4]. The identity of $A$ is an equivalence, with $g = h = \mathrm{id}$ and the paths $\mathrm{refl}$.

Lean has this notion as the structure `Equiv` of Mathlib, written `α ≃ β`, with the fields `toFun`, `invFun`, `left_inv` and `right_inv`: one inverse with both equations. Since the equations are proofs in `Prop`, the choice of form makes no difference there.

## The univalence axiom

A path between two types gives an equivalence. Let $\mathrm{Type}$ be a universe. For $A, B : \mathrm{Type}$, define
$$ \mathrm{idtoeqv} : \mathrm{Id}_{\mathrm{Type}}(A, B) \to A \simeq B $$
by path induction: at $\mathrm{refl}_A$ it gives the identity equivalence of $A$. Up to a path, its first component at $p$ is $\mathrm{transport}^{\lambda X.\,X}(p, \cdot)$, the function that `cast` is in Lean.

::: definition def:idty-univalence (The univalence axiom)
The **univalence axiom** for a universe $\mathrm{Type}$ states that $\mathrm{idtoeqv}$ is an equivalence for all $A, B : \mathrm{Type}$. Its inverse is written $\mathrm{ua} : A \simeq B \to \mathrm{Id}_{\mathrm{Type}}(A, B)$.
:::

::: lean def:idty-univalence
:::

So univalence states $\mathrm{Id}_{\mathrm{Type}}(A, B) \simeq (A \simeq B)$: paths between types are the same as equivalences. @fig:idty-univalence draws the two maps. Voevodsky proposed the axiom, and with it a type theory in which equivalent structures are equal and all constructions respect equivalence.

::: figure fig:idty-univalence {fig=f7-idty-univalence width=1.0}
The univalence axiom. On the left the type of the paths from $A$ to $B$ in the universe, on the right the type of the equivalences. The map $\mathrm{idtoeqv}$ goes right and sends $\mathrm{refl}_A$ to the identity. The map $\mathrm{ua}$ goes left. The two composites are the identity up to paths. The dots show the case $A = B = \mathrm{Bool}$, where each side has two terms.
:::

Univalence decides the question of function extensionality from Section 11.5.

::: theorem thm:idty-ua-funext (Univalence implies function extensionality) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
In Martin-Löf type theory with Π-types, Σ-types, identity types and a universe $\mathrm{Type}$ that satisfies the univalence axiom, function extensionality holds for all functions $f, g : \Pi x{:}A.\,B\,x$ with $A : \mathrm{Type}$ and $B : A \to \mathrm{Type}$. The proof is due to Voevodsky [@hottbook2013, Section 4.9].
:::

Awodey and Warren gave the homotopy reading of the rules: they interpreted the identity types in a model category, where a path is a path object in the sense of homotopy theory [@awodey2009]. The univalence axiom is consistent with the rules. Voevodsky built a model in the Kan simplicial sets with univalent universes, written up by Kapulkin and Lumsdaine [@kapulkin2021]. Its proof uses classical set theory with inaccessible cardinals. Cohen, Coquand, Huber and Mörtberg gave a cubical type theory, with a model in cubical sets in a constructive metatheory [@cohen2018]. In it function extensionality and univalence are theorems, and a path is a function from an interval. **Homotopy type theory** is the study of the type theory of Martin-Löf with univalence, and later with higher inductive types, read by homotopy as in this section [@hottbook2013].

## Equivalences of finite types

For finite types the equivalences can be listed. The package `examples/F7/idty` counts them.

::: algorithm alg:idty-equivs (The equivalences of small finite types)
Input: sizes $n$ and $m$. Output: the bi-invertible maps $\mathrm{Fin}\,n \to \mathrm{Fin}\,m$, with their number and the number of all maps.

1. List the $m^n$ maps $\mathrm{Fin}\,n \to \mathrm{Fin}\,m$ as lists of values.
2. For each map $f$, search the $n^m$ maps $g : \mathrm{Fin}\,m \to \mathrm{Fin}\,n$ for a left inverse, with $g\,(f\,i) = i$ for each $i$, and for a right inverse, with $f\,(g\,j) = j$ for each $j$.
3. Keep $f$ when it has both.
:::

::: lean alg:idty-equivs
:::

The example `Example_equivs` prints the four maps $\mathrm{Bool} \to \mathrm{Bool}$, with `false` as 0 and `true` as 1, and then the counts $k/M$ for $n, m \le 3$:

```text
const false [0 0] left inverse false right inverse false
id          [0 1] left inverse true right inverse true
not         [1 0] left inverse true right inverse true
const true  [1 1] left inverse false right inverse false
n = 0: 1/1 0/1 0/1 0/1
n = 1: 0/0 1/1 0/2 0/3
n = 2: 0/0 0/1 2/4 0/9
n = 3: 0/0 0/1 0/8 6/27
```

The counts are $n!$ on the diagonal and 0 off it, as the test `TestEquivCounts` checks up to 4. So $\mathrm{Bool} \simeq \mathrm{Bool}$ has two elements, and by univalence $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ has two elements up to paths, as in the groupoid model. Section 11.7 turns this into a proof that Lean refutes univalence.

::: check chk:idty-homotopy
1. Give the center and the paths that make $\mathrm{Unit}$ contractible.
2. What does $\mathrm{idtoeqv}(\mathrm{refl}_{\mathrm{Bool}})$ send `true` to?
:::
