---
title: "Link: sizes of universes"
---

This section meets F3, which built the cumulative hierarchy of sets and met the universes of Lean from the side of sets. It reads each universe as a set and asks how large it is. The later chapters do not depend on it.

## Sizes of universes {#sec:univ-link-f3 link=F3}

F3 met the universes of Lean as the [[universe-level|universe levels]] of @def:stl-universe-level: `Type u : Type (u + 1)`, and a type that quantifies over `Type u` lives one level up. This chapter added `Prop` at level 0, the level expressions with `imax`, and the rule that `Prop` is impredicative. F3 also defined an [[inaccessible-cardinal|inaccessible cardinal]] (@def:cum-inaccessible): an uncountable regular strong limit $\kappa$. If $\kappa$ is inaccessible, the stage $V_\kappa$ of the cumulative hierarchy is a model of ZFC (@thm:cum-inaccessible-model).

The set model of Lean reads a type as a set, a term as a member, and a Π-type as the set of dependent functions. A proposition is read as a set with at most one member, so `Prop` is read as the set $\{\emptyset, \{\emptyset\}\}$ of the two truth values. All proofs of a proposition then have the same value, which validates definitional proof irrelevance (@prop:univ-irrelevance). A Π-type into `Prop` is a proposition, so the model reads it as a truth value too: as $\{\emptyset\}$ if each factor is not empty and as $\emptyset$ otherwise, as @sec:tstr-set-model explains.

`Type u` is read as $V_{\kappa_u}$, where $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ are inaccessible cardinals. The universe must be closed under Π-types over its members. A product of fewer than $\kappa$ sets, each with fewer than $\kappa$ members, has fewer than $\kappa$ members when $\kappa$ is a regular strong limit, and this is where inaccessibility enters. The universe `Type u` is a member of `Type (u + 1)`, so $V_{\kappa_u} \in V_{\kappa_{u+1}}$, and the cardinals must increase. Carneiro builds such a model of the type theory of Lean in ZFC with inaccessible cardinals, one for each universe [@carneiro2019]. @fig:univ-sizes shows the picture.

::: figure fig:univ-sizes {fig=f7-univ-sizes width=1.0}
The universes of Lean in the set model. `Prop` is the set of two truth values. `Type`, `Type 1` and `Type 2` are the stages $V_{\kappa_0} \in V_{\kappa_1} \in V_{\kappa_2}$ of the cumulative hierarchy, at inaccessible cardinals. Each universe is a member of the next one, and each is closed under the Π-types over its members.
:::

Mathlib states smallness inside Lean. For `α : Type v`, the proposition `Small.{u} α` says that `α` is equivalent to some type of `Type u`. In the set model, `Small.{u} α` says that the set of `α` has fewer than $\kappa_u$ members. The theorem `not_small_type : ¬Small.{u} (Type (max u v))` says that `Type u` has no copy in `Type u`, which matches $|V_{\kappa_u}| = \kappa_u$. It is the type form of the rule of ZFC that the class of all sets is not a set, and the Lean form of @thm:univ-hurkens gives a proof of the same kind.

The model shows that Lean is consistent if ZFC with these inaccessible cardinals is. Some strength beyond ZFC is needed. The universes of Lean hold a model of ZFC (`ZFSet` in Mathlib). So a proof in ZFC that Lean is consistent would prove in ZFC that ZFC is consistent, against the second theorem of Gödel (@thm:inc-second). Chapter 13 compares the strength of Lean with that of set theory.

::: check chk:univ-sizes
1. In the set model, how many members does the set of `∀ α : Type, Nonempty α → Nonempty α` have?
2. Why can `Type 0` not be read as $V_\omega$, the set of hereditarily finite sets?
:::
