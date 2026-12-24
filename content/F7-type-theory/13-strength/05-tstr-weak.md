---
title: "Weaker type theories"
---

Below Lean on the ladder of @fig:tstr-opening stand type theories with fewer universes, with no impredicative `Prop`, or with no universe. This section places some of them, and states Aczel's interpretation of a set theory in a type theory.

## Type theory without universes

Martin-Löf type theory has Π-types, Σ-types, sums, identity types, the natural numbers, the unit type and the empty type [@martinlof1984]. Heyting arithmetic, the intuitionistic form of Peano arithmetic, is interpreted in it by the reading of propositions as types, except for Peano's fourth axiom. The reading takes $\forall$ as Π, $\exists$ as Σ, $\vee$ as a sum and $=$ as an identity type. An axiom of induction becomes the recursor of `Nat` with a family of types as its motive. Smith showed that the theory with no universe does not prove the fourth axiom $\neg(0 = n + 1)$ [@smith1988]. With a universe $U$, recursion on $n$ defines a family of types in $U$ that is the unit type at $0$ and $\bot$ at $n + 1$. A proof of $0 = n + 1$ then carries the member of the unit type to $\bot$. So the interpretation needs one universe, or the fourth axiom as a new rule.

A universe adds more strength. The W-types over $U$ give well-founded trees with branches indexed by any small type. With $U$ and W-types, the theory proves the consistency of a strong classical subsystem of second-order arithmetic, the one with $\Delta^1_2$ comprehension and bar induction [@griffor1994]. All of these theories are predicative: no type quantifies over a universe that contains it. F13 measures them by ordinals. Lean has the impredicative `Prop`, which System F already showed to be strong (@thm:girsn-unprovable).

## Aczel's sets

Aczel interpreted a constructive set theory in Martin-Löf type theory with one universe $U$ and W-types [@aczel1978]. A set is a well-founded tree: a type $A$ in $U$ of branches, and for each branch a set below it. The type of sets is the W-type of @def:indt-w-type
$$ V = \mathrm{W}_{A : U}\,A , \qquad \mathrm{sup}\,A\,f : V \quad \text{for } A : U \text{ and } f : A \to V . $$ {#eq:tstr-aczel-v}
Equality of sets is defined by recursion on both trees. Two sets $\mathrm{sup}\,A\,f$ and $\mathrm{sup}\,B\,g$ are equal when each $f\,a$ is equal to some $g\,b$, and each $g\,b$ to some $f\,a$. Membership is $x \in \mathrm{sup}\,B\,g$ when $x$ is equal to some $g\,b$. @fig:tstr-aczel shows three sets.

::: figure fig:tstr-aczel {fig=f7-tstr-aczel width=1.0}
Sets as well-founded trees in Aczel's interpretation. The empty set is $\mathrm{sup}\,\bot\,f$, a root with no branches. The set $\{\emptyset\}$ has one branch, indexed by the unit type, to the empty set. The set $\{\emptyset, \{\emptyset\}\}$ has two branches, indexed by `Bool`. The order of the branches does not matter, and a repeated branch gives an equal set.
:::

::: theorem thm:tstr-aczel (Aczel's interpretation) {lean="none: the constructive set theory CZF and its interpretation in type theory are not defined in Lean"}
With the equality and the membership above, every axiom of the constructive set theory CZF holds in $V$. So CZF is consistent relative to Martin-Löf type theory with one universe and W-types.
:::

The theorem is stated without proof. CZF is a set theory on intuitionistic logic. It has no power set axiom, and its axiom of separation is restricted to formulas whose quantifiers are bounded by sets. Werner's encoding in @thm:tstr-werner is the same tree with `Type` in place of $U$. The impredicative `Prop` then gives the power set, and the excluded middle with TTDA and TTCA gives the rest of ZFC.

::: check chk:tstr-weak
1. In @eq:tstr-aczel-v, why must $A$ be in $U$ and not any type?
2. Why is $\mathrm{sup}\,\bot\,f$ equal to $\mathrm{sup}\,\bot\,g$ for any two functions $f, g : \bot \to V$?
:::
