---
title: "Why one type of types is too many"
---

A type theory needs types of types. The type of the identity on every type, $\Pi A{:}*.\,A \to A$, quantifies over the types, so it needs a name $*$ for the collection of types. `List` takes a type and gives a type, so it is a term of a type $* \to *$. This section asks where $*$ itself lives, and why the first answer fails.

## A type for every type

In the λ-cube of Chapter 7 the answer is a second sort: $* : \square$, and $\square$ has no type (@def:dept-pts). The calculus of constructions can form $* \to *$, of sort $\square$, but it cannot quantify over the kinds, as $\Pi K{:}\square.\,K$ needs an axiom for $\square$. The shortest way to remove this limit is one sort with the axiom $* : *$. Then each type, each kind and the sort itself are terms of one universe, and every quantifier is allowed.

Martin-Löf's first type theory of 1971 took this way, with a universe $V$ and the rule $V \in V$ [@martinlof1971]. The rule is natural, since the universe holds every type, so it should hold itself. It is also the step that naive set theory took when it formed the set of all sets.

## The lesson of the paradoxes

Russell found the set of all sets that are not elements of themselves. If it is an element of itself, it is not, and if it is not, it is. His way out was a hierarchy: individuals have the type 0, classes of individuals the type 1, classes of these the type 2, and a class may only contain things of lower type [@russell1908]. The question "is $x$ an element of $x$?" then has no meaning, as both sides of $\in$ must differ in type.

Girard showed in 1972 that $* : *$ is inconsistent in the same way, by a type theoretic form of the paradox of Burali-Forti about the order of all ordinals [@girard1972]. There is a closed term of the type $\Pi q{:}*.\,q$, so every type has a term, and every proposition has a proof. @sec:univ-girard-paradox gives the proof in the short form of Hurkens.

## The plan of Lean

Lean follows Russell. It has a tower of universes, `Sort 0`, `Sort 1`, `Sort 2` and so on, with `Sort u : Sort (u + 1)` (@def:typ-universe). `Sort 0` is `Prop` and `Sort (u + 1)` is `Type u`. No universe is a term of itself, so the paradox has no place to start. A type that quantifies over `Type u` lives in `Type (u + 1)`, and the same rule moves each quantifier up one level.

The tower raises four questions. Is a type in `Type` also in `Type 1` (@sec:univ-hierarchy)? How does a definition work at every level at once (@sec:univ-levels)? Must a quantifier over `Prop` move up (@sec:univ-prop)? Which proofs may be taken apart to give data (@sec:univ-irrelevance)?

::: check chk:univ-why
1. In the calculus of constructions, which of $* \to *$, $\square \to *$ and $\Pi A{:}*.\,A$ have a type?
2. In which universe of Lean is `Type → Type`?
:::
